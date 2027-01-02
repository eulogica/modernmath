(sec-classical-propositional-logic)=
# Classical propositional logic

Classical propositional logic studies the statements that are built from given statements with the connectives
“not”, “and”, “or”, and “implies”, when every given statement is either true or false. It describes which
statements follow from others because of the way they are built, whatever the given statements say. This can be
tested by tables of truth values, and the same relation is described by derivations from a short list of axioms with
a single rule of inference.

For example, let $p$ and $q$ be two statements, and write $1$ for true and $0$ for false. There are four cases, and
the values of some compound statements in these cases are as follows.

$$
\begin{array}{cc|cccc}
p&q&\neg p&p\to q&\neg p\to q&(p\to q)\wedge(\neg p\to q)\\
\hline
1&1&0&1&1&1\\
1&0&0&0&1&0\\
0&1&1&1&1&1\\
0&0&1&1&0&0
\end{array}
$$

An implication is false only if its first member is true and its second member is false. The last column agrees with
the column of $q$: if $q$ follows from $p$ and also from $\neg p$, then $q$ is true. This is the principle of proof
by cases. To prove that $n^2+n$ is even for an integer $n$, let $p$ be “$n$ is even” and let $q$ be “$n^2+n$ is even”.
If $n$ is even, then $n(n+1)$ is a product with an even factor, and if $n$ is not even, then $n+1$ is even,
so the same holds. The table then gives $q$.

This page contains the following statements.

* A formula can be read in only one way, and its truth value is computed from those of its variables
    ({prf:ref}`def-formulas-over-a-set-of-variables`, {prf:ref}`lem-unique-reading`,
    {prf:ref}`def-truth-assignment`, and {prf:ref}`prop-truth-tables`).
* The laws for the connectives are the laws for complements, intersections, and unions of sets
    ({prf:ref}`prop-laws-of-propositional-logic`).
* Every function of truth values is given by a formula in disjunctive normal form
    ({prf:ref}`thm-truth-functions-and-normal-forms`), and a single connective is enough to write all of them
    ({prf:ref}`thm-complete-sets-of-connectives`).
* A calculus with ten axiom schemes and natural deduction derive the same formulas
    ({prf:ref}`def-classical-propositional-calculus`, {prf:ref}`thm-classical-deduction-theorem`,
    {prf:ref}`def-natural-deduction`, and {prf:ref}`thm-natural-deduction-and-the-calculus`).
* What can be derived from a set of formulas is exactly what follows from it
    ({prf:ref}`thm-soundness-of-propositional-logic`, {prf:ref}`lem-maximal-consistent-sets-of-formulas`, and
    {prf:ref}`thm-completeness-of-propositional-logic`).
* A set of formulas can be satisfied as soon as each of its finite subsets can
    ({prf:ref}`thm-compactness-of-propositional-logic`). It follows that every partial order extends to a total order
    ({prf:ref}`cor-extension-to-a-total-order`).

**Conventions.** Throughout, $P$ is a nonempty set of variables, which may be finite, countable, or
uncountable. Lower-case Greek letters stand for formulas, and $\Gamma$ and $\Delta$ for sets of formulas. For a
countably infinite set $P$ the formulas below are those of {prf:ref}`def-propositional-formula`, and the truth
assignments are the valuations in the two-element Heyting algebra $\{0,1\}$ in the sense of
{prf:ref}`def-propositional-valuation`. [](#sec-intuitionistic-propositional-logic) treats the logic
without the law of excluded middle; here everything is proved directly for the classical case.

(sec-formulas-and-truth-tables)=
## Formulas and truth tables

:::{prf:definition} Formulas over a set of variables
:label: def-formulas-over-a-set-of-variables

Let $P$ be a nonempty set, whose elements are called *variables*. The symbols are the variables and the six
signs $\neg$, $\wedge$, $\vee$, $\to$, $($, and $)$, which are not variables. The *formulas* over $P$ are the
finite sequences of symbols that are obtained in finitely many steps by the following rules: every variable is a
formula, and if $\alpha$ and $\beta$ are formulas, then so are $\neg\alpha$, $(\alpha\wedge\beta)$,
$(\alpha\vee\beta)$, and $(\alpha\to\beta)$. The *length* of a formula is the number of its symbols.

In writing formulas, outer brackets are left out, and $\alpha_1\wedge\alpha_2\wedge\dots\wedge\alpha_n$ stands for
$(\dots(\alpha_1\wedge\alpha_2)\wedge\dots)\wedge\alpha_n$; the same is done for $\vee$.
:::

The brackets make sure that a formula can be read in only one way. Without them $p\wedge q\vee r$ could be either of
two formulas, and these have different values if $p$ is false and $r$ is true.

:::{prf:lemma} Unique reading
:label: lem-unique-reading

1. No formula is a proper initial segment of another formula.
1. Every formula is either a variable, or of the form $\neg\beta$ with a formula $\beta$, or of the form
   $(\beta\circ\gamma)$ with formulas $\beta$ and $\gamma$ and a sign $\circ\in\{\wedge,\vee,\to\}$. Only one of the
   three cases occurs, and $\beta$, $\gamma$, and $\circ$ are determined by the formula.
:::

:::{prf:proof}
By the definition every formula has one of the three forms in (2). The first symbol is a variable in the first case,
$\neg$ in the second, and a left bracket in the third, so only one case occurs.

(1) We show by induction on $n$ that no formula of length at most $n$ has a proper initial segment that is a formula.
Let $\alpha$ be a formula of length $n$, and suppose that a formula $\alpha'$ is a proper initial segment of
$\alpha$. Both begin with the same symbol. If this is a variable, then $\alpha$ and $\alpha'$ are equal to that
variable, a contradiction. If it is $\neg$, then $\alpha=\neg\beta$ and $\alpha'=\neg\beta'$, and the formula $\beta'$
is a proper initial segment of $\beta$, which contradicts the induction hypothesis. Otherwise
$\alpha=(\beta\circ\gamma)$ and $\alpha'=(\beta'\circ'\gamma')$. The formulas $\beta$ and $\beta'$ are shorter than
$\alpha$ and begin at the same place, so one of them is an initial segment of the other, and by the induction
hypothesis $\beta=\beta'$. Hence $\circ=\circ'$, and $\gamma$ and $\gamma'$ begin at the same place. In the same way
$\gamma=\gamma'$, and so $\alpha=\alpha'$, a contradiction.

(2) It remains to show that the parts are determined. This is clear for $\neg\beta$. If
$(\beta\circ\gamma)=(\beta'\circ'\gamma')$, then one of $\beta$ and $\beta'$ is an initial segment of the other, so
$\beta=\beta'$ by (1). Hence $\circ=\circ'$, and $\gamma=\gamma'$.
:::

So a function on the set of formulas can be defined by recursion: one gives its values on the variables, and says how
its values at $\neg\alpha$ and $(\alpha\circ\beta)$ are computed from those at $\alpha$ and $\beta$.

:::{prf:definition} Truth assignment, consequence, tautology
:label: def-truth-assignment

A *truth assignment* on a nonempty set $P$ is a map $v\colon P\to\{0,1\}$. It is extended to all formulas over
$P$ by recursion:
$$
\begin{aligned}
v(\neg\alpha)&=1-v(\alpha),&\qquad v(\alpha\wedge\beta)&=\min(v(\alpha),v(\beta)),\\
v(\alpha\vee\beta)&=\max(v(\alpha),v(\beta)),&\qquad v(\alpha\to\beta)&=\max(1-v(\alpha),v(\beta)).
\end{aligned}
$$
Thus $v(\alpha\to\beta)=0$ if and only if $v(\alpha)=1$ and $v(\beta)=0$. The truth assignment $v$ *satisfies* the formula
$\alpha$ if $v(\alpha)=1$, and it satisfies a set $\Gamma$ of formulas if it satisfies every element of $\Gamma$. A
formula or a set of formulas is *satisfiable* if some truth assignment satisfies it.

A formula $\alpha$ is a *consequence* of $\Gamma$, written $\Gamma\models\alpha$, if every truth assignment that
satisfies $\Gamma$ satisfies $\alpha$. For $\Gamma=\{\alpha_1,\dots,\alpha_n\}$ one writes
$\alpha_1,\dots,\alpha_n\models\alpha$. The formula $\alpha$ is a *tautology* if it is a consequence of the
empty set, that is, if $v(\alpha)=1$ for every truth assignment $v$. Two formulas $\alpha$ and $\beta$ are
*equivalent*, written $\alpha\equiv\beta$, if $v(\alpha)=v(\beta)$ for every truth assignment $v$.
:::

:::{prf:proposition} Truth tables
:label: prop-truth-tables

Let $\alpha,\alpha_1,\dots,\alpha_n$ be formulas over $P$, and let $\Gamma$ be a set of formulas.

1. If two truth assignments agree at every variable that occurs in $\alpha$, then they have the same value at
   $\alpha$. So if the variables of $\alpha$ are among the distinct variables $p_1,\dots,p_k$, with $k\geq1$, then
   there is exactly one map $f_\alpha\colon\{0,1\}^k\to\{0,1\}$ with $v(\alpha)=f_\alpha(v(p_1),\dots,v(p_k))$ for
   every truth assignment $v$. It is called the *truth function* of $\alpha$ with respect to $p_1,\dots,p_k$, and
   the list of its $2^k$ values is the *truth table* of $\alpha$.
1. $\Gamma\models\alpha$ if and only if $\Gamma\cup\{\neg\alpha\}$ is not satisfiable.
1. $\alpha_1,\dots,\alpha_n\models\alpha$ if and only if $(\alpha_1\wedge\dots\wedge\alpha_n)\to\alpha$ is a
   tautology, for $n\geq1$.
1. There is an algorithm that decides, for all formulas $\alpha_1,\dots,\alpha_n$ and $\alpha$ with $n\geq0$,
   whether $\alpha_1,\dots,\alpha_n\models\alpha$.
:::

:::{prf:proof}
(1) The first sentence follows by induction on the length of $\alpha$, since the variables of $\beta$ and $\gamma$
occur in $\neg\beta$ and $(\beta\circ\gamma)$. As $p_1,\dots,p_k$ are distinct, every $a\in\{0,1\}^k$ is equal to
$(v(p_1),\dots,v(p_k))$ for some truth assignment $v$, and $f_\alpha(a)=v(\alpha)$ does not depend on the choice of
$v$.

(2) A truth assignment satisfies $\Gamma\cup\{\neg\alpha\}$ if and only if it satisfies $\Gamma$ and not $\alpha$.

(3) The implication has the value $0$ at $v$ if and only if $v$ satisfies $\alpha_1,\dots,\alpha_n$ and not $\alpha$.

(4) Let $p_1,\dots,p_k$ be the variables that occur in these formulas. By (1) it is enough to compute the values of
all the formulas for each of the $2^k$ elements of $\{0,1\}^k$, and to see whether $\alpha$ has the value $1$ whenever
$\alpha_1,\dots,\alpha_n$ have it.
:::

The number of rows of the table doubles with every new variable. No algorithm is known that decides in polynomial
time whether a formula is satisfiable. The problem is NP-complete already for formulas in the conjunctive normal form
defined below ({prf:ref}`thm-cook-levin`), so such an algorithm exists if and only if the classes P and NP are equal.

:::{prf:proposition} Laws of propositional logic
:label: prop-laws-of-propositional-logic

For a formula $\alpha$ over $P$ let $M(\alpha)$ be the set of the truth assignments $v$ with $v(\alpha)=1$.

1. $M(\neg\alpha)$ is the complement of $M(\alpha)$ in the set of all truth assignments,
   $M(\alpha\wedge\beta)=M(\alpha)\cap M(\beta)$, and $M(\alpha\vee\beta)=M(\alpha)\cup M(\beta)$. Moreover,
   $\alpha\models\beta$ if and only if $M(\alpha)\subseteq M(\beta)$, and $\alpha\equiv\beta$ if and only if
   $M(\alpha)=M(\beta)$.
1. For all formulas $\alpha$, $\beta$, and $\gamma$,
$$
  \begin{aligned}
  \neg\neg\alpha&\equiv\alpha,&\qquad \alpha\to\beta&\equiv\neg\alpha\vee\beta\equiv\neg\beta\to\neg\alpha,\\
  \neg(\alpha\wedge\beta)&\equiv\neg\alpha\vee\neg\beta,&\qquad
  \neg(\alpha\vee\beta)&\equiv\neg\alpha\wedge\neg\beta,\\
  \alpha\wedge(\beta\vee\gamma)&\equiv(\alpha\wedge\beta)\vee(\alpha\wedge\gamma),&\qquad
  \alpha\vee(\beta\wedge\gamma)&\equiv(\alpha\vee\beta)\wedge(\alpha\vee\gamma).
  \end{aligned}
$$
1. If $\alpha\equiv\alpha'$ and $\beta\equiv\beta'$, then $\neg\alpha\equiv\neg\alpha'$ and
   $(\alpha\circ\beta)\equiv(\alpha'\circ\beta')$ for $\circ\in\{\wedge,\vee,\to\}$. If every variable in a tautology is
   replaced by a formula, the same variable always by the same formula, then the result is a tautology.
1. The classes $[\alpha]$ of equivalent formulas form a Boolean algebra for the order with
   $[\alpha]\leq[\beta]$ if and only if $\alpha\models\beta$. In it $[\alpha]\vee[\beta]=[\alpha\vee\beta]$,
   $[\alpha]\wedge[\beta]=[\alpha\wedge\beta]$, and $[\neg\alpha]$ is the complement of $[\alpha]$. The greatest
   element is the class of the tautologies.
:::

:::{prf:proof}
(1) This is the definition of the values.

(2) By (1), $v(\alpha\to\beta)=v(\neg\alpha\vee\beta)$ for every $v$ by definition, and the other laws are laws for
complements, intersections, and unions of subsets of a set; for instance, $\neg\beta\to\neg\alpha$ is equivalent to
$\neg\neg\beta\vee\neg\alpha$, and hence to $\neg\alpha\vee\beta$.

(3) The value of a compound formula depends only on the values of its parts, which gives the first sentence. For the
second, let $s$ be a map from $P$ to the set of formulas, and let $\alpha^s$ be the sequence of symbols that arises
from $\alpha$ when every variable $p$ is replaced by $s(p)$. By induction on the length, $\alpha^s$ is a formula, and
$v(\alpha^s)=w(\alpha)$ for every truth assignment $v$, where $w$ is the truth assignment with $w(p)=v(s(p))$ for
$p\in P$. If $\alpha$ is a tautology, then $w(\alpha)=1$, and so $\alpha^s$ is a tautology.

(4) By (1) the map $[\alpha]\mapsto M(\alpha)$ is well defined and injective, and $[\alpha]\leq[\beta]$ if and only if
$M(\alpha)\subseteq M(\beta)$. So the classes form a partially ordered set that is isomorphic to the set
$\mathcal{M}$ of all the sets $M(\alpha)$, ordered by inclusion. By (1) the set $\mathcal{M}$ is closed under unions
and intersections of two sets and under complements. So unions and intersections are least upper and greatest lower
bounds in $\mathcal{M}$, and $\mathcal{M}$ is a distributive lattice. It contains the set
$M(\alpha\vee\neg\alpha)$ of all truth assignments and its complement, the empty set, so it is bounded, and the
complement of a set in $\mathcal{M}$ is its complement in the lattice. Finally, $M(\alpha)$ is the set of all truth
assignments if and only if $\alpha$ is a tautology.
:::

With these laws one can compute as with sets. For the formula of the first example,
$$
(p\to q)\wedge(\neg p\to q)\equiv(\neg p\vee q)\wedge(p\vee q)\equiv(\neg p\wedge p)\vee q\equiv q,
$$
where the last step holds because $\neg p\wedge p$ has the value $0$ at every truth assignment.

(sec-normal-forms-and-connectives)=
## Normal forms and connectives

A *literal* is a variable or the negation of a variable. A formula is in *disjunctive normal form* if it is
$\gamma_1\vee\dots\vee\gamma_m$ with $m\geq1$, where every $\gamma_j$ is a conjunction
$\lambda_1\wedge\dots\wedge\lambda_r$ of literals with $r\geq1$. It is in *conjunctive normal form* if it is
$\delta_1\wedge\dots\wedge\delta_m$ with $m\geq1$, where every $\delta_j$ is a disjunction
$\lambda_1\vee\dots\vee\lambda_r$ of literals with $r\geq1$.
Compare {prf:ref}`def-boolean-formula`, where formulas without the sign $\to$ in finitely many variables are the
input of algorithms.

:::{prf:theorem} Truth functions and normal forms
:label: thm-truth-functions-and-normal-forms

Let $p_1,\dots,p_n$ be distinct variables, with $n\geq1$.

1. For every map $f\colon\{0,1\}^n\to\{0,1\}$ there are a formula in disjunctive normal form and a formula in
   conjunctive normal form, with no variables except $p_1,\dots,p_n$, whose truth function with respect to
   $p_1,\dots,p_n$ is $f$.
1. Every formula is equivalent to a formula in disjunctive normal form and to a formula in conjunctive normal
   form, in which no new variables occur.
1. The formulas with no variables except $p_1,\dots,p_n$ fall into exactly $2^{2^n}$ classes of equivalent
   formulas.
:::

:::{prf:proof}
(1) For $a\in\{0,1\}^n$ let $\gamma_a$ be the conjunction $\lambda_1\wedge\dots\wedge\lambda_n$ with $\lambda_i=p_i$
if $a_i=1$ and $\lambda_i=\neg p_i$ if $a_i=0$. Its truth function has the value $1$ at $a$ and the value $0$ at all
other points. If $f$ is not constantly $0$, then the disjunction of the formulas $\gamma_a$ with $f(a)=1$ has the
truth function $f$. If $f$ is constantly $0$, take $p_1\wedge\neg p_1$.

Let $\delta_a$ be the disjunction $\lambda_1\vee\dots\vee\lambda_n$ with $\lambda_i=\neg p_i$ if $a_i=1$ and
$\lambda_i=p_i$ if $a_i=0$. Its truth function has the value $0$ at $a$ and the value $1$ at all other points. If $f$
is not constantly $1$, then the conjunction of the formulas $\delta_a$ with $f(a)=0$ has the truth function $f$. If
$f$ is constantly $1$, take $p_1\vee\neg p_1$.

(2) Let $p_1,\dots,p_n$ be the variables that occur in $\alpha$, and apply (1) to the truth function of $\alpha$.
Formulas with the same truth function are equivalent by {prf:ref}`prop-truth-tables`(1).

(3) By {prf:ref}`prop-truth-tables`(1) two of these formulas are equivalent if and only if they have the same
truth function, and by (1) every one of the $2^{2^n}$ maps from $\{0,1\}^n$ to $\{0,1\}$ is a truth function.
:::

For example, the formula $(p\to q)\wedge(q\to p)$ has the value $1$ at $(1,1)$ and $(0,0)$ and the value $0$ at
$(1,0)$ and $(0,1)$. The proof gives the two forms
$$
(p\wedge q)\vee(\neg p\wedge\neg q)\qquad\text{and}\qquad(\neg p\vee q)\wedge(p\vee\neg q).
$$

:::{prf:theorem} Complete sets of connectives
:label: thm-complete-sets-of-connectives

For formulas $\alpha$ and $\beta$ write $\alpha\mathbin{|}\beta$ for $\neg(\alpha\wedge\beta)$, “not both”, and
$\alpha\downarrow\beta$ for $\neg(\alpha\vee\beta)$, “neither”.

1. Let $\circ$ be one of $\wedge$, $\vee$, and $\to$. Every formula is equivalent to a formula with no
   connectives except $\neg$ and $\circ$.
1. Every formula is equivalent to an element of the smallest set of formulas that contains the variables and
   contains $\alpha\mathbin{|}\beta$ with $\alpha$ and $\beta$. The same holds with $\downarrow$ in place of
   $\mathbin{|}$.
1. A formula in which $\neg$ does not occur has the value $1$ at the truth assignment that is $1$ at every variable. So
   $\neg p$, for a variable $p$, is not equivalent to a formula in which $\neg$ does not occur.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-laws-of-propositional-logic`(2) and (3),
$$
\begin{aligned}
\alpha\vee\beta&\equiv\neg(\neg\alpha\wedge\neg\beta),&\qquad\alpha\to\beta&\equiv\neg(\alpha\wedge\neg\beta),\\
\alpha\wedge\beta&\equiv\neg(\neg\alpha\vee\neg\beta),&\qquad\alpha\to\beta&\equiv\neg\alpha\vee\beta,\\
\alpha\wedge\beta&\equiv\neg(\alpha\to\neg\beta),&\qquad\alpha\vee\beta&\equiv\neg\alpha\to\beta.
\end{aligned}
$$
The three lines are for $\wedge$, $\vee$, and $\to$. The statement follows by induction on the length of the formula:
its parts are equivalent to formulas of the required form, and by
{prf:ref}`prop-laws-of-propositional-logic`(3) they may be replaced by these.

(2) We have $\neg\alpha\equiv\alpha\mathbin{|}\alpha$ and
$\alpha\wedge\beta\equiv\neg(\alpha\mathbin{|}\beta)\equiv(\alpha\mathbin{|}\beta)\mathbin{|}(\alpha\mathbin{|}\beta)$.
In the same way $\neg\alpha\equiv\alpha\downarrow\alpha$ and
$\alpha\vee\beta\equiv(\alpha\downarrow\beta)\downarrow(\alpha\downarrow\beta)$. So by induction on the length every
formula with the connectives $\neg$ and $\wedge$ only, or $\neg$ and $\vee$ only, is equivalent to a formula of the
required form, and (1) gives the statement for all formulas.

(3) If $\alpha$ and $\beta$ have the value $1$, then so have $\alpha\wedge\beta$, $\alpha\vee\beta$, and
$\alpha\to\beta$, and the first sentence follows by induction. At this truth assignment $\neg p$ has the value $0$.
:::

(sec-derivations-in-classical-logic)=
## Derivations

A truth table decides whether a formula follows from finitely many others, but it says nothing about a reason. A
derivation is a finite list of formulas that leads from the hypotheses to the conclusion by steps which are easy to
check.

:::{prf:definition} Classical propositional calculus
:label: def-classical-propositional-calculus

The *axioms* are the formulas over $P$ of the following forms, for all formulas $\alpha$, $\beta$, and $\gamma$:
$$
\begin{array}{ll}
\text{(C1)} & \alpha\to(\beta\to\alpha),\\
\text{(C2)} & (\alpha\to(\beta\to\gamma))\to((\alpha\to\beta)\to(\alpha\to\gamma)),\\
\text{(C3)} & (\alpha\wedge\beta)\to\alpha,\\
\text{(C4)} & (\alpha\wedge\beta)\to\beta,\\
\text{(C5)} & \alpha\to(\beta\to(\alpha\wedge\beta)),\\
\text{(C6)} & \alpha\to(\alpha\vee\beta),\\
\text{(C7)} & \beta\to(\alpha\vee\beta),\\
\text{(C8)} & (\alpha\to\gamma)\to((\beta\to\gamma)\to((\alpha\vee\beta)\to\gamma)),\\
\text{(C9)} & (\alpha\to\beta)\to((\alpha\to\neg\beta)\to\neg\alpha),\\
\text{(C10)} & \neg\neg\alpha\to\alpha.
\end{array}
$$
Let $\Gamma$ be a set of formulas. A *derivation* from $\Gamma$ is a finite sequence of formulas, each of which
is an axiom, or an element of $\Gamma$, or a formula $\beta$ such that $\alpha$ and $\alpha\to\beta$ occur before it
for some formula $\alpha$. The last possibility is the rule of *modus ponens*. A formula $\alpha$ is
*derivable* from $\Gamma$, written $\Gamma\vdash\alpha$, if it is the last formula of a derivation from $\Gamma$.
For $\Gamma=\varnothing$ one writes $\vdash\alpha$.

The set $\Gamma$ is *inconsistent* if there is a formula $\alpha$ with $\Gamma\vdash\alpha$ and
$\Gamma\vdash\neg\alpha$, and *consistent* otherwise.
:::

Two consequences of this definition are used all the time. A derivation is finite, so if $\Gamma\vdash\alpha$, then
$\Gamma_0\vdash\alpha$ for a finite subset $\Gamma_0$ of $\Gamma$. And if $\Gamma\vdash\beta$ for every
$\beta\in\Delta$ and $\Delta\vdash\alpha$, then $\Gamma\vdash\alpha$: put derivations of the finitely many elements of
$\Delta$ that are used in front of the derivation of $\alpha$. As an example, the following is a derivation of
$p\to p$ from the empty set:
$$
\begin{array}{ll}
p\to((p\to p)\to p) & \text{(C1)},\\
(p\to((p\to p)\to p))\to((p\to(p\to p))\to(p\to p)) & \text{(C2)},\\
(p\to(p\to p))\to(p\to p) & \text{modus ponens},\\
p\to(p\to p) & \text{(C1)},\\
p\to p & \text{modus ponens}.
\end{array}
$$

:::{prf:theorem} Deduction theorem
:label: thm-classical-deduction-theorem

Let $\Gamma$ be a set of formulas, and let $\alpha$ and $\beta$ be formulas. Then
$\Gamma\cup\{\alpha\}\vdash\beta$ if and only if $\Gamma\vdash\alpha\to\beta$.
:::

:::{prf:proof}
If $\Gamma\vdash\alpha\to\beta$, then modus ponens with $\alpha$ gives $\Gamma\cup\{\alpha\}\vdash\beta$.

Conversely, let $\beta_1,\dots,\beta_n$ be a derivation from $\Gamma\cup\{\alpha\}$ with $\beta_n=\beta$. We show by
induction on $i$ that $\Gamma\vdash\alpha\to\beta_i$. If $\beta_i$ is an axiom or an element of $\Gamma$, then modus
ponens with the axiom $\beta_i\to(\alpha\to\beta_i)$ of the form (C1) gives $\alpha\to\beta_i$. If $\beta_i=\alpha$,
then $\alpha\to\alpha$ is derived as in the example above. Otherwise there is a formula $\gamma$ such that $\gamma$ and
$\gamma\to\beta_i$ occur before $\beta_i$. By the induction hypothesis $\alpha\to\gamma$ and
$\alpha\to(\gamma\to\beta_i)$ are derivable from $\Gamma$, and two applications of modus ponens to the axiom
$(\alpha\to(\gamma\to\beta_i))\to((\alpha\to\gamma)\to(\alpha\to\beta_i))$ of the form (C2) give $\alpha\to\beta_i$.
:::

The theorem replaces the search for a long derivation by a short argument. For example,
$\alpha\to\beta,\ \beta\to\gamma\vdash\alpha\to\gamma$, because two applications of modus ponens derive $\gamma$ from
$\alpha\to\beta$, $\beta\to\gamma$, and $\alpha$. It is also the first of the rules of natural deduction, which are
closer to the way in which proofs are written.

:::{prf:definition} Natural deduction
:label: def-natural-deduction

Let $\vdash_{\mathrm N}$ be the smallest relation between sets of formulas and formulas with the following properties,
for every set $\Gamma$ of formulas and all formulas $\alpha$, $\beta$, and $\gamma$.

1. If $\alpha\in\Gamma$, then $\Gamma\vdash_{\mathrm N}\alpha$.
1. If $\Gamma\vdash_{\mathrm N}\alpha$ and $\Gamma\vdash_{\mathrm N}\beta$, then
   $\Gamma\vdash_{\mathrm N}\alpha\wedge\beta$. If $\Gamma\vdash_{\mathrm N}\alpha\wedge\beta$, then
   $\Gamma\vdash_{\mathrm N}\alpha$ and $\Gamma\vdash_{\mathrm N}\beta$.
1. If $\Gamma\vdash_{\mathrm N}\alpha$ or $\Gamma\vdash_{\mathrm N}\beta$, then
   $\Gamma\vdash_{\mathrm N}\alpha\vee\beta$. If $\Gamma\vdash_{\mathrm N}\alpha\vee\beta$,
   $\Gamma\cup\{\alpha\}\vdash_{\mathrm N}\gamma$, and $\Gamma\cup\{\beta\}\vdash_{\mathrm N}\gamma$, then
   $\Gamma\vdash_{\mathrm N}\gamma$.
1. If $\Gamma\cup\{\alpha\}\vdash_{\mathrm N}\beta$, then $\Gamma\vdash_{\mathrm N}\alpha\to\beta$. If
   $\Gamma\vdash_{\mathrm N}\alpha$ and $\Gamma\vdash_{\mathrm N}\alpha\to\beta$, then
   $\Gamma\vdash_{\mathrm N}\beta$.
1. If $\Gamma\cup\{\alpha\}\vdash_{\mathrm N}\beta$ and $\Gamma\cup\{\alpha\}\vdash_{\mathrm N}\neg\beta$, then
   $\Gamma\vdash_{\mathrm N}\neg\alpha$. If $\Gamma\cup\{\neg\alpha\}\vdash_{\mathrm N}\beta$ and
   $\Gamma\cup\{\neg\alpha\}\vdash_{\mathrm N}\neg\beta$, then $\Gamma\vdash_{\mathrm N}\alpha$.

The formula $\alpha$ is *derivable* from $\Gamma$ *in natural deduction* if $\Gamma\vdash_{\mathrm N}\alpha$.
:::

The intersection of all relations with these properties has them too, so there is a smallest one. In it
$\Gamma\vdash_{\mathrm N}\alpha$ holds if and only if the pair $(\Gamma,\alpha)$ is the last member of a finite list of
pairs in which each pair is obtained from earlier ones by one of the rules, since the pairs with such a list form a
relation with the required properties. The first halves of rules (2) to (5) introduce a
connective, and the second halves of (2) to (4) eliminate one. The second half of (5) is the indirect proof.

:::{prf:theorem} Natural deduction and the calculus
:label: thm-natural-deduction-and-the-calculus

Let $\Gamma$ be a set of formulas and let $\alpha$ be a formula.

1. $\Gamma\vdash\alpha$ if and only if $\Gamma\vdash_{\mathrm N}\alpha$.
1. If $\Gamma$ is inconsistent, then $\Gamma\vdash\beta$ for every formula $\beta$.
1. $\Gamma\vdash\alpha$ if and only if $\Gamma\cup\{\neg\alpha\}$ is inconsistent.
:::

:::{prf:proof}
(1) We show first that the relation $\vdash$ has the five properties of {prf:ref}`def-natural-deduction`; then
$\Gamma\vdash_{\mathrm N}\alpha$ implies $\Gamma\vdash\alpha$. Property (1) is clear, (4) is
{prf:ref}`thm-classical-deduction-theorem` and modus ponens, and (2) and the first half of (3) follow from the axioms
(C3) to (C7) by modus ponens. For the second half of (3), {prf:ref}`thm-classical-deduction-theorem` gives
$\Gamma\vdash\alpha\to\gamma$ and $\Gamma\vdash\beta\to\gamma$, and with $\Gamma\vdash\alpha\vee\beta$ and (C8) three
applications of modus ponens give $\Gamma\vdash\gamma$. For the first half of (5),
{prf:ref}`thm-classical-deduction-theorem` gives $\Gamma\vdash\alpha\to\beta$ and
$\Gamma\vdash\alpha\to\neg\beta$, and (C9) gives $\Gamma\vdash\neg\alpha$. In the second half the same argument gives
$\Gamma\vdash\neg\neg\alpha$, and (C10) gives $\Gamma\vdash\alpha$.

For the converse, rule (1) and the second half of rule (4) show that it is enough to prove
$\Gamma\vdash_{\mathrm N}\alpha$ for every axiom $\alpha$ and every set $\Gamma$. By the first half of rule (4) it is
enough to derive the last member of the axiom from $\Gamma$ and the members in front of it.
* (C1): $\Gamma\cup\{\alpha,\beta\}\vdash_{\mathrm N}\alpha$ by rule (1).
* (C2): let $\Delta=\Gamma\cup\{\alpha\to(\beta\to\gamma),\ \alpha\to\beta,\ \alpha\}$. Modus ponens, the second half
    of rule (4), gives $\Delta\vdash_{\mathrm N}\beta$, $\Delta\vdash_{\mathrm N}\beta\to\gamma$, and
    $\Delta\vdash_{\mathrm N}\gamma$.
* (C3) to (C7): these are rules (2) and (3).
* (C8): let $\Delta=\Gamma\cup\{\alpha\to\gamma,\ \beta\to\gamma,\ \alpha\vee\beta\}$. Then
    $\Delta\cup\{\alpha\}\vdash_{\mathrm N}\gamma$ and $\Delta\cup\{\beta\}\vdash_{\mathrm N}\gamma$, so
    $\Delta\vdash_{\mathrm N}\gamma$ by rule (3).
* (C9): let $\Delta=\Gamma\cup\{\alpha\to\beta,\ \alpha\to\neg\beta\}$. Then
    $\Delta\cup\{\alpha\}\vdash_{\mathrm N}\beta$ and $\Delta\cup\{\alpha\}\vdash_{\mathrm N}\neg\beta$, so
    $\Delta\vdash_{\mathrm N}\neg\alpha$ by rule (5).
* (C10): let $\Delta=\Gamma\cup\{\neg\neg\alpha\}$. Then $\Delta\cup\{\neg\alpha\}$ contains $\neg\alpha$ and
    $\neg\neg\alpha$, so $\Delta\vdash_{\mathrm N}\alpha$ by the second half of rule (5), with $\neg\alpha$ in the place
    of $\beta$.

(2) If $\Gamma\vdash\gamma$ and $\Gamma\vdash\neg\gamma$, then the same formulas are derivable from
$\Gamma\cup\{\neg\beta\}$, and rule (5) gives $\Gamma\vdash\beta$.

(3) If $\Gamma\vdash\alpha$, then $\alpha$ and $\neg\alpha$ are derivable from $\Gamma\cup\{\neg\alpha\}$. The converse
is rule (5).
:::

For example, the law of excluded middle $\alpha\vee\neg\alpha$ is derived from the empty set as follows. Let
$\Delta=\{\neg(\alpha\vee\neg\alpha)\}$. From $\Delta\cup\{\alpha\}$ one derives $\alpha\vee\neg\alpha$ by rule (3) and
also its negation, so $\Delta\vdash\neg\alpha$ by rule (5). By rule (3) again $\Delta\vdash\alpha\vee\neg\alpha$, and
also $\Delta\vdash\neg(\alpha\vee\neg\alpha)$, so the second half of rule (5) gives $\vdash\alpha\vee\neg\alpha$. Only
the last step is an indirect proof, and without this rule the formula $p\vee\neg p$ cannot be derived
({prf:ref}`ex-excluded-middle`).

(sec-completeness-and-compactness-of-propositional-logic)=
## Completeness and compactness

:::{prf:theorem} Soundness
:label: thm-soundness-of-propositional-logic

Let $\Gamma$ be a set of formulas and let $\alpha$ be a formula. If $\Gamma\vdash\alpha$, then
$\Gamma\models\alpha$. Hence every satisfiable set of formulas is consistent; in particular the empty set is
consistent.
:::

:::{prf:proof}
We show that every axiom has the value $1$ at every truth assignment $v$. An implication has the value $0$ only if its
first member has the value $1$ and its second member has the value $0$. So if one of the axioms (C1) to (C9) had the
value $0$, then the members in front of its last member would have the value $1$, and the last member would have the
value $0$. This is impossible in each case.
* (C1): $v(\alpha)$ would be $1$ and $0$.
* (C2): from $v(\alpha\to(\beta\to\gamma))=v(\alpha\to\beta)=v(\alpha)=1$ it follows that $v(\beta)=1$, then
    $v(\beta\to\gamma)=1$, and then $v(\gamma)=1$.
* (C3) to (C7): this is clear from the values of $\alpha\wedge\beta$ and $\alpha\vee\beta$.
* (C8): if $v(\alpha\vee\beta)=1$, then $v(\alpha)=1$ or $v(\beta)=1$, and
    $v(\alpha\to\gamma)=v(\beta\to\gamma)=1$ gives $v(\gamma)=1$.
* (C9): if $v(\neg\alpha)=0$, then $v(\alpha)=1$, and $v(\alpha\to\beta)=v(\alpha\to\neg\beta)=1$ would give
    $v(\beta)=v(\neg\beta)=1$.

The axiom (C10) has the value $1$ because $v(\neg\neg\alpha)=v(\alpha)$.

Let $v$ satisfy $\Gamma$. If $v(\alpha)=1$ and $v(\alpha\to\beta)=1$, then $v(\beta)=1$. So by induction every formula
in a derivation from $\Gamma$ has the value $1$ at $v$, and $\Gamma\models\alpha$. If $\Gamma\vdash\alpha$ and
$\Gamma\vdash\neg\alpha$, then $v(\alpha)=v(\neg\alpha)=1$ for every truth assignment $v$ that satisfies $\Gamma$, which
is impossible, so $\Gamma$ is not satisfiable.
:::

Soundness is the way to show that something cannot be derived: a variable $q$ is not derivable from $p\to q$, since the
truth assignment that is $0$ everywhere satisfies $p\to q$ and not $q$. For the converse one has to find a truth assignment for
every consistent set. The idea is to enlarge the set until it decides the truth of every formula.

:::{prf:lemma} Maximal consistent sets
:label: lem-maximal-consistent-sets-of-formulas

A set $\Delta$ of formulas is *maximal consistent* if it is consistent and no consistent set of formulas contains
it properly.

1. Every consistent set of formulas is contained in a maximal consistent set.
1. If $v$ is a truth assignment, then $\Delta_v=\{\alpha:v(\alpha)=1\}$ is a maximal consistent set. Every maximal
   consistent set is equal to $\Delta_v$ for exactly one truth assignment $v$.
:::

:::{prf:proof}
(1) Let $\mathcal{C}$ be a nonempty set of consistent sets of formulas that is totally ordered by inclusion. If its
union were inconsistent, then two formulas $\alpha$ and $\neg\alpha$ would be derivable from finitely many elements of
the union, and these lie in one element of $\mathcal{C}$, which would be inconsistent. So the union is consistent, and
Zorn's lemma ({prf:ref}`thm-zorn-lemma`(2)) gives (1).

If $P$ is countable, then Zorn's lemma is not needed. The formulas can be listed as $\alpha_0,\alpha_1,\dots$; put
$\Gamma_0=\Gamma$, and let $\Gamma_{n+1}$ be $\Gamma_n\cup\{\alpha_n\}$ if this set is consistent, and $\Gamma_n$
otherwise. As before, the union $\Delta$ of these sets is consistent. If $\Delta\cup\{\alpha_n\}$ is consistent, then
so is $\Gamma_n\cup\{\alpha_n\}$, and hence $\alpha_n\in\Gamma_{n+1}\subseteq\Delta$. So $\Delta$ is maximal consistent.

(2) The truth assignment $v$ satisfies $\Delta_v$, so $\Delta_v$ is consistent by
{prf:ref}`thm-soundness-of-propositional-logic`. If $\alpha\notin\Delta_v$, then $\neg\alpha\in\Delta_v$, so
$\Delta_v\cup\{\alpha\}$ is inconsistent. Hence $\Delta_v$ is maximal consistent.

Let $\Delta$ be a maximal consistent set. We show four properties for all formulas $\alpha$ and $\beta$.

(a) If $\Delta\vdash\alpha$, then $\alpha\in\Delta$. For every formula that is derivable from $\Delta\cup\{\alpha\}$ is
derivable from $\Delta$, so $\Delta\cup\{\alpha\}$ is consistent and equal to $\Delta$.

(b) Exactly one of $\alpha$ and $\neg\alpha$ belongs to $\Delta$. Not both belong to it, since $\Delta$ is consistent.
If $\neg\alpha\notin\Delta$, then $\Delta\cup\{\neg\alpha\}$ is inconsistent, so $\Delta\vdash\alpha$ by
{prf:ref}`thm-natural-deduction-and-the-calculus`(3), and $\alpha\in\Delta$ by (a).

(c) $\alpha\wedge\beta\in\Delta$ if and only if $\alpha\in\Delta$ and $\beta\in\Delta$. This follows from (a) and the
axioms (C3) to (C5).

(d) If $\alpha\notin\Delta$, then $\Delta\cup\{\alpha\}\vdash\beta$ for every formula $\beta$. For $\neg\alpha\in\Delta$
by (b), so $\Delta\cup\{\alpha\}$ is inconsistent, and
{prf:ref}`thm-natural-deduction-and-the-calculus`(2) applies.

It follows that $\alpha\vee\beta\in\Delta$ if and only if $\alpha\in\Delta$ or $\beta\in\Delta$. If $\alpha$ or $\beta$
belongs to $\Delta$, then so does $\alpha\vee\beta$ by (a), (C6), and (C7). If neither does, then by (d) every formula
$\gamma$ is derivable from $\Delta\cup\{\alpha\}$ and from $\Delta\cup\{\beta\}$. If $\alpha\vee\beta$ belonged to
$\Delta$, then every formula would be derivable from $\Delta$ by rule (3) of natural deduction
({prf:ref}`thm-natural-deduction-and-the-calculus`(1)), and $\Delta$ would be inconsistent.

It follows also that $\alpha\to\beta\in\Delta$ if and only if $\alpha\notin\Delta$ or $\beta\in\Delta$. If $\alpha$ and
$\alpha\to\beta$ belong to $\Delta$, then so does $\beta$ by (a). If $\beta\in\Delta$, then
$\Delta\cup\{\alpha\}\vdash\beta$, and the same holds by (d) if $\alpha\notin\Delta$. In both cases
{prf:ref}`thm-classical-deduction-theorem` gives $\Delta\vdash\alpha\to\beta$, and (a) applies.

Now let $v$ be the truth assignment with $v(p)=1$ if and only if $p\in\Delta$. By the properties of $\Delta$ for $\neg$,
$\wedge$, $\vee$, and $\to$, induction on the length of $\alpha$ shows that $v(\alpha)=1$ if and only if
$\alpha\in\Delta$, so $\Delta=\Delta_v$. The values of $v$ at the variables are determined by $\Delta_v$.
:::

:::{prf:theorem} Completeness theorem
:label: thm-completeness-of-propositional-logic

Let $\Gamma$ be a set of formulas and let $\alpha$ be a formula.

1. $\Gamma$ is consistent if and only if it is satisfiable.
1. $\Gamma\vdash\alpha$ if and only if $\Gamma\models\alpha$. In particular the formulas that are derivable from the
   empty set are the tautologies.
:::

:::{prf:proof}
(1) A satisfiable set is consistent by {prf:ref}`thm-soundness-of-propositional-logic`. If $\Gamma$ is consistent,
then by {prf:ref}`lem-maximal-consistent-sets-of-formulas` it is contained in a set $\Delta_v$ for a truth assignment
$v$, and $v$ satisfies $\Gamma$.

(2) If $\Gamma\vdash\alpha$, then $\Gamma\models\alpha$ by {prf:ref}`thm-soundness-of-propositional-logic`. If
$\alpha$ is not derivable from $\Gamma$, then $\Gamma\cup\{\neg\alpha\}$ is consistent by
{prf:ref}`thm-natural-deduction-and-the-calculus`(3). By (1) a truth assignment satisfies it, and this one satisfies
$\Gamma$ and not $\alpha$.
:::

So any other list of tautologies from which (C1) to (C10) can be derived by modus ponens gives the same derivable
formulas. For a countably infinite set of variables,
{prf:ref}`cor-classical-propositional-completeness` obtains the tautologies in another way, from the axioms of the
intuitionistic calculus and the formulas $\neg\neg\beta\to\beta$.

:::{prf:theorem} Compactness theorem
:label: thm-compactness-of-propositional-logic

Let $\Gamma$ be a set of formulas and let $\alpha$ be a formula.

1. $\Gamma$ is satisfiable if and only if every finite subset of $\Gamma$ is satisfiable.
1. $\Gamma\models\alpha$ if and only if $\Gamma_0\models\alpha$ for a finite subset $\Gamma_0$ of $\Gamma$.
:::

:::{prf:proof}
One implication is clear in (1) and in (2).

*First proof, by derivations.* (1) If $\Gamma$ is not satisfiable, then it is inconsistent by
{prf:ref}`thm-completeness-of-propositional-logic`(1). Two derivations of formulas $\beta$ and $\neg\beta$ from
$\Gamma$ use only finitely many elements of $\Gamma$. These form an inconsistent finite subset, which is not
satisfiable. (2) If $\Gamma\models\alpha$, then $\Gamma\vdash\alpha$, hence $\Gamma_0\vdash\alpha$ for a finite subset
$\Gamma_0$ of $\Gamma$, and $\Gamma_0\models\alpha$.

*Second proof, by topology.* (1) Let $\{0,1\}$ have the discrete topology and let $X=\{0,1\}^P$, the set of all
truth assignments, have the product topology. It is compact by Tychonoff's theorem ({prf:ref}`thm-tychonoff`). For
a formula $\alpha$ the set $M(\alpha)=\{v\in X:v(\alpha)=1\}$ is open and closed, since by
{prf:ref}`prop-truth-tables`(1) the map $v\mapsto v(\alpha)$ is the composition of the projection to finitely
many coordinates with a map between finite discrete spaces. If every finite subset of $\Gamma$ is satisfiable, then
any finitely many of the closed sets $M(\alpha)$ with $\alpha\in\Gamma$ have a common point. As $X$ is compact, all of
them have a common point, and this is a truth assignment that satisfies $\Gamma$.
(2) If $\Gamma\models\alpha$, then $\Gamma\cup\{\neg\alpha\}$ is not satisfiable by
{prf:ref}`prop-truth-tables`(2). By (1) some finite subset of it is not satisfiable, and if $\Gamma_0$ is the set
of its elements that belong to $\Gamma$, then $\Gamma_0\cup\{\neg\alpha\}$ is not satisfiable. So
$\Gamma_0\models\alpha$.
:::

The theorem limits what can be said by formulas. For example, if $P$ is infinite, then no set $\Gamma$ of formulas is satisfied
by exactly those truth assignments that are $1$ at only finitely many variables. For every finite subset of
$\Gamma\cup P$ contains finitely many variables as elements, and it is satisfied by the truth assignment that is $1$ at
these and $0$ elsewhere. So $\Gamma\cup P$ would be satisfiable. But only the truth assignment that is $1$ everywhere
satisfies $P$, and it does not satisfy $\Gamma$.

In the other direction, the theorem carries statements from finite sets to infinite ones. One chooses a variable for
each fact that is to be decided, and writes down what the facts must satisfy. In this way one can prove that a graph
can be coloured with $k$ colours if each of its finite subgraphs can ({prf:ref}`thm-de-bruijn-erdos`), with a
variable for every vertex and every colour. The following corollary is another example.

:::{prf:corollary} Extension to a total order
:label: cor-extension-to-a-total-order

Let $\leq$ be a partial order on a set $X$. There is a total order $\preceq$ on $X$ such that $x\leq y$ implies
$x\preceq y$ for all $x,y\in X$. In particular every set has a total order.
:::

:::{prf:proof}
Suppose first that $X$ is finite. We use induction on the number of its elements; the case $X=\varnothing$ is clear.
Otherwise choose a minimal element $m$ of $X$. By the induction hypothesis the order of $X\setminus\{m\}$ extends to a
total order, and we put $m$ in front of all other elements. This is a total order on $X$. It extends $\leq$, since
$x\leq m$ only for $x=m$.

Now let $X$ be any nonempty set, and let $P$ be a set of distinct variables $p_{xy}$, one for each pair
$(x,y)\in X\times X$. Let $\Gamma$ be the set of the following formulas, for all $x,y,z\in X$:
$$
\begin{array}{ll}
p_{xy} & \text{if }x\leq y,\\
\neg(p_{xy}\wedge p_{yx}) & \text{if }x\neq y,\\
(p_{xy}\wedge p_{yz})\to p_{xz}, & \\
p_{xy}\vee p_{yx}. &
\end{array}
$$
If a truth assignment $v$ satisfies $\Gamma$, then the relation with $x\preceq y$ if and only if $v(p_{xy})=1$ contains
$\leq$, so it is reflexive. It is antisymmetric, transitive, and total by the other three kinds of formulas.

By {prf:ref}`thm-compactness-of-propositional-logic` it remains to satisfy a finite subset $\Gamma_0$ of $\Gamma$.
Let $X_0$ be the finite set of the elements of $X$ that occur in the indices of the variables of $\Gamma_0$. By the first part the
restriction of $\leq$ to $X_0$ extends to a total order $\preceq_0$ on $X_0$. Let $v(p_{xy})=1$ if $x,y\in X_0$ and
$x\preceq_0y$, and $v(p_{xy})=0$ otherwise. This truth assignment satisfies $\Gamma_0$.

The last sentence follows if $x\leq y$ is taken to mean $x=y$.
:::

% history

In his paper of 1921 on elementary propositions Post finds the notion of a truth table in the works
of Jevons and Venn, and its foundation in the formula of Boole for the expansion of a logical
function (p. 166, footnote of {cite}`Post1921`). He worked with the connectives $\neg$ and $\vee$ of
the *Principia Mathematica* of Whitehead and Russell. He proved that every truth table belongs to a
formula (pp. 167–168 of {cite}`Post1921`) and that the formulas that can be derived from the axioms
are those with a table of ones only (pp. 169–171 of {cite}`Post1921`), and he remarked that this
gives a method for deciding whether a formula can be derived (p. 171 of {cite}`Post1921`). Kleene
writes that these completeness results appeared first in Post's paper (p. 135 of
{cite}`Kleene1952`). According to Zach, Hilbert treated the completeness of the propositional
calculus in lectures of 1917–18, in the sense that no further formula can be added to the axioms
without a contradiction. Bernays proved in his *Habilitationsschrift* of 1918 that the derivable
formulas are exactly the tautologies, and that one can decide whether a formula is derivable; only
parts of this work were published later (pp. 332 and 339–343 of {cite}`Zach1999`). That one
connective is enough was shown by Sheffer in 1913 (pp. 486–488 of {cite}`Sheffer1913`), as Post
notes (p. 174 of {cite}`Post1921`). Sheffer replaces $\neg$ and $\vee$ by “neither $p$ nor $q$”, and
remarks that “not $p$ or not $q$” has the same property; his own sign $\mathbin{|}$ stands for the
operation in a list of axioms, of which “neither $p$ nor $q$” is an example. Today $\mathbin{|}$ is
written for “not both” and is called the Sheffer stroke (p. 51 of {cite}`Enderton2001`).

The ten axiom schemes are those of Kleene, who writes the first two members of (C2) in the other
order (p. 82 of {cite}`Kleene1952`). Kleene attributes the deduction theorem to Herbrand, who
proved it in 1930 (p. 98 of {cite}`Kleene1952`), and the rules that introduce and eliminate a
connective to Gentzen (p. 100 of {cite}`Kleene1952`). Here natural deduction is written as in
Avigad's book (Section 2.4 of {cite}`Avigad2023`). Kleene proves completeness without maximal
sets, by a method that he attributes to Kalmár: for each row of the truth table he derives the
formula from the literals that describe the row, and then combines the rows with the law of
excluded middle (pp. 132–135 of {cite}`Kleene1952`). That proof shows how to find a derivation,
but it does not treat infinite sets of hypotheses.

The proof by maximal consistent sets is the one given by Chang and Keisler (pp. 10–11 of
{cite}`ChangKeisler1990`), who call the first part of
{prf:ref}`lem-maximal-consistent-sets-of-formulas` the theorem of Lindenbaum. Mal'tsev proved the
compactness theorem in 1936 for sets of formulas of any cardinality, by transfinite induction, and
attributes the countable case to Gödel (pp. 323–325 of {cite}`Malcev1936`), who proved it in 1930
for countably infinite systems of formulas of the predicate calculus (Satz X, p. 358 of
{cite}`Goedel1930`). The name of the theorem comes from the compactness of the space of truth
assignments (p. 24 of {cite}`Enderton2001`), and Kunen sets the proof by Tychonoff's theorem as an
exercise (p. 108 of {cite}`Kunen2009`). That every partial order extends to a total order was proved
by Szpilrajn in 1930 {cite:p}`Szpilrajn1930`, as Chang and Keisler note (p. 605 of
{cite}`ChangKeisler1990`).

% formalisation-note

A theory of propositional formulas was not found in Mathlib at this commit; formulas in conjunctive normal form and their truth assignments are defined in
`Mathlib/Tactic/Sat/FromLRAT.lean` (by Mario Carneiro), for a tactic that reads the certificates of satisfiability solvers. The other formalisation links to
Mathlib on this page point to `Mathlib/Data/Set/Basic.lean` and `Mathlib/Order/BooleanAlgebra/Set.lean` (by Jeremy Avigad and Leonardo de Moura) and
`Mathlib/Order/BooleanAlgebra/Basic.lean` (by Johannes Hölzl and Bryan Gin-ge Chen) for the laws of sets, and to `Mathlib/Order/Extension/Linear.lean` (by
Bhavik Mehta) for the extension of a partial order, which is proved there by Zorn's lemma. In the directory `Mathlib/ModelTheory` (by Aaron Anderson) they point
to the corresponding facts for first-order logic: to `Satisfiability.lean` for the compactness theorem and for maximal theories, to `Types.lean` for the
extension to a maximal theory, to `Equivalence.lean` for equivalent formulas, and to `Complexity.lean` for an induction on the formulas without quantifiers that
uses only $\neg$ and one of $\wedge$ and $\vee$. Tau Ceti (by the Tau Ceti contributors) has propositional formulas in
`TauCeti/Logic/Propositional/Formula.lean`, with the connectives $\neg$, $\wedge$, and $\vee$ and two constants, sets of clauses and their consequences in
`TauCeti/Logic/Propositional/Clause.lean`, and the compactness theorem for sets of clauses in `TauCeti/Logic/Propositional/Compactness.lean`, with the second of
the two proofs given here. Normal forms of truth functions, the theorem on complete sets of connectives, and the calculi of this page with their completeness
theorem were not found in either library at these commits. Tau Ceti has a sequent calculus for first-order logic and its soundness in the directory
`TauCeti/ModelTheory/SequentCalculus`, and for sets of clauses the resolution rule in `TauCeti/Logic/Propositional/Resolution.lean`. Its files
`Equivalence.lean` and `Tautology.lean` in the directory `TauCeti/ModelTheory` treat equivalent first-order formulas and first-order formulas that are
tautologies.
