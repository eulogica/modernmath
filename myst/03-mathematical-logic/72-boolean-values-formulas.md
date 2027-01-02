(sec-boolean-values-formulas)=
# Boolean values of formulas of set theory

In a structure a sentence is either true or false. If the elements of a class $D$ are Boolean-valued
names (Page [](#sec-boolean-valued-names)), a sentence of set theory has a value in the
complete Boolean algebra $B$ instead: the connectives are computed in $B$, and the quantifiers range
over $D$ and become infima and suprema. The value $1$ takes the place of truth, and the elements of
$B$ between $0$ and $1$ measure to what extent the sentence holds.

This page defines the values and proves the rules to compute them. The formulas whose quantifiers
are all bounded by sets, the $\Delta_0$-formulas, have a special place. For them, truth does not
depend on the structure in which it is computed, as long as this is a transitive set, and in the
same way their values at the canonical names of sets are $1$ or $0$, according to whether they are
true or false.

This page contains:

- [](#sec-delta-zero): the language of set theory and $\Delta_0$-formulas;
- [](#sec-values-formulas): the Boolean value of a formula, and its rules;
- [](#sec-extensionality-values): replacing names by equal ones, and changing the class $D$;
- [](#sec-bounded-quantifiers-values): bounded quantifiers, and the values at canonical names;
- [](#sec-images-values): the action of complete homomorphisms and automorphisms on the values.

Formulas, free and bound variables, and substitutions are as in {prf:ref}`def-first-order-formula`:
only $\bot$, $\to$, and $\forall$ are basic, and the other connectives and $\exists$ are
abbreviations. On this page $B$ is a complete Boolean algebra, and the conventions of Page
[](#sec-boolean-valued-names) are in force. If $D$ is a proper class, the value of a formula
is defined by a separate definition for each formula, and a statement about all formulas is a
scheme, which consists of one statement for each formula.

(sec-delta-zero)=
## The language of set theory

:::{prf:definition} Language of set theory
:label: def-language-set-theory

The *language of set theory* $L_\in$ is the first-order language whose only symbol is the relation
symbol $\in$ of arity $2$. One writes $x\in y$ for the atomic formula $\in(x,y)$. Every set $S$ is
regarded as an $L_\in$-structure, with the interpretation $\{(u,v)\in S\times S:u\in v\}$ of the
symbol $\in$.
:::

As $L_\in$ has no function symbols, its terms are the variables, and its atomic formulas are $x=y$
and $x\in y$ for variables $x$ and $y$.

:::{prf:definition} Bounded quantifiers, $\Delta_0$-formula
:label: def-delta-zero-formula

Let $x$ and $y$ be different variables, and let $\varphi$ be an $L_\in$-formula. The *bounded
quantifiers* are the abbreviations
$$
\forall x\in y\;\varphi:\ \forall x\,(x\in y\to\varphi)\qquad\text{and}\qquad\exists x\in y\;\varphi:\ \neg\,\forall x\in y\;\neg\varphi .
$$
The *$\Delta_0$-formulas* are the $L_\in$-formulas that arise from the atomic formulas and $\bot$ by
forming $\varphi\to\psi$ and $\forall x\in y\;\varphi$, for $\Delta_0$-formulas $\varphi$ and $\psi$
and different variables $x$ and $y$, finitely many times.
:::

So $\neg\varphi$, $\varphi\wedge\psi$, $\varphi\vee\psi$, $\varphi\leftrightarrow\psi$, and
$\exists x\in y\;\varphi$ are $\Delta_0$-formulas if $\varphi$ and $\psi$ are. In every
$L_\in$-structure, $\exists x\in y\;\varphi$ holds under the same assignments as
$\exists x\,(x\in y\wedge\varphi)$.

:::{prf:proposition} Absoluteness of $\Delta_0$-formulas
:label: prop-delta-zero-absolute

Let $N$ be an $L_\in$-structure, in which the symbol $\in$ is interpreted by the relation $E$, and
let $M$ be a substructure of $N$ such that $u\in M$ whenever $u\mathrel{E}v$ for some $v\in M$. Let
$\varphi$ be a $\Delta_0$-formula and $a$ an assignment in $M$ whose domain contains the free
variables of $\varphi$. Then $M\models\varphi[a]$ if and only if $N\models\varphi[a]$.

In particular, if $S\subseteq T$ are sets, $S$ is transitive, and $a$ is an assignment in $S$, then
$S\models\varphi[a]$ if and only if $T\models\varphi[a]$.
:::

:::{prf:proof}
The proof is by induction on $\varphi$. For atomic formulas the statement holds because $M$ is a
substructure, and for $\bot$ and implications it is clear. Let $\varphi$ be $\forall x\in y\;\psi$.
Then $N\models\varphi[a]$ if and only if $N\models\psi[a(x/u)]$ for every $u\in N$ with
$u\mathrel{E}a(y)$. All these $u$ belong to $M$, so by the inductive assumption this holds if and
only if $M\models\psi[a(x/u)]$ for every $u\in M$ with $u\mathrel{E}a(y)$, that is,
$M\models\varphi[a]$. If $S$ is a transitive set and $S\subseteq T$, then $S$ is a substructure of
$T$ that satisfies the hypothesis.
:::

Every set belongs to a transitive set ({prf:ref}`lem-least-transitive-set`(2)). If $S$ and $S'$ are
transitive sets that contain the values of $a$, then $S\cup S'$ is transitive too, so a
$\Delta_0$-formula holds under $a$ in $S$ if and only if it holds in $S'$. One can therefore say
that a $\Delta_0$-formula is *true* of given sets, without naming a structure: it means that the
formula holds in every transitive set that contains them.

:::{prf:example} Properties given by $\Delta_0$-formulas
:label: ex-delta-zero-formulas

The following $\Delta_0$-formulas are true of exactly those sets that have the property.

1. $x\subseteq y$: $\forall u\in x\;u\in y$. The set $x$ is empty: $\forall u\in x\;\bot$.
1. $z=\{x,y\}$: $x\in z\wedge y\in z\wedge\forall u\in z\;(u=x\vee u=y)$.
1. $x$ is transitive: $\forall u\in x\;\forall v\in u\;v\in x$.
1. $x$ is an ordinal: the conjunction of the formula in (3) and
   $\forall u\in x\;\forall v\in x\;(u\in v\vee u=v\vee v\in u)$. This is condition (4) of
   {prf:ref}`prop-von-neumann-ordinals`.

For example, let $S$ be a transitive set with $x,y,z\in S$. The formula in (2) holds in $S$ of $x$,
$y$, and $z$ if and only if $x,y\in z$ and every element of $z$ in $S$ is equal to $x$ or $y$. As
all elements of $z$ belong to $S$, this means that $z=\{x,y\}$.
:::

(sec-values-formulas)=
## The value of a formula

:::{prf:definition} Boolean value of a formula
:label: def-boolean-value-formula

Let $D$ be a class of $B$-names. An *assignment* in $D$ is a map $a\colon X\to D$ from a set $X$ of
variables to $D$. For a variable $x$ and $d\in D$, $a(x/d)\colon X\cup\{x\}\to D$ is the assignment
that sends $x$ to $d$ and agrees with $a$ on $X\setminus\{x\}$. The *Boolean value*
$\lVert\varphi[a]\rVert_D\in B$ of an $L_\in$-formula $\varphi$ whose free variables belong to $X$
is defined by recursion on $\varphi$:
$$
\begin{aligned}
\lVert(x=y)[a]\rVert_D&=\lVert a(x)=a(y)\rVert,\qquad\lVert(x\in y)[a]\rVert_D=\lVert a(x)\in a(y)\rVert,\\
\lVert\bot[a]\rVert_D&=0,\qquad\lVert(\varphi\to\psi)[a]\rVert_D=\lVert\varphi[a]\rVert_D\Rightarrow\lVert\psi[a]\rVert_D,\\
\lVert(\forall x\,\varphi)[a]\rVert_D&=\bigwedge_{d\in D}\lVert\varphi[a(x/d)]\rVert_D .
\end{aligned}
$$
For a formula $\varphi(x_1,\dots,x_n)$ and $d_1,\dots,d_n\in D$, one writes
$\lVert\varphi(d_1,\dots,d_n)\rVert_D$ for the value of $\varphi$ under the assignment
$x_i\mapsto d_i$, and $\lVert\varphi\rVert_D$ if $\varphi$ is a sentence.
:::

If $D$ is a set, this is one recursion over all formulas. If $D$ is a proper class, it cannot be
carried out for all formulas at once in the language of set theory; then there is one definition for
each formula, in which the values of its subformulas are defined first.

The values of formulas without quantifiers do not depend on $D$. The other values can depend on it:
for $D=\{\emptyset\}$ the sentence $\exists x\,\exists y\;x\in y$ has the value $0$, and for $D=V^B$
it has the value $1$.

:::{prf:proposition} Rules for the values of formulas
:label: prop-boolean-value-connectives

Let $D$ be a class of $B$-names, $a\colon X\to D$ an assignment, and $\varphi$ and $\psi$
$L_\in$-formulas.

1. If the free variables of $\varphi$ belong to $X$, then $\lVert\varphi[a]\rVert_D$ depends only on
   the restriction of $a$ to the set of the free variables of $\varphi$.
1. If the free variables of $\varphi$ and $\psi$ belong to $X$, then $\lVert\top[a]\rVert_D=1$,
   $\lVert\neg\varphi[a]\rVert_D=\neg\lVert\varphi[a]\rVert_D$,
   $$
   \lVert(\varphi\wedge\psi)[a]\rVert_D=\lVert\varphi[a]\rVert_D\wedge\lVert\psi[a]\rVert_D,\qquad
   \lVert(\varphi\vee\psi)[a]\rVert_D=\lVert\varphi[a]\rVert_D\vee\lVert\psi[a]\rVert_D,
   $$
   and
   $\lVert(\varphi\leftrightarrow\psi)[a]\rVert_D=\bigl(\lVert\varphi[a]\rVert_D\Rightarrow\lVert\psi[a]\rVert_D\bigr)\wedge\bigl(\lVert\psi[a]\rVert_D\Rightarrow\lVert\varphi[a]\rVert_D\bigr)$.
   If the free variables of $\varphi$ belong to $X\cup\{x\}$, then
   $\lVert(\exists x\,\varphi)[a]\rVert_D=\bigvee_{d\in D}\lVert\varphi[a(x/d)]\rVert_D$.
1. Let $\sigma\colon Y\to X$ be a substitution of variables for the variables in a finite set $Y$, such
   that no variable that is bound in $\varphi$ is a value of $\sigma$. Let the free variables of
   $\varphi$ belong to $X\cup Y$, and let $a^\sigma\colon X\cup Y\to D$ be the assignment with
   $a^\sigma(y)=a(\sigma(y))$ for $y\in Y$ and $a^\sigma(x)=a(x)$ for $x\in X\setminus Y$. Then
   $\lVert\varphi^\sigma[a]\rVert_D=\lVert\varphi[a^\sigma]\rVert_D$.
1. If the free variables of $\varphi$ belong to $X$, and $\varphi'$ is obtained from $\varphi$ by
   renaming bound variables, then $\varphi'$ has the same free variables as $\varphi$, and
   $\lVert\varphi'[a]\rVert_D=\lVert\varphi[a]\rVert_D$.
:::

:::{prf:proof}
(1), (3), and (4) are proved word for word as the corresponding statements on satisfaction
({prf:ref}`prop-satisfaction-basic`(1) and (4), {prf:ref}`lem-renaming-bound-variables`(1)), with
equality of values in place of the equivalence of truth values, and with the infimum over $d\in D$
in place of the quantification over the elements of the structure.

(2) In $B$, $b\Rightarrow0=\neg b$ and $b\Rightarrow c=\neg b\vee c$. This gives the values of
$\neg\varphi$ and $\top$. By De Morgan's laws, $\neg(b\Rightarrow\neg c)=b\wedge c$ and
$\neg b\Rightarrow c=b\vee c$, which gives the values of $\varphi\wedge\psi$ and $\varphi\vee\psi$,
and then that of $\varphi\leftrightarrow\psi$. The complement exchanges infima and suprema, so
$\neg\bigwedge_{d}\neg b_d=\bigvee_{d}b_d$, which gives the value of $\exists x\,\varphi$.
:::

(sec-extensionality-values)=
## Extensionality

:::{prf:theorem} Extensionality of the values
:label: thm-boolean-value-extensionality

Let $D$ be a class of $B$-names, let $\varphi$ be an $L_\in$-formula, and let $a$ and $a'$ be
assignments in $D$ whose domains contain the free variables of $\varphi$. If $b\in B$ satisfies
$b\leq\lVert a(x)=a'(x)\rVert$ for every free variable $x$ of $\varphi$, then
$$
b\wedge\lVert\varphi[a]\rVert_D=b\wedge\lVert\varphi[a']\rVert_D .
$$
In particular, if $\lVert a(x)=a'(x)\rVert=1$ for every free variable $x$ of $\varphi$, then
$\lVert\varphi[a]\rVert_D=\lVert\varphi[a']\rVert_D$.
:::

:::{prf:proof}
By the symmetry of the hypothesis ({prf:ref}`prop-boolean-values-rules`(1)) it suffices to show that
$b\wedge\lVert\varphi[a]\rVert_D\leq\lVert\varphi[a']\rVert_D$ for all $a$ and $a'$, by induction on
$\varphi$. For atomic formulas this follows by applying the laws of equality
({prf:ref}`thm-boolean-equality-laws`(1)–(3)) to the two variables one after the other, and for
$\bot$ it is trivial.

Let $\varphi$ be $\psi\to\chi$, and let $c=\lVert\psi[a]\rVert_D\Rightarrow\lVert\chi[a]\rVert_D$.
By the inductive assumption for $\psi$, with $a$ and $a'$ exchanged, and for $\chi$,
$$
b\wedge c\wedge\lVert\psi[a']\rVert_D\leq b\wedge c\wedge\lVert\psi[a]\rVert_D\leq b\wedge\lVert\chi[a]\rVert_D\leq\lVert\chi[a']\rVert_D .
$$
So $b\wedge c\leq\lVert\psi[a']\rVert_D\Rightarrow\lVert\chi[a']\rVert_D$.

Let $\varphi$ be $\forall x\,\psi$, and let $d\in D$. The assignments $a(x/d)$ and $a'(x/d)$ satisfy
the hypothesis for $\psi$, because $\lVert d=d\rVert=1$. So
$b\wedge\lVert\varphi[a]\rVert_D\leq b\wedge\lVert\psi[a(x/d)]\rVert_D\leq\lVert\psi[a'(x/d)]\rVert_D$.
Take the infimum over $d$.
:::

:::{prf:corollary} One-point rules
:label: cor-one-point-rules

Let $D$ be a class of $B$-names, $a\colon X\to D$ an assignment, $\varphi$ an $L_\in$-formula whose
free variables belong to $X\cup\{x\}$, and $c\in D$. Then
$$
\bigwedge_{d\in D}\bigl(\lVert d=c\rVert\Rightarrow\lVert\varphi[a(x/d)]\rVert_D\bigr)=\lVert\varphi[a(x/c)]\rVert_D
=\bigvee_{d\in D}\bigl(\lVert d=c\rVert\wedge\lVert\varphi[a(x/d)]\rVert_D\bigr).
$$
:::

:::{prf:proof}
By {prf:ref}`thm-boolean-value-extensionality`,
$\lVert d=c\rVert\wedge\lVert\varphi[a(x/d)]\rVert_D=\lVert d=c\rVert\wedge\lVert\varphi[a(x/c)]\rVert_D$.
So $\lVert\varphi[a(x/c)]\rVert_D$ is at most every term of the infimum and at least every term of
the supremum. The terms for $d=c$ are equal to it, because $\lVert c=c\rVert=1$.
:::

:::{prf:proposition} Change of the class of names
:label: prop-change-names-class

Let $D$ and $D'$ be classes of $B$-names such that for every $d\in D$ there is $d'\in D'$ with
$\lVert d=d'\rVert=1$, and for every $d'\in D'$ there is $d\in D$ with $\lVert d=d'\rVert=1$. Let
$\varphi$ be an $L_\in$-formula, and let $a\colon X\to D$ and $a'\colon X\to D'$ be assignments such
that $X$ contains the free variables of $\varphi$ and $\lVert a(x)=a'(x)\rVert=1$ for every
$x\in X$. Then $\lVert\varphi[a]\rVert_D=\lVert\varphi[a']\rVert_{D'}$.
:::

:::{prf:proof}
The proof is by induction on $\varphi$. For atomic formulas see
{prf:ref}`thm-boolean-equality-laws`(4). The cases of $\bot$ and of implications are clear. Let
$\varphi$ be $\forall x\,\psi$. By the inductive assumption,
$\lVert\psi[a(x/d)]\rVert_D=\lVert\psi[a'(x/d')]\rVert_{D'}$ for all $d\in D$ and $d'\in D'$ with
$\lVert d=d'\rVert=1$. So the values over which the two infima are taken form the same subset of
$B$.
:::

(sec-bounded-quantifiers-values)=
## Bounded quantifiers and canonical names

:::{prf:proposition} Values of bounded quantifiers
:label: prop-bounded-quantifiers-values

Let $D$ be a class of $B$-names, $a\colon X\to D$ an assignment, $x$ and $y$ different variables
with $y\in X$, and $\varphi$ an $L_\in$-formula whose free variables belong to $X\cup\{x\}$. Let
$c=a(y)$, and write $\varphi(d)$ for $\lVert\varphi[a(x/d)]\rVert_D$.

1. $\lVert(\forall x\in y\;\varphi)[a]\rVert_D=\bigwedge_{d\in D}\bigl(\lVert d\in c\rVert\Rightarrow\varphi(d)\bigr)$
   and
   $\lVert(\exists x\in y\;\varphi)[a]\rVert_D=\bigvee_{d\in D}\bigl(\lVert d\in c\rVert\wedge\varphi(d)\bigr)$.
1. If $\operatorname{dom}(c)\subseteq D$, then
   $\lVert(\forall x\in y\;\varphi)[a]\rVert_D=\bigwedge_{t\in\operatorname{dom}(c)}\bigl(c(t)\Rightarrow\varphi(t)\bigr)$
   and
   $\lVert(\exists x\in y\;\varphi)[a]\rVert_D=\bigvee_{t\in\operatorname{dom}(c)}\bigl(c(t)\wedge\varphi(t)\bigr)$.
1. If $c=\check{z}$ for a set $z$, and $\check{w}\in D$ for every $w\in z$, then
   $\lVert(\forall x\in y\;\varphi)[a]\rVert_D=\bigwedge_{w\in z}\varphi(\check{w})$ and
   $\lVert(\exists x\in y\;\varphi)[a]\rVert_D=\bigvee_{w\in z}\varphi(\check{w})$.
:::

:::{prf:proof}
(1) follows from the definition and from {prf:ref}`prop-boolean-value-connectives`(2), because
$a(x/d)(y)=c$.

(2) By the definition of $\lVert d\in c\rVert$ and the distributive law, the supremum in (1) is the
supremum of the elements $c(t)\wedge\lVert d=t\rVert\wedge\varphi(d)$ with
$t\in\operatorname{dom}(c)$ and $d\in D$. For fixed $t$ the supremum over $d$ is
$c(t)\wedge\varphi(t)$ by {prf:ref}`cor-one-point-rules`. This proves the formula for $\exists$. The
formula for $\forall$ follows by applying it to $\neg\varphi$ and taking complements.

(3) is the case of (2) in which $c$ has the domain $\{\check{w}:w\in z\}$ and all weights are $1$.
:::

:::{prf:theorem} Values at canonical names
:label: thm-formulas-canonical-names

Let $S$ be a set, let $a\colon X\to S$ be an assignment, and let $\check{a}$ be the assignment
$x\mapsto a(x)\check{\ }$ in the set $\check{S}=\{\check{s}:s\in S\}$ of $B$-names. Let $\varphi$ be
an $L_\in$-formula whose free variables belong to $X$.

1. $\lVert\varphi[\check{a}]\rVert_{\check{S}}$ is $1$ if $S\models\varphi[a]$, and $0$ otherwise.
1. Let $S$ be transitive, let $\varphi$ be a $\Delta_0$-formula, and let $D$ be a class of $B$-names
   with $\check{S}\subseteq D$. Then $\lVert\varphi[\check{a}]\rVert_D$ is $1$ if $S\models\varphi[a]$,
   and $0$ otherwise.
:::

:::{prf:proof}
Both parts are proved by induction on $\varphi$. For atomic formulas they are
{prf:ref}`thm-canonical-names`(2), and for $\bot$ they are clear. For implications they follow from
$1\Rightarrow0=0$ and $1\Rightarrow1=0\Rightarrow b=1$.

In (1) let $\varphi$ be $\forall x\,\psi$. The value is the infimum of the elements
$\lVert\psi[\check{a}(x/\check{s})]\rVert_{\check{S}}$ with $s\in S$. By the inductive assumption
they are all $1$ if $S\models\psi[a(x/s)]$ for every $s\in S$, and otherwise one of them is $0$.

In (2) let $\varphi$ be $\forall x\in y\;\psi$, and let $z=a(y)$. As $S$ is transitive,
$z\subseteq S$. By {prf:ref}`prop-bounded-quantifiers-values`(3) the value is the infimum of the
elements $\lVert\psi[\check{a}(x/\check{w})]\rVert_D$ with $w\in z$. By the inductive assumption
they are all $1$ if $S\models\psi[a(x/w)]$ for every $w\in z$, and otherwise one of them is $0$.
:::

For example, let $\alpha$ be an ordinal, and let $\varphi$ be the $\Delta_0$-formula in
{prf:ref}`ex-delta-zero-formulas`(4) which says that $x$ is an ordinal. The set $\alpha+1$ is
transitive, so $\lVert\varphi(\check{\alpha})\rVert_{V^B}=1$.

(sec-images-values)=
## Homomorphisms and automorphisms

:::{prf:theorem} Values under complete homomorphisms
:label: thm-image-names-formulas

Let $f\colon B\to C$ be a complete homomorphism of complete Boolean algebras, $D$ a class of
$B$-names, and $f_*(D)=\{f_*(d):d\in D\}$. Let $\varphi$ be an $L_\in$-formula and $a$ an assignment
in $D$ whose domain contains the free variables of $\varphi$. Then
$$
\lVert\varphi[f_*\circ a]\rVert_{f_*(D)}=f\bigl(\lVert\varphi[a]\rVert_D\bigr).
$$
:::

:::{prf:proof}
The proof is by induction on $\varphi$. For atomic formulas the statement is
{prf:ref}`thm-image-names`(1), and for $\bot$ and implications it follows because $f$ preserves $0$
and $\Rightarrow$. If $\varphi$ is $\forall x\,\psi$, then
$$
\lVert\varphi[f_*\circ a]\rVert_{f_*(D)}=\bigwedge_{d\in D}\lVert\psi[f_*\circ a(x/d)]\rVert_{f_*(D)}=\bigwedge_{d\in D}f\bigl(\lVert\psi[a(x/d)]\rVert_D\bigr)
=f\bigl(\lVert\varphi[a]\rVert_D\bigr),
$$
because $f$ preserves infima.
:::

:::{prf:corollary} Automorphisms
:label: cor-automorphisms-values

Let $f$ be an automorphism of $B$, and let $D$ be $V^B$ or $V^B_\alpha$ for an ordinal $\alpha$. Let
$\varphi(x_1,\dots,x_n)$ be an $L_\in$-formula.

1. The map $f_*$ is a bijection from $D$ to itself, and
   $\lVert\varphi(f_*(d_1),\dots,f_*(d_n))\rVert_D=f\bigl(\lVert\varphi(d_1,\dots,d_n)\rVert_D\bigr)$
   for all $d_1,\dots,d_n\in D$.
1. If $d_1,\dots,d_n\in D$ are canonical names of sets, then $f$ fixes
   $\lVert\varphi(d_1,\dots,d_n)\rVert_D$. In particular, if $0$ and $1$ are the only elements of $B$
   that are fixed by all automorphisms of $B$, then $\lVert\varphi(d_1,\dots,d_n)\rVert_D$ is $0$ or
   $1$.
:::

:::{prf:proof}
(1) An automorphism of $B$ preserves the order in both directions, so it is a complete homomorphism,
and so is its inverse $g$. By {prf:ref}`thm-image-names`(3), $g_*(f_*(x))=f_*(g_*(x))=x$ for every
$B$-name $x$. The rank of $f_*(x)$ is that of $x$, by induction on $x$ with the formula in
{prf:ref}`prop-names-induction`(2). So $f_*$ is a bijection from $D$ to itself, and
{prf:ref}`thm-image-names-formulas` applies with $f_*(D)=D$.

(2) By {prf:ref}`thm-image-names`(2), $f_*(d_i)=d_i$ for every $i$. So the statement follows from
(1).
:::

% history

The hierarchy of the formulas of set theory that begins with the $\Delta_0$-formulas is from a work
of Lévy that was received in 1961 and appeared in 1965 ({cite}`Levy1965Hierarchy`; p. 200 of
{cite}`Jech2003`). Lévy calls the $\Delta_0$-formulas restricted formulas (Definition 1, p. 6 of
{cite}`Levy1965Hierarchy`), gives such formulas for inclusion, transitive sets, ordinals, and other
notions (Lemma 9, pp. 15–16 of {cite}`Levy1965Hierarchy`), and proves that they have the same
meaning in a transitive set and in the universe of sets (Lemma 34, pp. 51–52 of
{cite}`Levy1965Hierarchy`). Vopěnka's paper of 1967 contains the $\Delta_0$-formulas under the name
of absolute formulas, and states that they have the same meaning in every transitive class
(Metadefinition 2, p. 147, and Metatheorem 2, p. 148 of {cite}`Vopenka1967`). Jech's book has the
example of the ordinals and many more (Lemma 12.10 of {cite}`Jech2003`).

By Jech's account it was Solovay who observed that the forcing relation of Cohen {cite:p}`Cohen1963`
assigns Boolean values to formulas, and Scott formulated the theory of Boolean-valued models in 1967
after this observation (p. 224 of {cite}`Jech2003`); Scott's paper confirms this, and dates the
observation to September 1965 (pp. 108–109 of {cite}`Scott1967BooleanValued`). Independently of
this, Vopěnka defines the value of a formula for an arbitrary class with Boolean values of
membership, which the paper calls a sheaf of binary relations (Section 2, Metadefinition 1, p. 149
of {cite}`Vopenka1967`), and proves the extensionality for names (Section 3, Metatheorem 1, p. 152
of {cite}`Vopenka1967`). The paper also shows that the value of an absolute formula at names over a
complete subalgebra does not change when it is computed in the larger algebra (Section 4,
Metatheorem 1 and Theorem 1, pp. 155–156 of {cite}`Vopenka1967`).

Jech defines the values for any Boolean-valued model (pp. 206–207 of {cite}`Jech2003`). Hamkins and
Seabold do so for any first-order language, and then take the class of all names (p. 2 of
{cite}`HamkinsSeabold2012`). Their paper also considers the class
of the canonical names, over which all values are $0$ or $1$ and give the truth in the universe of
sets (Lemma 4 and pp. 4–5 of {cite}`HamkinsSeabold2012`). The statements for an arbitrary class $D$
follow the formalisation in Tau Ceti. Jech uses the invariance under automorphisms to construct a
model of the Zermelo–Fraenkel axioms in which the axiom of choice fails (pp. 221–223 of
{cite}`Jech2003`).

% formalisation-note

Apart from the exceptions named below, the propositions, the theorems, and the corollaries on this
page are formalised in Tau Ceti by the Tau Ceti contributors, in the files `Truth.lean`,
`DeltaZero.lean`, and `Map.lean` of the folder `TauCeti/SetTheory/Forcing/BName`, and in the files
`DeltaZero.lean` and `Ordinal.lean` of the folder `TauCeti/ModelTheory/SetTheory`. The class $D$ is
there an arbitrary set of names in a type of names, and the formulas are those of Mathlib
(`Mathlib/ModelTheory/Syntax.lean`), in which bound variables are numbered. So
{prf:ref}`prop-boolean-value-connectives`(1) and (4) have no counterpart.
{prf:ref}`thm-formulas-canonical-names`(1) and {prf:ref}`cor-automorphisms-values` are not stated
there; the corollary follows from the declarations linked to it.
