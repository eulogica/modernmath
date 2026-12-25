(sec-automata)=
# Automata, regular languages, and context-free grammars

A formal language is a set of finite sequences of letters. A finite automaton reads a word
letter by letter, with a finite memory that does not grow with the word, and accepts or rejects
it at the end; the languages it can recognise are the regular ones. The class of regular
languages has several descriptions, which this page proves equivalent: by deterministic
automata, by automata that may choose between several moves or move without reading
({prf:ref}`thm-subset-construction`), by regular expressions
({prf:ref}`thm-kleene-regular-languages`), and by the finiteness of a set of left quotients, the
Myhill–Nerode theorem ({prf:ref}`thm-myhill-nerode`). The page begins with words, languages,
and the Kleene star ({prf:ref}`def-formal-language`, {prf:ref}`prop-language-operations`, and
{prf:ref}`thm-arden-lemma`). It then treats deterministic automata and their runs
({prf:ref}`def-finite-automaton` and {prf:ref}`prop-automaton-runs`), the pumping lemma
({prf:ref}`lem-pumping` and {prf:ref}`cor-pumping-nondeterministic`), regular languages and
their closure properties ({prf:ref}`def-regular-language` and
{prf:ref}`prop-regular-language-closure`, {prf:ref}`prop-regular-reversal`, and
{prf:ref}`prop-regular-concatenation-star`), nondeterministic automata with and without
$\varepsilon$-moves ({prf:ref}`def-nondeterministic-automaton` and
{prf:ref}`def-epsilon-automaton` and {prf:ref}`prop-nondeterministic-runs`), regular expressions
and their derivatives ({prf:ref}`def-regular-expression` and
{prf:ref}`def-regular-expression-derivative` and {prf:ref}`prop-regular-expression-operations`
and {prf:ref}`prop-regular-expression-derivative`), and left quotients with the minimal
automaton ({prf:ref}`def-left-quotient` and {prf:ref}`cor-minimal-automaton`). The last part is
on context-free grammars, which generate all regular languages over a finite alphabet and, if it
has at least two letters, also languages that are not regular
({prf:ref}`def-context-free-grammar`, {prf:ref}`prop-context-free-derivations` and
{prf:ref}`prop-regular-context-free`, {prf:ref}`thm-context-free-reversal`, and
{prf:ref}`ex-equal-blocks-language`).

An *alphabet* is a set $A$, whose elements are called letters; it may be infinite,
and a statement that needs a finite alphabet says so. The power set of a set $Q$ is
$\mathcal{P}(Q)$. For a map $f\colon A\to B$ and a word $w=a_1\cdots a_n$ over $A$,
$f(w)$ is the word $f(a_1)\cdots f(a_n)$ over $B$, so that $f(uv)=f(u)f(v)$. An
automaton has a set of states that may be infinite too; it is called finite when its
set of states is finite. Elsewhere alphabets are usually assumed to be
finite, and nondeterministic automata start in a single state $q_0$.

(sec-words-languages)=
## Words and languages

:::{prf:definition} Formal language
:label: def-formal-language

Let $A$ be a set. A *word* over $A$ is a finite sequence $w=a_1a_2\cdots a_n$ of
elements of $A$; its length is $|w|=n$, and the word of length $0$ is the empty word
$\varepsilon$. The *concatenation* of $u=a_1\cdots a_n$ and $v=b_1\cdots b_m$ is
$uv=a_1\cdots a_nb_1\cdots b_m$, and the *reversal* of $w=a_1\cdots a_n$ is
$w^{R}=a_n\cdots a_1$. The set of all words over $A$ is $A^*$, and a *language*
over $A$ is a subset of $A^*$. For languages $K$
and $L$ over $A$ put
$$
KL=\{uv:u\in K,\ v\in L\},\qquad L^0=\{\varepsilon\},\qquad L^{n+1}=L^nL,\qquad
L^R=\{w^R:w\in L\},
$$
and let the *Kleene star* $L^*$ of $L$ be the set of all words $w_1w_2\cdots w_n$
with $n\geq0$ and $w_1,\dots,w_n\in L$; for $n=0$ this word is $\varepsilon$. For a map
$f\colon A\to B$, $f[L]=\{f(w):w\in L\}$ is the image of $L$, a language over $B$.
:::

:::{prf:proposition}
:label: prop-language-operations

Let $A$ and $B$ be sets, $f\colon A\to B$ a map, $K$, $L$, and $M$ languages over $A$,
and $(L_i)_{i\in I}$ a family of languages over $A$.

1. $(KL)M=K(LM)$, $\{\varepsilon\}L=L=L\{\varepsilon\}$, and
   $\emptyset L=\emptyset=L\emptyset$.
1. $K\bigcup_iL_i=\bigcup_iKL_i$ and $\bigl(\bigcup_iL_i\bigr)K=\bigcup_iL_iK$. If
   $L\subseteq M$, then $KL\subseteq KM$ and $LK\subseteq MK$.
1. $L^n$ is the set of the words $w_1\cdots w_n$ with $w_1,\dots,w_n\in L$, and
   $L^*=\bigcup_{n\in\mathbb{N}}L^n$. Every word of $L^*$ is a product $w_1\cdots w_n$,
   $n\geq0$, of words of $L$ different from $\varepsilon$.
1. $LL^*=L^*L$ and $L^*=\{\varepsilon\}\cup LL^*=\{\varepsilon\}\cup L^*L$.
1. If $KM\subseteq M$, then $K^*M\subseteq M$. If $MK\subseteq M$, then
   $MK^*\subseteq M$.
1. $f[KL]=f[K]f[L]$, $f[K\cup L]=f[K]\cup f[L]$, and $f[L^*]=f[L]^*$.
1. $(L^R)^R=L$, $(KL)^R=L^RK^R$, $\bigl(\bigcup_iL_i\bigr)^R=\bigcup_iL_i^R$,
   $\bigl(\bigcap_iL_i\bigr)^R=\bigcap_iL_i^R$ for $I\neq\emptyset$, and
   $(L^*)^R=(L^R)^*$.
:::

:::{prf:proof}
(1) and (2) Concatenation of words is associative with neutral element $\varepsilon$,
and a word $uv$ with $u\in K$ and $v\in\bigcup_iL_i$ is the same as a word $uv$ with
$u\in K$ and $v\in L_i$ for some $i$. The inclusions are immediate from the definition
of the product.
(3) The first assertion follows by induction on $n$, since $L^{n+1}=L^nL$, and the
second from the first. In a product $w_1\cdots w_n$ the factors equal to $\varepsilon$
can be left out without changing the word.
(4) By (3), $LL^n$ and $L^nL$ are both the set of products of $n+1$ words of $L$, so
both equal $L^{n+1}$. By (2) and (3), $LL^*=\bigcup_nL^{n+1}=L^*L$, and the union of
this set with $L^0=\{\varepsilon\}$ is $L^*$.
(5) Let $KM\subseteq M$. Then $K^nM\subseteq M$ for every $n$ by induction: $K^0M=M$,
and $K^{n+1}M=K^n(KM)\subseteq K^nM\subseteq M$. Hence
$K^*M=\bigcup_nK^nM\subseteq M$. If $MK\subseteq M$, then $MK^0=M$ and
$MK^{n+1}=(MK^n)K\subseteq MK\subseteq M$ by induction, so
$MK^*=\bigcup_nMK^n\subseteq M$.
(6) The first two equalities hold because $f(uv)=f(u)f(v)$ and because images commute
with unions. By the same rule, $f(w_1\cdots w_n)=f(w_1)\cdots f(w_n)$ and
$f(\varepsilon)=\varepsilon$, so $f[L^*]$ consists of the products of finitely many
words of $f[L]$.
(7) The map $w\mapsto w^R$ is a bijection of $A^*$ onto itself that is its own inverse,
which gives the equalities for $(L^R)^R$, unions, and intersections. As $(uv)^R=v^Ru^R$,
also $(KL)^R=L^RK^R$. Finally $(w_1\cdots w_n)^R=w_n^R\cdots w_1^R$, so the reversals
of the products of finitely many words of $L$ are the products of finitely many words
of $L^R$.
:::

The next theorem solves linear equations between languages.

:::{prf:theorem} Arden's lemma
:label: thm-arden-lemma

Let $K$, $L$, and $M$ be languages over a set $A$, with $\varepsilon\notin K$. Then
$L=KL\cup M$ if and only if $L=K^*M$.
:::

:::{prf:proof}
The language $L=K^*M$ is a solution, because
$K^*M=(\{\varepsilon\}\cup KK^*)M=M\cup K(K^*M)$ by
{prf:ref}`prop-language-operations`(1), (2), and (4).

Conversely, let $L=KL\cup M$. As $KL\subseteq L$,
{prf:ref}`prop-language-operations`(5) gives $K^*L\subseteq L$, and as
$M\subseteq L$, also $K^*M\subseteq K^*L\subseteq L$. For the other inclusion, we show
by induction on $|w|$ that every $w\in L$ lies in $K^*M$. If $w\in M$, then
$w=\varepsilon w\in K^*M$. Otherwise $w\in KL$, so $w=uv$ with $u\in K$ and $v\in L$.
Since $\varepsilon\notin K$, $u\neq\varepsilon$ and $|v|<|w|$, so $v\in K^*M$ by the
induction hypothesis, and $w\in KK^*M\subseteq K^*M$.
:::

(sec-deterministic-automata)=
## Deterministic automata

:::{prf:definition} Deterministic automaton
:label: def-finite-automaton

Let $A$ be a set. A *deterministic automaton* over $A$ is a quadruple
$M=(Q,\delta,q_0,F)$, where $Q$ is a set, whose elements are called states,
$\delta\colon Q\times A\to Q$ is a map, the transition function, $q_0\in Q$ is the
initial state, and $F\subseteq Q$ is the set of accepting states. It is a
*deterministic finite automaton* if $Q$ is finite. The transition function is
extended to words by $\delta(q,\varepsilon)=q$ and $\delta(q,aw)=\delta(\delta(q,a),w)$
for $q\in Q$, $a\in A$, and $w\in A^*$. For $q\in Q$ put
$L_q(M)=\{w\in A^*:\delta(q,w)\in F\}$. The language *accepted* by $M$ is
$L(M)=L_{q_0}(M)$.
:::

:::{prf:proposition}
:label: prop-automaton-runs

Let $M=(Q,\delta,q_0,F)$ be a deterministic automaton over a set $A$ and $q\in Q$.

1. $\delta(q,uv)=\delta(\delta(q,u),v)$ for all $u,v\in A^*$.
1. If $w\in A^*$ and $\delta(q,w)=q$, then $\delta(q,w^n)=q$ for every
   $n\in\mathbb{N}$, where $w^n$ is the product of $n$ copies of $w$.
1. If $Q$ is finite and $w\in A^*$ has length $|w|\geq|Q|$, there are words $x,y,z$,
   and a state $p$ such that $w=xyz$, $|xy|\leq|Q|$, $y\neq\varepsilon$,
   $\delta(q,x)=p$, $\delta(p,y)=p$, and $\delta(p,z)=\delta(q,w)$.
:::

:::{prf:proof}
(1) Induction on $|u|$. For $u=\varepsilon$ both sides are $\delta(q,v)$. For $u=au'$,
the induction hypothesis for the state $\delta(q,a)$ gives
$\delta(q,au'v)=\delta(\delta(q,a),u'v)=\delta(\delta(\delta(q,a),u'),v)
=\delta(\delta(q,au'),v)$.
(2) Induction on $n$: $\delta(q,w^0)=q$, and
$\delta(q,w^{n+1})=\delta(\delta(q,w),w^n)=\delta(q,w^n)=q$ by (1).
(3) Let $w=a_1\cdots a_m$ and $N=|Q|\leq m$. Among the $N+1$ states
$p_i=\delta(q,a_1\cdots a_i)$, $0\leq i\leq N$, two are equal, say $p_i=p_j=p$ with
$0\leq i<j\leq N$. Put $x=a_1\cdots a_i$, $y=a_{i+1}\cdots a_j$, and
$z=a_{j+1}\cdots a_m$. Then $|xy|=j\leq N$ and $y\neq\varepsilon$. By (1),
$\delta(q,x)=p$, $\delta(p,y)=\delta(q,xy)=p$, and
$\delta(p,z)=\delta(q,xyz)=\delta(q,w)$.
:::

:::{prf:lemma} Pumping lemma
:label: lem-pumping

Let $M$ be a deterministic finite automaton over a set $A$ with $N$ states, and let
$w\in L(M)$ with $|w|\geq N$. There are words $x,y,z\in A^*$ with $w=xyz$, $|xy|\leq N$,
and $y\neq\varepsilon$ such that $xy^nz\in L(M)$ for every $n\in\mathbb{N}$.
:::

:::{prf:proof}
Let $M=(Q,\delta,q_0,F)$, and let $x,y,z$ and $p$ be as in
{prf:ref}`prop-automaton-runs`(3) for $q=q_0$. For every $n$, by
{prf:ref}`prop-automaton-runs`(1) and (2),
$$
\delta(q_0,xy^nz)=\delta(\delta(\delta(q_0,x),y^n),z)=\delta(\delta(p,y^n),z)=
\delta(p,z)=\delta(q_0,w)\in F,
$$
so $xy^nz\in L(M)$.
:::

There is also a weaker form of the lemma, which says only that
an infinite regular language contains all words $xy^nz$, $n\geq1$, for some words
$x,y,z$ with $y\neq\varepsilon$.

:::{prf:definition} Regular language
:label: def-regular-language

A language $L$ over a set $A$ is *regular* if $L=L(M)$ for some deterministic
finite automaton $M$ over $A$.
:::

:::{prf:proposition}
:label: prop-regular-language-closure

Let $A$ and $B$ be sets, $f\colon B\to A$ a map, and $K$ and $L$ languages over $A$.

1. $L$ is regular if and only if its complement $A^*\setminus L$ is regular.
1. If $K$ and $L$ are regular, then $K\cup L$ and $K\cap L$ are regular.
1. If $L$ is regular, then $\{w\in B^*:f(w)\in L\}$ is a regular language over $B$.
:::

:::{prf:proof}
(1) If $L=L(M)$ with $M=(Q,\delta,q_0,F)$ and $Q$ finite, then
$(Q,\delta,q_0,Q\setminus F)$ accepts $A^*\setminus L$. The converse is the same
statement for $A^*\setminus L$ in place of $L$.
(2) Let $M_i=(Q_i,\delta_i,q_i,F_i)$, $i\in\{1,2\}$, be deterministic finite automata
with $K=L(M_1)$ and $L=L(M_2)$. On the finite set $Q_1\times Q_2$ put
$\delta((p,q),a)=(\delta_1(p,a),\delta_2(q,a))$. By induction on $|w|$,
$\delta((p,q),w)=(\delta_1(p,w),\delta_2(q,w))$ for every word $w$. So the
deterministic automaton $(Q_1\times Q_2,\delta,(q_1,q_2),F)$ accepts $K\cup L$ when
$F=\{(p,q):p\in F_1\text{ or }q\in F_2\}$, and $K\cap L$ when $F=F_1\times F_2$.
(3) Let $L=L(M)$ with $M=(Q,\delta,q_0,F)$ and $Q$ finite, and put
$\delta'(q,b)=\delta(q,f(b))$ for $q\in Q$ and $b\in B$. By induction on $|w|$,
$\delta'(q,w)=\delta(q,f(w))$ for $w\in B^*$, so the automaton $(Q,\delta',q_0,F)$ over
$B$ accepts $\{w\in B^*:f(w)\in L\}$.
:::

(sec-nondeterministic-automata)=
## Nondeterministic automata

:::{prf:definition} Nondeterministic automaton
:label: def-nondeterministic-automaton

Let $A$ be a set. A *nondeterministic automaton* over $A$ is a quadruple
$N=(Q,\Delta,I,F)$, where $Q$ is a set of states, $\Delta\subseteq Q\times A\times Q$ is
the set of transitions, $I\subseteq Q$ is the set of initial states, and $F\subseteq Q$
the set of accepting states; it is finite if $Q$ is finite. A *run* of $N$ on the
word $a_1\cdots a_n$ from $p$ to $q$ is a sequence $(q_0,q_1,\dots,q_n)$ of states with
$q_0=p$, $q_n=q$, and $(q_{i-1},a_i,q_i)\in\Delta$ for $1\leq i\leq n$. For
$S\subseteq Q$ and $w\in A^*$, $\Delta(S,w)$ is the set of the states $q$ for which
there is a run of $N$ on $w$ from some element of $S$ to $q$. The language accepted by
$N$ is $L(N)=\{w\in A^*:\Delta(I,w)\cap F\neq\emptyset\}$: a word is accepted if there
is a run on it from an initial state to an accepting state.
:::

:::{prf:definition} Automaton with $\varepsilon$-moves
:label: def-epsilon-automaton

Let $A$ be a set. A *nondeterministic automaton with $\varepsilon$-moves* over $A$
is a quadruple $N=(Q,\Delta,I,F)$ as in
{prf:ref}`def-nondeterministic-automaton`, except that
$\Delta\subseteq Q\times(A\cup\{\varepsilon\})\times Q$. A *run* of $N$ from $p$ to
$q$ is a sequence $(q_0,x_1,q_1,\dots,x_n,q_n)$, $n\geq0$, with $q_0=p$, $q_n=q$, and
$(q_{i-1},x_i,q_i)\in\Delta$ for $1\leq i\leq n$. Its *label* is the word
$x_1x_2\cdots x_n\in A^*$, in which the moves with $x_i=\varepsilon$ leave no trace. For
$S\subseteq Q$ and $w\in A^*$, $\Delta(S,w)$ is the set of the states $q$ for which
there is a run with label $w$ from an element of $S$ to $q$. The
*$\varepsilon$-closure* of $S$ is $E(S)=\Delta(S,\varepsilon)$, and the language
accepted by $N$ is $L(N)=\{w\in A^*:\Delta(I,w)\cap F\neq\emptyset\}$.
:::

:::{prf:proposition}
:label: prop-nondeterministic-runs

1. Let $N=(Q,\Delta,I,F)$ be a nondeterministic automaton over a set $A$. For
   $S\subseteq Q$, a family $(S_i)_i$ of subsets of $Q$, $a\in A$, and $u,v,w\in A^*$,
   $$
   \begin{aligned}
   \Delta(S,\varepsilon)&=S,&\qquad
   \Delta(S,a)&=\{q:(p,a,q)\in\Delta\text{ for some }p\in S\},\\
   \Delta(S,uv)&=\Delta(\Delta(S,u),v),&\qquad
   \Delta\Bigl(\bigcup_iS_i,w\Bigr)&=\bigcup_i\Delta(S_i,w).
   \end{aligned}
   $$
1. Let $N=(Q,\Delta,I,F)$ be a nondeterministic automaton with $\varepsilon$-moves
   over a set $A$. For $S\subseteq Q$, $E(S)$ is the smallest set $T\subseteq Q$ such
   that $S\subseteq T$ and such that $q\in T$ whenever $p\in T$ and
   $(p,\varepsilon,q)\in\Delta$. For $w\in A^*$ and $a\in A$,
   $$
   \Delta(S,wa)=E(\{q:(p,a,q)\in\Delta\text{ for some }p\in\Delta(S,w)\}).
   $$
:::

:::{prf:proof}
(1) The only runs on $\varepsilon$ are the sequences $(q_0)$, and the runs on $a$ are
the pairs $(p,q)$ with $(p,a,q)\in\Delta$. A run on $uv$ is cut at its state with index
$|u|$ into a run on $u$ and a run on $v$ that starts where the first ends, and two such
runs can be joined. The last equality holds because a run starts in $\bigcup_iS_i$ if
and only if it starts in some $S_i$.
(2) The set $E(S)$ contains $S$, by the runs $(q_0)$ without moves, and it is closed
under $\varepsilon$-moves, as a run can be prolonged by a move. If $T$ contains $S$ and
is closed under $\varepsilon$-moves, then all states of a run with label $\varepsilon$
that starts in $S$ lie in $T$, by induction along the run; so $E(S)\subseteq T$. For the
last equality, let $(q_0,x_1,q_1,\dots,x_n,q_n)$ be a run with label $wa$ and let $x_i$
be the last of $x_1,\dots,x_n$ that is not $\varepsilon$. Then $x_i=a$, the part of the
run up to $q_{i-1}$ has label $w$, and the part from $q_i$ on has label $\varepsilon$.
Conversely, a run with label $w$ from $S$ to $p$, a transition $(p,a,q)$, and a run with
label $\varepsilon$ that starts at $q$ can be joined to a run with label $wa$.
:::

:::{prf:theorem} Subset construction
:label: thm-subset-construction

Let $A$ be a set.

1. Let $N=(Q,\Delta,I,F)$ be a nondeterministic automaton over $A$. The deterministic
   automaton $(\mathcal{P}(Q),\delta,I,\{S\subseteq Q:S\cap F\neq\emptyset\})$ with
   $\delta(S,a)=\Delta(S,a)$ accepts $L(N)$.
1. Let $N=(Q,\Delta,I,F)$ be a nondeterministic automaton with $\varepsilon$-moves
   over $A$, and let $\Delta'$ be the set of the triples $(p,a,q)\in Q\times A\times Q$
   with $q\in E(\{q':(p,a,q')\in\Delta\})$. The nondeterministic automaton
   $(Q,\Delta',E(I),F)$ accepts $L(N)$.
1. Let $M=(Q,\delta,q_0,F)$ be a deterministic automaton over $A$ and let $\Delta$ be
   the set of the triples $(q,a,\delta(q,a))$ with $q\in Q$ and $a\in A$. The
   nondeterministic automaton $(Q,\Delta,\{q_0\},F)$ accepts $L(M)$. A nondeterministic
   automaton over $A$ is also one with $\varepsilon$-moves, without any transition
   $(p,\varepsilon,q)$, and it accepts the same language in both senses.
1. For a language $L$ over $A$ the following are equivalent: $L$ is regular; $L$ is
   accepted by a finite nondeterministic automaton; $L$ is accepted by a finite
   nondeterministic automaton with $\varepsilon$-moves.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-nondeterministic-runs`(1), $\Delta(S,\varepsilon)=S$ and
$\Delta(S,aw)=\Delta(\Delta(S,a),w)=\Delta(\delta(S,a),w)$, the recursion that defines
the extension of $\delta$ to words. Hence $\delta(S,w)=\Delta(S,w)$ for every word $w$,
by induction on $|w|$. So the deterministic automaton accepts $w$ if and only if
$\Delta(I,w)\cap F\neq\emptyset$, that is, $w\in L(N)$.

(2) We show $\Delta'(E(I),w)=\Delta(I,w)$ by induction on $|w|$. For $w=\varepsilon$
both sides are $E(I)$. Since $E(S)$ is the set of the states reached from elements of
$S$ by runs with label $\varepsilon$, $E$ commutes with unions, so that for every
$S\subseteq Q$
$$
\Delta'(S,a)=\bigcup_{p\in S}E(\{q:(p,a,q)\in\Delta\})=
E(\{q:(p,a,q)\in\Delta\text{ for some }p\in S\}).
$$
Let $S=\Delta(I,w)=\Delta'(E(I),w)$. By
{prf:ref}`prop-nondeterministic-runs`(1) for $\Delta'$ and by
{prf:ref}`prop-nondeterministic-runs`(2) for $\Delta$,
$\Delta'(E(I),wa)=\Delta'(S,a)=\Delta(I,wa)$. Both automata have the same accepting
states, so they accept the same words.

(3) There is exactly one run of $(Q,\Delta,\{q_0\},F)$ on a word $w=a_1\cdots a_n$ from
$q_0$: its states are $\delta(q_0,a_1\cdots a_i)$, $0\leq i\leq n$, by
{prf:ref}`prop-automaton-runs`(1), and it ends in $\delta(q_0,w)$. So this
automaton accepts $w$ if and only if $\delta(q_0,w)\in F$. Without transitions
$(p,\varepsilon,q)$, a run with label $w$ in the sense of
{prf:ref}`def-epsilon-automaton` is the same as a run on $w$ in the sense of
{prf:ref}`def-nondeterministic-automaton`.

(4) By (3) a regular language is accepted by a finite nondeterministic automaton, and
this is an automaton with $\varepsilon$-moves. The construction of (2) keeps the set of
states, and that of (1) replaces a finite set $Q$ by the finite set $\mathcal{P}(Q)$, so
a language accepted by a finite nondeterministic automaton with $\varepsilon$-moves is
regular.
:::

:::{prf:corollary}
:label: cor-pumping-nondeterministic

Let $N$ be a nondeterministic automaton with $\varepsilon$-moves over a set $A$, with a
finite set $Q$ of states, and let $w\in L(N)$ with $|w|\geq|Q|$. There are words
$x,y,z\in A^*$ with $w=xyz$, $|xy|\leq|Q|$, and $y\neq\varepsilon$ such that
$xy^nz\in L(N)$ for every $n\in\mathbb{N}$.
:::

:::{prf:proof}
By {prf:ref}`thm-subset-construction`(2) there is a nondeterministic automaton $N'$
without $\varepsilon$-moves, with the same set $Q$ of states, that accepts $L(N)$. Let
$w=a_1\cdots a_m$ and let $(q_0,\dots,q_m)$ be a run of $N'$ on $w$ from an initial
state to an accepting state. Since $m\geq|Q|$, two of the $|Q|+1$ states
$q_0,\dots,q_{|Q|}$ are equal, say $q_i=q_j$ with $0\leq i<j\leq|Q|$. Put
$x=a_1\cdots a_i$, $y=a_{i+1}\cdots a_j$, and $z=a_{j+1}\cdots a_m$. The part
$(q_i,\dots,q_j)$ is a run on $y$ from $q_i$ to itself, and it can be left out or
repeated: for every $n\geq0$ there is a run of $N'$ on $xy^nz$ from $q_0$ to $q_m$.
:::

:::{prf:proposition}
:label: prop-regular-reversal

Let $A$ be a set.

1. If $N=(Q,\Delta,I,F)$ is a nondeterministic automaton over $A$, then the
   nondeterministic automaton $N^R=(Q,\{(q,a,p):(p,a,q)\in\Delta\},F,I)$ accepts
   $L(N)^R$.
1. A language $L$ over $A$ is regular if and only if $L^R$ is regular.
:::

:::{prf:proof}
(1) A sequence $(q_0,\dots,q_n)$ is a run of $N$ on $w$ from an element of $I$ to an
element of $F$ if and only if $(q_n,\dots,q_0)$ is a run of $N^R$ on $w^R$ from an
element of $F$ to an element of $I$. So $w\in L(N)$ if and only if $w^R\in L(N^R)$.
(2) If $L$ is regular, it is accepted by a finite nondeterministic automaton $N$, by
{prf:ref}`thm-subset-construction`(4), and $L^R=L(N^R)$ is regular by the same
theorem. The converse follows, as $(L^R)^R=L$.
:::

:::{prf:proposition}
:label: prop-regular-concatenation-star

Let $A$ and $B$ be sets, $f\colon A\to B$ a map, and $K$ and $L$ regular languages over
$A$.

1. The languages $KL$ and $L^*$ are regular.
1. Every finite language over $A$ is regular.
1. $f[L]$ is a regular language over $B$.
:::

:::{prf:proof}
By {prf:ref}`thm-subset-construction`(4) it is enough to find, in each case, a finite
nondeterministic automaton, possibly with $\varepsilon$-moves, that accepts the
language.

(1) Let $N_i=(Q_i,\Delta_i,I_i,F_i)$, $i\in\{1,2\}$, be finite nondeterministic automata
that accept $K$ and $L$; renaming states, we may assume $Q_1\cap Q_2=\emptyset$. Let $N$
have the states $Q_1\cup Q_2$, the transitions
$\Delta_1\cup\Delta_2\cup\{(p,\varepsilon,q):p\in F_1,\ q\in I_2\}$, the initial states
$I_1$, and the accepting states $F_2$. No transition leads from $Q_2$ to $Q_1$, so a run
of $N$ from $I_1$ to $F_2$ uses exactly one $\varepsilon$-move $(p,\varepsilon,q)$. It
is a run of $N_1$ from $I_1$ to $p\in F_1$, followed by this move and by a run of $N_2$
from $q\in I_2$ to $F_2$, so its label lies in $KL$. Conversely, such runs of $N_1$ on
$u\in K$ and of $N_2$ on $v\in L$ can be joined to a run of $N$ with label $uv$. Hence
$L(N)=KL$.

Let $s$ be a new state, not in $Q_2$, and let $N'$ have the states $Q_2\cup\{s\}$, the
transitions
$\Delta_2\cup\{(s,\varepsilon,q):q\in I_2\}\cup\{(q,\varepsilon,s):q\in F_2\}$, and $s$
as its only initial and only accepting state. A run of $N'$ from $s$ to $s$ is cut by
its visits to $s$ into parts, each of which consists of a move from $s$ to some
$q\in I_2$, a run of $N_2$ from $q$ to some $q'\in F_2$, and the move from $q'$ to $s$.
So its label is a product of words of $L$, the empty product $\varepsilon$ when there is
no part. Conversely, every product $w_1\cdots w_n$ of words of $L$ is the label of such
a run. Hence $L(N')=L^*$.

(2) The automaton with states $\{0,1\}$, the transition $(0,a,1)$, initial state $0$, and
accepting state $1$ accepts $\{a\}$, for $a\in A$. An automaton with one state, which is
initial, and without transitions accepts $\{\varepsilon\}$ or $\emptyset$, according as
the state is accepting or not. By (1), $\{a_1\cdots a_n\}=\{a_1\}\cdots\{a_n\}$ is
regular for every word $a_1\cdots a_n$, and a finite union of regular languages is
regular by {prf:ref}`prop-regular-language-closure`(2).

(3) Let $N=(Q,\Delta,I,F)$ be a finite nondeterministic automaton that accepts $L$. Let
$N_f=(Q,\{(p,f(a),q):(p,a,q)\in\Delta\},I,F)$, a nondeterministic automaton over $B$. If
$(q_0,\dots,q_n)$ is a run of $N$ on $a_1\cdots a_n$, it is a run of $N_f$ on
$f(a_1)\cdots f(a_n)$. Conversely, if it is a run of $N_f$ on $b_1\cdots b_n$, there are
letters $a_i$ with $f(a_i)=b_i$ and $(q_{i-1},a_i,q_i)\in\Delta$, so it is a run of $N$
on a word $w$ with $f(w)=b_1\cdots b_n$. Hence $L(N_f)=f[L]$.
:::

(sec-regular-expressions)=
## Regular expressions

:::{prf:definition} Regular expression
:label: def-regular-expression

Let $A$ be a set. The *regular expressions* over $A$ are the formal expressions
built from the constants $0$ and $1$ and the letters $a\in A$ by the operations $R+S$,
$RS$, and $R^*$. The language $L(R)$ of a regular expression $R$ is defined by recursion:
$$
\begin{aligned}
L(0)&=\emptyset,&\qquad L(1)&=\{\varepsilon\},&\qquad L(a)&=\{a\},\\
L(R+S)&=L(R)\cup L(S),&\qquad L(RS)&=L(R)L(S),&\qquad L(R^*)&=L(R)^*.
\end{aligned}
$$
A word $w$ *matches* $R$ if $w\in L(R)$. Put $R^0=1$ and $R^{n+1}=R^nR$. For a
map $f\colon A\to B$, $f(R)$ is the regular expression over $B$ obtained by replacing
every letter $a$ that occurs in $R$ by $f(a)$.
:::

:::{prf:proposition}
:label: prop-regular-expression-operations

Let $R$ be a regular expression over a set $A$ and $f\colon A\to B$ a map. Then
$L(R^n)=L(R)^n$ for every $n\in\mathbb{N}$, and $L(f(R))=f[L(R)]$.
:::

:::{prf:proof}
The first equality follows by induction on $n$ from the recursions for $R^n$ and for
$L(R)^n$. The second is proved by induction on $R$. It is immediate for $0$, $1$, and
letters. If it holds for $R$ and $S$, then, by
{prf:ref}`prop-language-operations`(6),
$$
\begin{aligned}
L(f(R+S))&=f[L(R)]\cup f[L(S)]=f[L(R+S)],\\
L(f(RS))&=f[L(R)]f[L(S)]=f[L(RS)],\\
L(f(R^*))&=f[L(R)]^*=f[L(R^*)].
\end{aligned}
$$
:::

:::{prf:definition} Derivative of a regular expression
:label: def-regular-expression-derivative

Let $A$ be a set. To every regular expression $R$ over $A$ we assign a truth value
$e(R)$ by recursion: $e(1)$ and $e(R^*)$ are true, $e(0)$ and $e(a)$ are false for
$a\in A$, $e(R+S)$ is true if and only if $e(R)$ or $e(S)$ is true, and $e(RS)$ is true
if and only if both $e(R)$ and $e(S)$ are true. The *derivative* $D_aR$ of $R$ with
respect to a letter $a\in A$ is the regular expression defined by the following
recursion, where $b\in A$ is a letter different from $a$:
$$
\begin{aligned}
D_a0&=D_a1=D_ab=0,&\qquad D_aa&=1,\\
D_a(R+S)&=D_aR+D_aS,&\qquad D_a(R^*)&=(D_aR)R^*,
\end{aligned}
$$
and $D_a(RS)$ is $(D_aR)S+D_aS$ if $e(R)$ is true and $(D_aR)S$ if $e(R)$ is false.
It is also called the Brzozowski derivative.
:::

:::{prf:proposition}
:label: prop-regular-expression-derivative

Let $R$ be a regular expression over a set $A$.

1. $\varepsilon\in L(R)$ if and only if $e(R)$ is true.
1. $L(D_aR)=\{w\in A^*:aw\in L(R)\}$ for every $a\in A$.
1. A word $a_1a_2\cdots a_n$ over $A$ matches $R$ if and only if
   $e(D_{a_n}\cdots D_{a_2}D_{a_1}R)$ is true.
:::

:::{prf:proof}
(1) Induction on $R$: a star contains $\varepsilon$, a union contains $\varepsilon$ if
and only if one of its terms does, and a product $KL$ contains $\varepsilon$ if and only
if both factors do.

(2) Induction on $R$. Neither $\emptyset$ nor $\{\varepsilon\}$ contains a word $aw$,
and $aw\in\{b\}$ if and only if $b=a$ and $w=\varepsilon$. For $R+S$ the claim follows
from the claims for $R$ and $S$. For the product, $aw\in L(R)L(S)$ holds if and only if
one of the following holds: $w=uv$ with $au\in L(R)$ and $v\in L(S)$; or
$\varepsilon\in L(R)$ and $aw\in L(S)$. By the induction hypothesis the first means
$w\in L(D_aR)L(S)$, and by (1) the second means that $e(R)$ is true and $w\in L(D_aS)$.
So the claim holds for $D_a(RS)$. For the star, let $aw\in L(R)^*$. By
{prf:ref}`prop-language-operations`(3), $aw=w_1\cdots w_n$ with
$w_i\in L(R)\setminus\{\varepsilon\}$, where $n\geq1$ as $aw\neq\varepsilon$. So
$w_1=au$ for some $u$, and $w=uv$ with $v=w_2\cdots w_n\in L(R)^*$ and $u\in L(D_aR)$ by
the induction hypothesis; that is, $w\in L((D_aR)R^*)$. Conversely, if $w=uv$ with
$au\in L(R)$ and $v\in L(R)^*$, then $aw=(au)v\in L(R)^*$.

(3) By (2), $a_1a_2\cdots a_n\in L(R)$ if and only if $a_2\cdots a_n\in L(D_{a_1}R)$,
and so on, up to $\varepsilon\in L(D_{a_n}\cdots D_{a_1}R)$, which is the condition of
(3) by (1).
:::

:::{prf:theorem} Kleene's theorem
:label: thm-kleene-regular-languages

Let $A$ be a set.

1. The language $L(R)$ of every regular expression $R$ over $A$ is regular.
1. If $A$ is finite, every regular language over $A$ is the language $L(R)$ of some
   regular expression $R$ over $A$.

In particular, over a finite alphabet the regular languages are exactly the languages of
the regular expressions.
:::

:::{prf:proof}
(1) Induction on $R$: the languages $\emptyset$, $\{\varepsilon\}$, and $\{a\}$ are
regular by {prf:ref}`prop-regular-concatenation-star`(2), and the regular
languages are closed under union
({prf:ref}`prop-regular-language-closure`(2)), product, and star
({prf:ref}`prop-regular-concatenation-star`(1)).

(2) Let $M=(Q,\delta,q_0,F)$ be a deterministic automaton over $A$ with
$Q=\{1,\dots,n\}$. For $i,j\in Q$ and $0\leq k\leq n$ let $L^k_{ij}$ be the set of the
words $w=a_1\cdots a_m$ such that $\delta(i,w)=j$ and $\delta(i,a_1\cdots a_l)\leq k$ for
every $l$ with $0<l<m$. We show by induction on $k$ that each $L^k_{ij}$ is the language
of a regular expression. The set $L^0_{ij}$ consists of words of length at most $1$, so
it is finite, because $A$ is finite, and it is the language of a finite sum of letters
and possibly the constant $1$, or of $0$ if it is empty. For $k<n$,
$$
L^{k+1}_{ij}=L^k_{ij}\cup L^k_{i,k+1}\bigl(L^k_{k+1,k+1}\bigr)^*L^k_{k+1,j}.
$$
Indeed, let $w=a_1\cdots a_m\in L^{k+1}_{ij}$ and let $l_1<\dots<l_r$ be the indices $l$
with $0<l<m$ and $\delta(i,a_1\cdots a_l)=k+1$. If there are none, $w\in L^k_{ij}$.
Otherwise cut $w$ after the letters with the indices $l_1,\dots,l_r$: by
{prf:ref}`prop-automaton-runs`(1) the first part lies in $L^k_{i,k+1}$, the last
in $L^k_{k+1,j}$, and the others in $L^k_{k+1,k+1}$. Conversely, a product of such words
leads from $i$ to $j$, and every state strictly between the ends is either a state
$\leq k$ inside a factor or the state $k+1$ at a cut; so the product lies in
$L^{k+1}_{ij}$. Hence the claim for $k$ implies the claim for $k+1$. Finally,
$L(M)=\bigcup_{j\in F}L^n_{q_0j}$ is a finite union, so it is the language of a sum of
regular expressions, or of $0$ if $F=\emptyset$.
:::

If $A$ is infinite, (2) fails: the language $A^*$ is accepted by an automaton with one state,
but the words that match a regular expression contain only letters that occur in it.

(sec-minimal-automata)=
## Left quotients and minimal automata

:::{prf:definition} Left quotient
:label: def-left-quotient

Let $L$ be a language over a set $A$ and $u\in A^*$. The *left quotient* of $L$ by
$u$ is the language $u^{-1}L=\{v\in A^*:uv\in L\}$. Two words $u,u'\in A^*$ are
*equivalent* with respect to $L$, written $u\sim_Lu'$, if $u^{-1}L=u'^{-1}L$, that
is, if for every $v\in A^*$ the words $uv$ and $u'v$ are both in $L$ or both outside $L$.
:::

:::{prf:theorem} Myhill–Nerode theorem
:label: thm-myhill-nerode

Let $L$ be a language over a set $A$.

1. If $M=(Q,\delta,q_0,F)$ is a deterministic automaton over $A$ that accepts $L$,
   then $u^{-1}L=L_{\delta(q_0,u)}(M)$ for every $u\in A^*$.
1. Let $Q_L=\{u^{-1}L:u\in A^*\}$, $\delta_L(K,a)=a^{-1}K$ for $K\in Q_L$ and
   $a\in A$, and $F_L=\{K\in Q_L:\varepsilon\in K\}$. Then $M_L=(Q_L,\delta_L,L,F_L)$ is
   a deterministic automaton over $A$ that accepts $L$.
1. The language $L$ is regular if and only if the set $Q_L$ of its left quotients is
   finite, that is, if and only if the equivalence relation $\sim_L$ has finitely many
   classes.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-automaton-runs`(1), $uv\in L$ if and only if
$\delta(\delta(q_0,u),v)=\delta(q_0,uv)\in F$, that is, $v\in L_{\delta(q_0,u)}(M)$.

(2) For $u,v\in A^*$, $v^{-1}(u^{-1}L)=\{w:uvw\in L\}=(uv)^{-1}L$. So $a^{-1}K\in Q_L$
for $K\in Q_L$, and $L=\varepsilon^{-1}L\in Q_L$: $M_L$ is a deterministic automaton. We
have $\delta_L(L,u)=u^{-1}L$ for every word $u$, by induction on its length: this holds
for $u=\varepsilon$, and
$\delta_L(L,ua)=\delta_L(u^{-1}L,a)=a^{-1}(u^{-1}L)=(ua)^{-1}L$ by
{prf:ref}`prop-automaton-runs`(1) and the induction hypothesis. So $M_L$ accepts
$u$ if and only if $\varepsilon\in u^{-1}L$, that is, $u\in L$.

(3) If $L$ is accepted by $M=(Q,\delta,q_0,F)$ with $Q$ finite, then by (1)
$Q_L\subseteq\{L_q(M):q\in Q\}$, which is a finite set. If $Q_L$ is finite, $M_L$ is a
deterministic finite automaton that accepts $L$ by (2). By the definition of $\sim_L$,
the map that sends the class of $u$ to $u^{-1}L$ is a bijection of the set of classes of
$\sim_L$ onto $Q_L$.
:::

:::{prf:corollary} Minimal automaton
:label: cor-minimal-automaton

Let $L$ be a regular language over a set $A$ with exactly $n$ left quotients. The
automaton $M_L$ of {prf:ref}`thm-myhill-nerode`(2) has $n$ states, and every
deterministic automaton over $A$ that accepts $L$ has at least $n$ states.
:::

:::{prf:proof}
The states of $M_L$ are the left quotients of $L$. If $M=(Q,\delta,q_0,F)$ is a
deterministic automaton that accepts $L$, then by {prf:ref}`thm-myhill-nerode`(1) the
left quotient $u^{-1}L$ depends only on the state $\delta(q_0,u)$, so there are at most
$|Q|$ left quotients.
:::

(sec-context-free-grammars)=
## Context-free grammars

:::{prf:definition} Context-free grammar
:label: def-context-free-grammar

Let $A$ be a set. A *context-free grammar* over $A$ is a triple $G=(V,S,P)$, where
$V$ is a set disjoint from $A$, whose elements are called nonterminals, $S\in V$ is the
initial nonterminal, and $P$ is a finite set of pairs $(X,\gamma)$ with $X\in V$ and
$\gamma\in(A\cup V)^*$, called rules and written $X\to\gamma$. For words
$\alpha,\beta\in(A\cup V)^*$ write $\alpha\Rightarrow\beta$ if there are a rule
$X\to\gamma$ in $P$ and words $\mu,\nu\in(A\cup V)^*$ with $\alpha=\mu X\nu$ and
$\beta=\mu\gamma\nu$. Write $\alpha\Rightarrow^*\beta$, and say that $\beta$ is
*derived* from $\alpha$, if there are $n\geq0$ and words
$\alpha_0=\alpha,\alpha_1,\dots,\alpha_n=\beta$ with
$\alpha_0\Rightarrow\alpha_1\Rightarrow\dots\Rightarrow\alpha_n$. The language
*generated* by $G$ is $L(G)=\{w\in A^*:S\Rightarrow^*w\}$. A language over $A$ is
*context-free* if it is generated by a context-free grammar over $A$. The set $V$ may be infinite, but only
finitely many of its elements occur in the rules of $P$.
:::

:::{prf:proposition}
:label: prop-context-free-derivations

Let $G=(V,S,P)$ be a context-free grammar over a set $A$.

1. If $\alpha,\beta,\mu,\nu\in(A\cup V)^*$ and $\alpha\Rightarrow^*\beta$, then
   $\mu\alpha\nu\Rightarrow^*\mu\beta\nu$.
1. If $\alpha\Rightarrow\beta$, then $\alpha$ contains a nonterminal $X$ that is the
   left side of a rule $X\to\gamma$ of $P$.
1. Let $X\in V$ be a nonterminal that is the left side of no rule of $P$. If
   $X\Rightarrow^*\beta$, then $\beta=X$. In particular, if $S$ is the left side of no
   rule of $P$, then $L(G)=\emptyset$.
:::

:::{prf:proof}
(1) If $\alpha=\mu'X\nu'$ and $\beta=\mu'\gamma\nu'$ for a rule $X\to\gamma$, then
$\mu\alpha\nu=(\mu\mu')X(\nu'\nu)$ and $\mu\beta\nu=(\mu\mu')\gamma(\nu'\nu)$, so
$\mu\alpha\nu\Rightarrow\mu\beta\nu$. For a longer derivation apply this to every step.
(2) This is part of the definition of $\alpha\Rightarrow\beta$.
(3) The word $X$ contains no nonterminal other than $X$, so by (2) there is no $\beta$
with $X\Rightarrow\beta$, and the only derivation from $X$ has no steps. If this applies
to $S$, no word of $A^*$ is derived from $S$, since $S\notin A^*$.
:::

:::{prf:theorem}
:label: thm-context-free-reversal

Let $A$ be a set. For a context-free grammar $G=(V,S,P)$ over $A$, the context-free
grammar $G^R=(V,S,\{X\to\gamma^R:(X\to\gamma)\in P\})$ generates $L(G)^R$. Hence a
language $L$ over $A$ is context-free if and only if $L^R$ is context-free.
:::

:::{prf:proof}
If $\alpha=\mu X\nu$ and $\beta=\mu\gamma\nu$ with $(X\to\gamma)\in P$, then
$\alpha^R=\nu^RX\mu^R$ and $\beta^R=\nu^R\gamma^R\mu^R$. So $\alpha\Rightarrow\beta$ in
$G$ implies $\alpha^R\Rightarrow\beta^R$ in $G^R$, and by induction on the number of
steps $\alpha\Rightarrow^*\beta$ in $G$ implies $\alpha^R\Rightarrow^*\beta^R$ in $G^R$.
As $(G^R)^R=G$ and $(\alpha^R)^R=\alpha$, the converse implication holds too. For
$\alpha=S=S^R$ and $\beta=w\in A^*$ this says that $w\in L(G)$ if and only if
$w^R\in L(G^R)$, so $L(G^R)=L(G)^R$. The last assertion follows, as $(L^R)^R=L$.
:::

:::{prf:proposition}
:label: prop-regular-context-free

Every regular language over a finite set $A$ is context-free.
:::

:::{prf:proof}
Let $L=L(M)$ with $M=(Q,\delta,q_0,F)$ deterministic and $Q$ finite; renaming the
states, we may assume $Q\cap A=\emptyset$. Let $G=(Q,q_0,P)$, where $P$ consists of the
rules $q\to a\,\delta(q,a)$ for $q\in Q$ and $a\in A$ and the rules $q\to\varepsilon$
for $q\in F$. The set $P$ is finite, because $A$ and $Q$ are. The words derived from
$q_0$ are exactly the words $u\,\delta(q_0,u)$ with $u\in A^*$ and the words $u\in A^*$
with $\delta(q_0,u)\in F$. Indeed, $q_0=\varepsilon\,\delta(q_0,\varepsilon)$ is of the
first form. The words obtained in one step from $u\,\delta(q_0,u)$ are the words
$ua\,\delta(q_0,ua)$ with $a\in A$, by {prf:ref}`prop-automaton-runs`(1), and the
word $u$ if $\delta(q_0,u)\in F$; and no rule applies to a word of $A^*$. So every
derived word has one of the two forms, by induction on the number of steps, and every
word of these forms is derived, by induction on $|u|$. Hence
$L(G)=\{u\in A^*:\delta(q_0,u)\in F\}=L$.
:::

The alphabet has to be finite here. If $A$ is infinite, $A^*$ is regular, but it is not
context-free, because only finitely many letters occur in the rules of a context-free
grammar, and a word derived from the initial nonterminal contains no others.

:::{prf:example}
:label: ex-equal-blocks-language

Let $a\neq b$ and $L=\{a^nb^n:n\in\mathbb{N}\}$, a language over $A=\{a,b\}$. It is
context-free: it is generated by the grammar with the single nonterminal $S$ and the
rules $S\to aSb$ and $S\to\varepsilon$, since the words derived from $S$ are, by
induction on the number of steps, the words $a^nSb^n$ and $a^nb^n$ with
$n\in\mathbb{N}$. It is not regular: for $m,n\in\mathbb{N}$, $b^m\in(a^n)^{-1}L$ if and
only if $a^nb^m\in L$, that is, $m=n$. So the left quotients $(a^n)^{-1}L$,
$n\in\mathbb{N}$, are pairwise different, and $L$ is not regular by
{prf:ref}`thm-myhill-nerode`(3).
:::

% history

The study of finite automata began with McCulloch and Pitts, who described the behaviour of nets
of idealised nerve cells by logical means in 1943 ({cite}`McCullochPitts1943`; p. 81 of
{cite}`HopcroftMotwaniUllman2001`). Kleene studied these nets in the summer of 1951. The report
was printed in 1956 {cite:p}`Kleene1956`. It defines the regular events by expressions with
three operations, a sum, a product, and an iteration, and proves that they are exactly the events
that a finite automaton can represent (Theorems 3 and 5 of {cite}`Kleene1956`). This is
{prf:ref}`thm-kleene-regular-languages`, which is attributed to Kleene in Section 2.6 of
{cite}`Downey2024`. The deterministic automaton in the present form was proposed independently
by Huffman and by Moore, in work on switching circuits and on sequential machines
({cite}`Huffman1954`; {cite}`Moore1956`; p. 81 of {cite}`HopcroftMotwaniUllman2001`). Methods to
minimise the number of states are also in these two papers (Section 2.7.4 of
{cite}`Downey2024`).

Nondeterministic automata and the subset construction were introduced by Rabin and Scott in 1959
{cite:p}`RabinScott1959`. A year later McNaughton and Yamada considered moves without reading,
and gave the proof of {prf:ref}`thm-kleene-regular-languages`(2) that is now usual and is used
here ({cite}`McNaughtonYamada1960`; Sections 2.4 and 2.6 of {cite}`Downey2024`). The
characterisation of regular languages by a finite set of left quotients is due to Nerode
{cite:p}`Nerode1958`. Myhill had proved a similar theorem in 1957, with a congruence for the
multiplication of words from both sides in place of $\sim_L$ (Section 2.7.4 of
{cite}`Downey2024`). {prf:ref}`thm-arden-lemma` is named after Arden, who wrote on finite-state
machines with delays in 1961 {cite:p}`Arden1961`. The derivatives of
{prf:ref}`def-regular-expression-derivative` are the subject of a paper of Brzozowski of 1964
{cite:p}`Brzozowski1964`.

Context-free grammars come from linguistics. Chomsky proposed them in 1956 as a means to
describe natural languages, and showed that finite automata are not sufficient for English
({cite}`Chomsky1956`; p. 216 of {cite}`HopcroftMotwaniUllman2001`). Grammars whose languages are
the regular ones were found by Chomsky and Miller in 1958 ({cite}`ChomskyMiller1958`; Exercise
VIII.1.10 of {cite}`Odifreddi1999`); the grammars in the proof of
{prf:ref}`prop-regular-context-free` are of this kind. The pumping lemma goes back to a paper of
Bar-Hillel, Perles, and Shamir of 1961, which proves a corresponding theorem for context-free
languages (Theorem 4.1, pp. 154–156 of {cite}`BarHillelPerlesShamir1961`; p. 166 of
{cite}`HopcroftMotwaniUllman2001`): a long enough word of such a language can be written as
$xuwvy$ with $uv\neq\varepsilon$ so that all words $xu^nwv^ny$, $n\geq1$, belong to it.

The text follows the second chapter of Downey {cite:p}`Downey2024`, where alphabets are finite
and automata have a single initial state. The pumping lemma is stated there in the weaker form
(Theorem 2.2.1 of {cite}`Downey2024`). Deterministic automata are defined as in Li and Vitányi
(Section 6.8 of {cite}`LiVitanyi2019`), and context-free grammars as in a paper of Ginsburg and
Spanier (p. 289 of {cite}`GinsburgSpanier1966`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Language.lean` (by Fox Thomson, Martin Dvorak, and Rudy Peterson),
`DFA.lean` (by Fox Thomson, Chris Wong, and Rudy Peterson), `NFA.lean` (by
Fox Thomson, Maja Kądziołka, Chris Wong, and Rudy Peterson), `EpsilonNFA.lean` (by
Fox Thomson, Yaël Dillies, and Anthony DeRossi), `RegularExpressions.lean` (by Fox
Thomson), `MyhillNerode.lean` (by Chris Wong), and `ContextFreeGrammar.lean`
(by Martin Dvorak) of the directory `Mathlib/Computability`. Not in
Mathlib are the closure of the regular languages under concatenation and star
({prf:ref}`prop-regular-concatenation-star`), Kleene's theorem
({prf:ref}`thm-kleene-regular-languages`), the minimality statement of
{prf:ref}`cor-minimal-automaton`, {prf:ref}`prop-regular-context-free`, and
{prf:ref}`ex-equal-blocks-language`; and the bound of
{prf:ref}`cor-pumping-nondeterministic` is weaker there.
