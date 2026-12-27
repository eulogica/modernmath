(sec-first-order-formulas)=
# First-order formulas and theories

The formulas of a first-order language express properties of elements of a structure by
means of equality, the relations and functions of the language, the propositional
connectives, and quantifiers that range over the elements of the structure. A set of
formulas without free variables is a theory, and the structures in which all of them
hold are its models. This page defines terms and formulas
({prf:ref}`def-first-order-term` and {prf:ref}`def-first-order-formula` and
{prf:ref}`lem-unique-readability`) and satisfaction
({prf:ref}`def-satisfaction`), with the rules of computation that are used
everywhere ({prf:ref}`prop-term-values` and {prf:ref}`prop-satisfaction-basic` and
{prf:ref}`lem-renaming-bound-variables`). Homomorphisms and embeddings are described
by the formulas that they preserve ({prf:ref}`lem-homomorphisms-atomic-formulas`,
{prf:ref}`def-quantifier-free-formula`, and
{prf:ref}`prop-satisfaction-isomorphism`). Theories, elementary equivalence, and
consequence are the subject of {prf:ref}`def-first-order-theory`,
{prf:ref}`def-elementary-equivalence`, {prf:ref}`def-semantic-consequence`,
{prf:ref}`def-satisfiable-theory`, and {prf:ref}`def-complete-theory`,
{prf:ref}`prop-models-of-theories`, {prf:ref}`prop-universal-theories`,
and {prf:ref}`prop-equivalence-modulo-theory`, and {prf:ref}`ex-axioms-for-relations`.
Every formula is equivalent, in nonempty structures, to a formula in which all
quantifiers stand in front ({prf:ref}`thm-prenex-normal-form` and
{prf:ref}`rem-prenex-empty-structure`). {prf:ref}`prop-satisfaction-expansion`
describes satisfaction under changes of the language, in particular the exchange of
variables for constants, and {prf:ref}`thm-number-of-formulas` counts the formulas
of a language. {prf:ref}`ex-cardinality-sentences` gives the sentences that say that
a structure has at least $n$ elements.

Languages, structures, homomorphisms, and expansions are those of
[](#sec-first-order-structures). In particular structures may be empty, and
constants are function symbols of arity $0$. Only $\bot$, $\to$, and $\forall$ are basic
logical symbols besides equality; the other connectives and $\exists$ are
abbreviations. An assignment gives values to the variables in a set that contains at
least the free variables of the formula considered, so that no element of the structure
is needed to speak of the truth of a formula without free variables.

(sec-terms-formulas)=
## Terms and formulas

:::{prf:definition} Term
:label: def-first-order-term

Let $S$ be a set of symbols, each with an arity in $\mathbb{N}$. The *expressions*
over $S$ are the finite sequences of symbols obtained by the following rule: if
$s\in S$ has arity $n$ and $w_1,\dots,w_n$ are expressions over $S$, then the sequence
$s\,w_1\dots w_n$, that is, $s$ followed by $w_1$, then by $w_2$, and so on, is an
expression over $S$. In particular a symbol of arity $0$ is an expression, of length
$1$.

Let $L$ be a first-order language. A set $\mathcal{V}$ is fixed whose elements are
called *variables*; they are different from all other symbols. The set
$\mathcal{V}$ is infinite, and it is taken so large that it contains every set of
variables under consideration and infinitely many other variables. For a set $X$ of
variables, the *$L$-terms* with variables in $X$ are the expressions over the set
that consists of the variables $x\in X$, as symbols of arity $0$, and the function
symbols of $L$, with their arities. So every variable and every constant is a term, and
if $f$ is a function symbol of arity $n$ and $t_1,\dots,t_n$ are terms, then
$f\,t_1\dots t_n$ is a term, which is written $f(t_1,\dots,t_n)$. A term without
variables is *closed*. One writes $t(x_1,\dots,x_n)$ for a term $t$ and distinct
variables $x_1,\dots,x_n$ among which are all variables that occur in $t$.
:::

:::{prf:lemma} Unique readability
:label: lem-unique-readability

Let $S$ be a set of symbols, each with an arity in $\mathbb{N}$. For every expression
$w$ over $S$ there are exactly one $n\in\mathbb{N}$, one symbol $s\in S$ of arity $n$,
and one sequence $w_1,\dots,w_n$ of expressions over $S$ with $w=s\,w_1\dots w_n$. In
particular every term that is not a variable is $f(t_1,\dots,t_n)$ for exactly one
function symbol $f$ and exactly one sequence of terms $t_1,\dots,t_n$.
:::

:::{prf:proof}
The existence of $n$, $s$, and $w_1,\dots,w_n$ is the definition of an expression. For
the uniqueness, the following claim is proved first: if $u$ and $u'$ are expressions
and $u$ is an initial segment of $u'$, then $u=u'$. The proof is by induction on the
length of $u$. Let $u=s\,u_1\dots u_n$ and $u'=s'\,u'_1\dots u'_{n'}$ with $s,s'\in S$
of arities $n,n'$ and expressions $u_i$, $u'_i$. The first symbols agree, so $s=s'$ and
$n=n'$. Suppose that $i\leq n$ and that $u_j=u'_j$ for all $j<i$. After the common
beginning $s\,u_1\dots u_{i-1}$ is removed, $u_i\dots u_n$ is an initial segment of
$u'_i\dots u'_n$. Hence $u_i$ and $u'_i$ are both initial segments of $u'_i\dots u'_n$,
and so one of them is an initial segment of the other. The shorter one is at most as
long as $u_i$, hence shorter than $u$, so $u_i=u'_i$ by the induction hypothesis. By
induction on $i$, $u_i=u'_i$ for all $i\leq n$, so $u=u'$.

Now let $s\,w_1\dots w_n=s'\,w'_1\dots w'_{n'}$, with symbols $s$ and $s'$ of arities
$n$ and $n'$ and expressions $w_i$ and $w'_i$. The argument just given, with the claim
in place of the induction hypothesis, shows that $s=s'$, $n=n'$, and $w_i=w'_i$ for all
$i\leq n$.
:::

By {prf:ref}`lem-unique-readability` a function on the expressions over $S$ can be
defined by recursion: its value at $s\,w_1\dots w_n$ is prescribed in terms of $s$, of
$w_1,\dots,w_n$, and of its values at $w_1,\dots,w_n$. A property of expressions can be
proved by induction in the same way.

:::{prf:definition} Formula
:label: def-first-order-formula

Let $L$ be a first-order language. The *atomic* $L$-formulas are the formal
equations $t_1=t_2$ between $L$-terms, and the expressions $R(t_1,\dots,t_n)$ with $R$
a relation symbol of $L$ of arity $n$ and $t_1,\dots,t_n$ terms. The
*$L$-formulas* are the expressions over the set of symbols that consists of the
atomic $L$-formulas and $\bot$ (falsity), of arity $0$, the implication sign $\to$, of
arity $2$, and the quantifiers $\forall x$, for all variables $x$, of arity $1$. One
writes $\varphi\to\psi$ for $\to\varphi\,\psi$, with parentheses where they are needed.
So atomic formulas and $\bot$ are formulas, and if $\varphi$ and $\psi$ are formulas
and $x$ is a variable, then $\varphi\to\psi$ and $\forall x\,\varphi$ are formulas.

The set of *free variables* of a formula is defined by recursion. The free
variables of an atomic formula are the variables that occur in it, $\bot$ has none,
those of $\varphi\to\psi$ are the free variables of $\varphi$ and those of $\psi$, and
those of $\forall x\,\varphi$ are the free variables of $\varphi$ other than $x$. A
variable $x$ is *bound* in a formula if $\forall x$ occurs in it. A
*sentence* is a formula without free variables. One writes
$\varphi(x_1,\dots,x_n)$ for a formula $\varphi$ and distinct variables $x_1,\dots,x_n$
among which are all free variables of $\varphi$.

The following abbreviations are used:
$$
\begin{aligned}
\neg\varphi&:\ \varphi\to\bot, & \top&:\ \neg\bot, &
\varphi\wedge\psi&:\ \neg(\varphi\to\neg\psi),\\
\varphi\vee\psi&:\ \neg\varphi\to\psi, & \exists x\,\varphi&:\ \neg\forall x\,\neg\varphi, &
\varphi\leftrightarrow\psi&:\ (\varphi\to\psi)\wedge(\psi\to\varphi).
\end{aligned}
$$
For formulas $\varphi_1,\dots,\varphi_n$, $\bigwedge_{i=1}^{n}\varphi_i$ is
$\varphi_1\wedge(\varphi_2\wedge(\dots\wedge\varphi_n))$ and
$\bigvee_{i=1}^{n}\varphi_i$ is $\varphi_1\vee(\varphi_2\vee(\dots\vee\varphi_n))$; for
$n=0$ they are $\top$ and $\bot$.

Let $\sigma$ be a *substitution*, that is, a function from a finite set $Y$ of
variables to the set of terms. For a term $t$, $t^{\sigma}$ is obtained by replacing
every $y\in Y$ in $t$ by $\sigma(y)$. If no variable that is bound in $\varphi$ occurs
in one of the terms $\sigma(y)$, then $\varphi^{\sigma}$ is obtained from $\varphi$ by
replacing every free occurrence of every $y\in Y$ by $\sigma(y)$: in atomic formulas
all terms $t$ are replaced by $t^\sigma$, and $\bot^\sigma=\bot$,
$(\varphi\to\psi)^\sigma=\varphi^\sigma\to\psi^\sigma$, and
$(\forall x\,\varphi)^\sigma=\forall x\,\varphi^{\sigma'}$, where $\sigma'$ is the
restriction of $\sigma$ to $Y\setminus\{x\}$. To *rename* a bound variable of
$\varphi$ is to replace a formula $\forall x\,\psi$ that occurs in $\varphi$ by
$\forall z\,\psi^{\tau}$, where the variable $z$ does not occur in $\psi$ and $\tau$ is
the substitution of $z$ for $x$. For a formula $\varphi(x_1,\dots,x_n)$ and terms
$t_1,\dots,t_n$, $\varphi(t_1,\dots,t_n)$ is the formula obtained by renaming bound
variables of $\varphi$, if necessary, so that none of them occurs in $t_1,\dots,t_n$,
and then substituting $t_i$ for $x_i$ for $1\leq i\leq n$.

Elsewhere other connectives and the quantifier $\exists$ are often taken as basic.
:::

(sec-satisfaction)=
## Satisfaction

:::{prf:definition} Satisfaction
:label: def-satisfaction

Let $L$ be a first-order language and $M$ an $L$-structure. An *assignment* in $M$
is a map $a\colon X\to M$ from a set $X$ of variables to $M$. For a variable $x$ and
$b\in M$, $a(x/b)\colon X\cup\{x\}\to M$ is the assignment that sends $x$ to $b$ and
agrees with $a$ on $X\setminus\{x\}$.

The *value* $t^M[a]\in M$ of an $L$-term $t$ with variables in $X$ is defined by
recursion:
$$
x^M[a]=a(x),\qquad
f(t_1,\dots,t_n)^M[a]=f^M\bigl(t_1^M[a],\dots,t_n^M[a]\bigr).
$$

For an $L$-formula $\varphi$ whose free variables belong to $X$, the relation
$M\models\varphi[a]$, read *$\varphi$ holds in $M$ under $a$*, or *$a$
satisfies $\varphi$ in $M$*, is defined by recursion on $\varphi$:

1. $M\models(t_1=t_2)[a]$ if $t_1^M[a]=t_2^M[a]$;
1. $M\models R(t_1,\dots,t_n)[a]$ if $R^M(t_1^M[a],\dots,t_n^M[a])$ holds;
1. $M\models\bot[a]$ never holds;
1. $M\models(\varphi\to\psi)[a]$ if $M\models\psi[a]$ or $M\not\models\varphi[a]$;
1. $M\models(\forall x\,\varphi)[a]$ if $M\models\varphi[a(x/b)]$ for every
   $b\in M$.

For a term $t(x_1,\dots,x_n)$, a formula $\varphi(x_1,\dots,x_n)$, and
$\bar a=(a_1,\dots,a_n)\in M^n$, one writes $t^M(\bar a)$ and
$M\models\varphi[\bar a]$, or $M\models\varphi(\bar a)$, for the value of $t$ and the
satisfaction of $\varphi$ under the assignment $x_i\mapsto a_i$. If $\varphi$ is a
sentence, $X$ may be empty; one writes $M\models\varphi$ and says that $\varphi$
*holds*, or is *true*, in $M$. If $M$ is empty, the only assignment in $M$ is
the empty one, and $M\models\forall x\,\varphi$ for every formula $\varphi$ that has no
free variable other than $x$.
:::

:::{prf:proposition} Values of terms
:label: prop-term-values

Let $L$ be a first-order language, $M$ an $L$-structure, $a\colon X\to M$ an assignment,
and $t$ an $L$-term with variables in $X$.

1. The value $t^M[a]$ depends only on the restriction of $a$ to the set of variables
   that occur in $t$.
1. Let $\sigma$ be a substitution defined on $Y$, let $s$ be a term with variables
   in $X\cup Y$, and suppose that the variables of the terms $\sigma(y)$, $y\in Y$, belong
   to $X$. Let $a^\sigma\colon X\cup Y\to M$ be the assignment with
   $a^\sigma(y)=\sigma(y)^M[a]$ for $y\in Y$ and $a^\sigma(x)=a(x)$ for
   $x\in X\setminus Y$. In this situation $(s^{\sigma})^M[a]=s^M[a^{\sigma}]$.
1. If $h\colon M\to N$ is a homomorphism of $L$-structures, then
   $h(t^M[a])=t^N[h\circ a]$. In particular, if $S$ is a substructure of $M$ and the
   values of $a$ lie in $S$, then $t^S[a]=t^M[a]\in S$.
1. For every $A\subseteq M$, the substructure of $M$ generated by $A$ is
   $$
   \langle A\rangle=\{t^M(\bar a):n\in\mathbb{N},\ t(x_1,\dots,x_n)\text{ an }L\text{-term},\
   \bar a\in A^n\}.
   $$
:::

:::{prf:proof}
Items (1), (2), and (3) are proved by induction on the term.

(1) If $t$ is the variable $x$, then $t^M[a]=a(x)$. If $t=f(t_1,\dots,t_n)$, the
variables of each $t_i$ occur in $t$, so the values $t_i^M[a]$ depend only on the
restriction of $a$ to the variables of $t$, and so does $f^M(t_1^M[a],\dots,t_n^M[a])$.

(2) If $s$ is a variable $y\in Y$, then $(s^\sigma)^M[a]=\sigma(y)^M[a]=s^M[a^\sigma]$.
If $s$ is a variable $x\in X\setminus Y$, then $s^\sigma=x$, and both sides are $a(x)$.
If $s=f(s_1,\dots,s_n)$, then $s^\sigma=f(s_1^\sigma,\dots,s_n^\sigma)$, and the
equality follows from those for $s_1,\dots,s_n$ by applying $f^M$.

(3) If $t=x$, both sides are $h(a(x))$. If $t=f(t_1,\dots,t_n)$, then
$$
h(t^M[a])=h\bigl(f^M(t_1^M[a],\dots,t_n^M[a])\bigr)
=f^N\bigl(h(t_1^M[a]),\dots,h(t_n^M[a])\bigr)=t^N[h\circ a],
$$
because $h$ is a homomorphism and by the induction hypothesis. The second statement is
the case of the inclusion $S\to M$.

(4) Let $B$ be the set on the right. If $t(x_1,\dots,x_n)$ is a term and
$\bar a\in A^n$, then $t^M(\bar a)\in\langle A\rangle$ by (3), since $\langle A\rangle$
is a substructure that contains $A$. So $B\subseteq\langle A\rangle$. The set $B$
contains $A$, because $a=x_1^M(a)$ for $a\in A$. It is closed under the functions of
$M$: let $f$ be an $m$-ary function symbol and $b_1,\dots,b_m\in B$. By (2), applied to
substitutions of variables for variables, the variables in a term may be renamed, so
$b_i=t_i^M(\bar a_i)$ for terms $t_1,\dots,t_m$ without common variables and tuples
$\bar a_i$ of elements of $A$. Hence
$f^M(b_1,\dots,b_m)=f(t_1,\dots,t_m)^M(\bar a_1,\dots,\bar a_m)\in B$. So $B$ is a
substructure that contains $A$, and $\langle A\rangle\subseteq B$ by
{prf:ref}`prop-substructure-lattice`(2).
:::

:::{prf:proposition} Rules for satisfaction
:label: prop-satisfaction-basic

Let $L$ be a first-order language, $M$ an $L$-structure, $a\colon X\to M$ an
assignment, and let $\varphi$ and $\psi$ be $L$-formulas.

1. If the free variables of $\varphi$ belong to $X$, then the truth of
   $M\models\varphi[a]$ depends only on the restriction of $a$ to the set of free
   variables of $\varphi$.
1. The abbreviations have their usual meaning. If the free variables of $\varphi$
   and $\psi$ belong to $X$, then $M\models\top[a]$; $M\models\neg\varphi[a]$ if and only
   if $M\not\models\varphi[a]$; $M\models(\varphi\wedge\psi)[a]$ if and only if
   $M\models\varphi[a]$ and $M\models\psi[a]$; $M\models(\varphi\vee\psi)[a]$ if and only
   if $M\models\varphi[a]$ or $M\models\psi[a]$; $M\models(\varphi\leftrightarrow\psi)[a]$
   if and only if either both of $M\models\varphi[a]$ and $M\models\psi[a]$ hold or
   neither holds. The same is true of finite conjunctions and disjunctions. If the free
   variables of $\varphi$ belong to $X\cup\{x\}$, then $M\models(\exists x\,\varphi)[a]$
   if and only if $M\models\varphi[a(x/b)]$ for some $b\in M$.
1. Let $\varphi=\varphi(x_1,\dots,x_n)$. Then
   $M\models\forall x_1\dots\forall x_n\,\varphi$ if and only if $M\models\varphi[\bar a]$
   for every $\bar a\in M^n$, and $M\models\exists x_1\dots\exists x_n\,\varphi$ if and
   only if $M\models\varphi[\bar a]$ for some $\bar a\in M^n$.
1. Let $\sigma$ be a substitution defined on $Y$ such that no variable that is bound
   in $\varphi$ occurs in one of the terms $\sigma(y)$, $y\in Y$. Suppose that the
   variables of these terms belong to $X$ and the free variables of $\varphi$ to
   $X\cup Y$, and let $a^\sigma\colon X\cup Y\to M$ be the assignment with
   $a^\sigma(y)=\sigma(y)^M[a]$ for $y\in Y$ and $a^\sigma(x)=a(x)$ for
   $x\in X\setminus Y$. In this situation $M\models\varphi^\sigma[a]$ if and only if
   $M\models\varphi[a^\sigma]$.
:::

:::{prf:proof}
(1) The proof is by induction on $\varphi$, for all assignments at once. For atomic
formulas it is {prf:ref}`prop-term-values`(1), and the cases of $\bot$ and
$\varphi\to\psi$ are immediate. If $a$ and $a'$ agree on the free variables of
$\forall x\,\varphi$, then $a(x/b)$ and $a'(x/b)$ agree on the free variables of
$\varphi$, for every $b\in M$, so the statement for $\varphi$ gives that for
$\forall x\,\varphi$.

(2) By definition, $M\models(\varphi\to\bot)[a]$ if and only if
$M\not\models\varphi[a]$. This is the case of $\neg$, and it gives that of $\top$. The
formula $\neg(\varphi\to\neg\psi)$ holds under $a$ if and only if $\varphi\to\neg\psi$
does not, that is, if and only if $\varphi$ holds and $\neg\psi$ does not. The formula
$\neg\varphi\to\psi$ holds if and only if $\psi$ holds or $\neg\varphi$ does not. The
case of $\leftrightarrow$ follows from those of $\to$ and $\wedge$, and finite
conjunctions and disjunctions are treated by induction on their number of members. The
formula $\neg\forall x\,\neg\varphi$ holds under $a$ if and only if it is not the case
that $M\not\models\varphi[a(x/b)]$ for all $b\in M$.

(3) This follows by induction on $n$ from the clause for $\forall$ and from (2).

(4) The proof is by induction on $\varphi$, for all $X$, $Y$, $\sigma$, and $a$ at once.
For atomic formulas the claim follows from {prf:ref}`prop-term-values`(2), and
for $\bot$ and implications it is immediate. Let $\varphi=\forall x\,\psi$ and let
$\sigma'$ be the restriction of $\sigma$ to $Y\setminus\{x\}$. For $b\in M$, the
induction hypothesis for $\psi$, $\sigma'$, and $a(x/b)$ says that
$M\models\psi^{\sigma'}[a(x/b)]$ if and only if $M\models\psi[(a(x/b))^{\sigma'}]$. Now
$(a(x/b))^{\sigma'}=a^\sigma(x/b)$: both send $x$ to $b$; at $y\in Y\setminus\{x\}$ the
first has the value $\sigma(y)^M[a(x/b)]$, which is $\sigma(y)^M[a]=a^\sigma(y)$
because $x$ is bound in $\varphi$ and so does not occur in $\sigma(y)$; at the other
variables both agree with $a$. Quantifying over $b$ gives the claim for
$\forall x\,\psi$.
:::

:::{prf:lemma} Renaming bound variables
:label: lem-renaming-bound-variables

Let $L$ be a first-order language, $M$ an $L$-structure, $a\colon X\to M$ an assignment,
and $\varphi$ an $L$-formula.

1. If $\varphi'$ is obtained from $\varphi$ by renaming bound variables, then
   $\varphi'$ and $\varphi$ have the same free variables, and if these belong to $X$, then
   $M\models\varphi'[a]$ if and only if $M\models\varphi[a]$.
1. Let $\varphi=\varphi(x_1,\dots,x_n)$, and let $t_1,\dots,t_n$ be terms with
   variables in $X$. The formula $\varphi(t_1,\dots,t_n)$ satisfies
   $$
   M\models\varphi(t_1,\dots,t_n)[a]\quad\Longleftrightarrow\quad
   M\models\varphi\bigl[t_1^M[a],\dots,t_n^M[a]\bigr].
   $$
:::

:::{prf:proof}
(1) It suffices to treat one step, in which a formula $\forall x\,\psi$ that occurs in
$\varphi$ is replaced by $\forall z\,\psi^\tau$, where $z$ does not occur in $\psi$ and
$\tau$ substitutes $z$ for $x$. If $z=x$, then $\psi^\tau=\psi$. Let $z\neq x$. The
free variables of $\psi^\tau$ are those of $\psi$ with $x$, if it is among them,
replaced by $z$; so $\forall z\,\psi^\tau$ and $\forall x\,\psi$ have the same free
variables. Let $c\colon X'\to M$ be an assignment whose domain contains them. By
{prf:ref}`prop-satisfaction-basic`(1) it may be assumed that $X'$ is the set of
these free variables, so that $x,z\notin X'$. For $b\in M$,
{prf:ref}`prop-satisfaction-basic`(4), applied to $\psi$, $\tau$, and $c(z/b)$,
shows that $M\models\psi^\tau[c(z/b)]$ if and only if $M\models\psi[d]$, where
$d(x)=b$, $d(z)=b$, and $d$ agrees with $c$ on $X'$. Since $z$ does not occur in $\psi$,
the latter is equivalent to $M\models\psi[c(x/b)]$ by
{prf:ref}`prop-satisfaction-basic`(1). Quantifying over $b$ shows that
$\forall z\,\psi^\tau$ and $\forall x\,\psi$ hold under the same assignments. By
induction on $\varphi$, replacing an occurrence of $\forall x\,\psi$ in $\varphi$ by a
formula with the same free variables that holds under the same assignments does not
change the free variables of $\varphi$ or the assignments under which it holds.

(2) Let $\varphi'$ be obtained from $\varphi$ by renaming bound variables so that none
of them occurs in $t_1,\dots,t_n$, and let $\sigma$ be the substitution
$x_i\mapsto t_i$. By {prf:ref}`prop-satisfaction-basic`(1) and (4),
$M\models(\varphi')^\sigma[a]$ if and only if
$M\models\varphi'[t_1^M[a],\dots,t_n^M[a]]$, and by part (1) this is equivalent to
$M\models\varphi[t_1^M[a],\dots,t_n^M[a]]$.
:::

(sec-formulas-homomorphisms)=
## Formulas and homomorphisms

:::{prf:lemma} Homomorphisms and atomic formulas
:label: lem-homomorphisms-atomic-formulas

Let $L$ be a first-order language, let $M$ and $N$ be $L$-structures, and let
$h\colon M\to N$ be a map.

1. $h$ is a homomorphism if and only if $M\models\varphi[\bar a]$ implies
   $N\models\varphi[h(\bar a)]$, for every atomic $L$-formula $\varphi(x_1,\dots,x_n)$ and
   every $\bar a\in M^n$.
1. $h$ is an embedding if and only if $M\models\varphi[\bar a]$ is equivalent to
   $N\models\varphi[h(\bar a)]$, for every atomic $L$-formula $\varphi(x_1,\dots,x_n)$ and
   every $\bar a\in M^n$.
:::

:::{prf:proof}
Let $h$ be a homomorphism. By {prf:ref}`prop-term-values`(3),
$t^N(h(\bar a))=h(t^M(\bar a))$ for every term $t(x_1,\dots,x_n)$. If
$t_1^M(\bar a)=t_2^M(\bar a)$, then $t_1^N(h(\bar a))=t_2^N(h(\bar a))$, and the
converse holds if $h$ is injective. If $R^M(t_1^M(\bar a),\dots,t_m^M(\bar a))$ holds,
then $R^N$ holds of the image of this tuple under $h$, which is
$(t_1^N(h(\bar a)),\dots,t_m^N(h(\bar a)))$, and the converse is true if $h$ is an
embedding. This proves one direction of (1) and of (2).

For the converse in (1), let $f$ be an $n$-ary function symbol, $\bar a\in M^n$, and
$b=f^M(\bar a)$. The atomic formula $f(x_1,\dots,x_n)=y$ holds in $M$ at $(\bar a,b)$,
so it holds in $N$ at $(h(\bar a),h(b))$, that is, $f^N(h(\bar a))=h(f^M(\bar a))$. If
$R$ is an $n$-ary relation symbol, the atomic formula $R(x_1,\dots,x_n)$ shows that
$R^M(\bar a)$ implies $R^N(h(\bar a))$. For the converse in (2), the same formula shows
that $h$ reflects $R$, and the formula $x=y$ shows that $h(a)=h(b)$ implies $a=b$ for
$a,b\in M$.
:::

:::{prf:definition} Quantifier-free and prenex formulas
:label: def-quantifier-free-formula

Let $L$ be a first-order language. An $L$-formula is *quantifier-free* if no
quantifier $\forall x$ occurs in it, that is, if it is built from atomic formulas and
$\bot$ by means of $\to$. Hence $\neg\varphi$, $\varphi\wedge\psi$, $\varphi\vee\psi$,
and $\varphi\leftrightarrow\psi$ are quantifier-free if $\varphi$ and $\psi$ are. A
formula is *prenex* if it has the form
$$
Q_1x_1\,\dots\,Q_nx_n\,\psi
$$
with $n\in\mathbb{N}$, variables $x_1,\dots,x_n$, each $Q_i$ one of the symbols
$\forall$ and $\exists$, and $\psi$ quantifier-free. It is *universal* if it has
this form with $Q_1=\dots=Q_n=\forall$, and *existential* if it has this form with
$Q_1=\dots=Q_n=\exists$. A quantifier-free formula is universal and existential, with
$n=0$.

Elsewhere a larger class of
formulas is called universal, or existential, in which conjunctions and disjunctions may stand
outside the quantifiers.
:::

:::{prf:proposition} Preservation of formulas
:label: prop-satisfaction-isomorphism

Let $L$ be a first-order language, let $M$ and $N$ be $L$-structures, $h\colon M\to N$
a map, $\varphi(x_1,\dots,x_n)$ an $L$-formula, and $\bar a\in M^n$.

1. If $h$ is an isomorphism, then $M\models\varphi[\bar a]$ if and only if
   $N\models\varphi[h(\bar a)]$.
1. If $h$ is an embedding and $\varphi$ is quantifier-free, then
   $M\models\varphi[\bar a]$ if and only if $N\models\varphi[h(\bar a)]$.
1. If $h$ is an embedding, $\varphi$ is existential, and $M\models\varphi[\bar a]$,
   then $N\models\varphi[h(\bar a)]$.
1. If $h$ is an embedding, $\varphi$ is universal, and $N\models\varphi[h(\bar a)]$,
   then $M\models\varphi[\bar a]$.

In particular, if $M$ is a substructure of $N$ and $\varphi$ is quantifier-free, then
$M\models\varphi[\bar a]$ if and only if $N\models\varphi[\bar a]$.
:::

:::{prf:proof}
For an assignment $a$ in $M$, $h\circ a$ is an assignment in $N$ with the same domain,
and $h\circ(a(x/b))=(h\circ a)(x/h(b))$ for $b\in M$. Each statement is proved for
arbitrary assignments $a$ and $h\circ a$ in place of $\bar a$ and $h(\bar a)$.

(2) The proof is by induction on $\varphi$. For atomic formulas this is
{prf:ref}`lem-homomorphisms-atomic-formulas`(2), $\bot$ holds neither in $M$ nor in
$N$, and the statements for $\varphi$ and $\psi$ give that for $\varphi\to\psi$.

(1) An isomorphism is an embedding, so the induction in the proof of (2) covers all
cases except that of a quantifier. Suppose that the statement holds for $\varphi$ and
all assignments. Since $h$ is surjective, $N\models(\forall x\,\varphi)[h\circ a]$ if
and only if $N\models\varphi[(h\circ a)(x/h(b))]$ for all $b\in M$. By the hypothesis
on $\varphi$ this is the case if and only if $M\models\varphi[a(x/b)]$ for all
$b\in M$, that is, $M\models(\forall x\,\varphi)[a]$.

(3) The proof is by induction on the number of quantifiers in front of the
quantifier-free part; without quantifiers it is (2). If
$M\models(\exists x\,\varphi)[a]$, there is $b\in M$ with $M\models\varphi[a(x/b)]$ by
{prf:ref}`prop-satisfaction-basic`(2). By the induction hypothesis
$N\models\varphi[(h\circ a)(x/h(b))]$, so $N\models(\exists x\,\varphi)[h\circ a]$.

(4) Again the proof is by induction on the number of quantifiers, starting with (2). If
$N\models(\forall x\,\varphi)[h\circ a]$ and $b\in M$, then
$N\models\varphi[(h\circ a)(x/h(b))]$, so $M\models\varphi[a(x/b)]$ by the induction
hypothesis. Hence $M\models(\forall x\,\varphi)[a]$.

The last statement is (2) for the inclusion map.
:::

(sec-theories-models)=
## Theories and models

:::{prf:definition} Theory, model
:label: def-first-order-theory

Let $L$ be a first-order language. An *$L$-theory* is a set of $L$-sentences. An
$L$-structure $M$ is a *model* of an $L$-theory $T$, written $M\models T$, if
$M\models\varphi$ for every $\varphi\in T$. The *theory* of an $L$-structure $M$
is the set
$$
\mathrm{Th}(M)=\{\varphi:\varphi\text{ is an }L\text{-sentence and }M\models\varphi\}.
$$
A theory is *universal* if all its elements are universal sentences.
:::

:::{prf:definition} Elementary equivalence
:label: def-elementary-equivalence

Let $L$ be a first-order language. Two $L$-structures $M$ and $N$ are
*elementarily equivalent*, written $M\equiv N$, if
$\mathrm{Th}(M)=\mathrm{Th}(N)$, that is, if $M\models\varphi$ if and only if
$N\models\varphi$, for every $L$-sentence $\varphi$.
:::

:::{prf:proposition} Models of theories
:label: prop-models-of-theories

Let $L$ be a first-order language, let $T$ and $T'$ be $L$-theories, and let $M$ and $N$
be $L$-structures.

1. $M\models T\cup T'$ if and only if $M\models T$ and $M\models T'$. If
   $T\subseteq T'$ and $M\models T'$, then $M\models T$.
1. $M\models T$ if and only if $T\subseteq\mathrm{Th}(M)$.
1. $N\models\mathrm{Th}(M)$ if and only if $M\equiv N$.
1. Elementary equivalence is an equivalence relation. If $M\equiv N$, then
   $M\models T$ if and only if $N\models T$.
1. If $M$ and $N$ are isomorphic, then $M\equiv N$.
:::

:::{prf:proof}
(1), (2), and (4) are immediate from the definitions. (3) If $M\equiv N$, then
$N\models\mathrm{Th}(N)=\mathrm{Th}(M)$. Conversely, let $N\models\mathrm{Th}(M)$ and
let $\varphi$ be a sentence. If $M\models\varphi$, then $\varphi\in\mathrm{Th}(M)$, so
$N\models\varphi$. If $M\not\models\varphi$, then $M\models\neg\varphi$ by
{prf:ref}`prop-satisfaction-basic`(2), so $N\models\neg\varphi$ and
$N\not\models\varphi$. (5) This is {prf:ref}`prop-satisfaction-isomorphism`(1)
for sentences.
:::

:::{prf:proposition} Universal theories and substructures
:label: prop-universal-theories

Let $L$ be a first-order language, $T$ a universal $L$-theory, $N$ a model of $T$, and
$M$ an $L$-structure. If there is an embedding $M\to N$, then $M$ is a model of $T$. In
particular every substructure of $N$ is a model of $T$.
:::

:::{prf:proof}
Let $\varphi\in T$. Since $N\models\varphi$ and $\varphi$ is universal,
$M\models\varphi$ by {prf:ref}`prop-satisfaction-isomorphism`(4), applied to the
sentence $\varphi$. The inclusion of a substructure is an embedding.
:::

:::{prf:example} Axioms for relations and graphs
:label: ex-axioms-for-relations

Let $L$ be a first-order language with a binary relation symbol $R$, and let $M$ be an
$L$-structure. The sentences
$$
\begin{aligned}
&\forall x\,R(x,x),\qquad \forall x\,\neg R(x,x),\qquad
\forall x\,\forall y\,(R(x,y)\to R(y,x)),\\
&\forall x\,\forall y\,(R(x,y)\to(R(y,x)\to x=y)),\qquad
\forall x\,\forall y\,(R(x,y)\vee R(y,x)),\\
&\forall x\,\forall y\,\forall z\,(R(x,y)\to(R(y,z)\to R(x,z)))
\end{aligned}
$$
hold in $M$ if and only if the relation $R^M$ is, respectively, reflexive, irreflexive,
symmetric, antisymmetric, total, transitive. All of them are universal. If $R$ is the
only symbol of $L$, the models of the theory consisting of the second and the third
sentence are the graphs of {prf:ref}`ex-first-order-structures`, with $R^M$ as
adjacency. This theory has a nonempty model, the graph with one vertex, and by
{prf:ref}`prop-universal-theories` every substructure of a graph, that is, every
induced subgraph, is a graph.
:::

(sec-semantic-consequence)=
## Consequence, satisfiable and complete theories

:::{prf:definition} Consequence, equivalence modulo a theory
:label: def-semantic-consequence

Let $L$ be a first-order language, $T$ an $L$-theory, and $\varphi$ an $L$-formula. The
formula $\varphi$ is a *consequence* of $T$, written $T\models\varphi$, if
$M\models\varphi[a]$ for every nonempty model $M$ of $T$ and every assignment $a$ in
$M$ whose domain contains the free variables of $\varphi$. For a sentence $\varphi$
this means that $\varphi$ holds in every nonempty model of $T$. Two formulas $\varphi$
and $\psi$ are *equivalent modulo $T$*, or *$T$-equivalent*, if
$T\models\varphi\leftrightarrow\psi$. Formulas that are equivalent modulo the empty
theory are called *logically equivalent*: they are satisfied by the same
assignments in every nonempty $L$-structure.

The restriction to nonempty models follows the usual convention that structures are
nonempty. Elsewhere empty
models are admitted in the definition of consequence.
:::

:::{prf:proposition} Laws of equivalence modulo a theory
:label: prop-equivalence-modulo-theory

Let $L$ be a first-order language, $T$ an $L$-theory, $x$ a variable, and let
$\varphi$, $\varphi'$, $\psi$, $\psi'$, and $\chi$ be $L$-formulas.

1. Equivalence modulo $T$ is an equivalence relation on the set of $L$-formulas, and
   $\varphi$ and $\psi$ are $T$-equivalent if and only if $T\models\varphi\to\psi$ and
   $T\models\psi\to\varphi$. If $\varphi$ and $\psi$ are $T$-equivalent, $M$ is a nonempty
   model of $T$, and $a$ an assignment in $M$ whose domain contains their free variables,
   then $M\models\varphi[a]$ if and only if $M\models\psi[a]$.
1. If $\varphi$ is $T$-equivalent to $\varphi'$ and $\psi$ is $T$-equivalent to
   $\psi'$, then $\neg\varphi$ is $T$-equivalent to $\neg\varphi'$, $\varphi\to\psi$ to
   $\varphi'\to\psi'$, $\forall x\,\varphi$ to $\forall x\,\varphi'$, and
   $\exists x\,\varphi$ to $\exists x\,\varphi'$.
1. The following pairs of formulas are logically equivalent: $\varphi$ and
   $\neg\neg\varphi$; $\varphi\to\psi$ and $\neg\varphi\vee\psi$; $\varphi\vee\psi$ and
   $\neg(\neg\varphi\wedge\neg\psi)$; $\varphi\wedge\psi$ and
   $\neg(\neg\varphi\vee\neg\psi)$; $\forall x\,\varphi$ and $\neg\exists x\,\neg\varphi$;
   $\exists x\,\varphi$ and $\neg\forall x\,\neg\varphi$; $\varphi\wedge\neg\varphi$ and
   $\bot$; $\varphi\vee\neg\varphi$ and $\top$.
1. $T\models(\varphi\vee\psi)\to\chi$ if and only if $T\models\varphi\to\chi$ and
   $T\models\psi\to\chi$; $T\models\chi\to(\varphi\wedge\psi)$ if and only if
   $T\models\chi\to\varphi$ and $T\models\chi\to\psi$; $T\models\bot\to\varphi$ and
   $T\models\varphi\to\top$.
:::

:::{prf:proof}
Let $M$ be a nonempty model of $T$. Every assignment in $M$ extends to any larger set
of variables, because $M$ is nonempty, and by
{prf:ref}`prop-satisfaction-basic`(1) this does not change the truth of a
formula whose free variables are in the domain. So in all the statements it may be
assumed that the assignments $a$ have a domain containing the free variables of all the
formulas considered. By {prf:ref}`prop-satisfaction-basic`(2), $\varphi$ and
$\psi$ are $T$-equivalent if and only if, for every nonempty model $M$ of $T$ and every
such $a$, $M\models\varphi[a]$ is equivalent to $M\models\psi[a]$.

(1) This is the characterisation just given, since the equivalence of two conditions is
reflexive, symmetric, and transitive, and is the conjunction of two implications.

(2) The truth of $\neg\varphi$ and of $\varphi\to\psi$ under $a$ depends only on the
truth of $\varphi$ and $\psi$ under $a$. The truth of $\forall x\,\varphi$ and of
$\exists x\,\varphi$ under $a$ depends only on the set of those $b\in M$ for which
$M\models\varphi[a(x/b)]$, and this set is the same for $\varphi'$.

(3) In each case, {prf:ref}`prop-satisfaction-basic`(2) translates the statement
that the two formulas hold under the same assignments into a law for the words
*not*, *and*, *or*, *for all* and *there is*; for instance,
$\varphi\vee\psi$ fails under $a$ if and only if $\varphi$ and $\psi$ both fail, and
$\forall x\,\varphi$ fails if and only if $\varphi$ fails under $a(x/b)$ for some $b$.

(4) For every nonempty model $M$ of $T$ and every assignment $a$,
$(\varphi\vee\psi)\to\chi$ holds under $a$ if and only if both $\varphi\to\chi$ and
$\psi\to\chi$ hold under $a$: each of the two conditions says that $\chi$ holds or that
$\varphi$ and $\psi$ both fail. Likewise $\chi\to(\varphi\wedge\psi)$ holds under $a$
if and only if both $\chi\to\varphi$ and $\chi\to\psi$ do, since each condition says
that $\chi$ fails or that $\varphi$ and $\psi$ both hold. The last two statements are
true because $\bot$ never holds and $\top$ always does.
:::

:::{prf:definition} Satisfiable theory
:label: def-satisfiable-theory

Let $L$ be a first-order language. An $L$-theory $T$ is *satisfiable* if it has a
nonempty model. It is *finitely satisfiable* if every finite subset of $T$ is
satisfiable. Satisfiable theories are also called *consistent*.
:::

:::{prf:definition} Complete theory
:label: def-complete-theory

Let $L$ be a first-order language. An $L$-theory $T$ is *complete* if it is
satisfiable and, for every $L$-sentence $\varphi$, $T\models\varphi$ or
$T\models\neg\varphi$. Since $T$ has a
nonempty model, only one of the two holds, by
{prf:ref}`prop-satisfaction-basic`(2). Elsewhere a complete theory is not required to be satisfiable. For a nonempty $L$-structure $M$, the
theory $\mathrm{Th}(M)$ is complete: $M$ is a model of it, and for every sentence
$\varphi$ one of $\varphi$ and $\neg\varphi$ belongs to it.
:::

(sec-formulas-normal-forms)=
## Normal forms, language maps, and cardinality

:::{prf:theorem} Prenex normal form
:label: thm-prenex-normal-form

Let $L$ be a first-order language. For every $L$-formula $\varphi$ there is a prenex
$L$-formula $\varphi^*$, with free variables among those of $\varphi$, that is
logically equivalent to $\varphi$: for every nonempty $L$-structure $M$ and every
assignment $a$ in $M$ whose domain contains the free variables of $\varphi$,

$$
M\models\varphi[a]\quad\Longleftrightarrow\quad M\models\varphi^*[a].
$$
:::

:::{prf:proof}
The proof uses four equivalences. Let $\varphi$ and $\psi$ be formulas and $x$ a
variable.

(a) If $x$ is not free in $\psi$, then $(\forall x\,\varphi)\to\psi$ is logically
equivalent to $\exists x\,(\varphi\to\psi)$, and $(\exists x\,\varphi)\to\psi$ is
logically equivalent to $\forall x\,(\varphi\to\psi)$.

(b) If $x$ is not free in $\varphi$, then $\varphi\to\forall x\,\psi$ is logically
equivalent to $\forall x\,(\varphi\to\psi)$, and $\varphi\to\exists x\,\psi$ is
logically equivalent to $\exists x\,(\varphi\to\psi)$.

To prove (a), let $M$ be nonempty and $a$ an assignment in $M$ whose domain contains
the free variables of both formulas. By {prf:ref}`prop-satisfaction-basic`(1),
the truth of $\psi$ under $a(x/b)$ does not depend on $b$; say that $\psi$ holds if it
holds for these assignments. The formula $(\forall x\,\varphi)\to\psi$ fails if and
only if $\varphi$ holds under $a(x/b)$ for all $b\in M$ and $\psi$ does not hold. The
formula $\exists x\,(\varphi\to\psi)$ fails if and only if, for all $b\in M$, $\varphi$
holds under $a(x/b)$ and $\psi$ does not hold. Since $M$ is nonempty, these conditions
are the same. Both $(\exists x\,\varphi)\to\psi$ and $\forall x\,(\varphi\to\psi)$ fail
if and only if $\varphi$ holds under $a(x/b)$ for some $b\in M$ and $\psi$ does not
hold. The proof of (b) has the same form: $\varphi\to\forall x\,\psi$ and
$\forall x\,(\varphi\to\psi)$ fail if and only if $\varphi$ holds and $\psi$ fails
under $a(x/b)$ for some $b$, and $\varphi\to\exists x\,\psi$ and
$\exists x\,(\varphi\to\psi)$ fail if and only if $\varphi$ holds and $\psi$ fails
under $a(x/b)$ for all $b$, where for the last formula the nonemptiness of $M$ is used.

Next, if $\varphi$ and $\psi$ are prenex, then $\varphi\to\psi$ is logically equivalent
to a prenex formula with the same free variables. Let
$\varphi=Q_1x_1\dots Q_kx_k\,\varphi_0$ and $\psi=Q'_1y_1\dots Q'_ly_l\,\psi_0$ with
$\varphi_0$ and $\psi_0$ quantifier-free; the proof is by induction on $k+l$. If
$k=l=0$, then $\varphi\to\psi$ is quantifier-free. Let $k>0$ and
$\varphi=Q_1x_1\,\varphi_1$. After renaming bound variables, which by
{prf:ref}`lem-renaming-bound-variables`(1) changes neither the free variables nor the
assignments that satisfy the formula, and which does not change the number of
quantifiers in front or the quantifier-free form of the rest, $x_1$ does not occur in
$\psi$. By (a), $\varphi\to\psi$ is logically equivalent to $Qx_1\,(\varphi_1\to\psi)$,
where $Q$ is $\exists$ if $Q_1$ is $\forall$, and $\forall$ if $Q_1$ is $\exists$. By
the induction hypothesis $\varphi_1\to\psi$ is logically equivalent to a prenex formula
$\chi$ with the same free variables, so $\varphi\to\psi$ is logically equivalent to
$Qx_1\,\chi$ by {prf:ref}`prop-equivalence-modulo-theory`(1) and (2). If $k=0$
and $l>0$, the same argument with (b) moves $Q'_1y_1$ to the front, after renaming
$y_1$ so that it does not occur in $\varphi$.

Now the theorem follows by induction on $\varphi$. Atomic formulas and $\bot$ are
quantifier-free. If $\varphi^*$ and $\psi^*$ are prenex formulas for $\varphi$ and
$\psi$, then $\varphi\to\psi$ is logically equivalent to $\varphi^*\to\psi^*$ by
{prf:ref}`prop-equivalence-modulo-theory`(2), hence to a prenex formula with the
same free variables as $\varphi^*\to\psi^*$. Finally $\forall x\,\varphi$ is logically
equivalent to the prenex formula $\forall x\,\varphi^*$.
:::

:::{prf:remark} The empty structure
:label: rem-prenex-empty-structure

In the empty structure a sentence that begins with $\forall$ is true and a sentence
that begins with $\exists$ is false, so a prenex sentence that is logically equivalent
to a sentence $\varphi$ in the sense of {prf:ref}`def-semantic-consequence` need
not have the same truth value in the empty structure. If $L$ has no relation symbols of
arity $0$, then every formula $\varphi$ has a prenex form that is satisfied by the same
assignments in all $L$-structures. If $\varphi$ has a free variable, or if $L$ has a
constant, only nonempty structures matter. Otherwise $\varphi$ is a sentence, there is
exactly one $L$-structure with empty underlying set, and if $\varphi^*$ is a prenex
form of $\varphi$ and $y$ a variable that does not occur in it, then
$\forall y\,\varphi^*$ is suitable if $\varphi$ holds in the empty structure, and
$\exists y\,\varphi^*$ if it does not. With relation symbols of arity $0$ this can fail.
:::

:::{prf:proposition} Satisfaction and change of language
:label: prop-satisfaction-expansion

Let $L$ and $L'$ be first-order languages. For a language map $\lambda\colon L\to L'$,
an $L$-term $t$, an $L$-formula $\varphi$, and an $L$-theory $T$, let $\lambda(t)$ and
$\lambda(\varphi)$ be obtained from $t$ and $\varphi$ by replacing every symbol of $L$
by its image under $\lambda$, and let $\lambda(T)=\{\lambda(\varphi):\varphi\in T\}$.
If $L\subseteq L'$ and $\lambda$ is the inclusion, then $\lambda(t)=t$ and
$\lambda(\varphi)=\varphi$.

1. Let $M'$ be an $L'$-structure, $M$ its reduct along $\lambda$, and $a$ an
   assignment in $M$. For every $L$-term $t$ and every $L$-formula $\varphi$ whose free
   variables are in the domain of $a$, $\lambda(t)^{M'}[a]=t^M[a]$, and
   $M'\models\lambda(\varphi)[a]$ if and only if $M\models\varphi[a]$. Hence
   $M'\models\lambda(T)$ if and only if $M\models T$.
1. If $\lambda$ is injective, then $\lambda(T)$ is satisfiable if and only if $T$ is
   satisfiable.
1. Let $M$ be an $L$-structure, $A$ a set, $g\colon A\to M$ a map,
   $\varphi(x_1,\dots,x_n,y_1,\dots,y_m)$ an $L$-formula, $\bar a\in A^n$, and
   $\bar b\in M^m$. Let $\varphi(\bar a,\bar y)$ be the $L(A)$-formula obtained from
   $\varphi$ by substituting the constants $a_i$ for the variables $x_i$. In the expansion
   $(M,g)$ of $M$ to $L(A)$, $\varphi(\bar a,\bar y)$ is satisfied by $\bar b$ if and only
   if $M\models\varphi[g(\bar a),\bar b]$. In particular, if $A\subseteq M$, then
   $M_A\models\varphi(\bar a)$ if and only if $M\models\varphi[\bar a]$, for every
   $L$-formula $\varphi(x_1,\dots,x_n)$ and every $\bar a\in A^n$.
1. Let $A$ be a set. Every $L(A)$-formula $\psi(y_1,\dots,y_m)$ is
   $\varphi(\bar a,\bar y)$ for an $L$-formula $\varphi(x_1,\dots,x_n,y_1,\dots,y_m)$ and
   a tuple $\bar a$ of distinct elements of $A$.
1. Let $T$ be an $L$-theory, $\varphi(x_1,\dots,x_n)$ an $L$-formula, and
   $C=\{c_1,\dots,c_n\}$ a set of $n$ constants that are not in $L$. Then
   $T\models\varphi$ if and only if $T\models\varphi(c_1,\dots,c_n)$, where on the right
   $T$ is regarded as an $L(C)$-theory.

:::

:::{prf:proof}
(1) By the definition of the reduct, $\lambda(f)^{M'}=f^M$ and $\lambda(R)^{M'}=R^M$
for all symbols $f$ and $R$ of $L$. So the recursions that define the values of $t$ in
$M$ and of $\lambda(t)$ in $M'$ are the same, and so are those that define the
satisfaction of $\varphi$ in $M$ and of $\lambda(\varphi)$ in $M'$, since $M$ and $M'$
have the same elements.

(2) If $M'$ is a nonempty model of $\lambda(T)$, its reduct along $\lambda$ is a
nonempty model of $T$ by (1). If $M$ is a nonempty model of $T$, it has an expansion
$M'$ along $\lambda$ by {prf:ref}`prop-language-expansion-basic`(1), and
$M'\models\lambda(T)$ by (1).

(3) The formula $\varphi(\bar a,\bar y)$ is $\varphi^\sigma$ for the substitution
$\sigma$ that sends $x_i$ to the constant $a_i$. No variable occurs in a constant, and
the value of $a_i$ in $(M,g)$ is $g(a_i)$. So
{prf:ref}`prop-satisfaction-basic`(4), applied in $(M,g)$ to the assignment
$y_j\mapsto b_j$, says that $\varphi(\bar a,\bar y)$ is satisfied by $\bar b$ in
$(M,g)$ if and only if $(M,g)\models\varphi[g(\bar a),\bar b]$. By (1), applied to the
inclusion $L\to L(A)$, the latter is equivalent to $M\models\varphi[g(\bar a),\bar b]$.

(4) Let $a_1,\dots,a_n$ be the distinct elements of $A$ that occur as constants in
$\psi$. Choose distinct variables $x_1,\dots,x_n$ that do not occur in $\psi$ and are
different from $y_1,\dots,y_m$, and let $\varphi$ be obtained from $\psi$ by replacing
every occurrence of $a_i$ by $x_i$. This is an $L$-formula, and since no $x_i$ is bound
in it, $\varphi(\bar a,\bar y)=\psi$.

(5) Let $T\models\varphi$ and let $N$ be a nonempty $L(C)$-structure that is a model of
$T$. It is $(M,g)$ for its reduct $M$ to $L$ and the map $g$ that sends each $c_i$ to
its interpretation. By (1), $M$ is a model of $T$, so
$M\models\varphi[g(c_1),\dots,g(c_n)]$, and $N\models\varphi(c_1,\dots,c_n)$ by (3).
Conversely, let $T\models\varphi(c_1,\dots,c_n)$, let $M$ be a nonempty model of $T$,
and $\bar a\in M^n$. The constants $c_i$ are distinct, so there is a map
$g\colon C\to M$ with $g(c_i)=a_i$. By (1), $(M,g)$ is a model of $T$, so
$(M,g)\models\varphi(c_1,\dots,c_n)$ and $M\models\varphi[\bar a]$ by (3). By
{prf:ref}`prop-satisfaction-basic`(1), every assignment is covered by such
tuples.
:::

:::{prf:theorem} The number of terms and formulas
:label: thm-number-of-formulas

Let $L$ be a first-order language, let $X$ be a set of variables, and $V$ a countably
infinite set of variables.

1. There are at most $\max(|X|,|F|,\aleph_0)$ $L$-terms with variables in $X$, where
   $F$ is the set of function symbols of $L$.
1. There are at most $\max(|X|,|L|,\aleph_0)$ $L$-formulas whose free variables
   belong to $X$ and whose bound variables belong to $V$. Every $L$-formula with free
   variables in $X$ can be turned into one of these by renaming its bound variables.
1. In particular there are at most $\max(|L|,\aleph_0)$ $L$-formulas with variables
   in $V$, and at most $\max(|L|,\aleph_0)$ $L$-sentences with variables in $V$.
:::

:::{prf:proof}
(1) The terms are finite sequences of elements of the disjoint union $X\sqcup F$. By
{prf:ref}`thm-cardinal-absorption`, $|X\sqcup F|\leq\max(|X|,|F|,\aleph_0)$, and by
{prf:ref}`thm-finite-sequences-cardinality` the set of finite sequences of elements
of a set $S$ has cardinality at most $\max(|S|,\aleph_0)$; if $S$ is empty, the empty
sequence is the only one.

(2) Let $\kappa=\max(|X|,|L|,\aleph_0)$. By (1) the set $U$ of terms with variables in
$X\cup V$ has cardinality at most $\kappa$. An equation between terms in $U$ is given
by a pair of elements of $U$, and an atomic formula $R(t_1,\dots,t_n)$ with terms in
$U$ by a relation symbol and a finite sequence of elements of $U$. So there are at most
$\kappa\cdot\kappa+|L|\cdot\kappa\leq\kappa$ atomic formulas with variables in
$X\cup V$. The formulas with free variables in $X$ and bound variables in $V$ are
expressions over the set that consists of these atomic formulas, of $\bot$ and $\to$,
and of the quantifiers $\forall x$ for $x\in V$. This set has cardinality at most
$\kappa+\aleph_0=\kappa$, so the set of finite sequences of its elements has
cardinality at most $\kappa$. Given a formula with free variables in $X$, its finitely
many bound variables can be renamed one after the other, from the innermost quantifiers
outwards, each to an element of $V$ that does not yet occur in the formula.

(3) The formulas with variables in $V$ are the case $X=V$ of (2), and the sentences are
among them.
:::

:::{prf:example} Sentences about the number of elements
:label: ex-cardinality-sentences

Let $L$ be a first-order language and $M$ an $L$-structure.

1. For $n\in\mathbb{N}$ let $\varphi_{\geq n}$ be the sentence

   $$
   \exists x_1\,\dots\,\exists x_n\,\bigwedge_{1\leq i<j\leq n}\neg\,x_i=x_j .
   $$

   By {prf:ref}`prop-satisfaction-basic`(2) and (3), $M\models\varphi_{\geq n}$ if
   and only if $M$ contains $n$ distinct elements, that is, $n\leq|M|$. For $n=0$ the
   sentence is $\top$, and for $n=1$ it is $\exists x_1\,\top$.
1. The models of the theory $\{\varphi_{\geq n}:n\in\mathbb{N}\}$ are the infinite
   $L$-structures, and the models of $\{\varphi_{\geq 1}\}$ are the nonempty
   $L$-structures. Hence if $M\equiv N$, then $M$ is nonempty if and only if $N$ is
   nonempty, and $M$ is infinite if and only if $N$ is infinite.
1. Let $A$ be a set, and let $D_A$ be the $L(A)$-theory of all sentences $\neg\,a=b$
   with $a,b\in A$ and $a\neq b$. For a map $g\colon A\to M$, $(M,g)\models D_A$ if and
   only if $g$ is injective. Hence every model of $D_A$ has at least $|A|$ elements.
:::

% history

Quantifiers that bind variables entered logic in the *Begriffsschrift* of Frege, of 1879
{cite:p}`Frege1879`, and independently in the work of Mitchell, a student of Peirce
{cite:p}`Putnam1982`. Peirce developed a notation for them in 1885 {cite:p}`Peirce1885`.
Hodges traces the reduction to prenex form in {prf:ref}`thm-prenex-normal-form`
to this paper (p. 84 of {cite}`Hodges1993`). In combining premises, Peirce used distinct
indices for different premises and brought the quantifiers to the front
(p. 196 of {cite}`Peirce1885`). He kept the quantifiers of each premise in
their original order and noted that an existential and a universal quantifier
cannot in general be interchanged (p. 197 of {cite}`Peirce1885Continued`).
These systems went beyond the first-order formulas
considered here. Hilbert treated first-order logic as a system of its own in lectures of 1917
{cite:p}`Moore1997`, which became the core of the book published with Ackermann in 1928
{cite:p}`HilbertAckermann1928`.

The idea that a set of sentences singles out a class of structures comes from the foundations of
geometry at the end of the nineteenth century, as in Hilbert's book of 1899
{cite:p}`Hilbert1899`. How the truth of a sentence is defined was made explicit by Tarski in a
long paper on the concept of truth. Its results date for the most part from 1929, and it was
presented to the Warsaw Society of Sciences in 1931 (footnote 2, p. 267 of {cite}`Tarski1935`).
There the satisfaction of a formula by an assignment is defined by recursion on the formula
(Definition 22, p. 311 of {cite}`Tarski1935`), as in
{prf:ref}`def-satisfaction`, but not yet for arbitrary structures of a given language. The
definition for structures was in use for some years before Tarski and Vaught printed it in full
in 1957 (Definitions 1.1 and 1.3 of {cite}`TarskiVaught1957`); see p. 82 of {cite}`Hodges1993`.
The same paper defines elementary equivalence, also under the name of arithmetical equivalence,
and notes that isomorphic structures are elementarily equivalent (Definition 1.4 and Corollary
1.5 of {cite}`TarskiVaught1957`). Tarski also made the consequences of a theory, instead of the
valid formulas, the basic notion (p. 83 of {cite}`Hodges1993`).

A proof of unique readability is in Kleene's book of 1952 (Section 17 of {cite}`Kleene1952`).
The study of the formulas that embeddings preserve goes back to Robinson's thesis of 1949, which
was published in 1951 {cite:p}`RobinsonA1951`. {prf:ref}`prop-universal-theories` has a
converse, due to Tarski and Łoś: a sentence that passes from every structure to its
substructures is logically equivalent to a universal sentence (Theorem 6.5.4 and p. 320 of
{cite}`Hodges1993`). For languages with finitely many relation symbols and no function symbols
Tarski characterised in 1954 the classes of models of the universal theories (Theorem 1.2, p.
578 of {cite}`Tarski1954Models`).

The text follows the first two sections of the book of Tent and Ziegler
{cite:p}`TentZiegler2012`, the first chapter of Marker's book {cite:p}`Marker2002`, and, for
preservation, prenex formulas, and new constants, the first two chapters of the book of Hodges
{cite:p}`Hodges1993`. The conventions of these books differ. Tent and Ziegler and Marker take
$\exists$ as basic; Tent and Ziegler use the words universal and existential for the larger
class of formulas mentioned in {prf:ref}`def-quantifier-free-formula`, and call satisfiable
theories consistent. A complete theory need not be satisfiable for Marker (Definition 2.2.1 of
{cite}`Marker2002`), and Hodges admits empty models in the definition of consequence (Section
2.3 of {cite}`Hodges1993`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/ModelTheory/Syntax.lean` and `Mathlib/ModelTheory/Semantics.lean` (by Aaron Anderson,
Jesse Michael Han, and Floris van Doorn), and `Mathlib/ModelTheory/Complexity.lean`,
`Mathlib/ModelTheory/Equivalence.lean`, `Mathlib/ModelTheory/Encoding.lean`,
`Mathlib/ModelTheory/Graph.lean`, and `Mathlib/ModelTheory/Satisfiability.lean` (by Aaron
Anderson). There the bound variables have no names, so that formulas are counted up to renaming
of bound variables. {prf:ref}`lem-unique-readability` is formalised only for terms and formulas.
The converse directions of {prf:ref}`lem-homomorphisms-atomic-formulas` and
{prf:ref}`rem-prenex-empty-structure` are not in Mathlib, and the renaming of bound variables
has no counterpart there. As the reference for `Syntax.lean` and `Semantics.lean` Mathlib names
the work of Han and van Doorn (Section 2 of {cite}`HanVanDoorn2019`).
