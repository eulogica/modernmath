(sec-forcing-names-valuations)=
# Names over a forcing notion and their valuations

A name over a forcing notion $P$ is a set of pairs $(\tau,p)$ in which $\tau$ is again a name and
$p$ is a condition in $P$. A filter $G$ on $P$ turns every name $\sigma$ into a set, its valuation
$\sigma^G$: the elements of $\sigma^G$ are the valuations $\tau^G$ of those $\tau$ for which there
is a pair $(\tau,p)$ in $\sigma$ with $p\in G$. So a name describes a set that depends on a filter
that is not yet known. In the method of forcing the names belong to a given model of set theory, the
filter in general does not, and the valuations of the names in the model form a model that contains
the filter.

For example, let $P$ be the set of the finite partial functions from $\mathbb{N}$ to $\{0,1\}$. The
union $g$ of a filter $G$ on $P$ is a function from a subset of $\mathbb{N}$ to $\{0,1\}$, and there
is a name, which does not depend on $G$, whose valuation is the set of the numbers $n$ with $g(n)=1$
({prf:ref}`ex-forcing-names`). If $P$ has a weakest condition, then every set $x$ has a canonical
name, whose valuation is $x$ for every filter, and there is a name whose valuation is the filter
itself.

This page contains:

- [](#sec-names-subnames): names, induction on names, and classes of names that are closed under
  subnames;
- [](#sec-valuations-names): valuations, and the transitivity of the class of the valuations;
- [](#sec-canonical-generic-names): the canonical names of sets, the canonical name of the filter, and
  examples;
- [](#sec-maps-names): the image of a name under a map of forcing notions.

Forcing notions and filters are as in {prf:ref}`def-forcing-notion` and
{prf:ref}`def-generic-filter`. Ordered pairs are the sets of {prf:ref}`def-kuratowski-pair`, and the
rank of a set is as in {prf:ref}`def-von-neumann-hierarchy`. Neither names nor valuations depend on
the order of $P$, and valuations are defined for all subsets $G$ of $P$, whether or not they are
filters. The names on this page must be distinguished from the Boolean-valued names of
{prf:ref}`def-boolean-valued-name`, which are functions with values in a complete Boolean algebra;
Page [](#sec-forcing-names-boolean-completion) compares the two.

(sec-names-subnames)=
## Names and subnames

:::{prf:definition} Name over a forcing notion
:label: def-forcing-name

Let $P$ be a forcing notion. The sets $V^P_\alpha$ are defined for all ordinals $\alpha$ by
recursion ({prf:ref}`thm-transfinite-induction`(3)):
$$
V^P_\alpha=\bigcup_{\beta<\alpha}\mathcal{P}\bigl(V^P_\beta\times P\bigr).
$$
A *name* over $P$, or *$P$-name*, is an element of the class
$$
V^P=\bigcup_{\alpha\in\mathrm{Ord}}V^P_\alpha .
$$
For a $P$-name $\sigma$ let $\operatorname{dom}(\sigma)$ be the set of all $\tau$ with
$(\tau,p)\in\sigma$ for some $p\in P$. The elements of $\operatorname{dom}(\sigma)$ are the
*immediate subnames* of $\sigma$.
:::

One can think of a name as a well-founded tree: below the root $\sigma$ there is a branch for each
pair $(\tau,p)\in\sigma$, it is labelled with the condition $p$, and it leads to the tree of the
name $\tau$.

:::{prf:proposition} Induction on names
:label: prop-forcing-names-induction

Let $P$ be a forcing notion.

1. If $\alpha\leq\beta$, then $V^P_\alpha\subseteq V^P_\beta$. A set $\sigma$ is a $P$-name if and only
   if every element of $\sigma$ is a pair $(\tau,p)$ of a $P$-name $\tau$ and a condition $p\in P$.
1. If $\sigma$ is a $P$-name and $\tau\in\operatorname{dom}(\sigma)$, then
   $\operatorname{rank}(\tau)<\operatorname{rank}(\sigma)$. So there is no sequence
   $(\sigma_n)_{n\in\mathbb{N}}$ of $P$-names with $\sigma_{n+1}\in\operatorname{dom}(\sigma_n)$ for
   every $n$.
1. Let $\mathcal{C}$ be a class such that every $P$-name $\sigma$ with
   $\operatorname{dom}(\sigma)\subseteq\mathcal{C}$ belongs to $\mathcal{C}$. Then $\mathcal{C}$
   contains every $P$-name.
:::

:::{prf:proof}
(1) The first statement is clear from the definition. An element of $V^P_\alpha$ is a subset of
$V^P_\beta\times P$ for some $\beta<\alpha$, so its elements are pairs of the required form.
Conversely, let every element of the set $\sigma$ be a pair of a $P$-name and a condition. For
$\tau\in\operatorname{dom}(\sigma)$ let $\alpha_\tau$ be the least ordinal with
$\tau\in V^P_{\alpha_\tau}$, and let $\beta$ be the supremum of the ordinals $\alpha_\tau$, which
exists because $\operatorname{dom}(\sigma)$ is a set. Then $\sigma\subseteq V^P_\beta\times P$, so
$\sigma\in V^P_{\beta+1}$.

(2) Let $(\tau,p)\in\sigma$. The pair is $\{\{\tau\},\{\tau,p\}\}$, so
$\tau\in\{\tau\}\in(\tau,p)\in\sigma$, and the rank of an element of a set is less than the rank of
the set ({prf:ref}`prop-rank-rules`(2)). A sequence as described would give a strictly decreasing
sequence of ordinals.

(3) Otherwise there is a $P$-name $\sigma\notin\mathcal{C}$ of least rank. By (2),
$\operatorname{dom}(\sigma)\subseteq\mathcal{C}$, so $\sigma\in\mathcal{C}$, a contradiction.
:::

By (2), class functions on the $P$-names can be defined by recursion, where the value at $\sigma$ is
given by the values at the immediate subnames of $\sigma$. The following definitions are of this
kind.

:::{prf:definition} Classes closed under subnames
:label: def-closed-under-subnames

Let $P$ be a forcing notion. A class $N$ of $P$-names is *closed under subnames* if
$\operatorname{dom}(\sigma)\subseteq N$ for every $\sigma\in N$. The *closure*
$\operatorname{cl}(N)$ of a class $N$ of $P$-names is the class of all $P$-names $\tau$ for which
there are $n\in\mathbb{N}$ and $P$-names $\tau_0,\dots,\tau_n$ with $\tau_0=\tau$, $\tau_n\in N$,
and $\tau_i\in\operatorname{dom}(\tau_{i+1})$ for every $i<n$.
:::

:::{prf:proposition} Closure under subnames
:label: prop-subname-closure

Let $N$ and $N'$ be classes of $P$-names.

1. $\operatorname{cl}(N)$ is closed under subnames and contains $N$. If $N'$ is closed under subnames
   and $N\subseteq N'$, then $\operatorname{cl}(N)\subseteq N'$.
1. $\operatorname{cl}(N)=N$ if and only if $N$ is closed under subnames, and $N\subseteq N'$ implies
   $\operatorname{cl}(N)\subseteq\operatorname{cl}(N')$.
1. If $N$ is a set, then so is $\operatorname{cl}(N)$.
:::

:::{prf:proof}
(1) The case $n=0$ of the definition gives $N\subseteq\operatorname{cl}(N)$. If
$\tau_0,\dots,\tau_n$ are as in the definition and $\rho\in\operatorname{dom}(\tau_0)$, then
$\rho,\tau_0,\dots,\tau_n$ show that $\rho\in\operatorname{cl}(N)$. If $N\subseteq N'$ and $N'$ is
closed under subnames, then $\tau_n\in N'$, and $\tau_{i+1}\in N'$ implies $\tau_i\in N'$ for every
$i<n$; so $\tau=\tau_0\in N'$.

(2) If $N$ is closed under subnames, then (1) with $N'=N$ gives $\operatorname{cl}(N)\subseteq N$.
The other statements follow from (1).

(3) Let $N_0=N$ and $N_{n+1}=\bigcup\{\operatorname{dom}(\sigma):\sigma\in N_n\}$. If $N$ is a set,
then every $N_n$ is a set, by the axioms of replacement and union, and so is
$\operatorname{cl}(N)=\bigcup_{n\in\mathbb{N}}N_n$.
:::

(sec-valuations-names)=
## Valuations

:::{prf:definition} Valuation of a name
:label: def-forcing-name-valuation

Let $P$ be a forcing notion and $G$ a subset of $P$. The *valuation* $\sigma^G$ of a $P$-name
$\sigma$ at $G$ is the set defined by recursion on the rank of $\sigma$ by
$$
\sigma^G=\{\tau^G:(\tau,p)\in\sigma\text{ for some }p\in G\}.
$$
:::

:::{prf:proposition} Elementary properties of valuations
:label: prop-forcing-name-valuations

Let $P$ be a forcing notion and $G\subseteq P$.

1. If $(\tau,p)\in\sigma$ and $p\in G$, then $\tau^G\in\sigma^G$, and every element of $\sigma^G$ is of
   this form.
1. $\operatorname{rank}(\sigma^G)\leq\operatorname{rank}(\sigma)$ for every $P$-name $\sigma$.
1. If $N$ is a class of $P$-names that is closed under subnames, then the class
   $\{\sigma^G:\sigma\in N\}$ is transitive.
:::

:::{prf:proof}
(1) This is the definition.

(2) Suppose that this holds for the immediate subnames of $\sigma$. By (1), every element of
$\sigma^G$ is equal to $\tau^G$ for some $\tau\in\operatorname{dom}(\sigma)$, and
$\operatorname{rank}(\tau^G)+1\leq\operatorname{rank}(\tau)+1\leq\operatorname{rank}(\sigma)$ by
{prf:ref}`prop-forcing-names-induction`(2). So the inequality holds for $\sigma$, by
{prf:ref}`prop-rank-rules`(1). Hence it holds for all $P$-names, by
{prf:ref}`prop-forcing-names-induction`(3).

(3) Let $z\in\sigma^G$ with $\sigma\in N$. By (1) there is $\tau\in\operatorname{dom}(\sigma)$ with
$z=\tau^G$, and $\tau\in N$.
:::

(sec-canonical-generic-names)=
## Canonical names and the name of the filter

In this section the forcing notion $P$ has a condition $1$ with $p\leq1$ for every $p\in P$. If
there are several such conditions, then one of them is chosen and kept fixed, and the names that are
defined below depend on this choice. Every nonempty upper set in $P$ contains $1$; in particular
every filter on $P$ does. One can always add such a condition: the forcing notion that is obtained
from $P$ by adding a new condition that is weaker than all conditions in $P$ is forcing equivalent
to $P$ ({prf:ref}`prop-forcing-equivalence-examples`(4)).

:::{prf:definition} Canonical name of a set
:label: def-canonical-forcing-name

Let $P$ be a forcing notion with a condition $1$ such that $p\leq1$ for every $p\in P$. The
*canonical $P$-name* $\check{x}$ of a set $x$ is defined by recursion on the rank of $x$:
$$
\check{x}=\{(\check{y},1):y\in x\}.
$$
It is also called the *check name* of $x$.
:::

:::{prf:theorem} Valuations of canonical names
:label: thm-canonical-forcing-names

Let $P$ be a forcing notion with a condition $1$ such that $p\leq1$ for every $p\in P$.

1. If $G\subseteq P$ and $1\in G$, in particular if $G$ is a filter on $P$, then $\check{x}^G=x$ for
   every set $x$.
1. If $x\neq y$, then $\check{x}\neq\check{y}$.
1. The class of the canonical $P$-names of all sets is closed under subnames.
:::

:::{prf:proof}
(1) A filter is a nonempty upper set, so it contains $1$. If $\check{y}^G=y$ for every $y\in x$,
then $\check{x}^G=\{\check{y}^G:y\in x\}=\{y:y\in x\}=x$, because $1\in G$. The statement follows by
induction on sets ({prf:ref}`thm-membership-induction`(1)).

(2) By (1), $x=\check{x}^P$ is determined by $\check{x}$.

(3) The immediate subnames of $\check{x}$ are the names $\check{y}$ with $y\in x$.
:::

:::{prf:definition} Canonical name of the filter
:label: def-generic-filter-name

Let $P$ be a forcing notion with a condition $1$ such that $p\leq1$ for every $p\in P$. The $P$-name
$$
\Gamma=\{(\check{p},p):p\in P\}
$$
is called the *canonical name of the generic filter* on $P$.
:::

:::{prf:proposition} Valuation of the name of the filter
:label: prop-generic-filter-name

Let $P$ be a forcing notion with a condition $1$ such that $p\leq1$ for every $p\in P$, and let
$G\subseteq P$ with $1\in G$.

1. Let $(x_i)_{i\in I}$ be a family of sets and $(p_i)_{i\in I}$ a family in $P$. The valuation at $G$
   of the $P$-name $\{(\check{x}_i,p_i):i\in I\}$ is the set $\{x_i:i\in I,\ p_i\in G\}$.
1. $\Gamma^G=G$.
:::

:::{prf:proof}
(1) By definition the valuation is $\{\check{x}_i^G:i\in I,\ p_i\in G\}$, and $\check{x}_i^G=x_i$ by
{prf:ref}`thm-canonical-forcing-names`(1).

(2) Apply (1) to the families $(p)_{p\in P}$ and $(p)_{p\in P}$.
:::

:::{prf:example} Some names and their valuations
:label: ex-forcing-names

1. The empty set is a $P$-name, and $\emptyset^G=\emptyset$ for every $G\subseteq P$. For $p\in P$ the
   valuation of the $P$-name $\{(\emptyset,p)\}$ at $G$ is $\{\emptyset\}$ if $p\in G$, and $\emptyset$
   if $p\notin G$.
1. Let $P$ have a condition $1$ with $p\leq1$ for every $p\in P$, and let $\sigma$ and $\tau$ be
   $P$-names. If $1\in G$, then the valuation of the $P$-name $\{(\sigma,1),(\tau,1)\}$ at $G$ is
   $\{\sigma^G,\tau^G\}$.
1. Let $P=\operatorname{Fn}(\mathbb{N},\{0,1\})$, where the empty function is the condition $1$, and
   let $G$ be a filter on $P$. Any two elements of $G$ are compatible, so they agree where both are
   defined ({prf:ref}`prop-compatible-partial-functions`), and $g=\bigcup G$ is a function from a
   subset of $\mathbb{N}$ to $\{0,1\}$. Let
   $$
   c=\{(\check{n},p):p\in P,\ n\in\operatorname{dom}(p),\ p(n)=1\}.
   $$
   By {prf:ref}`prop-generic-filter-name`(1), $c^G$ is the set of all $n\in\operatorname{dom}(g)$ with
   $g(n)=1$. If $G$ meets the dense set $\{p\in P:n\in\operatorname{dom}(p)\}$ for every
   $n\in\mathbb{N}$, then $\operatorname{dom}(g)=\mathbb{N}$, and $g$ is the characteristic function of
   $c^G$. If $h\colon\mathbb{N}\to\{0,1\}$ is a function and $G$ also meets the dense set
   $\{p\in P:p(n)\neq h(n)\text{ for some }n\in\operatorname{dom}(p)\}$, then $g\neq h$, and $c^G$ is
   not the set of the numbers $n$ with $h(n)=1$.
:::

(sec-maps-names)=
## Images of names

:::{prf:definition} Image of a name over a forcing notion
:label: def-image-forcing-name

Let $P$ and $Q$ be forcing notions and $f\colon P\to Q$ a map. The *image* $f_*(\sigma)$ of a
$P$-name $\sigma$ under $f$ is the $Q$-name that is defined by recursion on the rank of $\sigma$ by
$$
f_*(\sigma)=\{(f_*(\tau),f(p)):(\tau,p)\in\sigma\}.
$$
:::

:::{prf:theorem} Images and valuations
:label: thm-image-forcing-names

Let $P$ and $Q$ be forcing notions, $f\colon P\to Q$ a map, and $\sigma$ a $P$-name.

1. $(\operatorname{id}_P)_*(\sigma)=\sigma$, and $(g\circ f)_*(\sigma)=g_*(f_*(\sigma))$ for every map
   $g\colon Q\to R$ to a forcing notion $R$. In particular, if $f$ is bijective, then
   $f_*\colon V^P\to V^Q$ is bijective, and its inverse is $(f^{-1})_*$.
1. $f_*(\sigma)^H=\sigma^{f^{-1}(H)}$ for every $H\subseteq Q$.
1. If $f$ is injective, then $f_*(\sigma)^{f(G)}=\sigma^G$ for every $G\subseteq P$.
1. Suppose that $P$ and $Q$ have conditions $1_P$ and $1_Q$ with $p\leq1_P$ for every $p\in P$ and
   $q\leq1_Q$ for every $q\in Q$, and that $f(1_P)=1_Q$. Then $f_*$ maps the canonical $P$-name of a
   set to the canonical $Q$-name of this set.
:::

:::{prf:proof}
All statements are proved by induction on names ({prf:ref}`prop-forcing-names-induction`(3)), except
(4), which is proved by induction on sets.

(1) If the statements hold for the immediate subnames of $\sigma$, then
$(\operatorname{id}_P)_*(\sigma)=\{(\tau,p):(\tau,p)\in\sigma\}=\sigma$ and
$$
g_*(f_*(\sigma))=\{(g_*(f_*(\tau)),g(f(p))):(\tau,p)\in\sigma\}=(g\circ f)_*(\sigma).
$$
For a bijective map $f$ apply this to $f^{-1}\circ f$ and $f\circ f^{-1}$.

(2) If the statement holds for the immediate subnames of $\sigma$, then
$$
\begin{aligned}
f_*(\sigma)^H&=\{f_*(\tau)^H:(\tau,p)\in\sigma,\ f(p)\in H\}\\
&=\{\tau^{f^{-1}(H)}:(\tau,p)\in\sigma,\ p\in f^{-1}(H)\}=\sigma^{f^{-1}(H)}.
\end{aligned}
$$

(3) If $f$ is injective, then $f^{-1}(f(G))=G$, and (2) applies.

(4) If the statement holds for the elements of $x$, then the image of the canonical $P$-name of $x$
consists of the pairs $(\check{y},f(1_P))=(\check{y},1_Q)$ with $y\in x$, where $\check{y}$ is the
canonical $Q$-name of $y$.
:::

By (1), every automorphism $f$ of a forcing notion $P$ permutes the $P$-names, and the automorphism
group of $P$ acts on the class $V^P$. By (3), the name $f_*(\sigma)$ describes at $f(G)$ the same
set as $\sigma$ at $G$.

% history

Cohen invented forcing in 1963 and used it for the independence proofs of the continuum hypothesis
and of the axiom of choice ({cite}`Cohen1963`; Historical Notes to Chapter 14 of {cite}`Jech2003`).
In Cohen's presentation the ground model satisfied the axiom of constructibility, the extension was
constructed from the generic object as the constructible hierarchy is, and the conditions were
thought of as sets of statements, not as elements of an arbitrary ordered set (p. 235 of
{cite}`Kunen1980`). Cohen also had names for the elements of the extension before the generic object
is chosen: the paper of 1963 treats the sets of the extension for a while as merely formal symbols
(p. 1145 of {cite}`Cohen1963`), and the book of 1966 gives them labels, whose values are defined by
recursion (Section IV.3, pp. 113–114 of {cite}`Cohen1966`). Scott and Solovay replaced this by names
with values in an arbitrary complete Boolean algebra, whose class is built by iterating a
Boolean-valued power set operation (p. 235 of {cite}`Kunen1980`). In Vopěnka's paper of 1967 such
names are functions with values in a complete Boolean algebra, and their valuation at an ultrafilter
is defined by recursion (Section 9, Definition 1, p. 168 of {cite}`Vopenka1967`). Shoenfield
observed that the construction can be carried out directly for an ordered set, without a Boolean
algebra (p. 235 of {cite}`Kunen1980`). Shoenfield's paper of 1971 defines the valuation of every set
of the ground model, the canonical names, and the name of the generic set (Section 4, pp. 361–362 of
{cite}`Shoenfield1971`). In Grigorieff's paper of 1975, which refers to Easton for the
generic extension, the valuation of an arbitrary set at a generic set is defined by the recursion of
this page, and the sets $V^P_\alpha$ and the images of names under automorphisms occur (§2.6 and
§2.7, p. 455, and §3.1, p. 458 of {cite}`Grigorieff1975`).

The definitions of this page are those of Kunen's books, in which a name is a set of pairs of a name
and a condition (Definitions VII.2.5, VII.2.6, VII.2.7, VII.2.10, and VII.2.12 of {cite}`Kunen1980`;
Definitions IV.2.5, IV.2.7, IV.2.9, and IV.2.11 of {cite}`Kunen2011`). There $P$ has a greatest
element, and in the applications it belongs to a transitive model of set theory, and only the names
in the model are used; the statements on valuations hold for every subset $G$ of $P$ that contains
the greatest element, as Kunen remarks (p. 191 of {cite}`Kunen1980`). The examples are from the same
book (pp. 189–193 of {cite}`Kunen1980`), and so are the images of names under a map (Definition
VII.7.12 and Lemma VII.7.13 of {cite}`Kunen1980`). Classes of names that are closed under subnames,
in the place of the names in a model, follow the formalisation in Tau Ceti.

% formalisation-note

The propositions and theorems of this page are formalised in Tau Ceti by the Tau Ceti contributors,
in the files `PName.lean` and `PName/Map.lean` of the folder `TauCeti/SetTheory/Forcing`, with the
exceptions named below. Names are there the elements of an inductive type: a name consists of a
family of names and a family of conditions with the same index type, so the same subname can occur
several times with the same condition, and names are not identified if they have the same pairs. The
valuation of a name is a pre-set, and equality of valuations is the equivalence of pre-sets
({prf:ref}`def-extensional-equivalence`). The sets $V^P_\alpha$ and the ranks in
{prf:ref}`prop-forcing-names-induction` and {prf:ref}`prop-forcing-name-valuations`(2),
{prf:ref}`prop-subname-closure`(3), {prf:ref}`thm-canonical-forcing-names`(2), and
{prf:ref}`ex-forcing-names` are not formalised.
