(sec-states)=
# States and the Gelfand–Naimark–Segal construction

A state of a C*-algebra is a positive linear functional of norm one. The
Gelfand–Naimark–Segal (GNS) construction turns every state into a cyclic
representation, irreducible exactly when the state is pure. Since pure states
detect the norm of every element, the direct sum of the GNS representations
is isometric: every C*-algebra is a C*-algebra of operators.

:::{prf:definition} State
:label: def-state

A linear functional $f$ on a C*-algebra $A$ is *positive* if
$f(a)\geq0$ for every $a\geq0$, and a *state* if moreover $\|f\|=1$. If
$\pi$ is a representation of $A$ on $H$ and $x\in H$, then
$a\mapsto\langle\pi(a)x,x\rangle$ is positive; it is a *vector state*
when $\|x\|=1$ and $A$ is unital (Section I.9 of {cite}`Davidson1996`). Every
positive functional satisfies the Cauchy–Schwarz inequality
$|f(b^*a)|^2\leq f(a^*a)f(b^*b)$.
:::

:::{prf:lemma}
:label: lem-positive-continuous

Positive linear functionals on a C*-algebra are continuous. If $(e_\lambda)$
is an approximate unit of $A$ and $f$ is positive, then
$\|f\|=\lim_\lambda f(e_\lambda)$; in particular $\|f\|=f(1)$ when $A$ is
unital (Lemma I.9.5 of {cite}`Davidson1996`).
:::

:::{prf:theorem} Gelfand–Naimark–Segal construction
:label: thm-gns

Let $f$ be a positive linear functional on a C*-algebra $A$. There are a
representation $\pi_f$ of $A$ on a Hilbert space $H_f$ and a cyclic vector
$x_f\in H_f$ with $\|x_f\|^2=\|f\|$ such that
$f(a)=\langle\pi_f(a)x_f,x_f\rangle$ for all $a\in A$
(Theorem I.9.6 of {cite}`Davidson1996`). The triple $(\pi_f,H_f,x_f)$ is unique up
to unitary equivalence (Exercise I.35 of {cite}`Davidson1996`).
:::

:::{prf:proof}
The set $N=\{a\in A : f(a^*a)=0\}$ is a closed left ideal, by the
Cauchy–Schwarz inequality. On $A/N$, $\langle a+N,b+N\rangle=f(b^*a)$ is an
inner product; let $H_f$ be the completion. Left multiplication
$\pi_f(a)(b+N)=ab+N$ satisfies $\|\pi_f(a)\|\leq\|a\|$, because
$f(b^*a^*ab)\leq\|a\|^2f(b^*b)$, and $\langle\pi_f(a)\xi,\eta\rangle=
\langle\xi,\pi_f(a^*)\eta\rangle$, so it extends to a representation. If $A$
is unital, take $x_f=1+N$. In general, the image $e_\lambda+N$ of an
approximate unit is a Cauchy net in $H_f$, and its limit $x_f$ has the
required properties.
:::

:::{prf:corollary}
:label: cor-state-extension

Every state of a C*-algebra $A$ has a unique extension to a state of
$\widetilde{A}$ (Corollary I.9.7 of {cite}`Davidson1996`).
:::

:::{prf:definition} Pure state
:label: def-pure-state

The *state space* $S(A)$ of a C*-algebra $A$ is the set of its states,
a convex set. A state is *pure* if it is an extreme point of $S(A)$
(Section I.9 of {cite}`Davidson1996`).
:::

:::{prf:theorem}
:label: thm-pure-irreducible

Let $\pi$ be a representation of a C*-algebra $A$ with a cyclic unit vector
$x$. Then the state $a\mapsto\langle\pi(a)x,x\rangle$ is pure if and only if
$\pi$ is irreducible (Theorem I.9.8 of {cite}`Davidson1996`). In particular the
GNS representation of a state is irreducible exactly when the state is pure.
According to Davidson, this refinement of the GNS construction is due to Segal
(Chapter I, Notes and Remarks of {cite}`Davidson1996`).
:::

:::{prf:lemma}
:label: lem-norming-pure-state

For every self-adjoint element $a$ of a C*-algebra $A$ there is a pure state
$f$ of $A$ with $|f(a)|=\|a\|$ (Lemma I.9.10 of {cite}`Davidson1996`).
:::

:::{prf:proof}
In $C^*(a)\subseteq\widetilde{A}$ there is a character $\varphi$ with
$|\varphi(a)|=\|a\|$, by {prf:ref}`thm-commutative-gelfand-naimark` and
{prf:ref}`prop-normal-norm`. The states of $\widetilde{A}$ that agree
with $\varphi$ at $a$, which exist by the Hahn–Banach theorem and
(Lemma I.9.9 of {cite}`Davidson1996`), form a weak*-compact face of the state
space. By the Krein–Milman theorem the face has an extreme point, which is
a pure state; it restricts to a pure state of $A$.
:::

:::{prf:corollary}
:label: cor-norming-irreducible

For every element $a$ of a C*-algebra $A$ there are an irreducible
representation $\pi$ of $A$ and a unit vector $x$ with $\|\pi(a)x\|=\|a\|$
(Corollary I.9.11 of {cite}`Davidson1996`).
:::

:::{prf:proof}
Apply {prf:ref}`lem-norming-pure-state` to $a^*a$ to get a pure state $f$
with $f(a^*a)=\|a\|^2$, and take the GNS representation of $f$, which is
irreducible by {prf:ref}`thm-pure-irreducible`; then
$\|\pi_f(a)x_f\|^2=f(a^*a)=\|a\|^2$.
:::

:::{prf:theorem} Gelfand–Naimark
:label: thm-gelfand-naimark

Every C*-algebra is isometrically $*$-isomorphic to a concrete C*-algebra of
operators on a Hilbert space. If $A$ is separable, the Hilbert space can be
taken separable (Theorem I.9.12 of {cite}`Davidson1996`). Davidson attributes the
notion of an abstract C*-algebra, and this theorem, to Gelfand and Naimark
(Chapter I, Notes and Remarks of {cite}`Davidson1996`).
:::

:::{prf:proof}
The direct sum $\pi=\bigoplus_{f\in S(A)}\pi_f$ of the GNS representations of
all states satisfies $\|\pi(a)\|=\|a\|$ for every $a$, by
{prf:ref}`cor-norming-irreducible`. If $A$ is separable, it suffices to
take one irreducible representation norming each element of a countable dense
subset.
:::

:::{prf:remark}
:label: rem-universal-representation

The representation $\bigoplus_{f\in S(A)}\pi_f$ is the *universal
representation* of $A$. Every state of $A$ is a vector state in it, and since
every bounded linear functional on a C*-algebra is a linear combination of
states, every functional has the form $a\mapsto\langle\pi(a)x,y\rangle$ in the
universal representation (Section I.9 of {cite}`Davidson1996`).
:::

:::{prf:corollary}
:label: cor-semisimple

C*-algebras are semisimple: the intersection of the kernels of all
algebraically irreducible representations is $\{0\}$
(Corollary I.9.13 of {cite}`Davidson1996`).
:::
