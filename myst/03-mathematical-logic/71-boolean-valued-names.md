(sec-boolean-valued-names)=
# Boolean-valued names

A subset of a set $X$ is given by a function from $X$ to $\{0,1\}$, which takes the value $1$ at the
elements of the subset. If the function is allowed to take values in a complete Boolean algebra $B$,
it no longer decides whether an element belongs to the subset; instead it assigns a value in $B$ to
the statement that it does. For example, if $B$ is the algebra of the events of a probability space,
taken modulo the events of probability $0$, such a function can be thought of as a random subset of
$X$, and its value at $x$ is the event that $x$ belongs to it.

A Boolean-valued name, or $B$-name, is a function with values in $B$ whose arguments are again
$B$-names. The equations $x=y$ and the statements $x\in y$ about $B$-names have values in $B$, and
these obey the laws of equality and the axiom of extensionality. This page treats names and these
values, two ways to construct names, the mixing lemma and the maximum principle, and the names of
the sets themselves. Page [](#sec-boolean-values-formulas) extends the values to all the
formulas of set theory, Page [](#sec-boolean-valued-quotients) forms two-valued structures
from names, and Page [](#sec-boolean-valued-names-for-subsets) relates the names for elements of a given set
to chain conditions and distributive laws.

This page contains:

- [](#sec-names-values): names and the Boolean values of equality, membership, and inclusion;
- [](#sec-boolean-equality): the laws of equality and extensionality;
- [](#sec-names-mixtures): names given by families, mixtures, and the maximum principle;
- [](#sec-canonical-names): the canonical names of sets;
- [](#sec-images-names): the images of names under complete homomorphisms.

On this page $B$ is a complete Boolean algebra ({prf:ref}`def-lattice`). The case $0=1$ is allowed.
The element $a\Rightarrow b=\neg a\vee b$ is the largest $c\in B$ with $c\wedge a\leq b$
({prf:ref}`thm-boolean-heyting`), and $a\wedge\bigvee S=\bigvee\{a\wedge s:s\in S\}$ for $a\in B$
and $S\subseteq B$ ({prf:ref}`thm-frame-heyting`). An empty supremum is $0$, and an empty infimum is
$1$. If $D$ is a class and $f(x)\in B$ is defined for the elements $x$ of $D$, then
$\bigvee_{x\in D}f(x)$ is the supremum of the set $\{f(x):x\in D\}\subseteq B$, and in the same way
for infima. The domain of a function $x$ is written $\operatorname{dom}(x)$. All the definitions and
results of this page except {prf:ref}`prop-boolean-values-rules`(4),
{prf:ref}`thm-maximum-principle`(2), and the second statement of {prf:ref}`cor-witness-membership`
hold, with the same proofs, if $B$ is only a frame ({prf:ref}`def-frame`); a complete homomorphism
is then a map that preserves finite meets, all suprema, all infima, and $\Rightarrow$.

(sec-names-values)=
## Names and their values

:::{prf:definition} Boolean-valued name
:label: def-boolean-valued-name

Let $B$ be a complete Boolean algebra. The sets $V^B_\alpha$ are defined for all ordinals $\alpha$
by recursion ({prf:ref}`thm-transfinite-induction`(3)): $V^B_\alpha$ is the set of the functions $x$
with values in $B$ such that $\operatorname{dom}(x)\subseteq V^B_\beta$ for some $\beta<\alpha$. A
*Boolean-valued name*, or *$B$-name*, is an element of the class
$$
V^B=\bigcup_{\alpha\in\mathrm{Ord}}V^B_\alpha .
$$
Let $x$ be a $B$-name. The element $x(t)\in B$ is the *weight* of $t\in\operatorname{dom}(x)$ in
$x$. The *rank* of $x$, written $\rho(x)$, is the least ordinal $\alpha$ with $x\in V^B_{\alpha+1}$.
:::

The rank is defined: if $x\in V^B_\alpha$, then $\operatorname{dom}(x)\subseteq V^B_\beta$ for some
$\beta<\alpha$, and $x\in V^B_{\beta+1}$. For example, $V^B_0=\emptyset$, the only element of
$V^B_1$ is the empty function $\emptyset$, and the elements of $V^B_2$ are $\emptyset$ and the
functions $\{(\emptyset,b)\}$ with $b\in B$.

:::{prf:proposition} Induction on names
:label: prop-names-induction

1. If $\alpha\leq\beta$, then $V^B_\alpha\subseteq V^B_\beta$. A function with values in $B$ is a
   $B$-name if and only if all the elements of its domain are $B$-names.
1. If $x$ is a $B$-name, then $\rho(x)=\sup\{\rho(t)+1:t\in\operatorname{dom}(x)\}$, and
   $x\in V^B_\alpha$ if and only if $\rho(x)<\alpha$.
1. Let $\mathcal{C}$ be a class such that every $B$-name $x$ with
   $\operatorname{dom}(x)\subseteq\mathcal{C}$ belongs to $\mathcal{C}$. Then $\mathcal{C}$ contains
   every $B$-name.
:::

:::{prf:proof}
The first statement in (1) follows from the definition. It implies that $V^B_{\alpha+1}$ consists of
the functions $x$ with values in $B$ and $\operatorname{dom}(x)\subseteq V^B_\alpha$. If
$x\in V^B_\alpha$, then $x\in V^B_{\beta+1}$ for some $\beta<\alpha$, so $\rho(x)\leq\beta<\alpha$.
Conversely, if $\rho(x)<\alpha$, then $x\in V^B_{\rho(x)+1}\subseteq V^B_\alpha$. This is the second
statement in (2).

The elements of the domain of a $B$-name are $B$-names by definition. Let $x$ be a function with
values in $B$ whose domain consists of $B$-names. By the axiom of replacement,
$\beta=\sup\{\rho(t)+1:t\in\operatorname{dom}(x)\}$ is an ordinal. Then
$\operatorname{dom}(x)\subseteq V^B_\beta$, so $x\in V^B_{\beta+1}$. So $x$ is a $B$-name, which
ends the proof of (1), and $\rho(x)\leq\beta$. On the other hand, $x\in V^B_{\rho(x)+1}$, so
$\operatorname{dom}(x)\subseteq V^B_{\rho(x)}$, and $\rho(t)<\rho(x)$ for every
$t\in\operatorname{dom}(x)$. So $\beta\leq\rho(x)$, and (2) is proved.

(3) By transfinite induction ({prf:ref}`thm-transfinite-induction`(1)) every $B$-name of rank
$\alpha$ belongs to $\mathcal{C}$: by (2) the elements of its domain have smaller ranks.
:::

:::{prf:definition} Boolean values of equality, membership, and inclusion
:label: def-boolean-value-atomic

The *Boolean value* $\lVert x=y\rVert\in B$ of the equality of two $B$-names $x$ and $y$ is defined
by recursion on the larger of the ordinals $\rho(x)$ and $\rho(y)$:
$$
\begin{aligned}
\lVert x=y\rVert={}&\bigwedge_{s\in\operatorname{dom}(x)}\Bigl(x(s)\Rightarrow\bigvee_{t\in\operatorname{dom}(y)}\bigl(y(t)\wedge\lVert s=t\rVert\bigr)\Bigr)\\
&\wedge\bigwedge_{t\in\operatorname{dom}(y)}\Bigl(y(t)\Rightarrow\bigvee_{s\in\operatorname{dom}(x)}\bigl(x(s)\wedge\lVert s=t\rVert\bigr)\Bigr).
\end{aligned}
$$
The Boolean values of membership and inclusion are
$$
\lVert x\in y\rVert=\bigvee_{t\in\operatorname{dom}(y)}\bigl(y(t)\wedge\lVert x=t\rVert\bigr),
\qquad
\lVert x\subseteq y\rVert=\bigwedge_{s\in\operatorname{dom}(x)}\bigl(x(s)\Rightarrow\lVert s\in y\rVert\bigr).
$$
The class $V^B$ with the values of equality and membership is called the *Boolean-valued model* of
set theory given by $B$.
:::

The recursion is possible because the elements of the domain of a name have smaller ranks than the
name.

:::{prf:example} Weights and values
:label: ex-weights-values

1. The formula for $\lVert\emptyset=\emptyset\rVert$ has only empty infima, so
   $\lVert\emptyset=\emptyset\rVert=1$. Let $b\in B$, and let $u=\{(\emptyset,1)\}$ and
   $v=\{(\emptyset,b)\}$. Then $\lVert\emptyset\in v\rVert=b\wedge\lVert\emptyset=\emptyset\rVert=b$,
   and $\lVert u=v\rVert=(1\Rightarrow b)\wedge(b\Rightarrow1)=b$. So every element of $B$ is the value
   of the equality of two names, and of the membership of one name in another.
1. The value $\lVert t\in x\rVert$ can be larger than the weight of $t$ in $x$. Let
   $s=\{(\emptyset,0)\}$. Then $\lVert s=\emptyset\rVert=(0\Rightarrow0)=1$, although $s$ and
   $\emptyset$ are different names. For $x=\{(\emptyset,b),(s,1)\}$ this gives
   $\lVert\emptyset\in x\rVert=b\vee1=1$, while the weight of $\emptyset$ in $x$ is $b$.
:::

:::{prf:proposition} Rules for Boolean values
:label: prop-boolean-values-rules

Let $x$ and $y$ be $B$-names.

1. $\lVert x=y\rVert=\lVert y=x\rVert$, and
   $\lVert x=y\rVert=\lVert x\subseteq y\rVert\wedge\lVert y\subseteq x\rVert$.
1. For $b\in B$, $b\leq\lVert x\subseteq y\rVert$ if and only if $b\wedge x(s)\leq\lVert s\in y\rVert$
   for every $s\in\operatorname{dom}(x)$.
1. $\lVert x=x\rVert=\lVert x\subseteq x\rVert=1$, and $x(s)\leq\lVert s\in x\rVert$ for every
   $s\in\operatorname{dom}(x)$.
1. $\neg\lVert x=y\rVert$ is the join of
   $\bigvee_{s\in\operatorname{dom}(x)}\bigl(x(s)\wedge\neg\lVert s\in y\rVert\bigr)$ and
   $\bigvee_{t\in\operatorname{dom}(y)}\bigl(y(t)\wedge\neg\lVert t\in x\rVert\bigr)$.
:::

:::{prf:proof}
(1) The symmetry follows by induction on the larger of the ranks: if
$\lVert s=t\rVert=\lVert t=s\rVert$ for all $s\in\operatorname{dom}(x)$ and
$t\in\operatorname{dom}(y)$, then exchanging $x$ and $y$ exchanges the two parts of the formula for
$\lVert x=y\rVert$. By the symmetry, the two parts are $\lVert x\subseteq y\rVert$ and
$\lVert y\subseteq x\rVert$.

(2) The element $b$ is a lower bound of the elements $x(s)\Rightarrow\lVert s\in y\rVert$ if and
only if $b\wedge x(s)\leq\lVert s\in y\rVert$ for every $s$.

(3) By {prf:ref}`prop-names-induction`(3) it can be assumed that $\lVert s=s\rVert=1$ for every
$s\in\operatorname{dom}(x)$. Then $x(s)=x(s)\wedge\lVert s=s\rVert\leq\lVert s\in x\rVert$. So
$\lVert x\subseteq x\rVert=1$ by (2) with $b=1$, and $\lVert x=x\rVert=1$ by (1).

(4) The complement is an order-reversing bijection of $B$ to itself, so it exchanges suprema and
infima, and $\neg(a\Rightarrow b)=a\wedge\neg b$. So (4) follows from (1).
:::

(sec-boolean-equality)=
## The laws of equality

:::{prf:theorem} Laws of equality
:label: thm-boolean-equality-laws

Let $x$, $y$, and $z$ be $B$-names.

1. $\lVert x=y\rVert\wedge\lVert y=z\rVert\leq\lVert x=z\rVert$.
1. $\lVert x=y\rVert\wedge\lVert z\in x\rVert\leq\lVert z\in y\rVert$.
1. $\lVert x=y\rVert\wedge\lVert x\in z\rVert\leq\lVert y\in z\rVert$.
1. The relation $\lVert x=y\rVert=1$ is an equivalence relation on $V^B$, and $\lVert x=y\rVert$,
   $\lVert x\in y\rVert$, and $\lVert x\subseteq y\rVert$ depend only on the classes of $x$ and $y$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-names-induction`(3) it can be assumed that
$\lVert s=t\rVert\wedge\lVert t=r\rVert\leq\lVert s=r\rVert$ for all $s\in\operatorname{dom}(x)$ and
all names $t$ and $r$. Let $b=\lVert x=y\rVert\wedge\lVert y=z\rVert$. By
{prf:ref}`prop-boolean-values-rules`(1) and (2),
$$
b\wedge x(s)\leq\bigvee_{t\in\operatorname{dom}(y)}\bigl(y(t)\wedge\lVert s=t\rVert\bigr)
\qquad\text{and}\qquad
b\wedge y(t)\leq\bigvee_{r\in\operatorname{dom}(z)}\bigl(z(r)\wedge\lVert t=r\rVert\bigr)
$$
for $s\in\operatorname{dom}(x)$ and $t\in\operatorname{dom}(y)$. So $b\wedge x(s)$ is at most the
supremum of the elements $z(r)\wedge\lVert s=t\rVert\wedge\lVert t=r\rVert$, hence at most
$\bigvee_{r}(z(r)\wedge\lVert s=r\rVert)=\lVert s\in z\rVert$. So $b\leq\lVert x\subseteq z\rVert$.
In the same way $b\wedge z(r)$ is at most the supremum of the elements
$x(s)\wedge\lVert r=t\rVert\wedge\lVert t=s\rVert$ with $t\in\operatorname{dom}(y)$ and
$s\in\operatorname{dom}(x)$. By the symmetry of the values and the assumption,
$\lVert r=t\rVert\wedge\lVert t=s\rVert\leq\lVert r=s\rVert$. So
$b\wedge z(r)\leq\lVert r\in x\rVert$ for every $r\in\operatorname{dom}(z)$, and
$b\leq\lVert z\subseteq x\rVert$.

(2) For $s\in\operatorname{dom}(x)$ and $t\in\operatorname{dom}(y)$,
$\lVert z=s\rVert\wedge\lVert s=t\rVert\leq\lVert z=t\rVert$ by (1). As
$\lVert x=y\rVert\wedge x(s)\leq\lVert s\in y\rVert$,
$$
\lVert x=y\rVert\wedge\lVert z\in x\rVert\leq\bigvee_{s}\bigl(\lVert s\in y\rVert\wedge\lVert z=s\rVert\bigr)
=\bigvee_{s,t}\bigl(y(t)\wedge\lVert s=t\rVert\wedge\lVert z=s\rVert\bigr)\leq\lVert z\in y\rVert .
$$

(3) For $r\in\operatorname{dom}(z)$, $\lVert x=y\rVert\wedge\lVert x=r\rVert\leq\lVert y=r\rVert$ by
(1) and the symmetry. Take the meet with $z(r)$ and the supremum over $r$.

(4) The relation is an equivalence relation by (1) and {prf:ref}`prop-boolean-values-rules`(1) and
(3). Let $\lVert x=x'\rVert=\lVert y=y'\rVert=1$. By (1) and the symmetry,
$\lVert x=y\rVert\leq\lVert x'=y\rVert\leq\lVert x'=y'\rVert$, and by (2) and (3),
$\lVert x\in y\rVert\leq\lVert x'\in y\rVert\leq\lVert x'\in y'\rVert$. The opposite inequalities
follow by exchanging the names. For the inclusion, let $s'\in\operatorname{dom}(x')$. Then
$x'(s')\leq\lVert s'\in x'\rVert=\lVert s'\in x\rVert$, and
$$
\begin{aligned}
\lVert x\subseteq y\rVert\wedge x'(s')&\leq\lVert x\subseteq y\rVert\wedge\lVert s'\in x\rVert
=\bigvee_{s\in\operatorname{dom}(x)}\bigl(\lVert x\subseteq y\rVert\wedge x(s)\wedge\lVert s'=s\rVert\bigr)\\
&\leq\bigvee_{s\in\operatorname{dom}(x)}\bigl(\lVert s\in y\rVert\wedge\lVert s'=s\rVert\bigr)\leq\lVert s'\in y\rVert
\end{aligned}
$$
by (3). So $\lVert x\subseteq y\rVert\leq\lVert x'\subseteq y\rVert$, and by exchanging $x$ and $x'$
the two values are equal. As $\lVert s'\in y\rVert=\lVert s'\in y'\rVert$ for all $s'$,
$\lVert x'\subseteq y\rVert=\lVert x'\subseteq y'\rVert$.
:::

:::{prf:theorem} Extensionality
:label: thm-boolean-extensionality

Let $x$ and $y$ be $B$-names.

1. If $D$ is a class of $B$-names with $\operatorname{dom}(x)\subseteq D$, then
   $\lVert x\subseteq y\rVert=\bigwedge_{z\in D}\bigl(\lVert z\in x\rVert\Rightarrow\lVert z\in y\rVert\bigr)$.
1. For $b\in B$, $b\leq\lVert x=y\rVert$ if and only if
   $b\wedge\lVert z\in x\rVert=b\wedge\lVert z\in y\rVert$ for every $B$-name $z$. In particular,
   $\lVert x=y\rVert=1$ if and only if $\lVert z\in x\rVert=\lVert z\in y\rVert$ for every $B$-name
   $z$.
:::

:::{prf:proof}
(1) Let $z\in D$. As $\lVert x\subseteq y\rVert\wedge x(s)\leq\lVert s\in y\rVert$ for
$s\in\operatorname{dom}(x)$, {prf:ref}`thm-boolean-equality-laws`(3) gives
$$
\lVert x\subseteq y\rVert\wedge\lVert z\in x\rVert\leq\bigvee_{s\in\operatorname{dom}(x)}\bigl(\lVert s\in y\rVert\wedge\lVert z=s\rVert\bigr)\leq\lVert z\in y\rVert .
$$
So $\lVert x\subseteq y\rVert$ is at most the infimum. Conversely, let $b$ be the infimum and
$s\in\operatorname{dom}(x)$. As $s\in D$ and $x(s)\leq\lVert s\in x\rVert$,
$b\wedge x(s)\leq b\wedge\lVert s\in x\rVert\leq\lVert s\in y\rVert$. So
$b\leq\lVert x\subseteq y\rVert$ by {prf:ref}`prop-boolean-values-rules`(2).

(2) By (1) with $D=V^B$ and {prf:ref}`prop-boolean-values-rules`(1), $b\leq\lVert x=y\rVert$ if and
only if $b\wedge\lVert z\in x\rVert\leq\lVert z\in y\rVert$ and
$b\wedge\lVert z\in y\rVert\leq\lVert z\in x\rVert$ for every $B$-name $z$.
:::

(sec-names-mixtures)=
## Mixtures and the maximum principle

:::{prf:definition} Name given by a family
:label: def-name-from-family

Let $(x_i)_{i\in I}$ be a family of $B$-names and $(b_i)_{i\in I}$ a family in $B$, both indexed by
a set $I$. The $B$-name *given by the family* $(x_i,b_i)_{i\in I}$ is the function $z$ with the
domain $\{x_i:i\in I\}$ and
$$
z(t)=\bigvee\{b_i:i\in I,\ x_i=t\}.
$$
If $(x_i)_{i\in I}$ is a family of $B$-names and $(b_i)_{i\in I}$ a family in $B$, then the
*mixture* of the names $x_i$ with the coefficients $b_i$ is the $B$-name $x$ with the domain
$\bigcup_{i\in I}\operatorname{dom}(x_i)$ and
$$
x(t)=\bigvee\{b_i\wedge x_i(t):i\in I,\ t\in\operatorname{dom}(x_i)\}.
$$
:::

The mixture is the name given by the family of the pairs $(t,b_i\wedge x_i(t))$, which is indexed by
the pairs $(i,t)$ with $i\in I$ and $t\in\operatorname{dom}(x_i)$.

:::{prf:proposition} Values at names given by families
:label: prop-names-from-families

Let $(x_i)_{i\in I}$ be a family of $B$-names, $(b_i)_{i\in I}$ a family in $B$, and $y$ a $B$-name.

1. If $z$ is the name given by the family $(x_i,b_i)_{i\in I}$, then
   $\lVert y\in z\rVert=\bigvee_{i\in I}\bigl(b_i\wedge\lVert y=x_i\rVert\bigr)$ and
   $\lVert z\subseteq y\rVert=\bigwedge_{i\in I}\bigl(b_i\Rightarrow\lVert x_i\in y\rVert\bigr)$.
1. If $x$ is the mixture of the names $x_i$ with the coefficients $b_i$, then
   $\lVert y\in x\rVert=\bigvee_{i\in I}\bigl(b_i\wedge\lVert y\in x_i\rVert\bigr)$ and
   $\rho(x)=\sup_{i\in I}\rho(x_i)$.
:::

:::{prf:proof}
(1) By the distributive law $z(t)\wedge\lVert y=t\rVert$ is the supremum of the elements
$b_i\wedge\lVert y=x_i\rVert$ with $x_i=t$. Take the supremum over $t$. For the inclusion,
$z(t)\Rightarrow\lVert t\in y\rVert$ is the infimum of the elements
$b_i\Rightarrow\lVert x_i\in y\rVert$ with $x_i=t$, because $c\wedge z(t)\leq\lVert t\in y\rVert$ if
and only if $c\wedge b_i\leq\lVert t\in y\rVert$ for all $i$ with $x_i=t$.

(2) By (1), $\lVert y\in x\rVert$ is the supremum of the elements
$b_i\wedge x_i(t)\wedge\lVert y=t\rVert$ with $i\in I$ and $t\in\operatorname{dom}(x_i)$, and for
fixed $i$ the supremum over $t$ is $b_i\wedge\lVert y\in x_i\rVert$. The formula for the rank
follows from {prf:ref}`prop-names-induction`(2).
:::

:::{prf:theorem} Mixing lemma
:label: thm-mixing-lemma

Let $(x_i)_{i\in I}$ be a family of $B$-names and $(b_i)_{i\in I}$ a family in $B$, and let $x$ be
the mixture of the names $x_i$ with the coefficients $b_i$.

1. If $b_i\wedge b_j\leq\lVert x_i=x_j\rVert$ for all $i,j\in I$, then $b_i\leq\lVert x=x_i\rVert$ for
   every $i\in I$. This applies in particular if $b_i\wedge b_j=0$ for all $i\neq j$.
1. If $y$ and $z$ are $B$-names with $b_i\leq\lVert y=x_i\rVert$ and $b_i\leq\lVert z=x_i\rVert$ for
   every $i\in I$, then $\bigvee_{i\in I}b_i\leq\lVert y=z\rVert$.

So, if $\bigvee_{i\in I}b_i=1$ and $b_i\wedge b_j\leq\lVert x_i=x_j\rVert$ for all $i,j\in I$, then
there is a $B$-name $x$ with $b_i\leq\lVert x=x_i\rVert$ for every $i\in I$, and
$\lVert x=y\rVert=1$ for every other $B$-name $y$ with this property.
:::

:::{prf:proof}
(1) Let $j\in I$, and let $y$ be a $B$-name. By {prf:ref}`prop-names-from-families`(2) and
{prf:ref}`thm-boolean-equality-laws`(2),
$$
b_j\wedge\lVert y\in x\rVert=\bigvee_{i\in I}\bigl(b_j\wedge b_i\wedge\lVert y\in x_i\rVert\bigr)
\leq\bigvee_{i\in I}\bigl(\lVert x_i=x_j\rVert\wedge\lVert y\in x_i\rVert\bigr)\leq\lVert y\in x_j\rVert ,
$$
and $b_j\wedge\lVert y\in x_j\rVert\leq\lVert y\in x\rVert$. So
$b_j\wedge\lVert y\in x\rVert=b_j\wedge\lVert y\in x_j\rVert$ for every $y$, and
$b_j\leq\lVert x=x_j\rVert$ by {prf:ref}`thm-boolean-extensionality`(2). If $b_i\wedge b_j=0$ for
all $i\neq j$, then the hypothesis holds, because $\lVert x_i=x_i\rVert=1$.

(2) By the symmetry and {prf:ref}`thm-boolean-equality-laws`(1),
$b_i\leq\lVert y=x_i\rVert\wedge\lVert x_i=z\rVert\leq\lVert y=z\rVert$ for every $i\in I$.
:::

:::{prf:definition} Disjoint mixtures
:label: def-closed-disjoint-mixtures

A family $(b_i)_{i\in I}$ in $B$ is *disjoint* if $b_i\wedge b_j=0$ for all $i\neq j$. A class $D$
of $B$-names is *closed under disjoint mixtures* if for every disjoint family $(b_i)_{i\in I}$ in
$B$, indexed by a set $I$, and every family $(x_i)_{i\in I}$ in $D$ there is $x\in D$ with
$b_i\leq\lVert x=x_i\rVert$ for every $i\in I$.
:::

Such a class is not empty, as the empty family shows.

:::{prf:theorem} Maximum principle
:label: thm-maximum-principle

1. The class $V^B$ and the sets $V^B_{\alpha+1}$, for all ordinals $\alpha$, are closed under disjoint
   mixtures.
1. Let $D$ be a class of $B$-names that is closed under disjoint mixtures, and let $\varphi(x)\in B$ be
   defined for the elements $x$ of $D$ in such a way that
   $\lVert x=y\rVert\wedge\varphi(x)\leq\varphi(y)$ for all $x,y\in D$. Then there is $x\in D$ with
   $\varphi(x)=\bigvee_{y\in D}\varphi(y)$.
:::

:::{prf:proof}
(1) By the mixing lemma ({prf:ref}`thm-mixing-lemma`(1)) the mixture $x$ of the names $x_i$ with the
coefficients $b_i$ has the required property. If $\rho(x_i)\leq\alpha$ for every $i$, then
$\rho(x)\leq\alpha$ by {prf:ref}`prop-names-from-families`(2).

(2) Let $b=\bigvee_{y\in D}\varphi(y)$, and let $S$ be the set of the elements $c\neq0$ of $B$ such
that $c\leq\varphi(y)$ for some $y\in D$. By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) there is a
maximal set $W\subseteq S$ such that $c\wedge c'=0$ for any two different elements $c$ and $c'$ of
$W$. Then $\bigvee W=b$. Clearly $\bigvee W\leq b$. If $d=b\wedge\neg\bigvee W$ were not $0$, then,
as $d=\bigvee_{y\in D}(d\wedge\varphi(y))$, there would be $y\in D$ with $c=d\wedge\varphi(y)\neq0$.
This element would belong to $S$ and be disjoint from every element of $W$, which contradicts the
maximality.

For every $c\in W$ choose $y_c\in D$ with $c\leq\varphi(y_c)$; if $D$ is a proper class, the choice
is made among such names of the least possible rank, which form a set. As $D$ is closed under
disjoint mixtures, there is $x\in D$ with $c\leq\lVert x=y_c\rVert$ for every $c\in W$. Then
$c\leq\lVert y_c=x\rVert\wedge\varphi(y_c)\leq\varphi(x)$ for every $c\in W$. So
$b=\bigvee W\leq\varphi(x)\leq b$.
:::

:::{prf:corollary} Names for elements
:label: cor-witness-membership

Let $z$ be a $B$-name. Then
$\bigvee_{y\in V^B}\lVert y\in z\rVert=\bigvee_{t\in\operatorname{dom}(z)}z(t)$, and there is a
$B$-name $x$ such that $\lVert x\in z\rVert$ is equal to this supremum.
:::

:::{prf:proof}
By definition $\lVert y\in z\rVert\leq\bigvee_tz(t)$ for every $y$, and
$z(t)\leq\lVert t\in z\rVert$ for $t\in\operatorname{dom}(z)$ by
{prf:ref}`prop-boolean-values-rules`(3). The maximum principle applies to the class $V^B$ and
$\varphi(y)=\lVert y\in z\rVert$, because of {prf:ref}`thm-boolean-equality-laws`(3).
:::

(sec-canonical-names)=
## Canonical names

:::{prf:definition} Canonical name
:label: def-canonical-name

The *canonical name* $\check{x}$ of a set $x$ is defined by recursion on the rank of $x$: it is the
$B$-name with the domain $\{\check{y}:y\in x\}$ and all weights equal to $1$. It is also called the
*check name* of $x$.
:::

:::{prf:theorem} Values at canonical names
:label: thm-canonical-names

Let $x$ and $y$ be sets, and let $\tau$ be a $B$-name.

1. $\lVert\tau\in\check{x}\rVert=\bigvee_{z\in x}\lVert\tau=\check{z}\rVert$ and
   $\lVert\check{x}\subseteq\tau\rVert=\bigwedge_{z\in x}\lVert\check{z}\in\tau\rVert$.
1. $\lVert\check{x}=\check{y}\rVert$ is $1$ if $x=y$ and $0$ if $x\neq y$;
   $\lVert\check{x}\in\check{y}\rVert$ is $1$ if $x\in y$ and $0$ if $x\notin y$; and
   $\lVert\check{x}\subseteq\check{y}\rVert$ is $1$ if $x\subseteq y$ and $0$ if $x\not\subseteq y$.
1. If $x\neq y$, then $\lVert\tau=\check{x}\rVert\wedge\lVert\tau=\check{y}\rVert=0$.
1. $\rho(\check{x})$ is the rank of $x$.
:::

:::{prf:proof}
(1) follows from the definitions, because the weights are $1$ and $(1\Rightarrow b)=b$.

(2) First it is shown by induction on $x$ ({prf:ref}`thm-membership-induction`(1)) that
$\lVert\check{x}=\check{y}\rVert=0$ for every set $y\neq x$. Assume this for the elements of $x$. If
there is $z\in x$ with $z\notin y$, then
$\lVert\check{z}\in\check{y}\rVert=\bigvee_{w\in y}\lVert\check{z}=\check{w}\rVert=0$ by the
assumption, so $\lVert\check{x}\subseteq\check{y}\rVert=0$ by (1). Otherwise there is $w\in y$ with
$w\notin x$, and
$\lVert\check{w}\in\check{x}\rVert=\bigvee_{z\in x}\lVert\check{w}=\check{z}\rVert=0$ by the
symmetry and the assumption, so $\lVert\check{y}\subseteq\check{x}\rVert=0$. In both cases
$\lVert\check{x}=\check{y}\rVert=0$. As $\lVert\check{x}=\check{x}\rVert=1$, the statement about
equality holds. The statements about membership and inclusion follow from it by (1).

(3) The meet is at most $\lVert\check{x}=\check{y}\rVert=0$ by
{prf:ref}`thm-boolean-equality-laws`(1).

(4) Both ordinals satisfy the same recursion, by {prf:ref}`prop-names-induction`(2) and
{prf:ref}`def-von-neumann-hierarchy`.
:::

The map $x\mapsto\check{x}$ from the class $V$ of all sets to $V^B$ is injective. If $0\neq1$ in
$B$, then equality and membership of sets can be read off from the values at their canonical names.
The other names stand for new objects, whose properties depend on $B$.

The canonical names also show that the supremum in {prf:ref}`cor-witness-membership` need not be
attained if $B$ is only a frame. Let $B$ be the interval $[0,1]$ of real numbers, in which the meet
of two elements is the smaller one, and let $z$ be the name with the domain
$\{\check{n}:n\in\mathbb{N}\}$ and $z(\check{n})=n/(n+1)$. The supremum of the weights is $1$. For
every name $y$, $\lVert y=\check{n}\rVert\wedge\lVert y=\check{m}\rVert=0$ for all $n\neq m$ by
{prf:ref}`thm-canonical-names`(3), so $\lVert y=\check{n}\rVert\neq0$ for at most one $n$, and
$\lVert y\in z\rVert<1$.

(sec-images-names)=
## Images of names

:::{prf:definition} Image of a name
:label: def-image-name

Let $B$ and $C$ be complete Boolean algebras. A homomorphism $f\colon B\to C$ of Boolean algebras is
*complete* if $f(\bigvee S)=\bigvee f(S)$ for every $S\subseteq B$; as $f$ preserves complements, it
then also preserves all infima. The *image* $f_*(x)$ of a $B$-name $x$ under $f$ is defined by
recursion on the rank: it is the $C$-name given by the family
$(f_*(t),f(x(t)))_{t\in\operatorname{dom}(x)}$. So its domain is
$\{f_*(t):t\in\operatorname{dom}(x)\}$, and the weight of $s$ in it is
$\bigvee\{f(x(t)):t\in\operatorname{dom}(x),\ f_*(t)=s\}$.
:::

:::{prf:theorem} Values at images of names
:label: thm-image-names

Let $f\colon B\to C$ be a complete homomorphism of complete Boolean algebras, and let $x$ and $y$ be
$B$-names.

1. $\lVert f_*(x)=f_*(y)\rVert=f(\lVert x=y\rVert)$,
   $\lVert f_*(x)\in f_*(y)\rVert=f(\lVert x\in y\rVert)$, and
   $\lVert f_*(x)\subseteq f_*(y)\rVert=f(\lVert x\subseteq y\rVert)$.
1. $f_*$ maps the canonical name of a set in $V^B$ to the canonical name of this set in $V^C$.
1. $(\operatorname{id}_B)_*(x)=x$, and $(g\circ f)_*(x)=g_*(f_*(x))$ for every complete homomorphism
   $g\colon C\to E$ of complete Boolean algebras.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-names-from-families`(1),
$$
\begin{aligned}
\lVert f_*(x)\in f_*(y)\rVert&=\bigvee_{t\in\operatorname{dom}(y)}\bigl(f(y(t))\wedge\lVert f_*(x)=f_*(t)\rVert\bigr),\\
\lVert f_*(x)\subseteq f_*(y)\rVert&=\bigwedge_{s\in\operatorname{dom}(x)}\bigl(f(x(s))\Rightarrow\lVert f_*(s)\in f_*(y)\rVert\bigr).
\end{aligned}
$$
The formula for equality is proved by induction on the larger of the ranks of $x$ and $y$. Assume
that $\lVert f_*(s)=f_*(t)\rVert=f(\lVert s=t\rVert)$ for all $s\in\operatorname{dom}(x)$ and
$t\in\operatorname{dom}(y)$. As $f$ preserves joins, meets, and $\Rightarrow$, the first formula
gives $\lVert f_*(s)\in f_*(y)\rVert=f(\lVert s\in y\rVert)$ for $s\in\operatorname{dom}(x)$, and
the second gives $\lVert f_*(x)\subseteq f_*(y)\rVert=f(\lVert x\subseteq y\rVert)$. By the symmetry
of the values the same holds with $x$ and $y$ exchanged, and the formula for equality follows by
{prf:ref}`prop-boolean-values-rules`(1). Now the two formulas give the statements about membership
and inclusion for all names.

(2) follows by induction on the set, because $f(1)=1$.

(3) follows by induction on $x$ ({prf:ref}`prop-names-induction`(3)). For the composition, the
domain of both names is $\{g_*(f_*(t)):t\in\operatorname{dom}(x)\}$ by the inductive assumption, and
as $g$ preserves suprema, the weight of $s$ in both names is the supremum of the elements
$g(f(x(t)))$ with $t\in\operatorname{dom}(x)$ and $g_*(f_*(t))=s$.
:::

% history

Cohen invented forcing, and used it to prove that the axiom of choice and the continuum hypothesis
are independent of the other axioms of set theory ({cite}`Cohen1963`; p. 224 of {cite}`Jech2003`).
The use of Boolean values goes back to two sources. Jech reports that Solovay observed that the
forcing relation assigns a value in a complete Boolean algebra to every formula, that Scott
formulated the version of forcing based on this in 1967, and that Vopěnka, in a series of papers
that began in 1964, used the open sets of a topological space as conditions and arrived at
essentially the same version (p. 224 of {cite}`Jech2003`). Kunen gives a similar account of the work
of Scott and Solovay (Section VII.9, p. 235 of {cite}`Kunen1980`). Scott's own account, in the paper
of 1967, says that Solovay pointed out in September 1965 that the definition of forcing can be
viewed as a way of assigning Boolean values to formulas, and that by November 1965 Solovay had
noticed that a Boolean-valued form of the power set construction leads to models of set theory (pp.
108–109 of {cite}`Scott1967BooleanValued`). The paper adjoins random real numbers and functions of
them, with values in the algebra of a probability space, and explains that any complete Boolean
algebra can take the place of this algebra (pp. 96, 102, and 110 of {cite}`Scott1967BooleanValued`).

Vopěnka's paper of 1967 defines the names as functions with nonzero values in $B$, by the same
recursion as here, and the value of membership and equality by recursion on the ranks (Section 3,
pp. 151–152 of {cite}`Vopenka1967`). It proves the laws of equality and the mixing lemma for
disjoint coefficients, and states a part of the facts on canonical names without a proof. A family
of Boolean values that has all disjoint mixtures is called a complete sheaf there; in the terms of
this page, $V^B$ is one. A remark at the end of the paper says that the author heard in September
1966 that Scott had obtained independence results with complete Boolean algebras, and did not know
whether the approaches were similar.

The definitions and the numbering of the ranks on this page follow Jech (pp. 209–212 of
{cite}`Jech2003`). Other authors take a name to be a set of pairs, in which an element can have
several weights. Hamkins and Seabold do so, and they state the mixing lemma for the coefficients in
an antichain (pp. 2–3 of {cite}`HamkinsSeabold2012`). The form of the mixing lemma for compatible
coefficients is the one of the formalisation in Tau Ceti. For forcing notions that need not be
Boolean algebras the maximum principle is Theorem IV.7.1 in the book by Kunen, who calls it the
maximal principle {cite:p}`Kunen2011`. Jech, and Hamkins and Seabold, express it by saying that
$V^B$ is full (Lemma 14.19, p. 211 of {cite}`Jech2003`; Section 1, Lemma 2, p. 3 of
{cite}`HamkinsSeabold2012`). Han and van Doorn formalised Boolean-valued models in Lean and used
them for a formal proof that the continuum hypothesis cannot be proved from the axioms of set theory
{cite:p}`HanVanDoorn2019`.

% formalisation-note

Apart from the exceptions named below, the propositions, the theorems, and the corollary on this
page are formalised in Tau Ceti by the Tau Ceti contributors, in the file `BName.lean` of the folder
`TauCeti/SetTheory/Forcing` and in the files `Mixing.lean`, `Check.lean`, `Map.lean`, and
`Separated.lean` of its subfolder `BName`. A name is there a well-founded tree whose branches carry
weights in $B$, as the pre-sets of {prf:ref}`def-pre-set` are trees without weights, so an element
can occur several times with different weights. Most of the results are proved there for a frame in
place of a complete Boolean algebra. The rank of a name is defined there by the formula in
{prf:ref}`prop-names-induction`(2). The following parts are not stated there: the statements on the
sets $V^B_\alpha$, those on the values of inclusions in {prf:ref}`thm-boolean-equality-laws`(4),
{prf:ref}`prop-names-from-families`(1), {prf:ref}`thm-canonical-names`, and
{prf:ref}`thm-image-names`, those on the ranks of mixtures and of canonical names, and the first
formula of {prf:ref}`cor-witness-membership`.
