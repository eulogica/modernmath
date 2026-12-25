(sec-turing-machines)=
# Turing machines

A Turing machine is a finite table of instructions that acts on a tape of cells, each of
which holds one letter: it looks at one cell at a time, and in each step it changes the
letter or moves to a neighbouring cell. Programs with a finite memory, and programs that
work on several stacks, are more convenient to write and can be simulated by Turing
machines; with them one proves that the functions computed by Turing machines are
exactly the partial recursive functions. The page begins with systems that run step by
step and with simulations between them ({prf:ref}`def-transition-system`
and {prf:ref}`def-simulation-transition-systems`, {prf:ref}`prop-transition-evaluation`,
and {prf:ref}`thm-simulation-transition-systems`). It defines Turing machines
({prf:ref}`def-turing-machine` and {prf:ref}`prop-turing-machine-states`),
program machines ({prf:ref}`def-program-machine`), and stack machines
({prf:ref}`def-stack-machine`), and gives the simulations between them
({prf:ref}`prop-program-to-turing-machine`,
{prf:ref}`prop-turing-to-program-machine`, {prf:ref}`prop-two-letter-alphabet`,
and {prf:ref}`prop-stack-to-program-machine`), from which the equivalence of the three models
follows ({prf:ref}`def-turing-computable-words` and
{prf:ref}`thm-turing-model-equivalence`). It then proves that a partial function of
natural numbers is partial recursive if and only if a Turing machine computes it
({prf:ref}`def-turing-computable-function` and {prf:ref}`def-sequence-functions`,
{prf:ref}`thm-partial-recursive-sequence-functions`,
{prf:ref}`thm-sequence-functions-stack-machines`,
and {prf:ref}`thm-turing-computes-partial-recursive`). The last part is on encodings and on
computations in polynomial time ({prf:ref}`def-encoding-words`
and {prf:ref}`def-polynomial-time-computable` and
{prf:ref}`prop-encodings-examples`
and {prf:ref}`prop-polynomial-time-functions`).

Words over a set $A$, the set $A^*$ of all words, the length $|w|$, the empty word
$\varepsilon$, and the reversal $w^R$ are those of {prf:ref}`def-formal-language`. A
partial function from $X$ to $Y$ is written $f\colon\subseteq X\to Y$; $f(x)\downarrow$ and
$f(x)\uparrow$ mean that it is defined or not defined at $x$, and
$f(x)\simeq g(y)$ means that both sides are undefined or both are defined and equal. The
elements of a disjoint union are named as in the sets of which it is formed.

(sec-transition-systems)=
## Transition systems and simulations

:::{prf:definition} Transition system
:label: def-transition-system

A *transition system* is a pair $(X,\sigma)$ of a set $X$, whose elements are called
configurations, and a partial function $\sigma\colon\subseteq X\to X$, the step function.
Write $x\to x'$ if $\sigma(x)\downarrow=x'$. For $n\in\mathbb{N}$ write $x\to^ny$ if $y$ is
obtained from $x$ by $n$ steps, that is, if there are $x_0=x,x_1,\dots,x_n=y$ with
$x_{i}\to x_{i+1}$ for $i<n$. Write $x\to^*y$ if $x\to^ny$ for some $n\geq0$, and
$x\to^+y$ if $x\to^ny$ for some $n\geq1$. A configuration $x$ is *terminal* if
$\sigma(x)\uparrow$. The system *halts* from $x$ (after $n$ steps) if $x\to^ny$ for
some terminal $y$. As $\sigma$ is a partial function, there is at most one such $y$; it is
the *result* of the run from $x$ and is written $\operatorname{eval}(x)$. If the
system does not halt from $x$, then $\operatorname{eval}(x)\uparrow$.
:::

:::{prf:proposition}
:label: prop-transition-evaluation

Let $(X,\sigma)$ be a transition system and $x,y,z\in X$.

1. If $x\to^*y$ and $x\to^*z$, then $y\to^*z$ or $z\to^*y$.
1. $\operatorname{eval}(x)\downarrow=y$ if and only if $x\to^*y$ and $y$ is terminal.
1. If $x\to^*y$, then $\operatorname{eval}(x)\simeq\operatorname{eval}(y)$.
1. If $\operatorname{eval}(x)\downarrow=y$ and $y\to^*z$, then $z=y$.
:::

:::{prf:proof}
For every $n$ there is at most one $y$ with $x\to^ny$, by induction on $n$, because
$\sigma$ is a partial function.
(1) Let $x\to^my$ and $x\to^nz$, and let $m\leq n$. After $m$ of the $n$ steps from $x$ to
$z$ the configuration is $y$, so $y\to^{n-m}z$. The case $n\leq m$ is symmetric.
(4) A terminal configuration $y$ has no successor, so $y\to^*z$ only for $z=y$.
(2) If $y$ and $z$ are terminal with $x\to^*y$ and $x\to^*z$, then $y=z$ by (1) and the
remark in (4). So the result is unique, and the claim is its definition.
(3) If $\operatorname{eval}(y)=z$, then $x\to^*y\to^*z$ and $z$ is terminal, so
$\operatorname{eval}(x)=z$. If $\operatorname{eval}(x)=z$, then by (1) $y\to^*z$ or
$z\to^*y$; in the second case $y=z$, as $z$ is terminal. So $y\to^*z$ and
$\operatorname{eval}(y)=z$.
:::

:::{prf:definition} Simulation
:label: def-simulation-transition-systems

Let $(X,\sigma)$ and $(Y,\tau)$ be transition systems. A *simulation* of the first in
the second is a relation $R\subseteq X\times Y$ such that the following holds for all
$(x,y)\in R$: if $x\to x'$, then there is $y'\in Y$ with $y\to^+y'$ and $(x',y')\in R$; if
$x$ is terminal, then $y$ is terminal. A map $\varphi\colon X\to Y$ is called a simulation if
its graph is one, that is, if $x\to x'$ implies $\varphi(x)\to^+\varphi(x')$ and
$\varphi(x)$ is terminal for every terminal $x$.
:::

:::{prf:theorem}
:label: thm-simulation-transition-systems

Let $R\subseteq X\times Y$ be a simulation of a transition system $X$ in a transition system
$Y$, and let $(x,y)\in R$.

1. If $x\to^*x'$, there is $y'$ with $y\to^*y'$ and $(x',y')\in R$.
1. If $y\to^*y'$, there are $x'\in X$ and $y''\in Y$ with $x\to^*x'$, $y'\to^*y''$, and
   $(x',y'')\in R$.
1. $X$ halts from $x$ if and only if $Y$ halts from $y$, and in this case the two
   results satisfy $(\operatorname{eval}(x),\operatorname{eval}(y))\in R$. In particular, if
   $\varphi\colon X\to Y$ is a simulation, then for every $x\in X$
   $$
   \operatorname{eval}(\varphi(x))\simeq\varphi(\operatorname{eval}(x)).
   $$
:::

:::{prf:proof}
(1) This follows by induction on the number of steps of $x\to^*x'$.

(2) We use induction on the number of steps of $y\to^*y'$. For no steps take $x'=x$ and
$y''=y$. Let $y\to^*z\to y'$, and let $x_1$ and $y_1$ be given by the induction hypothesis:
$x\to^*x_1$, $z\to^*y_1$, and $(x_1,y_1)\in R$. If $z\to^+y_1$, the first of these steps is
$z\to y'$, so $y'\to^*y_1$, and we take $x'=x_1$ and $y''=y_1$. Otherwise $y_1=z$. Since $z$
is not terminal and $(x_1,z)\in R$, $x_1$ is not terminal, say $x_1\to x_2$, and there is
$y_2$ with $z\to^+y_2$ and $(x_2,y_2)\in R$. The first of these steps is $z\to y'$, so
$y'\to^*y_2$, and we take $x'=x_2$ and $y''=y_2$.

(3) Let $\operatorname{eval}(x)=x'$. By (1) there is $y'$ with $y\to^*y'$ and
$(x',y')\in R$, and $y'$ is terminal because $x'$ is. So $\operatorname{eval}(y)=y'$ by
{prf:ref}`prop-transition-evaluation`(2). Conversely, let
$\operatorname{eval}(y)=y'$. By (2) there are $x'$ and $y''$ with $x\to^*x'$, $y'\to^*y''$,
and $(x',y'')\in R$. As $y'$ is terminal, $y''=y'$. If $x'$ were not terminal, $y'$ would
have a successor. So $x'$ is terminal and $\operatorname{eval}(x)=x'$.
:::

(sec-machine-models)=
## Turing, program, and stack machines

:::{prf:definition} Turing machine
:label: def-turing-machine

Let $\Gamma$ be a set with a distinguished element $\square$, the *blank*. A
*tape* over $\Gamma$ is a map $T\colon\mathbb{Z}\to\Gamma$ with $T(i)=\square$ for all
but finitely many $i$; the letter $T(0)$ is the one that is read. The *actions* over
$\Gamma$ are the symbols $L$, $R$, and $W_a$ for $a\in\Gamma$. They act on tapes by
$$
\begin{aligned}
(LT)(i)&=T(i-1),&\qquad(RT)(i)&=T(i+1)&&\text{for }i\in\mathbb{Z},\\
(W_aT)(0)&=a,&\qquad(W_aT)(i)&=T(i)&&\text{for }i\neq0.
\end{aligned}
$$
So $L$ and $R$ move the head by one cell to the left and to the right, and $W_a$ writes the
letter $a$. For a word $w=a_1\cdots a_n$ over $\Gamma$ let $T_w$ be the tape with
$T_w(i)=a_{i+1}$ for $0\leq i<n$ and $T_w(i)=\square$ for all other $i$. The
*right part* of a tape $T$ is the sequence $T^+=(T(0),T(1),T(2),\dots)$.

A *Turing machine* over $\Gamma$ is a triple $M=(Q,q_0,\mu)$ of a set $Q$ of states, an
initial state $q_0\in Q$, and a partial function $\mu$ from $Q\times\Gamma$ to the set of
pairs $(q,\alpha)$ of a state $q$ and an action $\alpha$. It is *finite* if $Q$ and
$\Gamma$ are finite. Its configurations are the pairs $(q,T)$ of a state and a tape, and
its steps are
$$
(q,T)\to(q',\alpha T)\quad\text{if }\mu(q,T(0))\downarrow=(q',\alpha);
$$
a configuration $(q,T)$ with $\mu(q,T(0))\uparrow$ is terminal. The machine halts on a word
$w$ over $\Gamma$ if it halts from $(q_0,T_w)$; $M(w)$ is then the right part of the
tape of $\operatorname{eval}(q_0,T_w)$, and otherwise $M(w)\uparrow$. A finite Turing
machine is given by the finite set of the quadruples $(q,a,\alpha,q')$ with
$\mu(q,a)=(q',\alpha)$.
:::

:::{prf:proposition}
:label: prop-turing-machine-states

Let $M=(Q,q_0,\mu)$ be a Turing machine over a set $\Gamma$ with blank $\square$.

1. Let $S\subseteq Q$ contain $q_0$ and, whenever $q\in S$, $a\in\Gamma$, and
   $\mu(q,a)\downarrow=(q',\alpha)$, also $q'$. If $(q_0,T_w)\to^*(q,T)$ for some word $w$,
   then $q\in S$. Hence the Turing machine $(S,q_0,\mu|_{S\times\Gamma})$ gives the result
   $M(w)$ for every word $w$.
1. Let $f\colon\Gamma\to\Gamma'$ and $g\colon Q\to Q'$ be injective maps. Let
   $f(\square)$ be the blank of $\Gamma'$, and let $M'=(Q',g(q_0),\mu')$ be the Turing
   machine over $\Gamma'$ with $\mu'(g(q),f(a))=(g(q'),\alpha')$ if $\mu(q,a)=(q',\alpha)$,
   where $\alpha'=W_{f(b)}$ if $\alpha=W_b$ and $\alpha'=\alpha$ if $\alpha\in\{L,R\}$, and
   with $\mu'$ undefined in all other cases. Then $(q,T)\mapsto(g(q),f\circ T)$ is a
   simulation of $M$ in $M'$.
:::

:::{prf:proof}
(1) The state of a successor of $(q,T)$ with $q\in S$ lies in $S$, so the first assertion
follows by induction on the number of steps. Both machines make the same steps from
configurations with a state in $S$, so their runs from $(q_0,T_w)$ are the same.
(2) The letter read in $f\circ T$ is $f(T(0))$, and $\alpha'(f\circ T)=f\circ(\alpha T)$ for
every action $\alpha$. So $(q,T)\to(q',\alpha T)$ in $M$ gives the step
$(g(q),f\circ T)\to(g(q'),f\circ(\alpha T))$ in $M'$. If $\mu(q,T(0))\uparrow$, then
$\mu'(g(q),f(T(0)))\uparrow$, because $g$ and $f$ are injective.
:::

The statements of the next definition are program texts. All decisions in them may depend
on the letter that is read and on a variable with values in a set $V$; the machine jumps
between such texts, which are named by labels.

:::{prf:definition} Program machine
:label: def-program-machine

Let $\Gamma$ be a set with a blank, $V$ a set, whose elements are the values of the
*variable*, and $\Lambda$ a set of *labels*. The *statements* over
$(\Gamma,V,\Lambda)$ are the finite expressions built by the following rules.
$\mathrm{halt}$ is a statement, and $\mathrm{goto}_l$ is one for every map
$l\colon\Gamma\times V\to\Lambda$. If $s$ is a statement, then $L\cdot s$, $R\cdot s$,
$\mathrm{write}_f\cdot s$, and $\mathrm{set}_g\cdot s$ are statements for all maps
$f\colon\Gamma\times V\to\Gamma$ and $g\colon\Gamma\times V\to V$. If $s_0$ and $s_1$ are
statements, then $\mathrm{if}_p(s_1,s_0)$ is a statement for every map
$p\colon\Gamma\times V\to\{0,1\}$.

Let $h$ be an element outside $\Lambda$, which stands for halting. The execution of a
statement $s$ from $v\in V$ and a tape $T$ over $\Gamma$ gives a triple $s[v,T]$ of an
element of $\Lambda\cup\{h\}$, a value of the variable, and a tape, defined by recursion on
$s$, where $a=T(0)$ is the letter read:
$$
\begin{aligned}
\mathrm{halt}[v,T]&=(h,v,T),&\qquad\mathrm{goto}_l[v,T]&=(l(a,v),v,T),\\
(L\cdot s)[v,T]&=s[v,LT],&\qquad(R\cdot s)[v,T]&=s[v,RT],\\
(\mathrm{write}_f\cdot s)[v,T]&=s[v,W_{f(a,v)}T],&\qquad
(\mathrm{set}_g\cdot s)[v,T]&=s[g(a,v),T],\\
\mathrm{if}_p(s_1,s_0)[v,T]&=s_{p(a,v)}[v,T].&&
\end{aligned}
$$

A *program machine* over $\Gamma$ is a tuple
$P=(\Lambda,\ell_0,V,v_0,(P_\ell)_{\ell\in\Lambda})$ with an initial label
$\ell_0\in\Lambda$, an initial value $v_0\in V$, and statements $P_\ell$ over
$(\Gamma,V,\Lambda)$. It is finite if $\Gamma$, $\Lambda$, and $V$ are finite. Its
configurations are the triples $(\ell,v,T)$ with $\ell\in\Lambda\cup\{h\}$, its steps are
$(\ell,v,T)\to P_\ell[v,T]$ for $\ell\in\Lambda$, and the configurations $(h,v,T)$ are
terminal. The machine halts on a word $w$ over $\Gamma$ if it halts from
$(\ell_0,v_0,T_w)$; $P(w)$ is then the right part of the tape of
$\operatorname{eval}(\ell_0,v_0,T_w)$, and otherwise $P(w)\uparrow$.
:::

:::{prf:definition} Stack machine
:label: def-stack-machine

Let $K$ be a finite set, $\Gamma_k$ a set for every $k\in K$, and let $V$ and $\Lambda$ be
sets; let $\bot$ be an element outside all $\Gamma_k$. A family of *stacks* is a
family $S=(S_k)_{k\in K}$ of words $S_k\in\Gamma_k^*$. The first letter of $S_k$ is its
*top*, and $\operatorname{top}(S_k)=\bot$ if $S_k=\varepsilon$. The statements are
built as in {prf:ref}`def-program-machine`, with maps that depend only on the
variable, and with commands for stacks in place of those for a tape: $\mathrm{halt}$ and
$\mathrm{goto}_l$ with $l\colon V\to\Lambda$ are statements, and if $s$, $s_0$, and $s_1$ are
statements, so are $\mathrm{set}_g\cdot s$ with $g\colon V\to V$, $\mathrm{if}_p(s_1,s_0)$
with $p\colon V\to\{0,1\}$, and $\alpha\cdot s$, where $\alpha$ is one of the *stack
commands* $\mathrm{push}_{k,f}$, $\mathrm{peek}_{k,g}$, and $\mathrm{pop}_{k,g}$ with
$k\in K$, $f\colon V\to\Gamma_k$, and $g\colon V\times(\Gamma_k\cup\{\bot\})\to V$. The
execution $s[v,S]$ of a statement is defined as in
{prf:ref}`def-program-machine`, with $(\alpha\cdot s)[v,S]=s[v',S']$, where
$$
\begin{aligned}
v'&=v,&\quad S'_k&=f(v)S_k&&\text{if }\alpha=\mathrm{push}_{k,f},\\
v'&=g(v,\operatorname{top}(S_k)),&\quad S'_k&=S_k&&\text{if }\alpha=\mathrm{peek}_{k,g},\\
v'&=g(v,\operatorname{top}(S_k)),&\quad S'_k&=S_k\text{ without its first letter}&&
\text{if }\alpha=\mathrm{pop}_{k,g},
\end{aligned}
$$
and $S'_j=S_j$ for $j\neq k$; the empty stack stays empty when its first letter is
removed.

A *stack machine* is a tuple
$P=(K,(\Gamma_k)_{k\in K},\Lambda,\ell_0,V,v_0,(P_\ell)_{\ell\in\Lambda})$ with
$\ell_0\in\Lambda$, $v_0\in V$, and statements $P_\ell$. It is finite if $\Lambda$, $V$, and
all $\Gamma_k$ are finite. Its configurations are the triples $(\ell,v,S)$ with
$\ell\in\Lambda\cup\{h\}$, its steps are $(\ell,v,S)\to P_\ell[v,S]$ for $\ell\in\Lambda$,
and the configurations $(h,v,S)$ are terminal. For $k\in K$ and $w\in\Gamma_k^*$, let
$[w]_k$ be the family of stacks with the word $w$ at the place $k$ and $\varepsilon$ at all
other places.
:::

(sec-machine-simulations)=
## Simulations between the models

:::{prf:proposition}
:label: prop-program-to-turing-machine

Let $P=(\Lambda,\ell_0,V,v_0,(P_\ell)_{\ell\in\Lambda})$ be a program machine over a set
$\Gamma$ with a blank. Let $\mathcal{S}$ be the set of all statements that occur in the
statements $P_\ell$, $\ell\in\Lambda$, these included. There is a Turing machine $M$ over
$\Gamma$ with the set of states $(\mathcal{S}\cup\{h\})\times V$ and the initial state
$(P_{\ell_0},v_0)$ such that the map
$$
\varphi(\ell,v,T)=((P_\ell,v),T)\ \text{ for }\ell\in\Lambda,\qquad
\varphi(h,v,T)=((h,v),T)
$$
is a simulation of $P$ in $M$. It satisfies $M(w)\simeq P(w)$ for every word $w$ over
$\Gamma$, and it is finite if $P$ is finite.
:::

:::{prf:proof}
For $s\in\mathcal{S}$, $v\in V$, and $a\in\Gamma$ define a state and an action
$\tau(s,v,a)$ by recursion on $s$:
$$
\begin{aligned}
\tau(L\cdot s,v,a)&=((s,v),L),&\qquad\tau(R\cdot s,v,a)&=((s,v),R),\\
\tau(\mathrm{write}_f\cdot s,v,a)&=((s,v),W_{f(a,v)}),&\qquad
\tau(\mathrm{set}_g\cdot s,v,a)&=\tau(s,g(a,v),a),\\
\tau(\mathrm{if}_p(s_1,s_0),v,a)&=\tau(s_{p(a,v)},v,a),&\qquad
\tau(\mathrm{goto}_l,v,a)&=((P_{l(a,v)},v),W_a),\\
\tau(\mathrm{halt},v,a)&=((h,v),W_a).&&
\end{aligned}
$$
Let $\mu((s,v),a)=\tau(s,v,a)$ and $\mu((h,v),a)\uparrow$. We show by induction on $s$ that
$$
((s,v),T)\to^+\varphi(s[v,T])\qquad\text{for all }v\in V\text{ and all tapes }T.
$$
Let $a=T(0)$. For $L\cdot s$ there is a step to $((s,v),LT)$, and
$((s,v),LT)\to^+\varphi(s[v,LT])=\varphi((L\cdot s)[v,T])$ by the induction hypothesis. The
statements $R\cdot s$ and $\mathrm{write}_f\cdot s$ are treated in the same way. By the
definition of $\tau$, the configurations $((\mathrm{set}_g\cdot s,v),T)$ and
$((s,g(a,v)),T)$ have the same successor, and the second satisfies
$((s,g(a,v)),T)\to^+\varphi(s[g(a,v),T])$, so the first does too. The same argument applies to
$\mathrm{if}_p(s_1,s_0)$. For $\mathrm{goto}_l$ and $\mathrm{halt}$ one step leads to the
claimed configuration, as $W_aT=T$.

A step $(\ell,v,T)\to P_\ell[v,T]$ of $P$ therefore gives
$\varphi(\ell,v,T)=((P_\ell,v),T)\to^+\varphi(P_\ell[v,T])$, and $\varphi(h,v,T)$ is
terminal. So $\varphi$ is a simulation. It keeps the tape and maps the initial
configuration $(\ell_0,v_0,T_w)$ to that of $M$, so $M(w)\simeq P(w)$ by
{prf:ref}`thm-simulation-transition-systems`(3). Since a statement is a finite
expression, $\mathcal{S}$ is finite if $\Lambda$ is.
:::

:::{prf:proposition}
:label: prop-turing-to-program-machine

Let $M=(Q,q_0,\mu)$ be a Turing machine over a set $\Gamma$ with a blank. There is a program
machine $P$ over $\Gamma$ whose variable has only one value $*$, whose set of labels is the
disjoint union of $Q$ and the set of pairs $(q,\alpha)$ of a state $q$ and an action
$\alpha$, and whose initial label is the copy of $q_0$ in the first summand, such that,
suppressing the tags of the disjoint union, the map
$$
\psi(q,T)=\begin{cases}(q,*,T)&\text{if }\mu(q,T(0))\downarrow,\\
(h,*,T)&\text{if }\mu(q,T(0))\uparrow\end{cases}
$$
is a simulation of $M$ in $P$. It satisfies $P(w)\simeq M(w)$ for every word $w$ over
$\Gamma$, and it is finite if $M$ is finite.
:::

:::{prf:proof}
With the same convention for the labels, the statement $P_q$ for $q\in Q$ is $\mathrm{if}_p(\mathrm{goto}_l,\mathrm{halt})$, where
$p(a,*)=1$ if and only if $\mu(q,a)\downarrow$, and $l(a,*)=\mu(q,a)$ in this case, with
$l(a,*)=q_0$ otherwise. The statement for the label $(q,\alpha)$ is
$\alpha\cdot\mathrm{goto}_q$ if $\alpha\in\{L,R\}$ and
$\mathrm{write}_b\cdot\mathrm{goto}_q$ if $\alpha=W_b$; here $q$ and $b$ stand for constant
maps.

If $\mu(q,T(0))\uparrow$, then $\psi(q,T)=(h,*,T)$ is terminal. Let
$\mu(q,T(0))=(q',\alpha)$, so that $(q,T)\to(q',\alpha T)$. In $P$ we have
$(q,*,T)\to((q',\alpha),*,T)\to(q',*,\alpha T)$. The last configuration is
$\psi(q',\alpha T)$ if $\mu(q',(\alpha T)(0))\downarrow$; otherwise one more step leads from
it to $(h,*,\alpha T)=\psi(q',\alpha T)$. So $\psi$ is a simulation. The initial
configuration $(q_0,*,T_w)$ of $P$ is $\psi(q_0,T_w)$ or has it as its successor, so both have
the same result by {prf:ref}`prop-transition-evaluation`(3). As $\psi$ keeps the
tape, $P(w)\simeq M(w)$ by {prf:ref}`thm-simulation-transition-systems`(3).
:::

The next proposition replaces the letters of a finite alphabet by blocks of letters $0$ and
$1$. So two letters are enough to compute every recursive function.

:::{prf:proposition}
:label: prop-two-letter-alphabet

Let $\Gamma$ be a finite set with blank $\square$.

1. There are $n\geq1$ and an injective map $e\colon\Gamma\to\{0,1\}^n$ with
   $e(\square)=0^n$.
1. Let $e$ be as in (1). For a tape $T$ over $\Gamma$ let $e(T)$ be the tape over
   $\{0,1\}$, with blank $0$, for which $e(T)(ni),\dots,e(T)(ni+n-1)$ are the letters of the
   word $e(T(i))$, for every $i\in\mathbb{Z}$. For every finite program machine
   $P=(\Lambda,\ell_0,V,v_0,(P_\ell)_{\ell\in\Lambda})$ over $\Gamma$ there is a program
   machine $P'$ over $\{0,1\}$ with the same $\Lambda$, $\ell_0$, $V$, and $v_0$, such that
   $\kappa(\ell,v,T)=(\ell,v,e(T))$, for $\ell\in\Lambda\cup\{h\}$, is a simulation of $P$ in
   $P'$.
1. Let $e$ be as in (1), and let $e$ act on words and on infinite sequences over
   $\Gamma$ by replacing every letter by its code. For every finite Turing machine $M$ over
   $\Gamma$ there is a finite Turing machine $M'$ over $\{0,1\}$ with
   $M'(e(w))\simeq e(M(w))$ for every word $w$ over $\Gamma$.
:::

:::{prf:proof}
(1) Choose $n\geq1$ with $2^n\geq|\Gamma|$. There is an injective map of $\Gamma$ into
$\{0,1\}^n$, and it can be chosen with $e(\square)=0^n$.

(2) Moving $n$ cells in $e(T)$ corresponds to moving one cell in $T$, that is,
$L^ne(T)=e(LT)$ and $R^ne(T)=e(RT)$. We write $L^n\cdot s$ for $L\cdot L\cdots L\cdot s$ with
$n$ letters $L$. Let $(s_a)_{a\in\Gamma}$ be a family of statements over
$(\{0,1\},V,\Lambda)$. For words $u$ over $\{0,1\}$ of length at most $n$ define statements
$r_u$ as follows. If $|u|=n$, then $r_u=L^n\cdot s_a$ if $u=e(a)$, and
$r_u=\mathrm{halt}$ if $u$ is not in the range of $e$. If $|u|<n$, then
$r_u=\mathrm{if}_p(R\cdot r_{u1},R\cdot r_{u0})$ with $p(b,v)=b$. The statement
$\mathrm{read}(s_a)=r_\varepsilon$, executed on the tape $e(T)$, reads the cells
$0,\dots,n-1$ one after the other, finds the word $e(T(0))$, and returns to the cell $0$.
Hence
$$
\mathrm{read}(s_a)[v,e(T)]=s_{T(0)}[v,e(T)].
$$

We translate the statements $s$ over $(\Gamma,V,\Lambda)$ into statements $s'$ over
$(\{0,1\},V,\Lambda)$ by recursion. Put $\mathrm{halt}'=\mathrm{halt}$,
$(L\cdot s)'=L^n\cdot s'$, and $(R\cdot s)'=R^n\cdot s'$. In the other cases $s'$ is
$\mathrm{read}(s_a)$, where
$$
s_a=\begin{cases}
\mathrm{goto}_{l_a}&\text{for }\mathrm{goto}_l,\text{ with }l_a(b,v)=l(a,v),\\
\mathrm{set}_{g_a}\cdot t'&\text{for }\mathrm{set}_g\cdot t,\text{ with }g_a(b,v)=g(a,v),\\
\mathrm{if}_{p_a}(s_1',s_0')&\text{for }\mathrm{if}_p(s_1,s_0),\text{ with }
p_a(b,v)=p(a,v),\\
\omega_a\cdot L^n\cdot t'&\text{for }\mathrm{write}_f\cdot t,
\end{cases}
$$
where $\omega_a$ is
$\mathrm{write}_{f_{a,1}}\cdot R\cdot\mathrm{write}_{f_{a,2}}\cdot R\cdots
\mathrm{write}_{f_{a,n}}\cdot R$ and $f_{a,j}(b,v)$ is the letter with the number $j$
of the word $e(f(a,v))$. By induction on
$s$, $s'[v,e(T)]=\kappa(s[v,T])$ for all $v$ and $T$. Let $P'$ be the program machine over
$\{0,1\}$ with the statements $(P_\ell)'$ for $\ell\in\Lambda$. Every step
$(\ell,v,T)\to P_\ell[v,T]$ of $P$ gives the step $\kappa(\ell,v,T)\to\kappa(P_\ell[v,T])$ of
$P'$, and $\kappa(h,v,T)$ is terminal.

(3) Let $P$ be the program machine of {prf:ref}`prop-turing-to-program-machine` for
$M$, $P'$ the machine of (2) for $P$, and $M'$ the Turing machine of
{prf:ref}`prop-program-to-turing-machine` for $P'$. As $e(\square)=0^n$,
$e(T_w)=T_{e(w)}$, so $\kappa$ maps the initial configuration of $P$ for $w$ to that of
$P'$ for $e(w)$. The right part of $e(T)$ is $e(T^+)$. By
{prf:ref}`thm-simulation-transition-systems`(3),
$M'(e(w))\simeq P'(e(w))\simeq e(P(w))\simeq e(M(w))$.
:::

:::{prf:proposition}
:label: prop-stack-to-program-machine

Let $P=(K,(\Gamma_k)_{k\in K},\Lambda,\ell_0,V,v_0,(P_\ell)_{\ell\in\Lambda})$ be a stack
machine. Let $\Theta$ be the set of the pairs $(b,(x_k)_{k\in K})$ with $b\in\{0,1\}$ and
$x_k\in\Gamma_k\cup\{\bot\}$; its blank is the pair with $b=0$ and $x_k=\bot$ for all $k$. For
a family $S$ of stacks let $T_S$ be the tape over $\Theta$ whose letter in the cell $i$ is
blank for $i<0$, and for $i\geq0$ is the pair $(b,(x_k)_k)$ with $b=1$ if and only if $i=0$,
and with $x_k$ the letter with the number $i+1$ of $S_k$ counted from the bottom, that is,
from the last letter of $S_k$, if $i<|S_k|$, and $x_k=\bot$ if $i\geq|S_k|$. There is a program
machine $\widehat{P}$ over $\Theta$, with a set of labels that contains $\Lambda$, with
initial label $\ell_0$, and with the same $V$ and $v_0$, such that
$\chi(\ell,v,S)=(\ell,v,T_S)$, $\ell\in\Lambda\cup\{h\}$, is a simulation of $P$ in
$\widehat{P}$. If $P$ is finite, so is $\widehat{P}$. Consequently, for every family $S$
of stacks, $\widehat{P}$ halts from $(\ell_0,v_0,T_S)$ if and only if $P$ halts from
$(\ell_0,v_0,S)$, and if the stacks at the end of the run of $P$ are $S'$, then the tape
at the end of the run of $\widehat{P}$ is $T_{S'}$.
:::

:::{prf:proof}
Let $\mathcal{S}$ be the set of all statements that occur in the statements $P_\ell$, these
included. Besides $\Lambda$, the labels of $\widehat{P}$ are new symbols
$\mathrm{go}_{\alpha,s}$ and $\mathrm{ret}_s$, not in $\Lambda$, for all
$\alpha\cdot s\in\mathcal{S}$ with a stack command $\alpha$. For $s\in\mathcal{S}$ let
$s^\circ$ be the statement obtained from
$s$ by replacing every largest part of the form $\alpha\cdot t$, $\alpha$ a stack command, by
$\mathrm{goto}_{\mathrm{go}_{\alpha,t}}$; so $\mathrm{halt}^\circ=\mathrm{halt}$,
$(\mathrm{goto}_l)^\circ=\mathrm{goto}_l$, $(\mathrm{set}_g\cdot s)^\circ=\mathrm{set}_g\cdot
s^\circ$, $\mathrm{if}_p(s_1,s_0)^\circ=\mathrm{if}_p(s_1^\circ,s_0^\circ)$, and
$(\alpha\cdot s)^\circ=\mathrm{goto}_{\mathrm{go}_{\alpha,s}}$, where the maps $l$, $g$, and
$p$ do not depend on the letter read.

The statement of $\widehat{P}$ for $\ell\in\Lambda$ is $(P_\ell)^\circ$. The statement for
$\mathrm{go}_{\alpha,s}$, where $\alpha$ is a command for the stack $k$, is
$$
\mathrm{if}_p(R\cdot\mathrm{goto}_{\mathrm{go}_{\alpha,s}},\ \alpha^\circ),\qquad
p((b,x),v)=1\text{ if and only if }x_k\neq\bot,
$$
that is, it moves to the right until it finds $x_k=\bot$, and then executes the statement
$\alpha^\circ$, which is
$$
\begin{aligned}
&\mathrm{write}_{f'}\cdot\mathrm{goto}_{\mathrm{ret}_s}&&
\text{for }\alpha=\mathrm{push}_{k,f},\\
&L\cdot\mathrm{set}_{g'}\cdot R\cdot\mathrm{goto}_{\mathrm{ret}_s}&&
\text{for }\alpha=\mathrm{peek}_{k,g},\\
&\mathrm{if}_{q}(\mathrm{set}_{g'}\cdot\mathrm{goto}_{\mathrm{ret}_s},\
L\cdot\mathrm{set}_{g'}\cdot\mathrm{write}_{f'}\cdot\mathrm{goto}_{\mathrm{ret}_s})&&
\text{for }\alpha=\mathrm{pop}_{k,g}.
\end{aligned}
$$
Here $g'((b,x),v)=g(v,x_k)$ and $q((b,x),v)=b$; the letter $f'((b,x),v)$ arises from $(b,x)$
if $x_k$ is replaced by $f(v)$, for $\alpha=\mathrm{push}_{k,f}$, and by $\bot$, for
$\alpha=\mathrm{pop}_{k,g}$. The statement for $\mathrm{ret}_s$ is
$\mathrm{if}_q(s^\circ,\ L\cdot\mathrm{goto}_{\mathrm{ret}_s})$.

*First claim.* Let $\alpha\cdot s\in\mathcal{S}$, $v\in V$, $S$ a family of stacks, and
let $(v',S')$ be the value and the stacks after the command $\alpha$, as in
{prf:ref}`def-stack-machine`. Then
$(\mathrm{go}_{\alpha,s},v,T_S)\to^+s^\circ[v',T_{S'}]$. Let $m=|S_k|$. The component $x_k$ is
different from $\bot$ in the cells $0,\dots,m-1$ of $T_S$, and it is $\bot$ in the cell $m$. So
after $m$ steps the configuration is $(\mathrm{go}_{\alpha,s},v,R^mT_S)$, and in the next step
$\alpha^\circ$ is executed with the head in the cell $m$. We show that this step leads to
$(\mathrm{ret}_s,v',R^jT_{S'})$ for some $j\geq0$. For $\mathrm{push}_{k,f}$ the component $x_k$
in the cell $m$ becomes $f(v)$, which turns $T_S$ into $T_{S'}$, and $j=m$. For
$\mathrm{peek}_{k,g}$ the component $x_k$ is read in the cell $m-1$. It is
$\operatorname{top}(S_k)$ if $m>0$, and if $m=0$, then the cell $-1$ is blank and
$x_k=\bot=\operatorname{top}(S_k)$. So $v'=g(v,\operatorname{top}(S_k))$, $S'=S$, and $j=m$. Let
$\alpha=\mathrm{pop}_{k,g}$. If $m=0$, then $b=1$ in the cell $m$, the variable becomes
$g(v,\bot)=v'$, $S'=S$, and $j=0$. If $m>0$, then $b=0$ in the cell $m$, the letter
$\operatorname{top}(S_k)$ is read in the cell $m-1$ and replaced by $\bot$, which turns $T_S$
into $T_{S'}$, and $j=m-1$. Finally, $b=1$ only in the cell $0$ of $T_{S'}$. So from
$(\mathrm{ret}_s,v',R^jT_{S'})$ the machine moves in $j$ steps to
$(\mathrm{ret}_s,v',T_{S'})$, and the next step leads to $s^\circ[v',T_{S'}]$.

*Second claim.* For all $s\in\mathcal{S}$, $v\in V$, and families $S$ of stacks,
$s^\circ[v,T_S]\to^*\chi(s[v,S])$. We use induction on $s$. For $\mathrm{halt}$ and
$\mathrm{goto}_l$ both sides are equal. For $\mathrm{set}_g\cdot s$ and
$\mathrm{if}_p(s_1,s_0)$ the claim is the induction hypothesis. For $\alpha\cdot s$ with a
stack command $\alpha$ and with $v'$ and $S'$ as in the first claim,
$$
(\alpha\cdot s)^\circ[v,T_S]=(\mathrm{go}_{\alpha,s},v,T_S)\to^+s^\circ[v',T_{S'}]\to^*
\chi(s[v',S'])=\chi((\alpha\cdot s)[v,S]).
$$

If $\ell\in\Lambda$, then $\chi(\ell,v,S)\to(P_\ell)^\circ[v,T_S]\to^*\chi(P_\ell[v,S])$ by the
second claim, and $\chi(h,v,S)$ is terminal. So $\chi$ is a simulation. If $P$ is finite,
then $\mathcal{S}$ and $\Theta$ are finite, so $\widehat{P}$ is finite. The last assertion is
{prf:ref}`thm-simulation-transition-systems`(3).
:::

:::{prf:definition} Computing a function of words
:label: def-turing-computable-words

Let $\Sigma$ be a finite set, $D\subseteq\Sigma^*$, and $F\colon\subseteq D\to\Sigma^*$ a
partial function. A finite Turing machine or a finite program machine $M$ over a set
$\Gamma\supseteq\Sigma$, whose blank is not in $\Sigma$, *computes* $F$ if for every
$w\in D$ the machine halts on $w$ if and only if $F(w)\downarrow$, and in this case
$M(w)=(a_1,\dots,a_m,\square,\square,\dots)$, where $F(w)=a_1\cdots a_m$. A finite stack
machine $P$ computes $F$ with the stack $k$ if $\Sigma\subseteq\Gamma_k$ and for every
$w\in D$ the machine halts from $(\ell_0,v_0,[w]_k)$ if and only if $F(w)\downarrow$, and in
this case the stacks at the end are $[F(w)]_k$.
:::

:::{prf:theorem} Equivalence of the machine models
:label: thm-turing-model-equivalence

Let $\Sigma$ be a finite set, $D\subseteq\Sigma^*$, and $F\colon\subseteq D\to\Sigma^*$ a
partial function. The following are equivalent:

1. some finite Turing machine computes $F$;
1. some finite program machine computes $F$;
1. some finite stack machine computes $F$.
:::

:::{prf:proof}
(1) and (2) are equivalent by {prf:ref}`prop-program-to-turing-machine`
and {prf:ref}`prop-turing-to-program-machine`, as the machines constructed there have the same
alphabet and the same results.

(2) implies (3). Let $P=(\Lambda,\ell_0,V,v_0,(P_\ell)_\ell)$ be a finite program machine over
$\Gamma$ that computes $F$. The labels added below are distinct from one another and from
the labels of $P$. We construct a stack machine with three stacks $l$, $r$, and $e$,
each with the alphabet $\Gamma$. Its variable has three components
$(v,x,u)\in V\times\Gamma\times(\Gamma\cup\{\bot\})$, with initial value
$(v_0,\square,\bot)$. Here $x$ is the letter read by $P$, and $u$ receives the
letters popped after the simulation of $P$ has ended. We say that $(x,S)$ represents
the tape $T$ if $x=T(0)$, $S_e=\varepsilon$, and for every $i\geq1$ the letter with the number $i$ of $S_r$, counted
from the top, is $T(i)$ and that of $S_l$ is $T(-i)$, where a letter that does not exist
counts as $\square$. The statements of $P$ are translated as follows. The commands $\mathrm{write}_f$ and
$\mathrm{set}_g$ become changes of the variable, $(v,x)\mapsto(v,f(x,v))$ and
$(v,x)\mapsto(g(x,v),x)$; $\mathrm{if}_p$ and $\mathrm{goto}_l$ are kept, with the maps
applied to $(x,v)$; $R$ becomes: push $x$ on $l$ and pop a letter from $r$ into $x$, where
$\bot$ is replaced by $\square$; $L$ becomes the same with $l$ and $r$ exchanged; and
$\mathrm{halt}$ becomes a jump to a new label $\ell_1$. All these commands act on the pair
$(v,x)$ as described and leave $u$ unchanged. By induction on $s$, if $(x,S)$
represents $T$ and $s[v,T]=(\ell,v',T')$, then the execution of the translation of $s$ from
$(v,x,u)$ and $S$ leads to the label $\ell$, or $\ell_1$ if $\ell=h$, to a value $(v',x',u)$,
and to stacks $S'$ such that $(x',S')$ represents $T'$.

The machine begins with a new label, at which it pops a letter from $r$ into $x$, again with
$\square$ for $\bot$, and jumps to $\ell_0$. If it is started with $[w]_r$, then after this
step $(x,S)$ represents $T_w$, and the machine makes the same steps as $P$. If $P$ halts, the
stack machine reaches $\ell_1$, and $(x,S)$ represents a tape $T$ with right part
$(a_1,\dots,a_m,\square,\dots)$, where $F(w)=a_1\cdots a_m$. At $\ell_1$ it pushes $x$ on
$r$, so that $r$ contains $F(w)\square^j$ for some $j\geq0$. It repeatedly pops a letter
from $r$ into $u$ and, unless $u=\bot$, pushes it on $e$. It then repeatedly pops a letter
from $e$ into $u$ and, unless $u$ is $\bot$ or $\square$, pushes it on $r$. Each loop
ends when $u=\bot$, which happens exactly when its stack is empty; a popped blank does
not end it. Finally it repeatedly pops
from $l$ into $u$ until $u=\bot$, and halts. The stacks are now $[F(w)]_r$, because
$\square$ does not occur in $F(w)$. Each of these three tasks is a loop at one label.
So the stack machine computes $F$ with the stack $r$.

(3) implies (2). Let $P$ be a finite stack machine that computes $F$ with the stack $k$. Let
$P_1$ be the following stack machine with one more stack $t$, with the alphabet $\Gamma_k$,
and with an auxiliary variable component $u\in\Gamma_k\cup\{\bot\}$, initially $\bot$.
It moves the letters of $t$ one by one to $k$: it repeatedly pops a letter from $t$ into
$u$ and, unless $u=\bot$, pushes it on $k$. When $u=\bot$, it sets the original variable
to $v_0$ and works like $P$, ignoring and preserving the auxiliary component. Instead of
halting, it moves the letters of $k$ to $t$ in the same way, and halts when $u=\bot$. Moving all letters of a stack to an empty stack reverses the word. So for
$w\in D$ the machine $P_1$ halts from the stacks $[w^R]_t$ if and only if $F(w)\downarrow$,
and then the stacks at the end are $[F(w)^R]_t$.

Let $\widehat{P}_1$ be the program machine over $\Theta$ of
{prf:ref}`prop-stack-to-program-machine` for $P_1$. The bottom letter of $w^R$ is the
first letter of $w$. So the tape that belongs to the stacks $[w^R]_t$ has the component
$x_t=a_{i+1}$ in the cell $i$ for $0\leq i<n$, where $w=a_1\cdots a_n$; it has $b=1$ in the
cell $0$, and all its other components are $0$ and $\bot$. We describe a program machine
$P_2$ over the disjoint union of $\Theta$ and $\Sigma$, whose blank $\square$ is that of
$\Theta$. It has the variable and the initial value of $\widehat{P}_1$, begins on the tape $T_w$,
and works in three parts, with new labels for the first and third parts. We identify the
alphabets with their copies in the disjoint union. The commands can be completed
arbitrarily on letters that are never read in the runs described below.

In the first part it replaces $T_w$ by the tape that belongs to $[w^R]_t$. In the cell $0$ it
writes the letter of $\Theta$ with $b=1$, with $x_t=a$ if it reads $a\in\Sigma$ and $x_t=\bot$
if it reads $\square$, and with all other components $\bot$, and moves to the right. As long as
it reads a letter $a\in\Sigma$, it replaces it by the letter of $\Theta$ with $b=0$, $x_t=a$, and
all other components $\bot$, and moves to the right. When it reads $\square$, it moves to the
left until it reads a letter with $b=1$, which is in the cell $0$.

In the second part it works like $\widehat{P}_1$, with every halt replaced by a jump to
the third part. It reaches the third part if and only if
$F(w)\downarrow$, and then the tape is the one that belongs to $[F(w)^R]_t$. The cells $i$
with $0\leq i<\max(1,|F(w)|)$ of this tape are not blank and all others are blank. In the
third part the machine moves to the right until it reads $\square$, and then to the left; on
its way to the left it replaces every letter by its component $x_t$, with $\square$ in place
of $\bot$, and it halts as soon as it has replaced a letter with $b=1$. (The component $x_t$
of these letters is in $\Sigma$ or $\bot$, as $F(w)\in\Sigma^*$.) It is then in the cell
$0$, and the tape is $T_{F(w)}$. So $P_2$ computes $F$.
:::

(sec-turing-computable-functions)=
## Turing computable functions

{prf:ref}`thm-turing-model-equivalence` applies to functions of natural numbers after
these have been written as words.

:::{prf:definition} Turing computable function
:label: def-turing-computable-function

For $x\in\mathbb{N}$ let $\mathrm{bin}(x)$ be the word over $\{0,1\}$ that consists of the
binary digits of $x$, the digit of least value first, without digits $0$ at the end, so that
$\mathrm{bin}(0)=\varepsilon$ and $\mathrm{bin}(6)=011$. Let $\mathbb{N}^*$ be the set of
finite sequences of natural numbers. The *code* of $v=(x_1,\dots,x_n)\in\mathbb{N}^*$ is
the word
$$
\beta(v)=\mathrm{bin}(x_1)\,c\,\mathrm{bin}(x_2)\,c\cdots\mathrm{bin}(x_n)\,c
$$
over the alphabet $\{0,1,c\}$ with three letters. The map $\beta$ is injective, since the
letters $c$ show where the words $\mathrm{bin}(x_i)$ end. A partial function
$F\colon\subseteq\mathbb{N}^*\to\mathbb{N}^*$ is computed by a machine if the partial function
$\beta(v)\mapsto\beta(F(v))$ with the set of inputs $D=\{\beta(v):v\in\mathbb{N}^*\}$ is
computed by it in the sense of {prf:ref}`def-turing-computable-words`. A partial
function $f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ is *Turing computable* if the partial
function $\beta(x_1,\dots,x_n)\mapsto\beta(f(x_1,\dots,x_n))$ with the set of inputs
$D=\{\beta(v):v\in\mathbb{N}^n\}$ is computed by a finite Turing machine.
:::

Elsewhere the number $x$ is often written as a block of $x$ letters $1$
instead.

The proof that partial recursive functions are Turing computable goes through a class of
operations on finite sequences, which avoids the composition of functions of several
variables.

:::{prf:definition}
:label: def-sequence-functions

For $v=(x_1,\dots,x_n)\in\mathbb{N}^*$ with $n\geq1$ put $\mathrm{hd}(v)=x_1$ and
$\mathrm{tl}(v)=(x_2,\dots,x_n)$. For the empty sequence $()$ put $\mathrm{hd}(())=0$ and
$\mathrm{tl}(())=()$. For $x\in\mathbb{N}$ let $x\frown v=(x,x_1,\dots,x_n)$. Let $\mathcal{C}$
be the smallest class of partial functions from $\mathbb{N}^*$ to $\mathbb{N}^*$ that contains
the functions
$$
\mathrm{Z}(v)=0\frown v,\qquad\mathrm{S}(v)=(\mathrm{hd}(v)+1),\qquad\mathrm{tl}
$$
and with $F$ and $G$ also the following partial functions, whose values at $v$ are defined
when all values of $F$ and $G$ that are used are defined:

1. $F\circ G$, with $(F\circ G)(v)=F(G(v))$;
1. $\langle F,G\rangle$, with $\langle F,G\rangle(v)=\mathrm{hd}(F(v))\frown G(v)$;
1. $[F\,|\,G]$, with $[F\,|\,G](v)=F(\mathrm{tl}(v))$ if $\mathrm{hd}(v)=0$, and
   $[F\,|\,G](v)=G((\mathrm{hd}(v)-1)\frown\mathrm{tl}(v))$ if $\mathrm{hd}(v)>0$;
1. $F^\infty$, defined as follows. Let $w_0=F(v)$ and, as long as $\mathrm{hd}(w_i)>0$,
   $w_{i+1}=F(\mathrm{tl}(w_i))$. If there is $n$ such that $w_0,\dots,w_n$ are defined and
   $\mathrm{hd}(w_n)=0$, then $F^\infty(v)=\mathrm{tl}(w_n)$; otherwise
   $F^\infty(v)\uparrow$.
:::

:::{prf:theorem}
:label: thm-partial-recursive-sequence-functions

For every partial recursive function $f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ there is
$F\in\mathcal{C}$ such that, for all $x_1,\dots,x_n\in\mathbb{N}$,
$F(x_1,\dots,x_n)\downarrow$ if and only if $f(x_1,\dots,x_n)\downarrow$, and in this case
$F(x_1,\dots,x_n)$ is the sequence $(f(x_1,\dots,x_n))$ with one term.
:::

:::{prf:proof}
We say that $F$ represents $f$ if it has the property of the theorem. The following functions
are in $\mathcal{C}$. The constant function $\mathrm{nil}=\mathrm{tl}\circ\mathrm{S}$ has the
value $()$, and $\mathrm{id}=\mathrm{tl}\circ\mathrm{Z}$ is the identity. The function
$\mathrm{first}=\langle\mathrm{id},\mathrm{nil}\rangle$ maps $v$ to $(\mathrm{hd}(v))$, and the
constant functions $\mathrm{zero}=\langle\mathrm{Z},\mathrm{nil}\rangle$ and
$\mathrm{one}=\mathrm{S}\circ\mathrm{Z}$ have the values $(0)$ and $(1)$. The function
$\mathrm{pred}=[\mathrm{zero}\,|\,\mathrm{first}]$ maps $v$ to $(0)$ if $\mathrm{hd}(v)=0$ and
to $(\mathrm{hd}(v)-1)$ otherwise. The function $\mathrm{first}\circ\mathrm{tl}^{i-1}$ maps
$(x_1,\dots,x_n)$ to $(x_i)$ for $1\leq i\leq n$, where $\mathrm{tl}^{i-1}$ is the composition
of $i-1$ functions $\mathrm{tl}$. For $G_1,\dots,G_m,G\in\mathcal{C}$ put
$\langle G_1,\dots,G_m,G\rangle=\langle G_1,\langle G_2,\dots\langle G_m,G\rangle\dots
\rangle\rangle$; its value at $v$ is
$\mathrm{hd}(G_1(v))\frown\cdots\frown\mathrm{hd}(G_m(v))\frown G(v)$.

We use induction on the definition of $f$ from the function of $0$ variables with value $0$,
the successor function, and the projections by composition, primitive recursion, and
minimisation. The zero function, the successor function, and the projections are
represented by $\mathrm{zero}$, $\mathrm{S}$, and
$\mathrm{first}\circ\mathrm{tl}^{i-1}$. If $F$ represents $f$ and $G_j$ represents $g_j$ for
$1\leq j\leq m$, then $F\circ\langle G_1,\dots,G_m,\mathrm{nil}\rangle$ represents
$f(g_1(\bar x),\dots,g_m(\bar x))$.

*Primitive recursion.* Let $h(0,\bar x)\simeq f(\bar x)$ and
$h(a+1,\bar x)\simeq g(a,h(a,\bar x),\bar x)$, and let $F$ and $G$ represent $f$ and $g$. Let
$$
H=[\,\langle\mathrm{zero},\mathrm{first}\circ\mathrm{tl}\rangle\,|\,
\langle\mathrm{one},\mathrm{first},\mathrm{S}\circ\mathrm{tl},G\circ\mathrm{tl},
\mathrm{tl}^3\rangle\,].
$$
By the definitions, for all $a,b,y\in\mathbb{N}$ and all $\bar x$,
$$
H(0,a,y,\bar x)=(0,y),\qquad H(b+1,a,y,\bar x)\simeq(1,b,a+1,g(a,y,\bar x),\bar x).
$$
So $H^\infty$, started at $(b,a,y,\bar x)$, repeats the change of $(b,a,y,\bar x)$ into
$(b-1,a+1,g(a,y,\bar x),\bar x)$ until $b=0$ and then has the value $(y)$. If $y=h(a,\bar x)$ at
the beginning, this equality holds at every stage, with the current $a$ and $y$. Hence
$H^\infty(n,0,f(\bar x),\bar x)\simeq(h(n,\bar x))$, and it is undefined if some value of
$g$ that is needed is undefined, that is, if $h(n,\bar x)\uparrow$. So
$H^\infty\circ\langle\mathrm{first},\mathrm{zero},F\circ\mathrm{tl},\mathrm{tl}\rangle$, whose
inner function maps $(n,\bar x)$ to $(n,0,f(\bar x),\bar x)$, represents $h$.

*Minimisation.* Let $h(\bar x)$ be the least $y$ such that $g(y,\bar x)=0$ and
$g(z,\bar x)$ is defined and different from $0$ for all $z<y$, undefined if there is no such
$y$, and let $G$ represent $g$. Let $H=\langle G,\mathrm{S},\mathrm{tl}\rangle$, so that
$H(y,\bar x)\simeq(g(y,\bar x),y+1,\bar x)$. Then $H^\infty$, started at $(0,\bar x)$, passes
from $(y,\bar x)$ to $(y+1,\bar x)$ as long as $g(y,\bar x)$ is defined and positive, and it has
the value $(y+1,\bar x)$ at the first $y$ with $g(y,\bar x)=0$. So
$\mathrm{pred}\circ H^\infty\circ\mathrm{Z}$ represents $h$.
:::

:::{prf:theorem}
:label: thm-sequence-functions-stack-machines

Every partial function $F\in\mathcal{C}$ is computed by a finite stack machine.
:::

:::{prf:proof}
We construct a finite stack machine for every $F\in\mathcal{C}$, by induction on the
definition of $\mathcal{C}$. Its input and output stack is $m$, with the alphabet
$\{0,1,c\}$, and it may have further stacks with this alphabet. We have to show: if the
stacks are $[\beta(v)]_m$ at the beginning, the machine halts if and only if
$F(v)\downarrow$, and then the stacks at the end are $[\beta(F(v))]_m$. The machines perform
several tasks one after the other; two machines are put in succession if
$\mathrm{halt}$ in the first is replaced by a jump to the initial label of the second, with
the variable set to its initial value. Since the values in the variable and the labels are
used for one task at a time, finite sets suffice. The following tasks are loops at one label
that pop a letter from a stack $i$ in every step:

(a) Move $i$ to $j$: push every letter popped from $i$ on $j$, until $i$ is empty. This
changes $S_j$ to $S_i^RS_j$ and empties $i$. The letters can also be pushed on two stacks $j$
and $j'$.

(b) Move $i$ to $j$ up to $c$: the same, but the task ends when a letter $c$ has been popped,
which is not pushed, or when $i$ is empty.

(c) Remove the letters of $i$, all of them or up to and including the first $c$.

$\mathrm{Z}$: push $c$ on $m$, as $\beta(0\frown v)=c\beta(v)$. $\mathrm{tl}$: remove the
letters of $m$ up to and including the first $c$; if $v=()$, then $m$ is empty and stays
empty.

$\mathrm{S}$: let $x=\mathrm{hd}(v)$. Pop letters from $m$; as long as the letter popped is
$1$, push $0$ on a further stack $e$. If the first other letter is $0$, push $1$ on $e$ and
move $m$ to $e$ up to $c$; if it is $c$ or $m$ is empty, push $1$ on $e$. Now $e$ contains
$\mathrm{bin}(x+1)^R$, because adding $1$ changes the digits $1^j0u$ to $0^j1u$ and $1^j$ to
$0^j1$. Remove all letters of $m$, push $c$ on $m$, and move $e$ to $m$. The stack $m$ contains
$\mathrm{bin}(x+1)c=\beta(\mathrm{S}(v))$.

$F\circ G$: put the machines for $G$ and for $F$ in succession; the further stacks are empty
when the second begins. If $G(v)\uparrow$, the first does not halt.

$\langle F,G\rangle$: let $s$, $d$, and $e$ be stacks that the machines for $F$ and $G$ do not
use. Move $m$ to $e$ and then $e$ to $m$ and $s$, so that $m$ and $s$ both contain $\beta(v)$.
Work like the machine for $F$; if it halts, $m$ contains $\beta(F(v))$. Move $m$ to $d$ up to
$c$, so that $d$ contains $\mathrm{bin}(x)^R$ for $x=\mathrm{hd}(F(v))$, and remove all letters
of $m$. Move $s$ to $e$ and $e$ to $m$; now $m$ contains $\beta(v)$ and $s$ and $e$ are empty.
Work like the machine for $G$; if it halts, $m$ contains $\beta(G(v))$. Push $c$ on $m$ and move
$d$ to $m$. Then $m$ contains $\mathrm{bin}(x)c\beta(G(v))=\beta(\langle F,G\rangle(v))$, and
the other stacks are empty.

$[F\,|\,G]$: look at the top letter of $m$. If it is $c$ or $m$ is empty, then
$\mathrm{hd}(v)=0$; pop $c$, so that $m$ contains $\beta(\mathrm{tl}(v))$, and work like the
machine for $F$. Otherwise $x=\mathrm{hd}(v)>0$ and $\mathrm{bin}(x)=0^j1u$ with $j\geq0$. Pop
letters from $m$; as long as the letter popped is $0$, push $1$ on $e$. After the first $1$
look at the next letter, and if it is not $c$, push $0$ on $e$. Then move $e$ to $m$. If
$u\neq\varepsilon$, then $m$ now begins with $1^j0u=\mathrm{bin}(x-1)$, and if
$u=\varepsilon$, with $1^j=\mathrm{bin}(x-1)$. So $m$ contains
$\beta((x-1)\frown\mathrm{tl}(v))$. Work like the machine for $G$.

$F^\infty$: work like the machine for $F$; if it halts, $m$ contains $\beta(w)$ with
$w=F(v)$. Look at the top letter of $m$. If it is $c$ or $m$ is empty, then
$\mathrm{hd}(w)=0$; pop $c$ and halt, with $\beta(\mathrm{tl}(w))$ on $m$. Otherwise
$\mathrm{hd}(w)>0$; remove the letters of $m$ up to and including the first $c$, so that $m$
contains $\beta(\mathrm{tl}(w))$, and begin again. By the definition of $F^\infty$, this
machine halts if and only if $F^\infty(v)\downarrow$, with the code of this value.
:::

:::{prf:theorem}
:label: thm-turing-computes-partial-recursive

Let $n\in\mathbb{N}$. For a partial function $f\colon\subseteq\mathbb{N}^n\to\mathbb{N}$ the
following are equivalent:

1. $f$ is partial recursive;
1. $f$ is Turing computable;
1. the partial function $\beta(x_1,\dots,x_n)\mapsto\beta(f(x_1,\dots,x_n))$ is computed by
   a finite stack machine.

:::

:::{prf:proof}
(1) implies (3) by {prf:ref}`thm-partial-recursive-sequence-functions`
and {prf:ref}`thm-sequence-functions-stack-machines`, and (3) is equivalent to (2) by
{prf:ref}`thm-turing-model-equivalence`.

(2) implies (1). Let $M=(Q,q_0,\mu)$ be a finite Turing machine over $\Gamma$ that computes
$\beta(\bar x)\mapsto\beta(f(\bar x))$. By {prf:ref}`prop-turing-machine-states`(2) we
may rename the states and the letters, and so assume that $Q=\{0,\dots,N-1\}$, $q_0=0$,
$\Gamma=\{0,\dots,d-1\}$, and $\square=0$; here $d\geq2$. A tape $T$ is coded by the two numbers
$$
A=\sum_{i\geq0}T(-1-i)d^i,\qquad B=\sum_{i\geq0}T(i)d^i,
$$
which determine $T$, since the expansion of a number to the base $d$ is unique. The letter
read is the remainder $B\bmod d$. The numbers that belong to $RT$, $LT$, and $W_aT$ are
$$
\begin{aligned}
&\bigl(dA+(B\bmod d),\ \lfloor B/d\rfloor\bigr),\\
&\bigl(\lfloor A/d\rfloor,\ dB+(A\bmod d)\bigr),\\
&\bigl(A,\ B-(B\bmod d)+a\bigr).
\end{aligned}
$$
So there are primitive recursive functions of $(q,A,B)$ that give the state and the two
numbers after one step of $M$, defined by cases according to the finitely many values of $q$
and $B\bmod d$; if $\mu(q,B\bmod d)\uparrow$, let them give $(q,A,B)$ again. The relation
$\mu(q,B\bmod d)\uparrow$ is primitive recursive too.

The initial tape $T_{\beta(\bar x)}$ has the numbers $A=0$ and $B=b(\bar x)$, where $b$ is
primitive recursive. Indeed, the length $|\mathrm{bin}(x)|$ is the least $j\leq x$ with
$x<2^j$, and the digit of $x$ with the number $j$ is $\lfloor x/2^j\rfloor\bmod2$. So
$$
b(x)=\sum_{j<|\mathrm{bin}(x)|}\delta(x,j)\,d^j+\hat c\,d^{|\mathrm{bin}(x)|}
$$
is primitive recursive, where $\hat c$ is the number in $\Gamma$ of the letter $c$ and
$\delta(x,j)$ that of the letter $0$ or $1$ that is the digit of $x$ with the number $j$; and
$b(x_1,\dots,x_n)=b(x_1)+d^{|\mathrm{bin}(x_1)|+1}b(x_2,\dots,x_n)$, with the value $0$ for the
empty sequence.

By primitive recursion on $t$, carried out for the triple $(q,A,B)$ coded as one number by a
pairing function, there are primitive recursive functions $q(t,\bar x)$, $A(t,\bar x)$, and
$B(t,\bar x)$ that give the configuration after $t$ steps of $M$ on $\beta(\bar x)$, or the
last configuration if $M$ has halted earlier. Let $t(\bar x)$ be the least $t$ such that the
configuration after $t$ steps is terminal. This is a partial recursive function, defined by
minimisation, and $t(\bar x)\downarrow$ if and only if $M$ halts on $\beta(\bar x)$, that is,
$f(\bar x)\downarrow$. In this case the right part of the last tape is that of $T_{\beta(y)}$ for
$y=f(\bar x)$, so $B(t(\bar x),\bar x)=b(y)$. The number $b(y)$ determines the sequence
$T_{\beta(y)}^+$, hence the word $\beta(y)$, in which the blank does not occur, and hence
$y$. So $f(\bar x)$ is the least $y$ with $b(y)=B(t(\bar x),\bar x)$. So $f$ is
partial recursive.
:::

(sec-polynomial-time-computation)=
## Computation in polynomial time

:::{prf:definition} Encoding
:label: def-encoding-words

Let $X$ and $A$ be sets. An *encoding* of $X$ over the alphabet $A$ is a map
$e\colon X\to A^*$ for which there is a partial function $d\colon\subseteq A^*\to X$, the
decoding, with $d(e(x))=x$ for every $x\in X$. Such a map $d$ exists if and only if $e$ is
injective.
:::

:::{prf:proposition}
:label: prop-encodings-examples

Let $X$, $Y$, $A$, and $B$ be sets.

1. The following maps are encodings: $x\mapsto\mathrm{bin}(x)$ and $x\mapsto1^x$, of
   $\mathbb{N}$ over $\{0,1\}$; the map $\{0,1\}\to\{0,1\}^*$ that sends a letter to the word
   with this letter; the identity of $A^*$, of the set $A^*$ over $A$.
1. If $e$ is an encoding of $X$ over $A$ and $e'$ an encoding of $Y$ over $B$, then
   $(x,y)\mapsto e(x)e'(y)$ is an encoding of $X\times Y$ over the disjoint union of $A$ and
   $B$.
1. If $A$ is countable and $X$ has an encoding over $A$, then $X$ is countable.
:::

:::{prf:proof}
(1) A number is determined by its binary digits and by the length of the word $1^x$. The last
two maps are injective.
(2) The word $e(x)$ consists of the letters from $A$ of the word $e(x)e'(y)$, and $e'(y)$ of
the letters from $B$. So $e(x)$ and $e'(y)$, and therefore $x$ and $y$, are determined by
$e(x)e'(y)$.
(3) If $A$ is countable, the set $A^*$ is countable, as the union of the countable sets of
words of length $n$, $n\in\mathbb{N}$, and $e$ is an injective map of $X$ into it.
:::

:::{prf:definition} Computation in polynomial time
:label: def-polynomial-time-computable

Let $e_X\colon X\to A^*$ and $e_Y\colon Y\to B^*$ be encodings over finite alphabets, and let
$t\colon\mathbb{N}\to\mathbb{N}$. A function $f\colon X\to Y$ is *computable in time $t$*
(with respect to $e_X$ and $e_Y$) if there are a finite stack machine
$P=(K,(\Gamma_k)_{k\in K},\Lambda,\ell_0,V,v_0,(P_\ell)_{\ell\in\Lambda})$ and stacks
$i,o\in K$, possibly equal, with $\Gamma_i=A$ and $\Gamma_o=B$, such that for every $x\in X$
there is $n\leq t(|e_X(x)|)$ with
$$
(\ell_0,v_0,[e_X(x)]_i)\to^n(h,v_0,[e_Y(f(x))]_o).
$$
The function $f$ is *computable in polynomial time* if it is computable in time $t$ for a
polynomial $t(n)=c_0+c_1n+\dots+c_rn^r$ with coefficients $c_j\in\mathbb{N}$.
:::

Elsewhere the running time is often defined for functions from $\{0,1\}^*$ to itself and for
Turing machines with several tapes. Up to polynomial factors in the time, the classes do not
depend on the kind of machine; {prf:ref}`prop-polynomial-time-functions`(3) is an instance.

:::{prf:proposition}
:label: prop-polynomial-time-functions

Let $e_X$, $e_Y$, and $e_Z$ be encodings of sets $X$, $Y$, and $Z$ over finite alphabets.

1. The identity $X\to X$ is computable in polynomial time, and in fact in time $1$.
1. If $f\colon X\to Y$ and $g\colon Y\to Z$ are computable in polynomial time, so is
   $g\circ f\colon X\to Z$.
1. Let $A$ be a finite set. A function $F\colon A^*\to A^*$ is computable in polynomial time,
   with respect to the identity of $A^*$ as the encoding on both sides, if and only if there are
   a finite Turing machine $M$ that computes $F$ and a polynomial $p$ with coefficients in
   $\mathbb{N}$ such that $M$ halts on every $w\in A^*$ after at most $p(|w|)$ steps.
:::

:::{prf:proof}
If $p$ is a polynomial with coefficients in $\mathbb{N}$, then $m\leq n$ implies
$p(m)\leq p(n)$, and sums, products, and compositions of such polynomials are such polynomials. For
a finite stack machine let $c$ be the largest number of commands in one of its statements. In
one step each of these commands is executed at most once. So if the stacks have at most $n$
letters in total at the beginning, they have at most $n+ct$ after $t$ steps.

(1) Take one stack, one label, and one value of the variable, and the statement
$\mathrm{halt}$.

(2) Let $P$ and $P'$ be stack machines that compute $f$ and $g$ in times $t$ and $t'$,
polynomials as in {prf:ref}`def-polynomial-time-computable`, with input and output stacks
$i$, $o$ and $i'$, $o'$. We rename the stacks and labels so that $i'=o$ is the only common stack
and there are no common labels. The machine with the stacks of both, the labels of both, the
variable in $V\times V'$, and the initial label of $P$ works like $P$ with the first component
of the variable, and where $P$ halts, it jumps to the initial label of $P'$ and works like $P'$
with the second component. It computes $g\circ f$, with the input stack $i$ and the output
stack $o'$, and needs at most $t(n)+t'(|e_Y(f(x))|)$ steps, where $n=|e_X(x)|$. As
$|e_Y(f(x))|\leq n+ct(n)$, this is at most $t(n)+t'(n+ct(n))$, a polynomial in $n$.

(3) If $A=\varnothing$, then $A^*=\{\varepsilon\}$, $F$ is the identity, and it is computed in
polynomial time by (1) and by a Turing machine without instructions. Let $A\neq\varnothing$. We
count the steps in the proof of {prf:ref}`thm-turing-model-equivalence`. Let $M$ be a Turing
machine as in the proposition. The program machine of
{prf:ref}`prop-turing-to-program-machine` needs at most $3$ steps for each step of $M$,
and at most one more at the beginning. The stack machine constructed in the proof that (2)
implies (3) makes one step for each step of the program machine and one step at the
beginning. At the end it makes at most a constant number of steps for each letter on its
stacks and a constant number of further steps, and the number of these letters is at most
$|w|+c(3p(|w|)+2)$. So its time is bounded by a polynomial in $|w|$. To obtain the alphabet $A$
for the input and output stack and the initial value of the variable at the end, we add a
stack with the alphabet $A$; its letters are moved to $e$ and then to $r$ at the beginning,
and those of $r$ to $e$ and then to it at the end, and at last the variable is set to
its initial value. This adds at most a constant number of steps for each letter.

Let $F$ be computable in polynomial time by a stack machine $P$. Moving, at the end, the
letters of the output stack to the input stack, through a third stack, gives a machine that
computes $F$ with one stack in the sense of {prf:ref}`def-turing-computable-words`,
still in polynomial time. The machine $P_1$ in the proof that (3) implies (2) also works in
polynomial time, and the number of letters on its stacks is bounded by a polynomial $q(n)$ in
the length $n$ of the input. By the proof of {prf:ref}`prop-stack-to-program-machine`, a
stack command of $P_1$ is simulated by at most $2q(n)+3$ steps of $\widehat{P}_1$, so that one
step of $P_1$ is simulated by at most $c(2q(n)+3)+1$ steps. The first and the third part of
$P_2$ take at most $2n+4$ and $2q(n)+4$ steps. So $P_2$ works in polynomial time. For one step
of $P_2$, the Turing machine of {prf:ref}`prop-program-to-turing-machine` makes one step
for every command $L$, $R$, or $\mathrm{write}_f$ that is executed and one step for the last
command, $\mathrm{goto}_l$ or $\mathrm{halt}$. The number of these steps is bounded by a
constant.
:::

% history

Turing described the machines that are now called Turing machines in 1936, to say what it means
that the digits of a real number can be calculated by finite means. The same paper constructs a
universal machine, which imitates every other machine whose table it is given, and derives from
it that Hilbert's decision problem for first-order logic is unsolvable {cite:p}`Turing1936`.
Independently, Post described in the same year a worker who marks boxes in an infinite row
according to a finite list of directions {cite:p}`Post1936`. In 1937 Turing proved that the
functions computed by these machines are the general recursive functions, and also the functions
definable in the $\lambda$-calculus of Church {cite:p}`Turing1937`; for total functions this is
the equivalence of (1) and (2) in {prf:ref}`thm-turing-computes-partial-recursive`. The machines
of {prf:ref}`def-turing-machine` have the form that Post gave them in 1947, in the proof that a
problem of Thue on words is unsolvable {cite:p}`Post1947`: the tape has no ends, a step either
writes or moves, and the machine halts where no instruction applies.

Shannon showed in 1956 that two letters suffice, as in {prf:ref}`prop-two-letter-alphabet`, and
that two states suffice as well if the alphabet may be large ({cite}`Shannon1956`; Section I.4,
p. 51 of {cite}`Odifreddi1989`). In the following years machines were described that are easier
to program. Wang replaced the table by a list of instructions with jumps in 1957
{cite:p}`Wang1957`; the program machines and the stack machines of this page develop this
idea. Shepherdson and Sturgis studied machines whose memory consists of registers for natural
numbers {cite:p}`ShepherdsonSturgis1963`.

The time that a computation takes became an object of the theory in 1965. Hartmanis and Stearns
classified the functions by the number of steps that a Turing machine with several tapes needs
{cite:p}`HartmanisStearns1965`, and Cobham and Edmonds proposed to take computation in
polynomial time as the mathematical form of what can be computed in practice
({cite}`Cobham1965`; {cite}`Edmonds1965`).

For the definitions compare the books of Downey {cite:p}`Downey2024` and Odifreddi
{cite:p}`Odifreddi1989`. The programs of Downey's programmable Turing machines are finite lists
of instructions without a variable (Definition 3.2.3 of {cite}`Downey2024`). Both authors write
the number $x$ as a block of $x$ letters $1$, where the text uses binary words (Definition 3.2.2
of {cite}`Downey2024`; Definition I.4.2 of {cite}`Odifreddi1989`). Odifreddi proves the
equivalence of (1) and (2) in {prf:ref}`thm-turing-computes-partial-recursive` for total
functions and attributes it to Turing (Theorem I.4.3 and Proposition I.7.9 of
{cite}`Odifreddi1989`). For partial functions it is the aim of Section 3.3.7 of
{cite}`Downey2024`; one direction is Exercise 3.3.6 there, and the other is contained in the
normal form theorem (Theorem 3.3.8 of {cite}`Downey2024`). Arora and Barak define the running
time for functions from $\{0,1\}^*$ to itself and for Turing machines with several tapes
(Definition 1.3 of {cite}`AroraBarak2009`), and discuss why the model matters only up to
polynomial factors (Section 1.3.1 of {cite}`AroraBarak2009`). That the functions computable in
polynomial time are closed under composition ({prf:ref}`prop-polynomial-time-functions`(2)) is
contained for these machines in the proof of Theorem 2.8 of {cite}`AroraBarak2009`.

% formalisation-note

The statements on this page are formalised in Mathlib, in two files of the directory
`Mathlib/Computability`, `StateTransition` (by Mario Carneiro, Pim Spelier,
and Daan van Gent) and `Encoding` (by Pim Spelier and Daan van Gent), and in the
files of its subdirectory `TuringMachine`: `Tape`, `Config`,
`ToPartrec`, `PostTuringMachine`, and `StackTuringMachine` are by Mario
Carneiro, and `Computable` is by Pim Spelier and Daan van Gent. The three kinds of
machines are called there TM0, TM1, and TM2. Not in Mathlib are
{prf:ref}`prop-two-letter-alphabet`(3), the simulation of a tape by stacks, which
proves that (2) implies (3) in {prf:ref}`thm-turing-model-equivalence`, the fact that
every Turing computable function is partial recursive
({prf:ref}`thm-turing-computes-partial-recursive`), and items (2) and (3) of
{prf:ref}`prop-polynomial-time-functions`.
