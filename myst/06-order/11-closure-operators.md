(sec-closure-operators)=
# Closure operators

A closure operator on a partially ordered set is a monotone map that sends every element upwards and does not move an element it has already produced. The elements left fixed are exactly the values of the operator. Every Galois connection determines such an operator by composing the upper adjoint after the lower adjoint.

This page contains the following statements.

* {prf:ref}`def-closure-operator`: closure operators.
* {prf:ref}`def-closed-elements`: closed elements.
* {prf:ref}`prop-closed-elements-range`: the closed elements are the range.
* {prf:ref}`thm-galois-connection-closure`: the closure operator of a Galois connection.
* {prf:ref}`thm-lower-adjoint-closure`: the closure operator of a lower adjoint.

Partial orders and monotone maps are those of {prf:ref}`def-chain-partial-order` and {prf:ref}`def-monotone-map`, and Galois connections those of {prf:ref}`def-galois-connection`. For the connection of {prf:ref}`ex-subset-galois-connection`, the closure operator of {prf:ref}`thm-galois-connection-closure` sends $A$ to $A\cup(X\setminus C)$.

:::{prf:definition} Closure operator
:label: def-closure-operator

A *closure operator* on a partially ordered set $P$ is a monotone map $c\colon P\to P$ such that $x\leq c(x)$ for every $x\in P$ and $c(c(x))=c(x)$ for every $x\in P$.
:::

:::{prf:definition} Closed elements
:label: def-closed-elements

Let $c$ be a closure operator on a partially ordered set $P$. An element $x\in P$ is *closed* when $c(x)=x$. The set of closed elements, ordered by the order of $P$, is denoted by $P_c$.
:::

:::{prf:proposition} Closed elements and the range
:label: prop-closed-elements-range

Let $c$ be a closure operator on a partially ordered set $P$. The closed elements are exactly the values of $c$: an element $x\in P$ satisfies $c(x)=x$ if and only if $x=c(y)$ for some $y\in P$.
:::

:::{prf:proof}
If $c(x)=x$, then $x=c(x)$. If $x=c(y)$, then $c(x)=c(c(y))=c(y)=x$.
:::

:::{prf:theorem} Closure operator of a Galois connection
:label: thm-galois-connection-closure

Let $(l,u)$ be a Galois connection between partially ordered sets $P$ and $Q$, with $l\colon P\to Q$ and $u\colon Q\to P$. The map $c\colon P\to P$ given by $c(x)=u(l(x))$ is a closure operator on $P$.
:::

:::{prf:proof}
By {prf:ref}`prop-galois-connection-inequalities`(1), both $l$ and $u$ are monotone, so $c$ is monotone. By part (2) of that proposition, $x\leq u(l(x))=c(x)$ for every $x\in P$. For the idempotence, take any $b\in Q$. Part (3) gives $l(u(b))\leq b$, and monotonicity of $u$ gives $u(l(u(b)))\leq u(b)$. Part (2), applied to $u(b)$, gives $u(b)\leq u(l(u(b)))$. The two inequalities and antisymmetry yield $u(l(u(b)))=u(b)$. Taking $b=l(x)$ gives $c(c(x))=u(l(u(l(x))))=u(l(x))=c(x)$.
:::

:::{prf:theorem} Closure operator of a lower adjoint
:label: thm-lower-adjoint-closure

Let $P$ and $Q$ be partially ordered sets, and let $u\colon Q\to P$. A map $l\colon P\to Q$ is a *lower adjoint* of $u$ when $(l,u)$ is a Galois connection. If $l$ is a lower adjoint of $u$, then $x\mapsto u(l(x))$ is a closure operator on $P$.
:::

:::{prf:proof}
The map is the closure operator of {prf:ref}`thm-galois-connection-closure`.
:::

% history

On a partially ordered set, Ore's closure operation $a\mapsto\bar{a}$ satisfies three conditions: the closure of a
closure is the closure, $\bar{a}$ contains $a$ (Ore's symbol is $\supset$), and $a\supset b$ implies
$\bar{a}\supset\bar{b}$ (Section 1, p. 494 of {cite}`Ore1944`). An element is closed if and only if it equals its closure.
This is the origin of {prf:ref}`def-closure-operator` and of
{prf:ref}`prop-closed-elements-range` (Section 1, pp. 494 and 496 of {cite}`Ore1944`). The page writes the order as
$\leq$, so the second condition is $x\leq c(x)$ and the third is monotonicity. The three axioms are the same.

Ore's Galois connexion is a pair of order-inverting maps $\varphi$ and $\psi$ with $p$ contained in $\psi(\varphi(p))$
and $q$ contained in $\varphi(\psi(q))$ (Section 2, pp. 495–496 of {cite}`Ore1944`). The composite of the two maps is a
closure operation with the three properties above, and Theorem 2 says that the closed elements are the image elements
(p. 496 of {cite}`Ore1944`). {prf:ref}`thm-galois-connection-closure` proves that the composite of the two monotone
adjoints is a closure operator. The page does not attribute that theorem, because those adjoints do not reverse the
order, and it does not attribute {prf:ref}`thm-lower-adjoint-closure`. {prf:ref}`prop-closed-elements-range`
is the identification of the closed elements with the range, for an arbitrary closure operator.

% formalisation-note

The formalisation note is written in a later pass.
