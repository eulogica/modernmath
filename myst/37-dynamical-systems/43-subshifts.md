(sec-subshifts)=
# Full shifts and subshifts

A subshift is a closed set of infinite sequences of letters that contains every translate of each of its elements. The sequences are
infinite to the right or in both directions. The shift moves every letter one place to the left. The translates of a sequence arise from it
by repeated application of the shift, and also of its inverse if the sequences are infinite in both directions. More generally, the letters
are placed at the elements of a group or of a monoid, and there is one shift map for each of its elements. For a countable group and a
finite alphabet with at least two letters, the subshifts of {prf:ref}`def-subshift` are the nonempty subshifts of this page. The empty set,
which is excluded there, is a subshift here.

Subshifts record the orbits of other systems. If a space is divided into finitely many pieces, then a map of the space into itself assigns
to each point the sequence of the pieces that the orbit of the point visits, and the passage from a point to its image becomes the shift. If
the map sends no point of one piece into a certain other piece, then a word of two letters does not occur in these sequences. For example,
the sequences of zeros and ones in which no two consecutive terms are equal to $1$ form a subshift with one forbidden word, the word $11$.
If the alphabet is discrete, for instance finite, then every subshift of sequences is given by a set of forbidden words, which may be
infinite, and it is determined by the words that occur in its elements.

This page contains, as its main results, the theorem that the subshifts over a discrete alphabet are the sets that are given by forbidden
patterns, and that such a subshift is determined by its language ({prf:ref}`thm-subshifts-and-forbidden-patterns`); the description of the
languages of subshifts of sequences over a discrete alphabet ({prf:ref}`thm-languages-of-sequences`); the bijection between the two-sided
subshifts and the one-sided subshifts that the shift maps onto themselves, over a compact alphabet
({prf:ref}`thm-one-sided-and-two-sided-subshifts`); and the periodic points of the shift of one-sided and of two-sided sequences, which
correspond to words and form a dense set ({prf:ref}`thm-periodic-sequences`).

It also contains the full shift over a monoid and its shift maps, their composition and powers, and the conditions under which they are
injective or surjective ({prf:ref}`def-full-shift` and {prf:ref}`prop-shift-maps`, {prf:ref}`prop-powers-of-shift-maps`, and
{prf:ref}`prop-injective-and-surjective-shift-maps`); patterns, their cylinders, which form a base of the topology if the alphabet is
discrete, and their occurrences ({prf:ref}`def-pattern` and {prf:ref}`prop-occurrences-of-patterns`,
{prf:ref}`prop-occurrences-at-a-given-element`, and {prf:ref}`prop-cylinders-form-a-base`); subshifts, the invariance of a set of sequences,
the lattice of subshifts, compact and Polish subshifts, and the subshift with given forbidden patterns ({prf:ref}`def-subshift-over-monoid`
and {prf:ref}`prop-invariant-sets-of-configurations`, {prf:ref}`prop-operations-on-subshifts`, {prf:ref}`prop-topology-of-subshifts`, and
{prf:ref}`prop-forbidden-patterns-define-subshifts`); the language of a subshift and the number of its patterns
({prf:ref}`def-language-of-subshift` and {prf:ref}`prop-rules-for-languages` and {prf:ref}`prop-number-of-patterns`); the map that forgets
the part of a two-sided sequence to the left of a coordinate ({prf:ref}`prop-reading-from-a-coordinate`); the periodic points of the shift
maps ({prf:ref}`prop-periodic-points-of-shift-maps`); examples, among them the golden mean shift and the even shift
({prf:ref}`ex-subshifts`); and subshifts whose positions are the elements of a set on which a group acts
({prf:ref}`def-subshift-of-an-action` and {prf:ref}`prop-subshifts-of-actions`).

**Conventions.** $M$ is a monoid, written multiplicatively, with the neutral element $1$. The sets $\mathbb{N}=\{0,1,2,\dots\}$ and
$\mathbb{Z}$ are monoids under addition, and their neutral element is $0$. A map $x$ on a set $I$ has the restriction $x|_U$ to
$U\subseteq I$. For a map $f$ of a set into itself $f^0$ is the identity, and $f^{n+1}=f\circ f^n$. A compact space need not be Hausdorff on
this page. A finite set, and every set that is called discrete, carries the discrete topology. The number of elements of a finite set $E$ is
$|E|$.

(sec-subshifts-full-shift)=
## The full shift

:::{prf:definition} Full shift and shift maps
:label: def-full-shift

Let $M$ be a monoid, and let $A$ be a topological space, called the *alphabet*. The elements of $A$ are called *letters*. The *full shift*
over $M$ with the alphabet $A$ is the set $A^M$ of all maps $x\colon M\to A$ with the product topology. Its elements are called
*configurations*. For $g\in M$ the *shift map* $\sigma_g\colon A^M\to A^M$ is given by

$$
(\sigma_gx)(h)=x(gh)\qquad(h\in M).
$$

For $M=\mathbb{N}$ and for $M=\mathbb{Z}$ the configurations are the one-sided sequences $x=(x_n)_{n\in\mathbb{N}}$ and the two-sided
sequences $x=(x_n)_{n\in\mathbb{Z}}$ with $x_n=x(n)$. In both cases $\sigma=\sigma_1$ is called the *shift*. It satisfies
$(\sigma x)_n=x_{n+1}$.
:::

The alphabet is finite in most applications. The shift moves all letters one place to the left. On $A^{\mathbb{N}}$ the letter $x_0$ is
lost, so that $\sigma(x_0,x_1,x_2,\dots)=(x_1,x_2,x_3,\dots)$.

:::{prf:proposition} Rules for the shift maps
:label: prop-shift-maps

Let $M$ be a monoid, let $A$ be a topological space, and let $g,h\in M$.

1. The map $\sigma_1$ is the identity of $A^M$, and $\sigma_{gh}=\sigma_h\circ\sigma_g$.
1. The map $\sigma_g$ is continuous.
:::

:::{prf:proof}
(1) For $x\in A^M$ and $k\in M$ we have $(\sigma_1x)(k)=x(k)$ and $(\sigma_h(\sigma_gx))(k)=(\sigma_gx)(hk)=x(ghk)=(\sigma_{gh}x)(k)$.

(2) For $h\in M$ the value $(\sigma_gx)(h)=x(gh)$ depends continuously on $x$, because it is the value of a projection of the product $A^M$.
So $\sigma_g$ is continuous by {prf:ref}`prop-product-continuity`(1).
:::

If $M$ is commutative, then the shift maps commute with each other, and $(g,x)\mapsto\sigma_gx$ is an action of $M$. In general the order of
the factors is reversed in (1). For a group one passes to inverses to get an action, as in {prf:ref}`prop-powers-of-shift-maps`(2). Another
convention uses the maps that send $x$ to the configuration $h\mapsto x(hg)$ instead. They define an action of every monoid, and they are
the shift maps of the opposite monoid, in which the order of the factors is reversed.

:::{prf:proposition} Powers of a shift map
:label: prop-powers-of-shift-maps

Let $M$ be a monoid, let $A$ be a topological space, and let $g\in M$.

1. For every $n\in\mathbb{N}$ we have $(\sigma_g)^n=\sigma_{g^n}$.
1. If $M$ is a group, then $\sigma_g$ is bijective with the inverse $\sigma_{g^{-1}}$, and $g\cdot x=\sigma_{g^{-1}}x$ defines an action of
   the group $M$ on $A^M$. So $(g\cdot x)(h)=x(g^{-1}h)$ for $h\in M$.
1. If $M$ is a group, and if $S\subseteq A^M$ is a set with $\sigma_g^{-1}(S)=S$, then $(\sigma_{g^k})^{-1}(S)=S$ for every
   $k\in\mathbb{Z}$.
:::

:::{prf:proof}
We use {prf:ref}`prop-shift-maps`(1) throughout. (1) The claim holds for $n=0$, because $\sigma_1$ is the identity. If it holds for $n$,
then $(\sigma_g)^{n+1}=\sigma_g\circ\sigma_{g^n}=\sigma_{g^ng}=\sigma_{g^{n+1}}$.

(2) We have $\sigma_g\circ\sigma_{g^{-1}}=\sigma_{g^{-1}g}=\sigma_1$ and in the same way $\sigma_{g^{-1}}\circ\sigma_g=\sigma_1$. Moreover
$1\cdot x=x$ and $(gh)\cdot x=\sigma_{h^{-1}g^{-1}}x=\sigma_{g^{-1}}(\sigma_{h^{-1}}x)=g\cdot(h\cdot x)$.

(3) For $k\geq0$ the map $\sigma_{g^k}$ is the iterate $(\sigma_g)^k$ by (1), and the claim follows by induction on $k$. Since $\sigma_g$ is
bijective with the inverse $\sigma_{g^{-1}}$, we also have $\sigma_{g^{-1}}^{-1}(S)=\sigma_g(S)=\sigma_g(\sigma_g^{-1}(S))=S$. So the claim
for $k<0$ follows from the one for $-k$ and the element $g^{-1}$.
:::

If $M$ is a group, then every shift map is a homeomorphism of $A^M$, because its inverse is a shift map as well, and all shift maps are
continuous.

:::{prf:proposition} Injective and surjective shift maps
:label: prop-injective-and-surjective-shift-maps

Let $M$ be a monoid, let $A$ be a topological space with at least two elements, and let $g\in M$.

1. The map $\sigma_g\colon A^M\to A^M$ is surjective if and only if $gh=gh'$ implies $h=h'$ for all $h,h'\in M$.
1. The map $\sigma_g\colon A^M\to A^M$ is injective if and only if $gM=M$.
:::

:::{prf:proof}
Let $\lambda\colon M\to M$ be the map $h\mapsto gh$, so that $\sigma_gx=x\circ\lambda$.

(1) Let $\lambda$ be injective, let $y\in A^M$, and let $a\in A$. Define $x(gh)=y(h)$ for $h\in M$ and $x(k)=a$ for $k\notin gM$. Then
$\sigma_gx=y$. Conversely, let $h\neq h'$ and $gh=gh'$. Then every configuration in the image of $\sigma_g$ has the same value at $h$ and at
$h'$, but not every element of $A^M$ has this property, because $A$ has two elements.

(2) Let $gM=M$. If $\sigma_gx=\sigma_gy$, then $x$ and $y$ are equal on $gM=M$. Conversely, let $k\in M\setminus gM$. Two different
configurations that are equal on $M\setminus\{k\}$ have the same image under $\sigma_g$.
:::

In particular all shift maps are surjective if $M$ is left cancellative, that is, if $gh=gh'$ implies $h=h'$ for all $g,h,h'\in M$. Groups,
and the monoid $\mathbb{N}$, have this property. If $A$ has at least two letters, then the shift of $A^{\mathbb{N}}$ is surjective and not
injective. The shift of $A^{\mathbb{Z}}$ is bijective.

(sec-subshifts-patterns)=
## Patterns and cylinders

A pattern is a configuration on a finite set of positions. Patterns describe the open sets of the full shift over a discrete alphabet, and a
subshift can be given by the patterns that are forbidden in it.

:::{prf:definition} Patterns, cylinders, and forbidden patterns
:label: def-pattern

Let $M$ be a monoid, and let $A$ be a topological space. A *pattern* over $M$ with letters in $A$ is a map $p\colon U\to A$ on a finite set
$U\subseteq M$, which is called the *support* of $p$. The *cylinder* of $p$ is the set

$$
[p]=\{x\in A^M:x|_U=p\}.
$$

The pattern $p$ *occurs* in a configuration $x\in A^M$ at $g\in M$ if $x(gu)=p(u)$ for every $u\in U$, that is, if $\sigma_gx\in[p]$. It
*occurs* in $x$ if it occurs in $x$ at some $g\in M$. For a set $P$ of patterns over $M$ with letters in $A$ let

$$
X_P=\{x\in A^M:\text{no pattern in }P\text{ occurs in }x\}.
$$

The elements of $P$ are then called the *forbidden patterns*. For $M=\mathbb{N}$ and for $M=\mathbb{Z}$ a word $w=a_0a_1\cdots a_{n-1}$ over
$A$ is identified with the pattern $\{0,\dots,n-1\}\to A$, $k\mapsto a_k$. So $w$ occurs in $x$ at $m$ if and only if
$x_mx_{m+1}\cdots x_{m+n-1}=w$.
:::

The pattern with the empty support occurs in every configuration at every $g$, and its cylinder is $A^M$. For sets $P$ and $Q$ of patterns
the definition gives $X_{P\cup Q}=X_P\cap X_Q$. The cylinders $N_n(x)$ of {prf:ref}`def-cylinder` are, for $M=\mathbb{N}$, the cylinders of
the patterns with a support $\{0,\dots,n-1\}$.

:::{prf:proposition} Cylinders and occurrences
:label: prop-occurrences-of-patterns

Let $M$ be a monoid, let $A$ be a topological space, let $p\colon U\to A$ be a pattern over $M$, let $g,h\in M$, and let $x\in A^M$.

1. If $A$ is a $T_1$ space, then the cylinder $[p]$ is closed in $A^M$. If $A$ is discrete, then $[p]$ is open and closed.
1. The pattern $p$ occurs in $\sigma_gx$ at $h$ if and only if it occurs in $x$ at $gh$.
1. Let $M$ be left cancellative. Then $p$ occurs in $x$ at $g$ if and only if $x\in[gp]$, where $gp$ is the pattern with the support $gU$
   and $(gp)(gu)=p(u)$ for $u\in U$.
:::

:::{prf:proof}
(1) The cylinder is the intersection of the preimages of the sets $\{p(u)\}$ under the projections $x\mapsto x(u)$ with $u\in U$. These
finitely many maps are continuous ({prf:ref}`prop-product-continuity`(1)). The sets $\{p(u)\}$ are closed in a $T_1$ space, and they are
open and closed in a discrete space. By {prf:ref}`thm-continuity-criteria` the same holds for their preimages.

(2) By {prf:ref}`prop-shift-maps`(1) we have $\sigma_h(\sigma_gx)=\sigma_{gh}x$.

(3) Since $M$ is left cancellative, $gp$ is well defined. Both conditions say that $x(gu)=p(u)$ for every $u\in U$.
:::

:::{prf:proposition} Occurrences at a given element
:label: prop-occurrences-at-a-given-element

Let $M$ be a monoid, let $A$ be a topological space, let $p$ be a pattern over $M$ with letters in $A$, and let $g\in M$. The set of all
configurations $x\in A^M$ in which $p$ occurs at $g$ is closed if $A$ is a $T_1$ space, and it is open and closed if $A$ is discrete.
:::

:::{prf:proof}
This set is the preimage of the cylinder $[p]$ under $\sigma_g$, which is continuous by {prf:ref}`prop-shift-maps`(2). So the claim follows
from {prf:ref}`prop-occurrences-of-patterns`(1) and {prf:ref}`thm-continuity-criteria`.
:::

:::{prf:proposition} Cylinders form a base
:label: prop-cylinders-form-a-base

Let $M$ be a monoid, and let $A$ be a discrete space. The cylinders of the patterns over $M$ with letters in $A$ form a base of the topology
of $A^M$.
:::

:::{prf:proof}
The cylinders are open by {prf:ref}`prop-occurrences-of-patterns`(1). Let $W\subseteq A^M$ be open, and let $x\in W$. By
{prf:ref}`prop-product-topology`(2) there are a finite set $U\subseteq M$ and open sets $V_u\ni x(u)$ for $u\in U$ such that $W$ contains
every $y\in A^M$ with $y(u)\in V_u$ for all $u\in U$. So $x\in[x|_U]\subseteq W$, and the claim follows from
{prf:ref}`prop-topological-basis`(1).
:::

(sec-subshifts-subshifts)=
## Subshifts

:::{prf:definition} Subshift
:label: def-subshift-over-monoid

Let $M$ be a monoid, and let $A$ be a topological space. A set $S\subseteq A^M$ is *invariant* if $\sigma_g(S)\subseteq S$ for every
$g\in M$. A *subshift* over $M$ with the alphabet $A$ is a closed invariant subset of $A^M$. For $M=\mathbb{N}$ it is called *one-sided*,
and for $M=\mathbb{Z}$ it is called *two-sided*.
:::

Subshifts are also called shift spaces. If $M$ is a group, then a set is invariant if and only if it is invariant under the action of
{prf:ref}`prop-powers-of-shift-maps`(2), because $g^{-1}$ runs through $M$ with $g$. For a countable group and a finite alphabet with at
least two letters this is the invariance in {prf:ref}`def-subshift`. So the two definitions differ only in the empty set.

:::{prf:proposition} Invariant sets of configurations
:label: prop-invariant-sets-of-configurations

Let $A$ be a topological space.

1. Let $M$ be a group, and let $S\subseteq A^M$ be invariant. Then $\sigma_g(S)=S$ for every $g\in M$.
1. A set $S\subseteq A^{\mathbb{N}}$ is invariant if and only if $\sigma(S)\subseteq S$.
1. A set $S\subseteq A^{\mathbb{Z}}$ is invariant if and only if $\sigma(S)=S$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-powers-of-shift-maps`(2) we have $S=\sigma_g(\sigma_{g^{-1}}(S))\subseteq\sigma_g(S)\subseteq S$.

(2) This holds because $\sigma_n=\sigma^n$ for $n\in\mathbb{N}$ by {prf:ref}`prop-powers-of-shift-maps`(1).

(3) An invariant set $S$ satisfies $\sigma(S)=S$ by (1). Conversely, let $\sigma(S)=S$. Since $\sigma$ is bijective, $\sigma^{-1}(S)=S$. By
{prf:ref}`prop-powers-of-shift-maps`(3) we get $\sigma_n^{-1}(S)=S$ for every $n\in\mathbb{Z}$, and so $\sigma_n(S)\subseteq S$.
:::

In (3) the inclusion $\sigma(S)\subseteq S$ does not suffice. The set of all $x\in\{0,1\}^{\mathbb{Z}}$ with $x_n=0$ for every $n\geq0$ is
closed, and $\sigma$ maps it into itself, but it is not invariant under $\sigma_{-1}$.

:::{prf:proposition} Intersections, unions, and closures of subshifts
:label: prop-operations-on-subshifts

Let $M$ be a monoid, and let $A$ be a topological space.

1. The sets $\varnothing$ and $A^M$ are subshifts.
1. The intersection of a nonempty family of subshifts and the union of a finite family of subshifts are subshifts.
1. The closure of an invariant set $S\subseteq A^M$ is the smallest subshift that contains $S$. In particular the closure of the orbit
   $\{\sigma_gx:g\in M\}$ of a configuration $x$ is the smallest subshift that contains $x$.
1. The subshifts over $M$ with the alphabet $A$, ordered by inclusion, form a complete lattice ({prf:ref}`def-transfinite-iteration`).
:::

:::{prf:proof}
(1) and (2) are clear from the definition.

(3) Let $g\in M$. Since $\sigma_g$ is continuous ({prf:ref}`prop-shift-maps`(2)), {prf:ref}`thm-continuity-criteria` gives
$\sigma_g(\overline S)\subseteq\overline{\sigma_g(S)}\subseteq\overline S$. So $\overline S$ is a subshift, and every closed set that
contains $S$ contains $\overline S$. The orbit of $x$ is invariant, because $\sigma_h(\sigma_gx)=\sigma_{gh}x$, and it contains
$x=\sigma_1x$. Every subshift that contains $x$ contains its orbit.

(4) The greatest lower bound of a nonempty family of subshifts is its intersection by (2), and that of the empty family is $A^M$. The least
upper bound of a family is the closure of its union by (3), because the union of invariant sets is invariant.
:::

:::{prf:proposition} Compact and Polish subshifts
:label: prop-topology-of-subshifts

Let $M$ be a monoid, let $A$ be a topological space, and let $X\subseteq A^M$ be a subshift with the subspace topology.

1. If $A$ is compact, then $X$ is compact.
1. If $M$ is countable and $A$ is a Polish space, then $X$ is a Polish space, and with its Borel sets it is a standard Borel space.
:::

:::{prf:proof}
The set $X$ is closed in $A^M$. (1) The space $A^M$ is compact by Tychonoff's theorem ({prf:ref}`thm-tychonoff`), and so are its closed
subsets ({prf:ref}`prop-compact-sets`(2)).

(2) A countable product of Polish spaces and a closed subspace of a Polish space are Polish by {prf:ref}`prop-polish-operations`.
:::

The proof uses only that $X$ is closed. Part (1) applies to every finite alphabet, and part (2) to every countable discrete alphabet if $M$
is countable. If $M$ is a group with the discrete topology, and if $A$ is a compact Hausdorff space, then every nonempty subshift is a flow
of $M$ in the sense of {prf:ref}`def-flow`, with the action of {prf:ref}`prop-powers-of-shift-maps`(2).

:::{prf:proposition} Forbidden patterns define subshifts
:label: prop-forbidden-patterns-define-subshifts

Let $M$ be a monoid, let $A$ be a discrete space, and let $P$ be a set of patterns over $M$ with letters in $A$. Then $X_P$ is a subshift.
:::

:::{prf:proof}
By {prf:ref}`prop-occurrences-at-a-given-element` the configurations in which a given pattern occurs at a given element form an open set.
The complement of $X_P$ is a union of such sets, so $X_P$ is closed. Let $x\in X_P$ and $g\in M$. If some $p\in P$ occurred in $\sigma_gx$
at $h$, then it would occur in $x$ at $gh$, by {prf:ref}`prop-occurrences-of-patterns`(2). So $\sigma_gx\in X_P$.
:::

(sec-subshifts-language)=
## The language of a subshift

The patterns that are seen in the elements of a subshift form its language. If the alphabet is discrete, then all other patterns can be
taken as the forbidden ones, and so the language determines the subshift.

:::{prf:definition} Language of a set of configurations
:label: def-language-of-subshift

Let $M$ be a monoid, let $A$ be a topological space, and let $X\subseteq A^M$ be a set. For a finite set $U\subseteq M$ let

$$
L_U(X)=\{x|_U:x\in X\}.
$$

This is a set of patterns with the support $U$. The *language* $L(X)$ of $X$ is the union of the sets $L_U(X)$ over all finite sets
$U\subseteq M$. For $M=\mathbb{N}$ and for $M=\mathbb{Z}$ let $W_n(X)=\{x_0x_1\cdots x_{n-1}:x\in X\}$ for $n\in\mathbb{N}$. This is the set
of the words of length $n$ in $L(X)$. The elements of $W(X)=\bigcup_{n\in\mathbb{N}}W_n(X)$ are called the *words* of $X$.
:::

:::{prf:proposition} Rules for languages
:label: prop-rules-for-languages

Let $M$ be a monoid, let $A$ be a topological space, let $X,Y\subseteq A^M$ be sets, and let $U\subseteq M$ be finite.

1. If $X\subseteq Y$, then $L_U(X)\subseteq L_U(Y)$. Moreover $L_U(X\cup Y)=L_U(X)\cup L_U(Y)$ and
   $L_U(X\cap Y)\subseteq L_U(X)\cap L_U(Y)$.
1. If $A$ is finite, then there are only finitely many patterns over $M$ with letters in $A$ and with the support $U$.
:::

:::{prf:proof}
(1) This holds for the images of sets under every map, here under $x\mapsto x|_U$. (2) These patterns are the maps from the finite set $U$
to the finite set $A$.
:::

The last inclusion in (1) can be strict, also for subshifts. The one-sided subshifts $X=\{000\cdots\}$ and $Y=\{0101\cdots,1010\cdots\}$ are
disjoint, but the word $0$ belongs to $L(X)$ and to $L(Y)$.

:::{prf:proposition} Number of patterns
:label: prop-number-of-patterns

Let $M$ be a monoid, let $A$ be finite, let $X\subseteq A^M$ be a set, and let $V\subseteq U\subseteq M$ be finite sets. The map
$p\mapsto p|_V$ sends $L_U(X)$ onto $L_V(X)$, and so $|L_V(X)|\leq|L_U(X)|\leq|A|^{|U|}$. In particular, for $M=\mathbb{N}$ and for
$M=\mathbb{Z}$, the number $|W_n(X)|$ of the words of length $n$ does not decrease if $n$ increases.
:::

:::{prf:proof}
For $x\in X$ the restriction of $x|_U$ to $V$ is $x|_V$. The set $U$ has $|A|^{|U|}$ maps to $A$. The last statement is the case of the sets
$\{0,\dots,n-1\}$.
:::

For a one-sided or a two-sided subshift over a finite alphabet the exponential growth rate of $|W_n(X)|$ is the topological entropy
({prf:ref}`thm-entropy-of-subshifts`).

:::{prf:theorem} Subshifts, languages, and forbidden patterns
:label: thm-subshifts-and-forbidden-patterns

Let $M$ be a monoid, let $A$ be a discrete space, and let $X\subseteq A^M$ be a subshift.

1. A pattern over $M$ with letters in $A$ belongs to $L(X)$ if and only if it occurs in some element of $X$.
1. A configuration $x\in A^M$ belongs to $X$ if and only if $x|_U\in L_U(X)$ for every finite set $U\subseteq M$.
1. We have $X=X_P$, where $P$ is the set of all patterns over $M$ with letters in $A$ that do not belong to $L(X)$. So the subshifts over
   $M$ with the alphabet $A$ are the sets that are given by forbidden patterns.
1. Let $Y\subseteq A^M$ be another subshift. Then $X\subseteq Y$ if and only if $L(X)\subseteq L(Y)$, and $X=Y$ if and only if $L(X)=L(Y)$.
:::

:::{prf:proof}
(1) A pattern $x|_U$ with $x\in X$ occurs in $x$ at $1$. Conversely, if $p$ with the support $U$ occurs in $x\in X$ at $g$, then
$p=(\sigma_gx)|_U$ and $\sigma_gx\in X$.

(2) The condition is necessary by definition. Let $x\notin X$. Since the complement of $X$ is open, {prf:ref}`prop-cylinders-form-a-base`
and {prf:ref}`prop-topological-basis`(1) give a pattern $p$ with $x\in[p]$ and $[p]\cap X=\varnothing$. Let $U$ be its support. Then
$p=x|_U$, and no element of $X$ has the restriction $p$ to $U$. So $x|_U\notin L_U(X)$.

(3) If $x\in X$, then all patterns that occur in $x$ belong to $L(X)$ by (1), and so $x\in X_P$. Conversely, let $x\in X_P$. For every
finite set $U\subseteq M$ the pattern $x|_U$ occurs in $x$ at $1$. So it does not belong to $P$, and it is an element of $L(X)$ with the
support $U$, that is, of $L_U(X)$. By (2) we get $x\in X$. The second statement follows with
{prf:ref}`prop-forbidden-patterns-define-subshifts`.

(4) If $X\subseteq Y$, then $L(X)\subseteq L(Y)$ by {prf:ref}`prop-rules-for-languages`(1). Conversely, let $L(X)\subseteq L(Y)$ and
$x\in X$. For every finite $U$ the pattern $x|_U$ is an element of $L(Y)$ with the support $U$, and hence of $L_U(Y)$. By (2) we get
$x\in Y$.
:::

Subshifts over $\mathbb{N}$ and $\mathbb{Z}$ are already determined by their words, and the sets of words that belong to them can be
described.

:::{prf:theorem} Languages of one-sided and two-sided subshifts
:label: thm-languages-of-sequences

A word $u$ is a *factor* of a word $w$ if $w=vuv'$ for some words $v$ and $v'$. Let $A$ be a discrete space. In (2) and (3) let $L$ be a set
of words over $A$ that contains every factor of each of its elements.

1. A subshift $X$ of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$ consists of all sequences $x$ such that every word that occurs in $x$ belongs
   to $W(X)$. In particular it is determined by $W(X)$.
1. There is a subshift $X\subseteq A^{\mathbb{N}}$ with $W(X)=L$ if and only if for every $w\in L$ there is $a\in A$ with $wa\in L$.
1. There is a subshift $X\subseteq A^{\mathbb{Z}}$ with $W(X)=L$ if and only if for every $w\in L$ there are $a,b\in A$ with $awb\in L$.
:::

:::{prf:proof}
(1) Words that occur in elements of $X$ belong to $W(X)$ by {prf:ref}`thm-subshifts-and-forbidden-patterns`(1). Conversely, let every word
that occurs in $x$ belong to $W(X)$, and let $U$ be a finite set of positions. Choose a position $m$ and $n\in\mathbb{N}$ with
$U\subseteq\{m,\dots,m+n-1\}$, where $m=0$ for one-sided sequences. The word $x_mx_{m+1}\cdots x_{m+n-1}$ belongs to $W(X)$, so it is equal
to $y_0y_1\cdots y_{n-1}$ for some $y\in X$. The sequence $z=\sigma_{-m}y$ belongs to $X$, and $z_{m+i}=y_i=x_{m+i}$ for $0\leq i<n$. So
$x|_U=z|_U\in L_U(X)$, and $x\in X$ by {prf:ref}`thm-subshifts-and-forbidden-patterns`(2).

(2) If $w=x_0\cdots x_{n-1}$ with $x\in X$, then $wx_n\in W(X)$. Conversely, let the condition hold, and let $X$ be the set of all
$x\in A^{\mathbb{N}}$ such that every word that occurs in $x$ belongs to $L$. This is a subshift by
{prf:ref}`prop-forbidden-patterns-define-subshifts`, and $W(X)\subseteq L$. Let $w\in L$. By the condition we can choose letters
$a_1,a_2,\dots$ one after the other such that $wa_1\cdots a_k\in L$ for every $k$. Let $x\in A^{\mathbb{N}}$ be the sequence that begins
with $w$ and continues with $a_1,a_2,\dots$. Every word that occurs in $x$ is a factor of $wa_1\cdots a_k$ for some $k$, and so it belongs
to $L$. Hence $x\in X$ and $w\in W(X)$.

(3) If $w=x_0\cdots x_{n-1}$ with $x\in X$, then $x_{-1}wx_n$ occurs in $x$, and it belongs to $W(X)$ by
{prf:ref}`thm-subshifts-and-forbidden-patterns`(1). Conversely, let the condition hold, and define $X\subseteq A^{\mathbb{Z}}$ as in (2).
Let $w\in L$ have the length $n$. By the condition there are letters $a_1,a_2,\dots$ and $b_1,b_2,\dots$ such that
$w_k=a_k\cdots a_1wb_1\cdots b_k$ belongs to $L$ for every $k$. Let $x\in A^{\mathbb{Z}}$ be the sequence with $x_0\cdots x_{n-1}=w$, with
$x_{-k}=a_k$, and with $x_{n-1+k}=b_k$ for $k\geq1$. Every word that occurs in $x$ is a factor of some $w_k$. So $x\in X$ and $w\in W(X)$.
:::

The hypothesis that $L$ contains the factors of its elements is necessary, because every factor of a word of a subshift is a word of the
subshift. The empty set of words belongs to the empty subshift. The set of the words of a nonempty subshift contains the empty word, and it
is infinite.

(sec-subshifts-sides)=
## One-sided and two-sided subshifts

If a two-sided sequence is read from some coordinate on, then it gives a one-sided sequence. Over a compact alphabet a two-sided subshift
can be recovered from the one-sided sequences that arise from its elements in this way.

:::{prf:proposition} Reading a two-sided sequence from a coordinate on
:label: prop-reading-from-a-coordinate

Let $A$ be a topological space, let $c\in\mathbb{Z}$, and let $\rho_c\colon A^{\mathbb{Z}}\to A^{\mathbb{N}}$ be the map with
$(\rho_cx)_n=x_{c+n}$ for $n\in\mathbb{N}$. Then $\rho_c$ is continuous, and $\rho_c\circ\sigma=\sigma\circ\rho_c$.
:::

:::{prf:proof}
Each coordinate of $\rho_cx$ is a coordinate of $x$, so $\rho_c$ is continuous by {prf:ref}`prop-product-continuity`(1). Both sides of the
equation send $x$ to the sequence $(x_{c+n+1})_{n\in\mathbb{N}}$.
:::

:::{prf:theorem} One-sided and two-sided subshifts
:label: thm-one-sided-and-two-sided-subshifts

Let $A$ be a compact space, for example a finite set.

1. Let $X\subseteq A^{\mathbb{Z}}$ be a subshift. The set $\rho_c(X)$ is the same for all $c\in\mathbb{Z}$. It is a subshift
   $Y\subseteq A^{\mathbb{N}}$ with $\sigma(Y)=Y$, and $W(Y)=W(X)$.
1. The map $X\mapsto\rho_0(X)$ is a bijection from the set of all subshifts $X\subseteq A^{\mathbb{Z}}$ onto the set of all subshifts
   $Y\subseteq A^{\mathbb{N}}$ with $\sigma(Y)=Y$. Its inverse sends $Y$ to
   $\{x\in A^{\mathbb{Z}}:\rho_c(x)\in Y\text{ for every }c\in\mathbb{Z}\}$.
:::

:::{prf:proof}
(1) For $c\in\mathbb{Z}$ we have $\rho_c=\rho_0\circ\sigma_c$, and $\sigma_c(X)=X$ by {prf:ref}`prop-invariant-sets-of-configurations`(1).
So $\rho_c(X)=\rho_0(X)$. Let $Y$ be this set. The space $A^{\mathbb{Z}}$ is the product of $A^{\mathbb{N}}$ and of the space of all maps
from the set of the negative integers to $A$ ({prf:ref}`prop-product-associativity`(3)), and $\rho_0$ is the projection onto
$A^{\mathbb{N}}$. The other factor is compact by Tychonoff's theorem ({prf:ref}`thm-tychonoff`). So $\rho_0$ is a closed map by
{prf:ref}`thm-closed-projection`, and $Y$ is closed. Moreover $\sigma(Y)=\sigma(\rho_0(X))=\rho_0(\sigma(X))=\rho_0(X)=Y$ by
{prf:ref}`prop-reading-from-a-coordinate`, and so $Y$ is a subshift. The first $n$ letters of $\rho_0(x)$ are $x_0,\dots,x_{n-1}$, which
gives $W(Y)=W(X)$.

(2) Let $Y\subseteq A^{\mathbb{N}}$ be a subshift with $\sigma(Y)=Y$, and let $\widehat Y$ be the set of all $x\in A^{\mathbb{Z}}$ with
$\rho_c(x)\in Y$ for every $c\in\mathbb{Z}$. It is closed, because the maps $\rho_c$ are continuous
({prf:ref}`prop-reading-from-a-coordinate`), and it is invariant, because $\rho_c(\sigma_nx)=\rho_{c+n}(x)$. By definition
$\rho_0(\widehat Y)\subseteq Y$. Let $y\in Y$. Since $\sigma(Y)=Y$, there are $y^{(k)}\in Y$ for $k\in\mathbb{N}$ with $y^{(0)}=y$ and
$\sigma(y^{(k+1)})=y^{(k)}$. Then $\sigma^j(y^{(k+j)})=y^{(k)}$ for all $j$ and $k$, so there is exactly one $x\in A^{\mathbb{Z}}$ with
$\rho_{-k}(x)=y^{(k)}$ for every $k\in\mathbb{N}$. We have $\rho_0(x)=y$. For $c\geq0$ also $\rho_c(x)=\sigma^c(y)\in Y$. So
$x\in\widehat Y$, and hence $\rho_0(\widehat Y)=Y$.

It remains to show that a subshift $X\subseteq A^{\mathbb{Z}}$ with $\rho_0(X)=Y$ is equal to $\widehat Y$. By (1) we have $\rho_c(X)=Y$ for
every $c$, and so $X\subseteq\widehat Y$. Let $x\in\widehat Y$. For every $k\in\mathbb{N}$ there is $z^{(k)}\in X$ with
$\rho_{-k}(z^{(k)})=\rho_{-k}(x)$, that is, with $z^{(k)}_n=x_n$ for every $n\geq-k$. An open set that contains $x$ contains all sequences
with the same letters as $x$ in some finite set of positions, and so it contains $z^{(k)}$ for all large $k$. Hence $x$ is in the closure of
$X$, which is $X$.
:::

Compactness is used only to show that $\rho_0(X)$ is closed. {prf:ref}`ex-subshifts`(4) shows that this can fail for the alphabet
$\mathbb{N}$.

(sec-subshifts-periodic)=
## Periodic points

The periodic points of the shift are the periodic sequences. Such a sequence repeats one word, so that periodic points are counted by words.

:::{prf:proposition} Periodic points of the shift maps
:label: prop-periodic-points-of-shift-maps

Let $M$ be a monoid, let $A$ be a topological space, let $g\in M$ and $n\in\mathbb{N}$, and let $x\in A^M$. Then $x$ is a periodic point of
period $n$ of $\sigma_g$ ({prf:ref}`def-periodic-point`) if and only if $x(g^nh)=x(h)$ for every $h\in M$. In particular a sequence $x$ in
$A^{\mathbb{N}}$ or in $A^{\mathbb{Z}}$ is a periodic point of period $n$ of the shift if and only if $x_{m+n}=x_m$ for every position $m$.
:::

:::{prf:proof}
By {prf:ref}`prop-powers-of-shift-maps`(1) we have $(\sigma_g)^nx=\sigma_{g^n}x$, and this configuration has the value $x(g^nh)$ at $h$.
:::

:::{prf:theorem} Periodic sequences and words
:label: thm-periodic-sequences

Let $A$ be a topological space, let $\sigma$ be the shift of $A^{\mathbb{N}}$ or of $A^{\mathbb{Z}}$, and let $n\geq1$.

1. For a word $w=a_0a_1\cdots a_{n-1}$ over $A$ let $w^\infty$ be the sequence with $(w^\infty)_m=a_r$, where $r$ is the remainder of $m$
   modulo $n$. The map $w\mapsto w^\infty$ is a bijection from the set of the words of length $n$ onto the set of the periodic points of
   period $n$ of $\sigma$. Its inverse is $x\mapsto x_0x_1\cdots x_{n-1}$.
1. If $A$ is finite, then $\sigma$ has exactly $|A|^n$ periodic points of period $n$.
1. The periodic points of $\sigma$ are dense in $A^{\mathbb{N}}$ and in $A^{\mathbb{Z}}$.
:::

:::{prf:proof}
By {prf:ref}`prop-periodic-points-of-shift-maps` the periodic points of period $n$ are the sequences $x$ with $x_{m+n}=x_m$ for every $m$.

(1) The sequence $w^\infty$ has this property, and its first letters $(w^\infty)_0,\dots,(w^\infty)_{n-1}$ form the word $w$. Conversely, if
$x$ has this property, then $x_m=x_r$, where $r$ is the remainder of $m$ modulo $n$, and so $x=(x_0\cdots x_{n-1})^\infty$.

(2) There are $|A|^n$ words of length $n$.

(3) Let $W$ be a nonempty open set of sequences, and let $x\in W$. By {prf:ref}`prop-product-topology`(2) there is a finite set $U$ of
positions such that $W$ contains every sequence that is equal to $x$ on $U$. Choose a position $m$ and $k\geq1$ with
$U\subseteq\{m,\dots,m+k-1\}$, where $m=0$ for one-sided sequences. The set $\{m,\dots,m+k-1\}$ contains exactly one element of every
residue class modulo $k$. So there is a sequence $y$ with $y_{j+k}=y_j$ for every position $j$ and $y_j=x_j$ for $m\leq j<m+k$. It is a
periodic point of period $k$, and it belongs to $W$.
:::

(sec-subshifts-examples)=
## Examples

:::{prf:example} Subshifts given by forbidden words
:label: ex-subshifts

1. The *golden mean shift* is the subshift of $\{0,1\}^{\mathbb{Z}}$ with the forbidden word $11$. It consists of the sequences in which two
   terms equal to $1$ are never adjacent.
1. The *even shift* is the subshift of $\{0,1\}^{\mathbb{Z}}$ with the forbidden words $10^{2k+1}1$ for $k\in\mathbb{N}$, where $0^j$ is the
   word of $j$ zeros. It consists of the sequences in which there is an even number of zeros between any two successive ones.
1. The words $10^k1$ with $k\in\mathbb{N}$ are the forbidden words of the subshift of $\{0,1\}^{\mathbb{Z}}$ that consists of all sequences
   with at most one term equal to $1$. If $x$ is the sequence with $x_0=1$ and $x_n=0$ for $n\neq0$, then this subshift is the closure of
   the orbit of $x$. It is countable, and its only periodic point is the sequence of zeros.
1. Let $\mathbb{N}$ be discrete. For $k\geq1$ let $z^{(k)}\in\mathbb{N}^{\mathbb{Z}}$ be the sequence with $z^{(k)}_n=k-n$ for $n<0$, with
   $z^{(k)}_n=n$ for $0\leq n<k$, and with $z^{(k)}_n=n+1$ for $n\geq k$. The set $X=\{\sigma_mz^{(k)}:m\in\mathbb{Z},\,k\geq1\}$ is a
   subshift, but $\rho_0(X)$ is not closed in $\mathbb{N}^{\mathbb{N}}$.
:::

:::{prf:proof}
Parts (1) and (2) only rephrase the definitions. For (3) let $X$ be the set of all sequences with at most one term equal to $1$. It is the
subshift with the given forbidden words, and it consists of the sequences $\sigma_nx$ with $n\in\mathbb{Z}$ and of the sequence $0$ of
zeros. The sequences $\sigma_nx$ converge to $0$ for $n\to\infty$, because $(\sigma_nx)_m=0$ for $n>-m$. So $X$ is the closure of the orbit
of $x$. A periodic point with one term equal to $1$ would have infinitely many of them.

(4) The set $X$ is invariant. Let $w\in\mathbb{N}^{\mathbb{Z}}$ be in its closure. For every $j\geq1$ there are $m_j\in\mathbb{Z}$ and
$k_j\geq1$ such that $\sigma_{m_j}z^{(k_j)}$ and $w$ are equal at all positions between $-j$ and $j$. We have $z^{(k)}_n\geq|n|$ for all
$n$, and so $|m_j|\leq w_0$ for all $j$. Hence some $m\in\mathbb{Z}$ is equal to $m_j$ for infinitely many $j$. For these $j$ with
$j\geq|m|+1$ the value $w_{-m-1}$ is equal to $z^{(k_j)}_{-1}=k_j+1$. So $k_j$ has the same value $k$ for all these $j$, and
$w=\sigma_mz^{(k)}\in X$. Thus $X$ is closed. The sequences $\rho_0(z^{(k)})$ converge to $(0,1,2,\dots)$ for $k\to\infty$. This limit is
not in $\rho_0(X)$. Indeed, $\rho_0(\sigma_mz^{(k)})$ begins with $z^{(k)}_m$, which is $0$ only for $m=0$, and $\rho_0(z^{(k)})$ has the
term $k+1$ at the position $k$.
:::

(sec-subshifts-actions)=
## Subshifts of an action on a set

In some applications the positions of the letters are not the elements of a group, but the elements of a set on which a group acts, for
example the edges of a periodic graph.

:::{prf:definition} Subshift of an action
:label: def-subshift-of-an-action

Let $\Gamma$ be a group that acts on a set $I$, and let $A$ be a topological space. The formula

$$
(\gamma\cdot x)(i)=x(\gamma^{-1}i)\qquad(\gamma\in\Gamma,\ x\in A^I,\ i\in I)
$$

defines an action of $\Gamma$ on the set $A^I$ of all maps from $I$ to $A$, which carries the product topology. A *subshift* of $A^I$ for
the action of $\Gamma$ on $I$ is a closed set $X\subseteq A^I$ with $\gamma\cdot x\in X$ for all $\gamma\in\Gamma$ and $x\in X$.
:::

The formula defines an action, because $(\gamma\cdot(\delta\cdot x))(i)=(\delta\cdot x)(\gamma^{-1}i)=x(\delta^{-1}\gamma^{-1}i)$. The map
$x\mapsto\gamma\cdot x$ is a homeomorphism of $A^I$, since its coordinates and those of its inverse are coordinates of $x$. The proof of
{prf:ref}`prop-topology-of-subshifts` shows that $X$ is compact if $A$ is compact, and that $X$ is a Polish space if $A$ is a Polish space
and $I$ is countable.

:::{prf:proposition} Subshifts of a group acting on itself
:label: prop-subshifts-of-actions

Let $\Gamma$ be a group, and let $A$ be a topological space. For the action of $\Gamma$ on itself by left multiplication we have
$\gamma\cdot x=\sigma_{\gamma^{-1}}x$ for all $\gamma\in\Gamma$ and $x\in A^\Gamma$. The subshifts of $A^\Gamma$ for this action are the
subshifts over $\Gamma$ with the alphabet $A$.
:::

:::{prf:proof}
Both $\gamma\cdot x$ and $\sigma_{\gamma^{-1}}x$ have the value $x(\gamma^{-1}h)$ at $h\in\Gamma$. As $\gamma$ runs through $\Gamma$, so
does $\gamma^{-1}$. Hence a set is invariant under the action if and only if it is invariant under all shift maps.
:::

% history

Symbolic dynamics is often traced back to Hadamard's paper of 1898 on the geodesics of surfaces whose principal curvatures have opposite
signs (pp. 227–228 of {cite}`CovenNitecki2008`). Hadamard writes a closed curve on such a surface as a product of symbols for certain
elementary closed curves. After one superfluous elementary curve has been left out, the reduced product is determined by the class of the
curve up to a cyclic permutation, where two curves belong to the same class if one can be deformed into the other (§ 20 and § 21, pp. 45–46
of {cite}`Hadamard1898`). By a theorem of this paper each class of curves that cannot be contracted to a point contains exactly one closed
geodesic, except for the classes of the curves around certain infinite ends of the surface (§ 37, pp. 54–55 of {cite}`Hadamard1898`).

Infinite sequences appear in two papers of Morse of 1921. On certain surfaces of negative curvature the geodesics, each with a direction,
that stay in a bounded part of the surface correspond to the two-sided sequences of finitely many symbols in which no symbol is followed by
its inverse; two sequences are regarded as the same if one is a translate of the other (p. 90 of {cite}`Morse1921Recurrent`). A geodesic is
closed if and only if its sequence is periodic. Each finite part of a sequence is also part of a periodic one, and so every geodesic of this
kind is a limit of closed geodesics (Theorems 7 and 9, pp. 91–93 of {cite}`Morse1921Recurrent`). With the sequence in two symbols that is
now called the Thue–Morse sequence, Morse finds geodesics that are recurrent without being closed (pp. 95–98 of {cite}`Morse1921Recurrent`).
The other paper has a similar correspondence for a surface that is composed of infinitely many copies of a piece of the given surface and
lies over it: the geodesics that lie wholly on it correspond to the sequences of successive copies that are infinite in both directions
(Theorem III, p. 48 of {cite}`Morse1921Representation`).

In 1938 Morse and Hedlund studied such sequences for their own sake, in a paper with the title *Symbolic dynamics*. They define a distance
between two-sided sequences over a finite alphabet with at least two letters, each with a distinguished position, and prove that the space
is compact, perfect, and totally disconnected, and so homeomorphic to the Cantor set (Theorem 3.2 and its corollary, pp. 819–820 of
{cite}`MorseHedlund1938`). They also consider the sequences all of whose blocks belong to a given set of admissible blocks, under four
conditions on this set, and show that these sequences form a compact subset (Theorem 5.1, pp. 822–823 of {cite}`MorseHedlund1938`). Coven
and Nitecki remark that the shift is not treated there as a map that generates a dynamical system (p. 234 of {cite}`CovenNitecki2008`). This
is done in Hedlund's paper of 1944 on Sturmian minimal sets. It proves that the shift is a one-to-one continuous map of the space of
sequences onto itself with a continuous inverse (Theorem 3.1, p. 609 of {cite}`Hedlund1944`), and it states that the periodic orbits are
dense (p. 610 of {cite}`Hedlund1944`). In this paper Coven and Nitecki see the beginning of symbolic dynamics as it is known today (p. 227
of {cite}`CovenNitecki2008`).

Smale's survey of 1967 describes the shift of the two-sided sequences over a set of $N$ elements as a homeomorphism of a compact space. It
proves that the periodic points are dense and that $N^k$ of them have the period $k$ (Proposition 5.1, p. 770 of {cite}`Smale1967`). A
subshift is there a closed invariant set of such sequences in which the periodic points are dense (p. 786 of {cite}`Smale1967`). The last
condition is not part of the definition today. Marcus's survey explains, for two-sided sequences over a finite alphabet, that forbidden
words and closed invariant sets give the same notion, that the language determines the subshift, and which languages occur (pp. 431–432 of
{cite}`Marcus2023`).

Configurations on an arbitrary group, with an arbitrary set as the alphabet, are treated in the book of Ceccherini-Silberstein and Coornaert
(Sections 1.1–1.3 of {cite}`CeccheriniSilbersteinCoornaert2010`). Subshifts are the subject of its exercises, among them their
intersections, finite unions, and orbit closures (Exercise 1.21 of {cite}`CeccheriniSilbersteinCoornaert2010`), the description by forbidden
patterns (Exercise 1.23 of {cite}`CeccheriniSilbersteinCoornaert2010`), and, for the group $\mathbb{Z}$, the characterisation of the
languages of subshifts (Exercise 1.36 of {cite}`CeccheriniSilbersteinCoornaert2010`). The relation between the two-sided subshifts and the
one-sided subshifts on which the shift is surjective is stated, for finite alphabets, in Brix's survey (p. 23 of {cite}`Brix2024`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. The full shift over a monoid, its shift maps, cylinders, patterns,
forbidden patterns, subshifts, and the language of a set of configurations are in Mathlib, in the file
`Mathlib/Dynamics/SymbolicDynamics/Basic.lean` (by Silvère Gangloff). A pattern is there a configuration together with a finite support
outside of which it has a default value. This amounts to a map on the support. For a discrete alphabet Mathlib proves that the occurrence of
a pattern at a given element is an open and closed condition, and that forbidden patterns define a subshift, if the monoid is left
cancellative; {prf:ref}`prop-occurrences-at-a-given-element` and {prf:ref}`prop-forbidden-patterns-define-subshifts` do not need this
hypothesis. The general fact behind {prf:ref}`prop-injective-and-surjective-shift-maps`, on the composition with a fixed map, is in
`Mathlib/Logic/Function/Basic.lean` (by Johannes Hölzl and Mario Carneiro). The general facts on closures, compact spaces, products, and
Polish spaces behind {prf:ref}`prop-operations-on-subshifts`, {prf:ref}`prop-topology-of-subshifts`, and
{prf:ref}`prop-reading-from-a-coordinate` are in the directory `Mathlib/Topology`. The links to Tau Ceti lead to the directory
`TauCeti/Dynamics/SymbolicDynamics` (by the Tau Ceti contributors), except that the bijectivity of the shift maps of a group is in
`TauCeti/MeasureTheory/Constructions/FullShift/Shift.lean`. The base of cylinders and the map from two-sided to one-sided sequences are in
`Basic.lean`, the iterates of the shift maps, their periodic points, and the correspondence between words and periodic points of the
one-sided shift in `Shift.lean`, and the words of a set of one-sided sequences in `Language.lean`. The subshifts of an action on a set are
in `Subshift.lean` and `Subshift/StandardBorel.lean`, and `MulSubshift.lean` compares them with the subshifts of Mathlib. The action by
which they are defined is in Mathlib, in the file `Mathlib/Algebra/Group/Action/Basic.lean` (by Chris Hughes). The theorem that every
subshift over a discrete alphabet is given by forbidden patterns and determined by its language, the description of the languages of
subshifts of sequences, the bijection between two-sided and one-sided subshifts, and the density of the periodic points are not in these
files.
