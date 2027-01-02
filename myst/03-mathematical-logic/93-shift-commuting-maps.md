(sec-shift-commuting-maps-of-infinite-sets-of-integers)=
# Shift-commuting maps of infinite sets of integers

A shift-commuting map sends infinite sets of natural numbers to infinite sets of natural numbers in such a way that it makes no difference
whether the least element is deleted before or after the map is applied. For example, let the map $A$ send $x=\{x_0<x_1<x_2<\cdots\}$ to the
set of all elements $x_{n+x_n}$ with $n\in\mathbb{N}$; it sends $\{1,2,4,8,\dots\}$ to $\{2,8,64,2048,\dots\}$. A shift-commuting map takes
sets that differ in finitely many elements to sets that differ in finitely many elements. So the relations $H_r$, by which $x$ and $y$ are
equivalent if $A^r(x)$ and $A^r(y)$ differ in finitely many elements, increase with $r$. Each of them has the same Borel degree as eventual
equality of binary sequences, but their union is not hypersmooth, that is, it is not the union of an increasing sequence of smooth
equivalence relations. This remains so on the infinite subsets of any given infinite set.

This page contains, as its main results, the theorem that this happens for every Borel map that commutes with the shift and sends every set
to a subset that omits infinitely many of its elements ({prf:ref}`thm-shift-commuting-maps`); the case of the map $A$ and of its continuous
extension to Cantor space ({prf:ref}`cor-successor-jump-extensions`); a dichotomy for the Borel maps that commute with the shift and send
every set to a subset ({prf:ref}`cor-subcube-dichotomy`); and the hypersmoothness of the union on a set of measure one for every probability
measure, and on all $\sigma$-compact sets if the map is continuous ({prf:ref}`prop-shift-commuting-conull`).

It also contains the definitions of the shift and of internal maps ({prf:ref}`def-shift-commuting-map`), the relation of the shift to
eventual equality ({prf:ref}`prop-shift-and-eventual-equality`), a description of all internal maps that commute with the shift
({prf:ref}`prop-internal-shift-commuting-maps`), and the example of the map $A$ ({prf:ref}`ex-successor-jump-map`); continuous right
inverses on the infinite subsets of a sparse set ({prf:ref}`lem-jump-sections`); differences along the shift
({prf:ref}`def-shift-difference`) and three lemmas that bring maps and their differences to a normal form
({prf:ref}`lem-shift-commuting-thinning`, {prf:ref}`lem-internal-normal-form`, and {prf:ref}`lem-compare-maxima`); and the displacement of
two related sets with the sets of marks that it gives on a hypersmooth relation ({prf:ref}`lem-shift-displacement` and
{prf:ref}`lem-shift-marks`).

**Conventions.** On this page $\mathbb{N}=\{0,1,2,\dots\}$, and $\mathcal{P}(\mathbb{N})$ is the set of all subsets of $\mathbb{N}$,
identified with $2^{\mathbb{N}}$ by characteristic functions. The space $[M]^\omega$ of the infinite subsets of an infinite set
$M\subseteq\mathbb{N}$, the notion of an initial segment, and the sets $M/s$ are those of {prf:ref}`def-cube-infinite-subsets`. For
$x\in[\mathbb{N}]^\omega$, $x_0<x_1<x_2<\cdots$ are the elements of $x$. The symmetric difference of $P$ and $Q$ is $P\triangle Q$.
Hypersmooth relations are those of {prf:ref}`def-e1`, and $E_0(E,T)$ and $E_t(E,T)$ are the extensions of an equivalence relation $E$ by an
endomorphism $T$ at equal and at unequal iterates ({prf:ref}`def-endomorphism-extension`). $T^n$ is the $n$th iterate of $T$, and $T^0$ is
the identity.

(sec-shift-and-maps-that-commute-with-it)=
## The shift and the maps that commute with it

:::{prf:definition} Shift, internal maps, and shift-commuting maps
:label: def-shift-commuting-map

Let $M\subseteq\mathbb{N}$ be infinite.

1. The *shift* $S\colon[M]^\omega\to[M]^\omega$ deletes the least element: $S(x)=x\setminus\{x_0\}$. So $S^a(x)_n=x_{a+n}$ for all
   $a,n\in\mathbb{N}$.
1. A map $V\colon[M]^\omega\to[M]^\omega$ *commutes with the shift* if $V(S(x))=S(V(x))$ for all $x\in[M]^\omega$.
1. A map $G\colon[M]^\omega\to\mathcal{P}(\mathbb{N})$ is *internal* if $G(x)\subseteq x$ for all $x\in[M]^\omega$.
1. Two subsets of $\mathbb{N}$ are $E_0$-equivalent if their characteristic functions are, that is, if their symmetric difference is finite.
   The restriction of this relation to $[M]^\omega$ is also written $E_0$.
:::

:::{prf:proposition} The shift and eventual equality
:label: prop-shift-and-eventual-equality

Let $M\subseteq\mathbb{N}$ be infinite, with the elements $m_0<m_1<m_2<\cdots$.

1. The shift $S\colon[M]^\omega\to[M]^\omega$ is continuous. If $y\subseteq x$, then $S(y)\subseteq S(x)$, for all $x,y\in[M]^\omega$. If
   $S^a(x)=S^b(x)$ for some $x\in[M]^\omega$, then $a=b$.
1. For $x,y\in[M]^\omega$ one has $x\mathrel{E_0}y$ if and only if $S^a(x)=S^b(y)$ for some $a,b\in\mathbb{N}$.
1. The relation $E_0$ on $[M]^\omega$ is hypersmooth and an $F_\sigma$ subset of $[M]^\omega\times[M]^\omega$. The inclusion of $[M]^\omega$
   into $2^{\mathbb{N}}$ is a continuous reduction of $E_0$ on $[M]^\omega$ to $E_0$ on $2^{\mathbb{N}}$, and the map that sends
   $c\in2^{\mathbb{N}}$ to $\{m_{2n+c(n)}:n\in\mathbb{N}\}$ is a continuous reduction of $E_0$ on $2^{\mathbb{N}}$ to $E_0$ on $[M]^\omega$.
1. Let $V\colon[M]^\omega\to[M]^\omega$ be a Borel map that commutes with the shift. Then $V$ is a Borel endomorphism of $E_0$, and for all
   $x,y\in[M]^\omega$

   $$
   \begin{aligned}
     x\mathrel{E_0(E_0,V)}y&\iff\exists a,b,n\in\mathbb{N}\ \ S^a(V^n(x))=S^b(V^n(y)),\\
     x\mathrel{E_t(E_0,V)}y&\iff\exists a,b,n,m\in\mathbb{N}\ \ S^a(V^n(x))=S^b(V^m(y)).
   \end{aligned}
   $$

   If $S^a(V^n(x))=S^b(V^m(y))$, then $S^a(V^{n+k}(x))=S^b(V^{m+k}(y))$ for all $k\in\mathbb{N}$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-cube-infinite-subsets`(4), $[M]^\omega$ is homeomorphic to a space of sequences by means of $x\mapsto(x_n)_n$, and
$S(x)_n=x_{n+1}$. So $S$ is continuous. Let $y\subseteq x$. If $x_0\in y$, then $x_0$ is the least element of $y$ as well, and it is deleted
from both sets. Otherwise $S(y)\subseteq y\subseteq x\setminus\{x_0\}=S(x)$. The least element of $S^a(x)$ is $x_a$, and the elements $x_a$
with $a\in\mathbb{N}$ are distinct.

(2) If $S^a(x)=S^b(y)=z$, then $x\triangle y\subseteq(x\setminus z)\cup(y\setminus z)$ is finite. Conversely, let $k$ be greater than all
elements of the finite set $x\triangle y$. Then $\{n\in x:n\geq k\}=\{n\in y:n\geq k\}$. This set is $S^a(x)$ and $S^b(y)$, where $a$ and
$b$ are the numbers of the elements of $x$ and of $y$ that are less than $k$.

(3) For $k\in\mathbb{N}$ the set of the pairs $(x,y)$ with $\{n\in x:n\geq k\}=\{n\in y:n\geq k\}$ is closed, and it is a smooth equivalence
relation, because $x\mapsto\{n\in x:n\geq k\}$ is a Borel reduction of it to equality on $2^{\mathbb{N}}$. These relations increase with
$k$, and their union is $E_0$. The assertion on the inclusion holds by definition. For $c\in2^{\mathbb{N}}$ let
$\beta(c)=\{m_{2n+c(n)}:n\in\mathbb{N}\}$. This set has exactly one element in each of the pairs $\{m_{2n},m_{2n+1}\}$, so it is infinite,
and whether a number belongs to it depends on at most one term of $c$. So $\beta$ is continuous. The set $\beta(c)\triangle\beta(c')$ is
finite if and only if $c(n)\neq c'(n)$ for only finitely many $n$.

(4) If $S^a(x)=S^b(y)$, then $S^a(V(x))=V(S^a(x))=V(S^b(y))=S^b(V(y))$. By (2), $V$ preserves $E_0$. The same computation, applied $k$ times
to $V^n(x)$ and $V^m(y)$ in place of $x$ and $y$, proves the last assertion. The two equivalences follow from the definition of the
extensions and (2).
:::

An internal map that commutes with the shift is determined by a function with values in $\mathbb{N}$, which says how many elements of $x$
come before the least element of $V(x)$.

:::{prf:proposition} Internal maps that commute with the shift
:label: prop-internal-shift-commuting-maps

Let $M\subseteq\mathbb{N}$ be infinite.

1. Let $p\colon[M]^\omega\to\mathbb{N}$ be a Borel map with $p(x)\leq p(S(x))$ for all $x$. Then

   $$
     V_p(x)=\{x_{n+p(S^n(x))}:n\in\mathbb{N}\}
   $$

   defines a Borel internal map $V_p\colon[M]^\omega\to[M]^\omega$ that commutes with the shift, and $V_p(x)_n=x_{n+p(S^n(x))}$ for all $n$.
   The map $V_p$ is continuous if and only if $p$ is continuous.
1. Every Borel internal map $V\colon[M]^\omega\to[M]^\omega$ that commutes with the shift is $V_p$ for exactly one $p$ as in (1), the
   *position function* of $V$. It is given by $V(x)_0=x_{p(x)}$.
1. Let $V=V_p$ be as in (1), and let $x\in[M]^\omega$. The set $x\setminus V(x)$ is infinite if the nondecreasing sequence $(p(S^n(x)))_n$
   is unbounded, and otherwise its number of elements is $\max_np(S^n(x))$.
1. Let $V$ be as in (2). Then $V$ maps $[L]^\omega$ into $[L]^\omega$ for every infinite $L\subseteq M$, and every iterate $V^r$ is a Borel
   internal map that commutes with the shift.
1. Let $V$ be as in (2). The set $x\setminus V(x)$ is infinite for every $x\in[M]^\omega$ if and only if, for every $x\in[M]^\omega$, the
   sets $S^a(V^r(x))$ with $a,r\in\mathbb{N}$ are pairwise different, that is, $S^a(V^r(x))=S^b(V^s(x))$ only if $a=b$ and $r=s$.
:::

:::{prf:proof}
We use that $x\mapsto(x_n)_n$ is a homeomorphism onto a space of strictly increasing sequences ({prf:ref}`prop-cube-infinite-subsets`(4)).

(1) Since $p(S^n(x))\leq p(S^{n+1}(x))$, the indices $n+p(S^n(x))$ increase strictly with $n$. So $V_p(x)$ is an infinite subset of $x$, and
$V_p(x)_n=x_{n+p(S^n(x))}$. This number is a Borel function of $x$ for every $n$, and a continuous one if $p$ is continuous. So $V_p$ is
Borel, and it is continuous if $p$ is. Moreover

$$
V_p(S(x))_n=S(x)_{n+p(S^{n+1}(x))}=x_{n+1+p(S^{n+1}(x))}=V_p(x)_{n+1}=S(V_p(x))_n .
$$

If $V_p$ is continuous, then the set $\{x:p(x)=j\}=\{x:V_p(x)_0=x_j\}$ is open for every $j$, so $p$ is continuous.

(2) Since $V(x)_0\in x$, there is exactly one $p(x)\in\mathbb{N}$ with $V(x)_0=x_{p(x)}$. The set $\{x:p(x)=j\}=\{x:V(x)_0=x_j\}$ is Borel
for every $j$. For every $n$

$$
V(x)_n=S^n(V(x))_0=V(S^n(x))_0=S^n(x)_{p(S^n(x))}=x_{n+p(S^n(x))}.
$$

Since $V(x)_0<V(x)_1$, we get $p(x)<1+p(S(x))$, that is, $p(x)\leq p(S(x))$. So $V=V_p$. The function $p$ is unique, because
$V_p(x)_0=x_{p(x)}$.

(3) Of the $n+p(S^n(x))$ elements of $x$ that are less than $V(x)_n$, exactly $n$ belong to $V(x)$. So exactly $p(S^n(x))$ elements of
$x\setminus V(x)$ are less than $V(x)_n$. Every element of $x\setminus V(x)$ is less than $V(x)_n$ for all large $n$.

(4) If $x\in[L]^\omega$, then $V(x)\subseteq x\subseteq L$. The assertion on the iterates follows by induction.

(5) Suppose that $x\setminus V(x)$ is finite for some $x$. Then $x\mathrel{E_0}V(x)$, and $S^a(V(x))=S^b(x)$ for some $a,b$, by
{prf:ref}`prop-shift-and-eventual-equality`(2). So the sets that belong to the pairs $(a,1)$ and $(b,0)$ are equal. Conversely, suppose that
$x\setminus V(x)$ is infinite for every $x$, and let $S^a(V^r(x))=S^b(V^s(x))$ with $r\geq s$. Let $y=V^s(x)$. If $r>s$, then
$V^{r-s}(y)\mathrel{E_0}y$ and $V^{r-s}(y)\subseteq V(y)\subseteq y$. So $y\setminus V(y)$ is finite, a contradiction. Hence $r=s$ and
$S^a(y)=S^b(y)$, and $a=b$ by {prf:ref}`prop-shift-and-eventual-equality`(1).
:::

:::{prf:example} Steps given by the elements
:label: ex-successor-jump-map

Let $\varphi\colon\mathbb{N}\to\mathbb{N}$ be a nondecreasing unbounded function. The function $p(x)=\varphi(x_0)$ on $[\mathbb{N}]^\omega$
is continuous, and $p(x)\leq p(S(x))$. So by {prf:ref}`prop-internal-shift-commuting-maps` the map
$V\colon[\mathbb{N}]^\omega\to[\mathbb{N}]^\omega$ with

$$
V(x)_n=x_{n+\varphi(x_n)}
$$

is continuous and internal, it commutes with the shift, and $x\setminus V(x)$ is infinite for every $x$, since the numbers
$p(S^n(x))=\varphi(x_n)$ are unbounded. For $\varphi(k)=k$ this is the map $A$ with

$$
A(x)_n=x_{n+x_n}.
$$

If $x_n=2^n$, then $A(x)_n=2^{n+2^n}$. The map $A$ is not onto: the elements $A(x)_n$ and $A(x)_{n+1}$ of $x$ have indices that differ by
$1+x_{n+1}-x_n\geq2$, so $A(x)_{n+1}\geq A(x)_n+2$, and $A(x)$ never contains two consecutive integers.

The map $A$ has a continuous extension $\widehat{A}\colon2^{\mathbb{N}}\to2^{\mathbb{N}}$. For a set $x\subseteq\mathbb{N}$, finite or
infinite, with the elements $x_0<x_1<\cdots$, let $\widehat{A}(x)$ be the set of all $x_{n+x_n}$ for which $x$ has more than $n+x_n$
elements. For $k\in\mathbb{N}$ one has $k\in\widehat{A}(x)$ if and only if $k\in x$ and the number of the elements of $x$ that are less than
$k$ is $n+x_n$ for some $n$ such that $x_n$ exists; then $x_n\leq k$. So $x\cap\{0,\dots,k\}$ determines whether $k\in\widehat{A}(x)$, and
$\widehat{A}$ is continuous. The map $\widehat{A}$ is an endomorphism of $E_0$. Indeed, it agrees with $A$ on infinite sets, where
{prf:ref}`prop-shift-and-eventual-equality`(4) applies, and it sends finite sets, which form one class of $E_0$, to finite sets. As above,
$\widehat{A}(x)$ never contains two consecutive integers, because $n+x_n$ and $n'+x_{n'}$ differ by at least $2$ for $n\neq n'$.
:::

(sec-continuous-right-inverses-of-shift-commuting-maps)=
## Continuous right inverses

An internal map that commutes with the shift need not be onto. But every infinite set contains a sparse infinite set $Q$ such that the
infinite subsets of $Q$ are values of the map, and preimages can be chosen continuously. To find a preimage $x$ of $y$ one lists the
elements of $x$ in increasing order. On a suitable cube the elements listed so far decide whether the next element will belong to the value
of the map. If it will, one takes the next element of $y$, and otherwise one takes an element that serves as a filler.

:::{prf:lemma} Continuous right inverses
:label: lem-jump-sections

Let $M\subseteq\mathbb{N}$ be infinite, and let $V\colon[M]^\omega\to[M]^\omega$ be a Borel internal map that commutes with the shift.

1. There are an infinite set $Q\subseteq M$ and a continuous map $L\colon[Q]^\omega\times2^{\mathbb{N}}\to[M]^\omega$ such that
   $V(L(y,c))=y$ for all $y\in[Q]^\omega$ and $c\in2^{\mathbb{N}}$. If $x\setminus V(x)$ is infinite for every $x\in[M]^\omega$, then
   $L(y,c)\neq L(y,c')$ for all $y\in[Q]^\omega$ and $c\neq c'$ in $2^{\mathbb{N}}$, so that $V^{-1}(\{y\})$ has the cardinality of the
   continuum for every $y\in[Q]^\omega$.
1. There are infinite sets $M=M_0\supseteq M_1\supseteq M_2\supseteq\cdots$ and continuous maps $L_i\colon[M_i]^\omega\to[M]^\omega$ such
   that $V^i(L_i(y))=y$ for all $i\in\mathbb{N}$ and $y\in[M_i]^\omega$.
:::

:::{prf:proof}
(1) *Deciding membership in advance.* Let $p$ be the position function of $V$ ({prf:ref}`prop-internal-shift-commuting-maps`). For every
finite set $s\subseteq M$ the set of all $w\in[M/s]^\omega$ with $p(s\cup w)=|s|$ is Borel, because $w\mapsto s\cup w$ is continuous
({prf:ref}`prop-cube-infinite-subsets`(6)). By {prf:ref}`lem-diagonal-homogeneous`(2) there is an infinite set $R\subseteq M$ such that for
every finite $s\subseteq R$ the equation $p(s\cup w)=|s|$ holds for all $w\in[R/s]^\omega$ or for none of them. Let $\mathcal{T}$ be the set
of the finite sets $s\subseteq R$ for which it holds for all $w\in[R/s]^\omega$. Call a finite set $u\subseteq R$ with the elements
$u_0<\dots<u_{j-1}$ *ready* if one of the sets $\{u_n,\dots,u_{j-1}\}$ with $0\leq n\leq j$ belongs to $\mathcal{T}$; for $n=j$ this is the
empty set. Then for all $x\in[R]^\omega$ and $j\in\mathbb{N}$

$$
x_j\in V(x)\iff\{x_0,\dots,x_{j-1}\}\text{ is ready}.
$$ (eq-ready-prefix)

Indeed, $V(x)_n=x_{n+p(S^n(x))}$, so $x_j\in V(x)$ if and only if $p(S^n(x))=j-n$ for some $n\leq j$. For $s=\{x_n,\dots,x_{j-1}\}$ and
$w=S^j(x)$ one has $S^n(x)=s\cup w$, $w\in[R/s]^\omega$, and $|s|=j-n$. So $p(S^n(x))=j-n$ if and only if $s\in\mathcal{T}$.

*Fillers.* Let $u\subseteq R$ be a finite set and $e=(e_0,e_1,\dots)\in2^{\mathbb{N}}$. Let $u^0=u$. As long as $u^i$ is not ready, let
$u^{i+1}$ be the union of $u^i$ and the least element of $R/u^i$ if $e_i=0$, and of $u^i$ and the second element of $R/u^i$ if $e_i=1$. We
claim that there is a number $B$, which depends only on $u$, such that for every $e$ one of the sets $u^0,\dots,u^B$ is ready. If $u$ is
ready, take $B=0$. If $u$ is not ready, consider the finite sequences $(e_0,\dots,e_{i-1})$ of zeros and ones, with $i\geq0$, for which the
sets $u^0,\dots,u^i$ are all defined and not ready. They form a tree. If there is no number $B$ as claimed, this tree is infinite, and by
{prf:ref}`prop-koenig-trees` it has an infinite branch $e$. For this $e$ all sets $u^i$ are defined, and none of them is ready. Their union
$x$ is an infinite subset of $R$ with the initial segments $u^i$. By {eq}`eq-ready-prefix`, $x_j\notin V(x)$ for all $j\geq|u|$. This is
impossible, since $V(x)$ is an infinite subset of $x$.

*The construction for a given set.* Let $y\in[R]^\omega$ and $c\in2^{\mathbb{N}}$. We define finite sets $u_0,u_1,\dots$ as follows, as long
as the condition stated below holds. Start with the empty set, and add fillers until a ready set $u_0$ is reached. When the ready set $u_n$
has been found, and

$$
y_n\text{ is greater than all elements of }u_n ,
$$ (eq-next-value-fits)

form $u_n\cup\{y_n\}$, and add fillers until a ready set $u_{n+1}$ is reached; no filler is added if $u_n\cup\{y_n\}$ is ready. The fillers
are numbered $0,1,2,\dots$ in the order in which they are added in the whole construction, and the filler with the number $m$ is the least
or the second element of the set of all elements of $R$ that are greater than those already taken, according as $c(m)=0$ or $c(m)=1$. By the
claim, each step is finite. The set $u_n$ depends only on $y_0,\dots,y_{n-1}$ and on finitely many terms of $c$, and for given
$y_0,\dots,y_{n-1}$ only finitely many sets $u_n$ arise when $c$ varies.

*The sparse set.* Choose $q_0<q_1<\cdots$ in $R$ recursively such that $q_k$ is greater than all elements of the finitely many sets $u_n$
that arise from finite sequences $y_0<\dots<y_{n-1}$ in $\{q_0,\dots,q_{k-1}\}$, with $n\geq0$, and from arbitrary $c$. Let
$Q=\{q_0,q_1,\dots\}$. If $y\in[Q]^\omega$, then condition {eq}`eq-next-value-fits` holds for every $n$: if $y_n=q_k$, then
$y_0,\dots,y_{n-1}\in\{q_0,\dots,q_{k-1}\}$. So for $y\in[Q]^\omega$ and $c\in2^{\mathbb{N}}$ the sets $u_0\subseteq u_1\subseteq\cdots$ are
all defined, and we let $L(y,c)=\bigcup_nu_n\in[R]^\omega\subseteq[M]^\omega$.

*The value of $V$.* Every element of $x=L(y,c)$ is larger than those that were taken before it. So when an element of $x$ is taken, the
elements taken before it are exactly the smaller elements of $x$. The element $y_n$ is added to the ready set $u_n$, so $y_n\in V(x)$ by
{eq}`eq-ready-prefix`. Every other element of $x$ is a filler and is added to a set that is not ready, so it does not belong to $V(x)$.
Hence $V(x)=y$.

*Continuity.* The set $u_n$ is an initial segment of $L(y,c)$ with at least $n$ elements, and it depends only on $y_0,\dots,y_{n-1}$ and
finitely many terms of $c$. So for all $(y',c')$ in a neighbourhood of $(y,c)$ the set $L(y',c')$ has the initial segment $u_n$. By
{prf:ref}`prop-cube-infinite-subsets`(1) this shows that $L$ is continuous.

*Different fillers.* Suppose that $x\setminus V(x)$ is infinite for every $x\in[M]^\omega$. Then infinitely many fillers are used for
$L(y,c)$, because they are the elements of $L(y,c)\setminus y$. Let $c\neq c'$, and let $m$ be the least number with $c(m)\neq c'(m)$. The
constructions for $(y,c)$ and $(y,c')$ agree up to the point at which the filler with the number $m$ is chosen. At this point both have
taken the same finite set, and the next elements that they take are different. So $L(y,c)\neq L(y,c')$. Hence $V^{-1}(\{y\})$ has at least
the cardinality of $2^{\mathbb{N}}$, and it has at most this cardinality, as a subset of $\mathcal{P}(\mathbb{N})$.

(2) Let $M_0=M$, and let $L_0$ be the identity. Suppose that $M_i$ and $L_i$ have been found. By
{prf:ref}`prop-internal-shift-commuting-maps`(4), $V$ maps $[M_i]^\omega$ into itself. By (1), applied to $[M_i]^\omega$ and to
$c=(0,0,\dots)$, there are an infinite set $M_{i+1}\subseteq M_i$ and a continuous map $K\colon[M_{i+1}]^\omega\to[M_i]^\omega$ with
$V(K(y))=y$ for all $y$. Let $L_{i+1}=L_i\circ K$. Then $V^{i+1}(L_{i+1}(y))=V(V^i(L_i(K(y))))=V(K(y))=y$.
:::

(sec-differences-along-the-shift)=
## Differences along the shift

The results of this subsection say that a Borel map, after its domain has been replaced by a smaller cube, has a special form. They use the
Galvin–Prikry theorem in the form of {prf:ref}`cor-galvin-prikry-colouring`: for every finite Borel colouring of $[M]^\omega$ there is an
infinite set $N\subseteq M$ such that the colouring is constant on $[N]^\omega$. We say that $M$ is *thinned* if it is replaced by such a
set $N$; the notation for the set is then kept.

:::{prf:definition} Differences along the shift
:label: def-shift-difference

Let $M\subseteq\mathbb{N}$ be infinite.

1. For a map $G\colon[M]^\omega\to\mathcal{P}(\mathbb{N})$ let $\partial G\colon[M]^\omega\to\mathcal{P}(\mathbb{N})$ be the map

   $$
     \partial G(x)=G(x)\triangle G(S(x)).
   $$
1. For a finite set $P\subseteq\mathbb{N}$ let $\max P$ be the greatest element of $P$ if $P\neq\emptyset$, and let $\max\emptyset=-1$.
1. A function $f$ on $[M]^\omega$ *separates first elements* if $f(\{a\}\cup z)\neq f(\{b\}\cup z)$ for all $a,b\in M$ and $z\in[M]^\omega$
   with $a<b<\min z$.
:::

If $G$ is internal, then $\partial G$ is internal, because $S(x)\subseteq x$. For two maps $G$ and $G'$, the map $x\mapsto G(x)\triangle
G'(x)$ is written $G\triangle G'$, and $\partial(G\triangle G')=\partial G\triangle\partial G'$. If $G$ is Borel, then so is $\partial G$,
because the shift is continuous. If $f$ separates first elements on $[M]^\omega$, it does so on $[N]^\omega$ for every infinite $N\subseteq
M$.

To compare the values of a map $f$ at $\{a\}\cup z$ and at $\{b\}\cup z$ for $a<b<\min z$, one uses colourings of the sets $w=\{a,b\}\cup
z$. One has $a=w_0$, $b=w_1$, $z=S^2(w)$, and $\{b\}\cup z=S(w)$, and the maps $w\mapsto\{w_0\}\cup S^2(w)$ and $w\mapsto S(w)$ are
continuous. So if $f$ is Borel, then $w\mapsto f(\{w_0\}\cup S^2(w))$ and $w\mapsto f(S(w))$ are Borel, and a relation between the two
values, such as their equality, is a finite Borel colouring.

:::{prf:lemma} Removing powers of the shift
:label: lem-shift-commuting-thinning

Let $M\subseteq\mathbb{N}$ be infinite, and let $V\colon[M]^\omega\to[M]^\omega$ be a Borel internal map that commutes with the shift. There
are an infinite set $N\subseteq M$, a number $j\in\mathbb{N}$, and a Borel internal map $W\colon[N]^\omega\to[N]^\omega$ that commutes with
the shift, such that

$$
V^k(x)=S^{jk}(W^k(x))\qquad\text{for all }k\in\mathbb{N}\text{ and }x\in[N]^\omega ,
$$

and such that one of the following two conditions holds.

1. $W(x)=x$ for all $x\in[N]^\omega$. In this case $V(x)=S^j(x)$ for all $x\in[N]^\omega$.
1. $W(x)\subseteq S(x)$ for all $x\in[N]^\omega$, and the function $x\mapsto\min W(x)$ separates first elements. In this case $x\setminus
   W(x)$ and $x\setminus V(x)$ are infinite for all $x\in[N]^\omega$.
:::

:::{prf:proof}
*The construction.* Let $N_0=M$ and $V_0=V$. Suppose that an infinite set $N_i\subseteq M$ and a Borel internal map
$V_i\colon[N_i]^\omega\to[N_i]^\omega$ that commutes with the shift have been found. By {prf:ref}`cor-galvin-prikry-colouring` there is an
infinite set $N_i'\subseteq N_i$ such that one of the following holds:

- (a) $\min V_i(\{a\}\cup z)\neq\min V_i(\{b\}\cup z)$ for all $a,b\in N_i'$ and $z\in[N_i']^\omega$ with $a<b<\min z$;
- (b) $\min V_i(\{a\}\cup z)=\min V_i(\{b\}\cup z)$ for all such $a$, $b$, and $z$.

In case (a) the construction stops. In case (b) one has $V_i(\{a\}\cup z)=V_i(\{b\}\cup z)$ for all such $a$, $b$, and $z$, because the two
sets have the same least element, and the shift maps both of them to $V_i(z)$. Let $c_i<c_i'$ be the two least elements of $N_i'$, let
$N_{i+1}=N_i'\setminus\{c_i,c_i'\}$, and for $x\in[N_{i+1}]^\omega$ let

$$
V_{i+1}(x)=V_i(\{c_i\}\cup x)=V_i(\{c_i'\}\cup x).
$$

This set is contained in $\{c_i\}\cup x$ and in $\{c_i'\}\cup x$, and hence in $x$. The map $V_{i+1}$ is Borel. By (b), applied to $a=c_i$,
$b=x_0$, and $z=S(x)$,

$$
V_{i+1}(S(x))=V_i(\{c_i\}\cup S(x))=V_i(x)=V_i(S(\{c_i\}\cup x))=S(V_{i+1}(x)).
$$

So $V_{i+1}$ commutes with the shift, and $V_i(x)=S(V_{i+1}(x))$ for all $x\in[N_{i+1}]^\omega$.

*The construction stops.* Otherwise we have $c_0<c_1<\cdots$ with $c_i\in N_i'\subseteq N_i$. Let $x=\{c_0,c_1,\dots\}$. Then
$S^{i+1}(x)=\{c_{i+1},c_{i+2},\dots\}\subseteq N_{i+1}$, and so

$$
V_{i+1}(S^{i+1}(x))=V_i(\{c_i\}\cup S^{i+1}(x))=V_i(S^i(x))\qquad\text{for all }i\in\mathbb{N}.
$$

Hence $V(x)=V_i(S^i(x))\subseteq S^i(x)$ for all $i$. This is impossible, because $V(x)$ is not empty and no number belongs to all the sets
$S^i(x)$.

*The two cases.* Let the construction stop at the index $j$. Since $V_i=S\circ V_{i+1}$ on $[N_{i+1}]^\omega$ for all $i<j$, we have
$V(x)=S^j(V_j(x))$ for all $x\in[N_j]^\omega$. By {prf:ref}`cor-galvin-prikry-colouring` there is an infinite set $N\subseteq N_j'$ such
that $\min V_j(x)=\min x$ holds for all $x\in[N]^\omega$ or for none of them. Let $W$ be the restriction of $V_j$ to $[N]^\omega$. It maps
$[N]^\omega$ into itself, and $V=S^j\circ W$ there. Since $V$ commutes with the shift, induction on $k$ gives

$$
V^{k+1}(x)=V(S^{jk}(W^k(x)))=S^{jk}(V(W^k(x)))=S^{j(k+1)}(W^{k+1}(x)).
$$

If $\min W(x)=\min x$ for all $x\in[N]^\omega$, then $W(x)_n=\min W(S^n(x))=\min S^n(x)=x_n$ for all $n$, so $W(x)=x$, and $V(x)=S^j(x)$.
This is case (1). Otherwise $x_0\notin W(x)$, so $W(x)\subseteq S(x)$ for all $x\in[N]^\omega$, and $x\mapsto\min W(x)$ separates first
elements by (a).

*The omitted elements in case (2).* Let $p$ be the position function of $W$, so that $\min W(x)=x_{p(x)}$ and $p(x)\geq1$. Let
$z\in[N]^\omega$, and let $a_1<\dots<a_m$ be elements of $N$ that are less than $\min z$. The numbers $\min W(\{a_i\}\cup
z)=z_{p(\{a_i\}\cup z)-1}$ are pairwise different, so the $m$ numbers $p(\{a_i\}\cup z)$ are pairwise different. They are at least $1$, and
at most $p(z)$ by {prf:ref}`prop-internal-shift-commuting-maps`(2), because $z=S(\{a_i\}\cup z)$. So $p(z)\geq m$. For $x\in[N]^\omega$ and
$z=S^n(x)$ we can take $a_1,\dots,a_m$ to be $x_0,\dots,x_{n-1}$, and we get $p(S^n(x))\geq n$. By
{prf:ref}`prop-internal-shift-commuting-maps`(3), $x\setminus W(x)$ is infinite. The set $x\setminus V(x)$ contains it, because
$V(x)=S^j(W(x))\subseteq W(x)$.
:::

The next lemma changes a finite set $F(x)\subseteq x$, which is given in a Borel way, by a difference along the shift. The aim is that the
greatest element of the changed set depends on the first element of $x$, unless the changed set is always empty. The proof is an induction
on the rank of a well-founded tree that is attached to $F$.

:::{prf:lemma} Normal form of finite internal maps
:label: lem-internal-normal-form

Let $M\subseteq\mathbb{N}$ be infinite, and let $F\colon[M]^\omega\to\mathcal{P}(\mathbb{N})$ be a Borel internal map all of whose values
are finite. There are an infinite set $N\subseteq M$ and a Borel internal map $G\colon[N]^\omega\to\mathcal{P}(\mathbb{N})$ with finite
values such that the map $K$ on $[N]^\omega$ with $K(x)=F(x)\triangle\partial G(x)$ has one of the following two properties.

1. $K(x)=\emptyset$ for all $x\in[N]^\omega$.
1. $K(x)\neq\emptyset$ for all $x\in[N]^\omega$, and the function $x\mapsto\max K(x)$ separates first elements.
:::

:::{prf:proof}
Let $\mathbb{F}$ be the countable set of all finite subsets of $\mathbb{N}$, with the discrete topology. For $P\in\mathbb{F}$ the set of all
$x$ with $F(x)=P$ is Borel, so $F$ is a Borel map into $\mathbb{F}$. By {prf:ref}`prop-borel-map-continuous-on-cube` we can make $M$ smaller
such that $F\colon[M]^\omega\to\mathbb{F}$ is continuous. For an infinite set $N\subseteq\mathbb{N}$ call a map $[N]^\omega\to\mathbb{F}$
*admissible* if it is continuous and internal. If $G$ and $G'$ are admissible maps on $[N]^\omega$, then so are $\partial G$ and $G\triangle
G'$, because the shift is continuous. We shall find an admissible $G$.

*The rank of an admissible map.* Let $F$ be an admissible map on $[M]^\omega$. Let $T_M(F)$ be the set that consists of $\emptyset$ and of
all nonempty finite sets $p\subseteq M$ for which there is $x\in[M]^\omega$ with the initial segment $p$ and with $\max F(x)>\max p$. For
$p,q\in T_M(F)$ let $q\prec p$ if $q=p\cup\{m\}$ for some $m$ that is greater than all elements of $p$. There is no sequence $(p_n)$ in
$T_M(F)$ with $p_{n+1}\prec p_n$ for all $n$. For if there is one, then the sets $p_n$ are initial segments of the infinite set
$x=\bigcup_np_n\in[M]^\omega$. Since $F$ is continuous, there is $k$ such that $F(y)=F(x)$ for all $y\in[M]^\omega$ with the initial segment
$p_k$ ({prf:ref}`prop-cube-infinite-subsets`(1)). Choose $n\geq k$ with $p_n\neq\emptyset$ and $\max p_n\geq\max F(x)$. There is
$y\in[M]^\omega$ with the initial segment $p_n$ and with $\max F(y)>\max p_n$. But $p_k$ is an initial segment of $y$, so $F(y)=F(x)$, a
contradiction. By {prf:ref}`prop-accessible-points`(3) the relation $\prec$ on $T_M(F)$ is well-founded. Let $\rho_M(F)$ be the rank of
$\emptyset$ ({prf:ref}`def-rank-function-relation`). Let $N\subseteq M$ be infinite, and let $F'$ be an admissible map on $[N]^\omega$. We
use two facts.

(R1) If $\max F'(x)\leq\max F(x)$ for all $x\in[N]^\omega$, then $\rho_N(F')\leq\rho_M(F)$. For then $T_N(F')\subseteq T_M(F)$, and the
restriction to $T_N(F')$ of the rank function of $T_M(F)$ decreases along $\prec$, by {prf:ref}`thm-rank-function-properties`(1). Apply
{prf:ref}`cor-ordinal-valued-well-founded`(2). In particular, $\rho_N(F')\leq\rho_M(F)$ if $F'$ is the restriction of $F$.

(R2) If $r\in M$ is less than all elements of $N$, and $\max F'(z)=\max F(\{r\}\cup z)\in z$ for all $z\in[N]^\omega$, then
$\rho_N(F')<\rho_M(F)$. To see this, let $p\in T_N(F')$. Then $\{r\}\cup p\in T_M(F)$. Indeed, if $p=\emptyset$, then $\max F(\{r\}\cup
z)\geq\min z>r$ for any $z\in[N]^\omega$. If $p\neq\emptyset$, choose $z\in[N]^\omega$ with the initial segment $p$ and with $\max
F'(z)>\max p$; the set $\{r\}\cup z$ has the initial segment $\{r\}\cup p$, and $\max F(\{r\}\cup z)>\max p$. The map $p\mapsto\{r\}\cup p$
preserves $\prec$. So by the same two results, $\rho_N(F')$ is at most the rank of $\{r\}$ in $T_M(F)$, which is less than the rank of
$\emptyset$, because $\{r\}\prec\emptyset$.

*The claim.* For every ordinal $\alpha$ the following holds. If $M$ is an infinite set and $F$ is an admissible map on $[M]^\omega$ with
$\rho_M(F)\leq\alpha$, then there are an infinite set $N\subseteq M$ and an admissible map $G$ on $[N]^\omega$ such that
$K=F\triangle\partial G$ has the property (1) or the property (2) of the lemma, and $\rho_N(K)\leq\alpha$. The lemma follows, with
$\alpha=\rho_M(F)$. We prove the claim by induction on $\alpha$. So we assume that it holds for all ordinals $\beta<\alpha$, and that
$\rho_M(F)\leq\alpha$. By (R1) this inequality remains true when $M$ is thinned.

We thin $M$ such that $F(x)=\emptyset$ for all $x\in[M]^\omega$ or $F(x)\neq\emptyset$ for all $x\in[M]^\omega$. In the second case we thin
it further such that the function $\max F$ separates first elements, or $\max F(\{a\}\cup z)=\max F(\{b\}\cup z)$ for all $a,b\in M$ and
$z\in[M]^\omega$ with $a<b<\min z$. If $F(x)$ is always empty, or if it is never empty and $\max F$ separates first elements, then we take
$N=M$ and $G(x)=\emptyset$ for all $x$, so that $K=F$. It remains to treat the case in which $F(x)$ is never empty and

$$
\max F(\{a\}\cup z)=\max F(\{b\}\cup z)\in z
$$ (eq-maxima-without-first-element)

for all $a,b\in M$ and $z\in[M]^\omega$ with $a<b<\min z$. The common value belongs to $z$, because it belongs to $\{a\}\cup z$ and to
$\{b\}\cup z$.

*Comparing the values at three first elements.* For $a,b\in M$ and $z\in[M]^\omega$ with $a<b<\min z$ let

$$
P_a(z)=F(\{a\}\cup z)\cap z,\qquad d(a,b;z)=\max(P_a(z)\triangle P_b(z)).
$$

So $d(a,b;z)$ is $-1$ or an element of $z$. We thin $M$ to an infinite set $R$ in two steps. In the first step we use the colouring of
$w\in[M]^\omega$ that records whether $d(w_0,w_1;S^2(w))=-1$. If this equality fails on the set found, we use in the second step the
colouring that records the order of the numbers $d(w_0,w_1;S^3(w))$ and $d(w_1,w_2;S^3(w))$. So one of the following cases occurs.

- Case I: $d(a,b;z)=-1$ for all $a,b\in R$ and $z\in[R]^\omega$ with $a<b<\min z$.
- Case II: $d(a,b;z)\geq0$ for all such $a,b,z$, and $d(a,b;z)<d(b,c;z)$ for all $a,b,c\in R$ and $z\in[R]^\omega$ with $a<b<c<\min z$.
- Case III: $d(a,b;z)\geq0$ for all such $a,b,z$, and $d(a,b;z)>d(b,c;z)$ for all such $a,b,c,z$.
- Case IV: $d(a,b;z)\geq0$ for all such $a,b,z$, and $d(a,b;z)=d(b,c;z)$ for all such $a,b,c,z$.

Case IV is impossible. Let $a<b<c<e$ be elements of $R$ and let $z\in[R]^\omega$ with $e<\min z$. Let $m=d(a,b;z)=d(b,c;z)$. Since

$$
P_a(z)\triangle P_c(z)=(P_a(z)\triangle P_b(z))\triangle(P_b(z)\triangle P_c(z)),
$$ (eq-three-first-elements)

and both sets on the right have the greatest element $m$, we get $d(a,c;z)<m$. But the triples $a<c<e$ and $b<c<e$ give
$d(a,c;z)=d(c,e;z)=d(b,c;z)=m$, a contradiction.

*The correction.* Let $r_0<r_1<r_2<\cdots$ be the elements of $R$, and let $N=\{r_2,r_4,r_6,\dots\}$. For $z\in[N]^\omega$ let $\ell(z)=r_0$
in the cases I and II, and let $\ell(z)=r_{2k-1}$ in case III if $\min z=r_{2k}$. For $z,x\in[N]^\omega$ let

$$
g(z)=P_{\ell(z)}(z),\qquad W(x)=F(x)\triangle g(S(x)).
$$

Since $\ell(z)$ depends only on $\min z$, the maps $g$ and $W$ are admissible. For $z\in[N]^\omega$ the numbers $r_0$ and $r_1$ are less
than $\min z$. So by {eq}`eq-maxima-without-first-element` the number $\max F(\{a\}\cup z)$ is the same for all $a\in M$ with $a<\min z$,
and it belongs to $z$. In particular

$$
\begin{aligned}
\max g(z)&=\max F(\{r_0\}\cup z)\in z,\\
\max g(S(x))&=\max F(\{x_0\}\cup S(x))=\max F(x)
\end{aligned}
$$

for $z,x\in[N]^\omega$. By (R2), with $r=r_0$, the first equation gives $\rho_N(g)<\rho_M(F)\leq\alpha$. The second one gives $\max
W(x)\leq\max F(x)$, and hence $\rho_N(W)\leq\alpha$ by (R1).

*After thinning, $W$ has the property (1) or (2).* For $x\in[N]^\omega$

$$
W(x)\cap S(x)=P_{x_0}(S(x))\triangle P_{\ell(S(x))}(S(x)).
$$ (eq-correction-on-the-tail)

In case I one has $r_0<x_0$, and the set in {eq}`eq-correction-on-the-tail` is empty. So $W(x)\subseteq\{x_0\}$. We thin $N$ such that
$W(x)$ is always empty or $W(x)=\{x_0\}$ for all $x$. In the latter case $\max W(x)=x_0$ separates first elements.

In the cases II and III the set in {eq}`eq-correction-on-the-tail`, and hence $W(x)$, is not empty for any $x\in[N]^\omega$, because its
greatest element is $d(r_0,x_0;S(x))\geq0$ in case II and $d(x_0,\ell(S(x));S(x))\geq0$ in case III. In case III one has $x_0<\ell(S(x))$ by
the choice of $N$ and $\ell$. Since all elements of $S(x)$ are greater than $x_0$, this number is $\max W(x)$. It remains to show that $\max
W$ separates first elements. Let $a,b\in N$ and $z\in[N]^\omega$ with $a<b<\min z$.

In case II one has $r_0<a$, and so $d(r_0,a;z)<d(a,b;z)$. As in {eq}`eq-three-first-elements`, $P_{r_0}(z)\triangle P_b(z)$ is the symmetric
difference of two sets whose greatest elements are $d(r_0,a;z)$ and $d(a,b;z)$. The larger one of two different greatest elements is not
cancelled, so $d(r_0,b;z)=d(a,b;z)>d(r_0,a;z)$. These two numbers are $\max W(\{b\}\cup z)$ and $\max W(\{a\}\cup z)$, and they are
different.

In case III let $e=\ell(z)$. By the choice of $N$ and $\ell$ one has $a<b<e<\min z$, and $e\in R$. So $d(a,b;z)>d(b,e;z)$, and as before
$d(a,e;z)=d(a,b;z)>d(b,e;z)$. These two numbers are $\max W(\{a\}\cup z)$ and $\max W(\{b\}\cup z)$. So in both cases $W$ has the property
(2).

*The end of the induction.* Let $\beta=\rho_N(g)<\alpha$, with the set $N$ that has now been found; by (R1) the inequality is still true. By
the claim for $\beta$ we can thin $N$ such that there is an admissible map $u$ on $[N]^\omega$ for which $J=g\triangle\partial u$ has the
property (1) or (2), and $\rho_N(J)\leq\beta$. For $x\in[N]^\omega$

$$
F(x)\triangle\partial(g\triangle u)(x)=F(x)\triangle g(x)\triangle g(S(x))\triangle\partial u(x)=W(x)\triangle J(x).
$$

We thin $N$ once more such that the order of the numbers $\max W(x)$ and $\max J(x)$ is the same for all $x\in[N]^\omega$.

If $\max W(x)>\max J(x)$ for all $x$, then $W(x)$ is never empty, so $W$ has the property (2). Since $\max(W(x)\triangle J(x))=\max W(x)$,
the map $K=W\triangle J$ has the property (2) as well, and $\rho_N(K)\leq\rho_N(W)\leq\alpha$ by (R1). If $\max W(x)<\max J(x)$ for all $x$,
then in the same way $K=W\triangle J$ has the property (2), and $\rho_N(K)\leq\rho_N(J)\leq\beta$. In both cases we take $G=g\triangle u$.

Finally let $\max W(x)=\max J(x)$ for all $x$. Then $\max(W(x)\triangle J(x))\leq\max J(x)$, so $\rho_N(W\triangle
J)\leq\rho_N(J)\leq\beta$. By the claim for $\beta$, applied to $W\triangle J$, we can thin $N$ such that there is an admissible map $u'$ on
$[N]^\omega$ for which $K=W\triangle J\triangle\partial u'$ has the property (1) or (2), and $\rho_N(K)\leq\beta<\alpha$. Here
$K=F\triangle\partial G$ with $G=g\triangle u\triangle u'$. This proves the claim for $\alpha$.
:::

:::{prf:lemma} Equal greatest elements
:label: lem-compare-maxima

Let $M\subseteq\mathbb{N}$ be infinite, and let $W\colon[M]^\omega\to[M]^\omega$ be a Borel internal map that commutes with the shift, such
that $x\mapsto\min W(x)$ separates first elements. Let $D,E\colon[M]^\omega\to\mathcal{P}(\mathbb{N})$ be Borel internal maps such that for
all $x\in[M]^\omega$ the sets $\partial D(x)$ and $\partial E(x)$ are finite and not empty, and such that the functions

$$
f(x)=\max\partial D(x),\qquad g(x)=\max\partial E(x)
$$

separate first elements. Suppose that $D(x)\mathrel{E_0}E(W(x))$ for all $x\in[M]^\omega$. Then there is an infinite set $N\subseteq M$ with

$$
f(x)=g(W(x))\qquad\text{for all }x\in[N]^\omega .
$$
:::

:::{prf:proof}
*The function $g\circ W$ separates first elements.* Let $a,b\in M$ and $z\in[M]^\omega$ with $a<b<\min z$. The shift maps $W(\{a\}\cup z)$
and $W(\{b\}\cup z)$ to $W(z)$. So there are $a',b'\in M$, both less than $\min W(z)$, with $W(\{a\}\cup z)=\{a'\}\cup W(z)$ and
$W(\{b\}\cup z)=\{b'\}\cup W(z)$. By the hypothesis on $W$, $a'\neq b'$. Since $g$ separates first elements, its values at these two sets
are different.

*A finite difference.* Let $B(x)=D(x)\triangle E(W(x))$. This set is finite, and it is contained in $x$, because $E(W(x))\subseteq
W(x)\subseteq x$. Since $W(S(x))=S(W(x))$,

$$
\partial B(x)=D(x)\triangle E(W(x))\triangle D(S(x))\triangle E(S(W(x)))=\partial D(x)\triangle\partial E(W(x)).
$$

By {prf:ref}`cor-galvin-prikry-colouring` there is an infinite set $N\subseteq M$ such that the order of the numbers $f(x)$ and $g(W(x))$ is
the same for all $x\in[N]^\omega$. Suppose that they are not equal. Then $\max\partial B(x)$ is the larger one of them. So $\partial B(x)$
is not empty for any $x\in[N]^\omega$, and the function $x\mapsto\max\partial B(x)$ is $f$ or $g\circ W$ on $[N]^\omega$ and separates first
elements.

*The contradiction.* By the same corollary we can thin $N$ such that $\max B(x)<\max B(S(x))$ for all $x\in[N]^\omega$, or $\max
B(x)\geq\max B(S(x))$ for all $x\in[N]^\omega$. In the second case let $x\in[N]^\omega$. Then $\max B(S^j(x))\leq\max B(x)$ for all $j$.
Choose $j$ with $x_j>\max B(x)$. The sets $B(S^j(x))\subseteq S^j(x)$ and $B(S^{j+1}(x))\subseteq S^{j+1}(x)$ consist of numbers that are at
least $x_j$, so they are empty, and $\partial B(S^j(x))=\emptyset$, a contradiction. In the first case $\max\partial B(x)=\max B(S(x))$ for
all $x\in[N]^\omega$. So for $a,b\in N$ and $z\in[N]^\omega$ with $a<b<\min z$ the function $\max\partial B$ has the value $\max B(z)$ at
$\{a\}\cup z$ and at $\{b\}\cup z$, and it does not separate first elements, a contradiction. Hence $f(x)=g(W(x))$ for all $x\in[N]^\omega$.
:::

(sec-displacements-and-marks)=
## Displacements and marks

If two sets are related by the extension at equal iterates, then the images under some iterate agree after certain numbers of elements have
been deleted from them. The difference of these numbers is a cocycle. On a hypersmooth relation its parity comes from a sequence of
functions of one variable ({prf:ref}`lem-parity-potentials`), and the Galvin–Prikry theorem makes sets of marks from these functions.

:::{prf:lemma} Displacement at equal iterates
:label: lem-shift-displacement

Let $M\subseteq\mathbb{N}$ be infinite, and let $V\colon[M]^\omega\to[M]^\omega$ be a Borel map that commutes with the shift.

1. If $x\mathrel{E_0(E_0,V)}y$, then the difference $a-b$ is the same for all $a,b,r\in\mathbb{N}$ with $S^a(V^r(x))=S^b(V^r(y))$. Call it
   $\delta(x,y)$. The map $\delta$ is a Borel cocycle on $E_0(E_0,V)$ with values in $\mathbb{Z}$.
1. If $E_0(E_0,V)$ is hypersmooth, then there is a Borel map $h\colon[M]^\omega\to2^{\mathbb{N}}$ such that, whenever
   $S^a(V^r(x))=S^b(V^r(y))$ with $x,y\in[M]^\omega$ and $a,b,r\in\mathbb{N}$,

   $$
     h(x)(k)-h(y)(k)\equiv a-b\pmod2\qquad\text{for all sufficiently large }k.
   $$
:::

:::{prf:proof}
(1) By {prf:ref}`prop-shift-and-eventual-equality`(4), such numbers exist if and only if $x\mathrel{E_0(E_0,V)}y$, and $r$ can be replaced
by any larger number. So if $(a,b,r)$ and $(a',b',r')$ are two triples as in the statement, we may suppose that $r=r'$. Let $u=V^r(x)$ and
$v=V^r(y)$. Then $S^a(u)=S^b(v)$ and $S^{a'}(u)=S^{b'}(v)$, so

$$
S^{a+b'}(u)=S^{b+b'}(v)=S^{a'+b}(u).
$$

By {prf:ref}`prop-shift-and-eventual-equality`(1), $a+b'=a'+b$, that is, $a-b=a'-b'$. Let $x$, $y$, and $z$ be related. For a common $r$
there are $a,b,a',b'$ with $S^a(V^r(x))=S^b(V^r(y))$ and $S^{a'}(V^r(y))=S^{b'}(V^r(z))$. Then

$$
S^{a+a'}(V^r(x))=S^{b+a'}(V^r(y))=S^{b+b'}(V^r(z)),
$$

and $\delta(x,z)=(a+a')-(b+b')=\delta(x,y)+\delta(y,z)$. For $d\in\mathbb{Z}$ the set of the pairs with $\delta(x,y)=d$ is the union of the
Borel sets $\{(x,y):S^a(V^r(x))=S^b(V^r(y))\}$ over all $a,b,r\in\mathbb{N}$ with $a-b=d$. So $\delta$ is Borel. Its domain $E_0(E_0,V)$ is
Borel by {prf:ref}`prop-endomorphism-extension-basic`(3) and {prf:ref}`prop-shift-and-eventual-equality`(3).

(2) The reduction of $\delta$ modulo $2$ is a parity cocycle on $E_0(E_0,V)$. Apply {prf:ref}`lem-parity-potentials`(3) to this cocycle.
:::

:::{prf:lemma} Sets of marks on a hypersmooth relation
:label: lem-shift-marks

Let $M\subseteq\mathbb{N}$ be infinite, and let $V\colon[M]^\omega\to[M]^\omega$ be a Borel internal map that commutes with the shift.
Suppose that the relation $E_0(E_0,V)$ on $[M]^\omega$ is hypersmooth. Then there are infinite sets $M\supseteq U_0\supseteq
U_1\supseteq\cdots$ such that $U_i\setminus U_{i+1}$ is finite for every $i$, and Borel internal maps
$D_i\colon[U_i]^\omega\to\mathcal{P}(\mathbb{N})$, for $i\in\mathbb{N}$, with the following properties for every $i$.

1. $D_i(x)\mathrel{E_0}D_i(S(x))$ for all $x\in[U_i]^\omega$.
1. $D_i(x)\mathrel{E_0}D_{i+1}(V(x))$ for all $x\in[U_{i+1}]^\omega$.
1. Every infinite set $L\subseteq U_i$ has an infinite subset $x$ such that $D_i(x)$ is infinite.
:::

:::{prf:proof}
*Bits on smaller cubes.* Let $M=M_0\supseteq M_1\supseteq\cdots$ and $L_i\colon[M_i]^\omega\to[M]^\omega$ be as in
{prf:ref}`lem-jump-sections`(2), and let $h$ be as in {prf:ref}`lem-shift-displacement`(2). For $i\in\mathbb{N}$ let
$h_i\colon[M]^\omega\to2^{\mathbb{N}}$ be the Borel map with $h_i(z)=h(L_i(z))$ for $z\in[M_i]^\omega$ and with $h_i(z)=(0,0,\dots)$ for all
other $z$. Then

$$
\begin{aligned}
h_i(S(z))(k)&\neq h_i(z)(k)&&\text{for all }z\in[M_i]^\omega\text{ and all sufficiently large }k,
\end{aligned}
$$ (eq-bits-and-shift)

$$
\begin{aligned}
h_{i+1}(V(z))(k)&=h_i(z)(k)&&\text{for all }z\in[M_{i+1}]^\omega\text{ and all sufficiently large }k,
\end{aligned}
$$ (eq-bits-and-levels)

where the bound for $k$ may depend on $i$ and $z$. For {eq}`eq-bits-and-shift` let $x=L_i(z)$ and $y=L_i(S(z))$. Then
$S(V^i(x))=S(z)=V^i(y)$, so $h(x)(k)-h(y)(k)$ is odd for all large $k$. For {eq}`eq-bits-and-levels` let $x=L_i(z)$ and $y=L_{i+1}(V(z))$,
which is defined because $V(z)\subseteq z\subseteq M_{i+1}$. Then $V^{i+1}(x)=V(z)=V^{i+1}(y)$, so $h(x)(k)-h(y)(k)$ is even for all large
$k$.

*Bits that are decided by a finite part.* The triples $(s,i,k)$ of a finite set $s\subseteq M$ and numbers $i,k\in\mathbb{N}$ can be
arranged in a sequence. For such a triple, $w\mapsto h_i(s\cup w)(k)$ is a finite Borel colouring of $[M/s]^\omega$
({prf:ref}`prop-cube-infinite-subsets`(6)). By {prf:ref}`lem-diagonal-homogeneous`(1), applied to these colourings and to the sets
$M_0\supseteq M_1\supseteq\cdots$, there are an infinite set $P\subseteq M$ such that $P\setminus M_n$ is finite for every $n$, and for
every triple $(s,i,k)$ a bit $b(s,i,k)\in\{0,1\}$ and a number $B(s,i,k)\in\mathbb{N}$, greater than all elements of $s$, such that

$$
h_i(s\cup w)(k)=b(s,i,k)\qquad\text{for all }w\in[P]^\omega\text{ with }\min w>B(s,i,k).
$$ (eq-decided-bits)

*The choice of the marks.* We choose infinite sets $\mathbb{N}\supseteq I_0\supseteq I_1\supseteq\cdots$ and numbers $k_0<k_1<\cdots$ and
$m_0<m_1<\cdots$ recursively. Let $j\in\mathbb{N}$, and suppose that the choices have been made for all smaller indices. There are finitely
many pairs $(s,i)$ with $s\subseteq\{m_0,\dots,m_{j-1}\}$ and $i\leq j$. So there is an infinite set $I_j\subseteq\mathbb{N}$, contained in
$I_{j-1}$ if $j\geq1$, such that for each of these pairs $b(s,i,k)$ is the same for all $k\in I_j$. Let $k_j\in I_j$, with $k_j>k_{j-1}$ if
$j\geq1$. Let $m_j\in P\cap M_j$ be greater than $m_{j-1}$ if $j\geq1$, and greater than $B(s,i,k_j)$ for all these pairs $(s,i)$. This is
possible, because $P\setminus M_j$ is finite. Let

$$
\begin{aligned}
U_i&=\{m_j:j\geq i\},\\
D_i(x)&=\{m_j:j\geq i,\ h_i(x)(k_j)\neq h_i(x)(k_{j+1})\}\quad\text{for }x\in[U_i]^\omega.
\end{aligned}
$$

Then $U_i\subseteq P\cap M_i$, since $M_j\subseteq M_i$ for $j\geq i$, and $U_i\setminus U_{i+1}=\{m_i\}$. The map $D_i$ is Borel.

*The maps $D_i$ are internal.* Let $x\in[U_i]^\omega$, $j\geq i$, and $m_j\notin x$. Let $s=x\cap\{m_0,\dots,m_{j-1}\}$ and $w=x\setminus
s$. Then $w\in[P]^\omega$ and $\min w\geq m_{j+1}$. The number $m_{j+1}$ is greater than $m_j$, and hence greater than $B(s,i,k_j)$. It is
also greater than $B(s,i,k_{j+1})$ by its choice, because $s\subseteq\{m_0,\dots,m_j\}$ and $i\leq j+1$. By {eq}`eq-decided-bits`,
$h_i(x)(k_j)=b(s,i,k_j)$ and $h_i(x)(k_{j+1})=b(s,i,k_{j+1})$. These bits are equal, because $k_j$ and $k_{j+1}$ belong to $I_j$. So
$m_j\notin D_i(x)$. This shows that $D_i(x)\subseteq x$.

*The properties.* (1) Let $x\in[U_i]^\omega$. By {eq}`eq-bits-and-shift`, for all large $j$ the bits of $h_i(S(x))$ at $k_j$ and $k_{j+1}$
are both different from those of $h_i(x)$. So $m_j\in D_i(S(x))$ if and only if $m_j\in D_i(x)$. (2) Let $x\in[U_{i+1}]^\omega$. Then
$V(x)\in[U_{i+1}]^\omega$, and by {eq}`eq-bits-and-levels`, for all large $j$ the bits of $h_{i+1}(V(x))$ and of $h_i(x)$ agree at $k_j$ and
at $k_{j+1}$. So $m_j\in D_{i+1}(V(x))$ if and only if $m_j\in D_i(x)$. (3) Suppose that $L\subseteq U_i$ is infinite and that $D_i(x)$ is
finite for all $x\in[L]^\omega$. Then the bits $h_i(x)(k_j)$ are the same for all large $j$. Call this value $e(x)$. The map
$e\colon[L]^\omega\to\{0,1\}$ is Borel, and $e(S(x))\neq e(x)$ by {eq}`eq-bits-and-shift`. By {prf:ref}`cor-galvin-prikry-colouring`, $e$ is
constant on $[L']^\omega$ for some infinite $L'\subseteq L$. This is a contradiction, since $L'$ and $S(L')$ belong to $[L']^\omega$.
:::

(sec-extensions-by-shift-commuting-maps)=
## Extensions that are not hypersmooth

:::{prf:theorem} Extensions of eventual equality by shift-commuting maps
:label: thm-shift-commuting-maps

Let $M\subseteq\mathbb{N}$ be infinite, and let $V\colon[M]^\omega\to[M]^\omega$ be a Borel map that commutes with the shift, such that
$V(x)\subseteq x$ and $x\setminus V(x)$ is infinite for every $x\in[M]^\omega$. For $r\in\mathbb{N}$ let

$$
H_r=\{(x,y)\in[M]^\omega\times[M]^\omega:V^r(x)\mathrel{E_0}V^r(y)\}.
$$

1. Neither $E_0(E_0,V)$ nor $E_t(E_0,V)$ is hypersmooth.
1. $E_0=H_0\subsetneq H_1\subsetneq H_2\subsetneq\cdots$, and the union of these equivalence relations is $E_0(E_0,V)$. For every $r$, the
   relation $H_r$ on $[M]^\omega$ and the relation $E_0$ on $2^{\mathbb{N}}$ satisfy $H_r\leq_BE_0$ and $E_0\leq_cH_r$. In particular $H_r$
   is hypersmooth. For $r\geq1$, some class of $H_r$ has the cardinality of the continuum.
1. If $V$ is continuous, then $H_r\leq_cE_0$ for every $r$, and the relations $H_r$, $E_0(E_0,V)$, and $E_t(E_0,V)$ are $F_\sigma$ subsets
   of $[M]^\omega\times[M]^\omega$.

For every infinite $L\subseteq M$, the restriction of $V$ to $[L]^\omega$ is a map of $[L]^\omega$ into itself with the same properties as
$V$, and its two extensions of $E_0$ are the restrictions of $E_0(E_0,V)$ and $E_t(E_0,V)$. So $E_0(E_0,V)$ and $E_t(E_0,V)$ are not
hypersmooth on $[L]^\omega$ either, and the relations $H_r$ increase strictly on $[L]^\omega$.
:::

:::{prf:proof}
The last paragraph of the statement follows from {prf:ref}`prop-internal-shift-commuting-maps`(4) and the definitions, together with (1) and
(2) for $L$ in place of $M$. We prove (1) to (3).

(1) *Reduction.* By {prf:ref}`prop-shift-and-eventual-equality`(4), $V$ is a Borel endomorphism of $E_0$. So by
{prf:ref}`cor-unequal-iterates-hypersmooth` it suffices to show that $E_0(E_0,V)$ is not hypersmooth. Suppose that it is. Let $N$, $j$, and
$W$ be as in {prf:ref}`lem-shift-commuting-thinning`. Case (1) of this lemma does not occur, because $x\setminus S^j(x)$ is finite. So we
are in case (2). For $x\in[N]^\omega$ and $k\in\mathbb{N}$ the set $V^k(x)=S^{jk}(W^k(x))$ is $E_0$-equivalent to $W^k(x)$. So $E_0(E_0,W)$
is the restriction of $E_0(E_0,V)$ to the set $[N]^\omega$, which is closed by {prf:ref}`prop-cube-infinite-subsets`(2), and it is
hypersmooth by {prf:ref}`prop-hypersmooth-closure`(2). Let $U_i$ and $D_i$, for $i\in\mathbb{N}$, be as in {prf:ref}`lem-shift-marks`,
applied to $W$ and $N$ in place of $V$ and $M$.

*Corrected marks.* We construct infinite sets $N_0\supseteq N_1\supseteq\cdots$ with $N_i\subseteq U_i$ and Borel internal maps
$D_i'\colon[N_i]^\omega\to\mathcal{P}(\mathbb{N})$ with the following properties for every $i$:

- (a) $D_i'(x)\mathrel{E_0}D_i(x)$ for all $x\in[N_i]^\omega$;
- (b) $\partial D_i'(x)$ is finite and not empty for all $x\in[N_i]^\omega$, and the function $f_i(x)=\max\partial D_i'(x)$ separates first
  elements;
- (c) if $i\geq1$, then $f_{i-1}(x)=f_i(W(x))$ for all $x\in[N_i]^\omega$.

Let $i\in\mathbb{N}$, and suppose that this has been done for all smaller indices. Let $N'=U_0$ if $i=0$ and $N'=N_{i-1}\cap U_i$ if
$i\geq1$. This set is infinite, because $N_{i-1}\subseteq U_{i-1}$ and $U_{i-1}\setminus U_i$ is finite. The map $\partial D_i$ is internal
and Borel, and it has finite values on $[U_i]^\omega$ by {prf:ref}`lem-shift-marks`(1). By {prf:ref}`lem-internal-normal-form`, applied to
its restriction to $[N']^\omega$, there are an infinite set $N''\subseteq N'$ and a Borel internal map $G$ on $[N'']^\omega$ with finite
values such that

$$
K=\partial D_i\triangle\partial G=\partial(D_i\triangle G)
$$

has one of the two properties of that lemma. Let $D_i'=D_i\triangle G$ on $[N'']^\omega$. This map is Borel and internal, and it satisfies
(a) on $[N'']^\omega$. Suppose that $K(x)=\emptyset$ for all $x\in[N'']^\omega$. Then $D_i'(x)=D_i'(S(x))$ for all $x$, and so
$D_i'(x)=D_i'(S^n(x))\subseteq S^n(x)$ for all $n$. Hence $D_i'(x)=\emptyset$, and $D_i(x)=G(x)$ is finite for all $x\in[N'']^\omega$, which
contradicts {prf:ref}`lem-shift-marks`(3). So $K=\partial D_i'$ has the second property, and (b) holds on $[N'']^\omega$. If $i=0$, let
$N_0=N''$.

If $i\geq1$, let $x\in[N'']^\omega$. Then $x\in[U_i]^\omega$ and $W(x)\in[N'']^\omega$. By (a) for $i-1$, {prf:ref}`lem-shift-marks`(2), and
(a) for $i$,

$$
D_{i-1}'(x)\mathrel{E_0}D_{i-1}(x)\mathrel{E_0}D_i(W(x))\mathrel{E_0}D_i'(W(x)).
$$

The function $x\mapsto\min W(x)$ separates first elements on $[N'']^\omega$, and so do $f_{i-1}$ and $f_i$. By
{prf:ref}`lem-compare-maxima`, applied on $[N'']^\omega$ to $D=D_{i-1}'$ and $E=D_i'$, there is an infinite set $N_i\subseteq N''$ such that
(c) holds. The properties (a) and (b) remain true on $[N_i]^\omega$.

*The contradiction.* Choose $x_0<x_1<\cdots$ with $x_j\in N_{j+1}$, and let $x=\{x_0,x_1,\dots\}$. Since the sets $N_i$ decrease,
$S^j(x)\subseteq N_{j+1}$ for all $j$. We have $W^j(x)\subseteq S^j(x)$ for all $j$. For $j=0$ this is trivial. If it holds for $j$, then
$W^{j+1}(x)\subseteq S(W^j(x))\subseteq S(S^j(x))$, since $W(y)\subseteq S(y)$ for all $y\in[N]^\omega$ and by
{prf:ref}`prop-shift-and-eventual-equality`(1). So $W^j(x)\in[N_{j+1}]^\omega$, and by (c) for $i=j+1$

$$
f_j(W^j(x))=f_{j+1}(W^{j+1}(x))\qquad\text{for all }j\in\mathbb{N}.
$$

Hence $f_0(x)=f_j(W^j(x))$ for all $j$. This number belongs to $W^j(x)$, because $\partial D_j'$ is internal and its values are not empty.
So $f_0(x)\in S^j(x)$ for all $j$. No number has this property. This contradiction shows that $E_0(E_0,V)$ is not hypersmooth.

(2) By {prf:ref}`prop-endomorphism-union`(1), the $H_r$ are Borel equivalence relations with $E_0=H_0\subseteq H_1\subseteq\cdots$ and with
the union $E_0(E_0,V)$, and $V^r$ is a Borel reduction of $H_r$ to $E_0$ on $[M]^\omega$. By {prf:ref}`prop-shift-and-eventual-equality`(3),
$H_r\leq_BE_0$ for $E_0$ on $2^{\mathbb{N}}$, and $H_r$ is hypersmooth by {prf:ref}`prop-hypersmooth-closure`(1). Let $M_r$ and $L_r$ be as
in {prf:ref}`lem-jump-sections`(2). Since $V^r(L_r(y))=y$, the map $L_r$ is a continuous reduction of $E_0$ on $[M_r]^\omega$ to $H_r$. Its
composition with the continuous reduction of $E_0$ on $2^{\mathbb{N}}$ to $E_0$ on $[M_r]^\omega$ of
{prf:ref}`prop-shift-and-eventual-equality`(3) shows that $E_0\leq_cH_r$.

By definition, $(x,y)\in H_{r+1}$ if and only if $(V(x),V(y))\in H_r$. So $H_r=H_{r+1}$ implies $H_{r+1}=H_{r+2}$, and by induction
$H_s=H_r$ for all $s\geq r$. Then the union $E_0(E_0,V)$ would be the hypersmooth relation $H_r$, which contradicts (1). So all inclusions
are strict. Finally, let $r\geq1$. By {prf:ref}`lem-jump-sections`(1) there is $y\in[M]^\omega$ such that $V^{-1}(\{y\})$ has the
cardinality of the continuum. This set lies in one class of $H_1$, and hence in one class of $H_r$. No class is larger, because $[M]^\omega$
has the cardinality of the continuum.

(3) If $V$ is continuous, then so is $V^r$, and $H_r\leq_cE_0$ by the same argument. The relation $E_0$ on $[M]^\omega$ is $F_\sigma$ by
{prf:ref}`prop-shift-and-eventual-equality`(3). The set $H_r$ is the preimage of it under the continuous map $(x,y)\mapsto(V^r(x),V^r(y))$,
so it is $F_\sigma$ ({prf:ref}`prop-hierarchy-closure`). The two extensions are $F_\sigma$ by
{prf:ref}`prop-endomorphism-extension-basic`(3).
:::

So the relations $H_r$ of {prf:ref}`thm-shift-commuting-maps` form an increasing sequence of hypersmooth relations whose union is not
hypersmooth. All of them have the Borel degree of $E_0$, and in a sequence with this property only finitely many members can have a smaller
degree; compare {prf:ref}`rem-union-hypersmooth-rank`. For $r\geq1$ the relation $H_r$ has an uncountable class and is not hyperfinite, so
the theorem does not give an increasing sequence of hyperfinite relations. By {prf:ref}`prop-shift-and-eventual-equality`(2), $E_0$ is the
relation on $[M]^\omega$ that the shift generates. So $E_t(E_0,V)$ is the relation that the two commuting maps $S$ and $V$ generate; compare
{prf:ref}`prop-commuting-maps-extension`.

:::{prf:corollary} The map with $A(x)_n=x_{n+x_n}$
:label: cor-successor-jump-extensions

Let $A\colon[\mathbb{N}]^\omega\to[\mathbb{N}]^\omega$ and $\widehat{A}\colon2^{\mathbb{N}}\to2^{\mathbb{N}}$ be the maps of
{prf:ref}`ex-successor-jump-map`.

1. For every infinite $M\subseteq\mathbb{N}$, the restrictions of $E_0(E_0,A)$ and $E_t(E_0,A)$ to $[M]^\omega$ are $F_\sigma$ and not
   hypersmooth. On $[M]^\omega$ the relations $\{(x,y):A^r(x)\mathrel{E_0}A^r(y)\}$ with $r\in\mathbb{N}$ are $F_\sigma$, they increase
   strictly with $r$, and each of them is continuously reducible to $E_0$ on $2^{\mathbb{N}}$, and $E_0$ is continuously reducible to it.
1. The map $\widehat{A}$ is a continuous endomorphism of $E_0$, and $E_0(E_0,\widehat{A})$ and $E_t(E_0,\widehat{A})$ are $F_\sigma$
   equivalence relations on $2^{\mathbb{N}}$ that are not hypersmooth. The first one is the union of the strictly increasing sequence of the
   $F_\sigma$ relations $\{(x,y):\widehat{A}^r(x)\mathrel{E_0}\widehat{A}^r(y)\}$, each of which is continuously reducible to $E_0$, and
   $E_0$ is continuously reducible to it.
:::

:::{prf:proof}
(1) By {prf:ref}`ex-successor-jump-map`, $A$ is continuous and satisfies the hypotheses of {prf:ref}`thm-shift-commuting-maps`. Apply the
theorem to the restriction of $A$ to $[M]^\omega$.

(2) The first assertion is part of {prf:ref}`ex-successor-jump-map`. The relation $E_0$ on $2^{\mathbb{N}}$ is the union over $k$ of the
closed sets of all $(x,y)$ that agree from the index $k$ on. So it is $F_\sigma$, both extensions are $F_\sigma$
({prf:ref}`prop-endomorphism-extension-basic`(3)), and so are the relations
$\widehat{H}_r=\{(x,y):\widehat{A}^r(x)\mathrel{E_0}\widehat{A}^r(y)\}$ ({prf:ref}`prop-hierarchy-closure`). The map $\widehat{A}$ agrees
with $A$ on the Borel set $[\mathbb{N}]^\omega$, which $A$ maps into itself. So the restrictions to $[\mathbb{N}]^\omega$ of the two
extensions by $\widehat{A}$ are the two extensions by $A$, and the restriction of $\widehat{H}_r$ is the relation in (1) for $M=\mathbb{N}$.
Since restrictions of hypersmooth relations to Borel sets are hypersmooth ({prf:ref}`prop-hypersmooth-closure`(2)), the extensions by
$\widehat{A}$ are not hypersmooth. By {prf:ref}`prop-endomorphism-union`(1), $E_0(E_0,\widehat{A})$ is the union of the increasing sequence
of the relations $\widehat{H}_r$, and $\widehat{A}^r$ is a continuous reduction of $\widehat{H}_r$ to $E_0$. The sequence is strictly
increasing, because it is so on $[\mathbb{N}]^\omega$, and a continuous reduction of $E_0$ to the restriction of $\widehat{H}_r$ is one to
$\widehat{H}_r$.
:::

Compare {prf:ref}`thm-union-not-hypersmooth` for another continuous endomorphism of $E_0$ on Cantor space for which neither extension is
hypersmooth. That map is open and onto, and the map $\widehat{A}$ is not onto, because no set $\widehat{A}(x)$ contains two consecutive
integers.

:::{prf:corollary} Dichotomy for internal maps
:label: cor-subcube-dichotomy

Let $M\subseteq\mathbb{N}$ be infinite, and let $V\colon[M]^\omega\to[M]^\omega$ be a Borel map that commutes with the shift, with
$V(x)\subseteq x$ for all $x$. Then there is an infinite set $L\subseteq M$ such that exactly one of the following two statements holds.

1. There is $j\in\mathbb{N}$ with $V(x)=S^j(x)$ for all $x\in[L]^\omega$, and the restrictions of $E_0(E_0,V)$ and $E_t(E_0,V)$ to
   $[L]^\omega$ are both equal to $E_0$.
1. For every infinite $L'\subseteq L$, neither the restriction of $E_0(E_0,V)$ to $[L']^\omega$ nor that of $E_t(E_0,V)$ is hypersmooth.
:::

:::{prf:proof}
Let $N$, $j$, and $W$ be as in {prf:ref}`lem-shift-commuting-thinning`, and let $L=N$. By {prf:ref}`prop-internal-shift-commuting-maps`(4),
$V$ maps $[L]^\omega$ into itself. In case (1) of the lemma $V=S^j$ on $[L]^\omega$. Then $V^n(x)=S^{jn}(x)\mathrel{E_0}x$ for all
$x\in[L]^\omega$ and $n\in\mathbb{N}$. So $V^n(x)\mathrel{E_0}V^m(y)$ if and only if $x\mathrel{E_0}y$, and both restrictions are equal to
$E_0$. In case (2) of the lemma $x\setminus V(x)$ is infinite for all $x\in[L]^\omega$, and statement (2) is
{prf:ref}`thm-shift-commuting-maps` for the restriction of $V$ to $[L]^\omega$. The two statements exclude each other for the same $L$,
because $E_0$ on $[L]^\omega$ is hypersmooth ({prf:ref}`prop-shift-and-eventual-equality`(3)).
:::

(sec-shift-commuting-maps-on-small-sets)=
## Hypersmoothness on small sets

By {prf:ref}`thm-shift-commuting-maps`, the extensions of $E_0$ by the maps considered there are not hypersmooth on any cube. The next
result shows that in the case of equal iterates no probability measure is a witness for this, and no $\sigma$-compact set if the map is
continuous. It holds for maps that commute with the shift, internal or not.

:::{prf:proposition} Hypersmoothness almost everywhere and on $\sigma$-compact sets
:label: prop-shift-commuting-conull

Let $M\subseteq\mathbb{N}$ be infinite, and let $V\colon[M]^\omega\to[M]^\omega$ be a Borel map that commutes with the shift.

1. For every Borel probability measure $\mu$ on $[M]^\omega$ there is a Borel set $Z\subseteq[M]^\omega$ with $\mu(Z)=1$ that is a union of
   classes of $E_t(E_0,V)$, such that the restriction of $E_0(E_0,V)$ to $Z$ is hypersmooth.
1. If $V$ is continuous and $K\subseteq[M]^\omega$ is $\sigma$-compact, that is, a union of countably many compact sets, then the
   restriction of $E_0(E_0,V)$ to $K$ is hypersmooth.
:::

:::{prf:proof}
*Sets that are given by a sequence of bounds.* For a sequence $b=(b_r)$ in $\mathbb{N}$ let $Z_b$ be the set of all $x\in[M]^\omega$ with
the following property: for all $c\in\mathbb{Z}$ and $d\in\mathbb{N}$ one has $V^{r+c}(x)_d\leq b_r$ for all sufficiently large $r$. Here
only numbers $r$ with $r+c\geq0$ are considered. The set $Z_b$ is Borel, because $x\mapsto V^n(x)_d$ is a Borel function for all $n$ and
$d$.

*$Z_b$ is a union of classes of $E_t(E_0,V)$.* Let $x\in Z_b$ and $x\mathrel{E_t(E_0,V)}y$. By
{prf:ref}`prop-shift-and-eventual-equality`(4) there are $a,a',m,m'\in\mathbb{N}$ with $S^a(V^{m+k}(x))=S^{a'}(V^{m'+k}(y))$ for all
$k\in\mathbb{N}$. Let $c\in\mathbb{Z}$, $d\in\mathbb{N}$, and $d'=d+a'$. For $r\geq m'-c$ we get, with $k=r+c-m'$,

$$
V^{r+c}(y)_d\leq V^{r+c}(y)_{d'}=S^{a'}(V^{m'+k}(y))_d=S^a(V^{m+k}(x))_d
$$

and $S^a(V^{m+k}(x))_d=V^{r+c+m-m'}(x)_{d+a}$. Since $x\in Z_b$, this number is at most $b_r$ for all large $r$. So $y\in Z_b$.

*The restriction of $E_0(E_0,V)$ to $Z_b$ is hypersmooth.* Let

$$
\theta\colon Z_b\to(2^{\mathbb{N}})^{\mathbb{N}},\qquad\theta(x)_r=\{n\in V^r(x):n>b_r\}.
$$

This map is Borel. We show that it is a reduction to $E_1$. If $\theta(x)_r=\theta(y)_r$ for some $r$, then $V^r(x)\mathrel{E_0}V^r(y)$, and
so $x\mathrel{E_0(E_0,V)}y$. Conversely, let $x,y\in Z_b$ be related. There are $a,a',m\in\mathbb{N}$ with $S^a(V^r(x))=S^{a'}(V^r(y))$ for
all $r\geq m$. For all large $r$ we have $V^r(x)_a\leq b_r$ and $V^r(y)_{a'}\leq b_r$. Then all elements of $V^r(x)$ that are greater than
$b_r$ belong to $S^a(V^r(x))$, and all elements of $V^r(y)$ that are greater than $b_r$ belong to $S^{a'}(V^r(y))$. So
$\theta(x)_r=\theta(y)_r$ for all large $r$. By {prf:ref}`prop-hypersmooth-closure`(3) the restriction is hypersmooth.

*The choice of the bounds.* For $r\in\mathbb{N}$ let $f_r(x)=\max\{V^n(x)_r:0\leq n\leq2r\}$. If $f_r(x)\leq b_r$ for all large $r$, then
$x\in Z_b$. For let $c\in\mathbb{Z}$ and $d\in\mathbb{N}$. If $r\geq|c|$ and $r\geq d$, then $0\leq r+c\leq2r$, and $V^{r+c}(x)_d\leq
V^{r+c}(x)_r\leq f_r(x)$.

(1) The functions $f_r\colon[M]^\omega\to\mathbb{N}$ are Borel. For fixed $r$ the sets $\{x:f_r(x)>b\}$ decrease to the empty set as
$b\to\infty$. By {prf:ref}`prop-measure-properties`(5) there is $b_r\in\mathbb{N}$ with $\mu(\{x:f_r(x)>b_r\})\leq2^{-r}$. By
{prf:ref}`thm-borel-cantelli`(1), for almost all $x$ one has $f_r(x)\leq b_r$ for all large $r$. So $\mu(Z_b)=1$, and $Z=Z_b$ has the
required properties.

(2) Let $K=\bigcup_jK_j$ with compact sets $K_j$. The functions $f_r$ are continuous. So $f_r(K_0\cup\dots\cup K_r)$ is a compact subset of
the discrete space $\mathbb{N}$ ({prf:ref}`prop-compact-sets`), and hence finite. Let $b_r$ be an upper bound of it. If $x\in K_j$, then
$f_r(x)\leq b_r$ for all $r\geq j$. So $K\subseteq Z_b$. Compact subsets of the metrizable space $[M]^\omega$ are closed
({prf:ref}`thm-compact-sets-hausdorff`), so $K$ is Borel, and the restriction of $E_0(E_0,V)$ to $K$ is hypersmooth by
{prf:ref}`prop-hypersmooth-closure`(2).
:::

For the map of {prf:ref}`thm-union-not-hypersmooth` and the fair measure on Cantor space compare {prf:ref}`prop-union-conull-hypersmooth`.

% history

The questions behind this page are older than its results. Dougherty, Jackson, and Kechris asked
in 1994 whether the extension of a hypersmooth relation by a Borel endomorphism at unequal
iterates is hypersmooth (Section 8, pp. 214–215 of {cite}`DJK1994`), and Kechris and Louveau asked
in 1997 whether the union of an increasing sequence of hypersmooth relations is hypersmooth
(Problem 1.2, p. 219 of {cite}`KechrisLouveau1997`). Kechris's book states the first question for
both extensions (Problem 7.39, p. 72 of {cite}`Kechris2024`). The main tool of this page, the
theorem on Borel colourings of the infinite sets of natural numbers, was proved by Galvin and
Prikry in 1973 (Theorem 2, p. 195 of {cite}`GalvinPrikry1973`). It implies that the graph that
joins each strictly increasing sequence of natural numbers to its shift has no Borel colouring
with finitely many colours. Kechris, Solecki, and Todorcevic prove this in their paper of 1999.
They write that it seems to be a folklore result, and that the earliest explicit proof that they
found is in a paper of Nešetřil and Rödl of 1985 (Example 3.2, p. 10 of
{cite}`KechrisSoleckiTodorcevic1999`). That paper does not mention Borel colourings. It joins the
sets $\{y_0<y_1<\cdots\}$ and $\{y_1<y_2<\cdots\}$ of ordinals below a cardinal $\kappa$, and
notes that this graph has no cycles, so that two colours suffice by the axiom of choice. If every
colouring of these sets with two colours had an infinite homogeneous set, more colours would be
necessary. This shows that Ramsey's theorem does not extend to the partitions of infinite subsets
(Theorem 1, p. 339 of {cite}`NesetrilRodl1985`).

Maps that commute with the shift were studied before, under the name of shift-invariant maps. Di
Prisco and Todorcevic studied the continuous ones in 2006. They proved that such a map is given by a
function of finite initial segments, and brought this function to a canonical form on the infinite
subsets of some infinite set (Proposition 3, p. 1865, and p. 1867 of
{cite}`DiPriscoTodorcevic2006`). They used this to answer a question of Kechris, Solecki, and
Todorcevic: on some Borel set of infinite sets that is closed under the shift, the graph of the
shift has no Borel colouring with finitely many colours, although the set does not contain all
infinite subsets of any infinite set (Section 4, p. 1869 of {cite}`DiPriscoTodorcevic2006`). In the
slides of a talk of 2025, Vidnyánszky states the first result for the Borel homomorphisms of the
graph of the shift into itself, on the infinite subsets of some infinite set (p. 34 of
{cite}`Vidnyanszky2025`). Todorcevic and Vidnyánszky used such maps in 2021 to pass from Borel sets
to closed sets without a change of the Borel chromatic number (Theorem 1.4, p. 228 of
{cite}`TodorcevicVidnyanszky2021`).

The answers date from December 2026, and they are contained in preprints that have not been
refereed. Wang found two commuting maps, on a space of arrays made from infinite sets of natural
numbers, that generate a relation which is not hypersmooth (Theorem 1.1 of {cite}`Wang2026`).
Independently, Bursics, Imolay-Kocsis, Lyons, and Vidnyánszky introduced the map $A$ (Examples 3.3
and 8.1, pp. 6 and 19 of {cite}`BursicsImolayKocsisLyonsVidnyanszky2026`) and considered families
of commuting internal Borel maps of the space of infinite sets (Sections 5 and 8 of
{cite}`BursicsImolayKocsisLyonsVidnyanszky2026`). They show that $A$ and the shift commute freely,
in the sense of {prf:ref}`prop-internal-shift-commuting-maps`(5), and they state, without a proof,
the form of all internal maps that commute freely with the shift (Proposition 8.2 and Example 8.3,
p. 19 of {cite}`BursicsImolayKocsisLyonsVidnyanszky2026`). By a theorem of theirs, two freely
commuting internal Borel maps generate a relation that is not hypersmooth (Corollary 5.6, p. 14 of
{cite}`BursicsImolayKocsisLyonsVidnyanszky2026`). If one of the two maps is the shift, this is the
part of {prf:ref}`thm-shift-commuting-maps`(1) that concerns unequal iterates. The proofs in both
preprints use the Galvin–Prikry theorem, and those of Bursics, Imolay-Kocsis, Lyons, and
Vidnyánszky also use a cohomology theory for Borel equivalence relations.

The results of this page on equal iterates are due to Lupini, in a preprint of 25 December 2026
that has not been refereed {cite:p}`LupiniHypersmooth2026`. It contains the case of the map $A$
({prf:ref}`cor-successor-jump-extensions`) (Theorem 1.4 of {cite}`LupiniHypersmooth2026`),
{prf:ref}`thm-shift-commuting-maps` (Theorem 1.5 of {cite}`LupiniHypersmooth2026`),
{prf:ref}`prop-shift-commuting-conull` (Proposition 1.6 of {cite}`LupiniHypersmooth2026`), and
{prf:ref}`cor-subcube-dichotomy` (Corollary 7.1 of {cite}`LupiniHypersmooth2026`), together with
the lemmas on right inverses, on marks, on the normal form, and on greatest elements (Lemmas 6.1
to 6.4 of {cite}`LupiniHypersmooth2026`). The passage from a hypersmooth relation to sequences of
parity bits is Wang's (Lemma 2.1, p. 5 of {cite}`Wang2026`); compare
{prf:ref}`lem-parity-potentials`.

The preprint proves its theorem first for the map $A$ and then for general maps. The page has one
proof for all of them. Two statements go a little beyond the preprint, with its arguments: the
preprint shows that the map $A$ has fibres with the cardinality of the continuum, which is proved
for all maps of {prf:ref}`thm-shift-commuting-maps` in {prf:ref}`lem-jump-sections`; and in the
first case of {prf:ref}`cor-subcube-dichotomy` it states that both extensions are equal to $E_0$,
but not that the map is an iterate of the shift on some cube. The same preprint contains another
example of an increasing union of hypersmooth relations that is not hypersmooth, on Cantor space
with a map that preserves the fair measure; compare
[](#sec-increasing-unions-of-hypersmooth-equivalence-relations).