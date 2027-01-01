---
description: "Intuitionistic propositional logic: logic without the excluded middle, completeness for Heyting algebras, and Glivenko's theorem."
---

(sec-intuitionistic-propositional-logic)=
# Intuitionistic propositional logic

Intuitionistic propositional logic is the logic of the connectives "implies", "or", "and",
and "not" without the law of excluded middle and the law of double negation. Its formulas are
those of classical propositional logic, but it derives fewer of them: neither $p\vee\neg p$ nor
$\neg\neg p\to p$ is derivable for a propositional variable $p$. Its algebras are the Heyting
algebras, as the Boolean algebras are those of classical logic: a formula is derivable exactly
when it takes the value $1$ in every Heyting algebra, whatever values its variables are given. In
particular the variables may stand for open subsets of a topological space, with $\vee$ and $\wedge$
for union and intersection and $\neg$ for the interior of the complement. If $p$ stands for the
open half-line $(0,\infty)$ in the real line, then $p\vee\neg p$ stands for
$\mathbb{R}\setminus\{0\}$, which is not the whole line, and so $p\vee\neg p$ is not derivable.

This page defines formulas and their values in a Heyting algebra
({prf:ref}`def-propositional-formula` and {prf:ref}`def-propositional-valuation`) and a calculus
with ten axiom schemes and the rule of modus ponens ({prf:ref}`def-intuitionistic-calculus`),
for which it proves the deduction theorem ({prf:ref}`thm-intuitionistic-deduction-theorem`). The
formulas up to provable equivalence form a Heyting algebra
({prf:ref}`thm-lindenbaum-heyting-algebra`). It follows that the derivable formulas are those
valid in all Heyting algebras, in the algebras of open sets of all topological spaces, or in all
finite Heyting algebras ({prf:ref}`thm-intuitionistic-completeness`), so that derivability can be
decided by an algorithm ({prf:ref}`cor-intuitionistic-decidable`), while the excluded middle and
the law of double negation are not derivable ({prf:ref}`ex-excluded-middle`). A disjunction is
derivable only if one of its two members is ({prf:ref}`thm-intuitionistic-disjunction-property`),
and hence no single finite Heyting algebra is enough to test derivability
({prf:ref}`cor-no-finite-characteristic-algebra`). Finally, Glivenko's theorem compares the two
logics: a formula is a classical tautology if and only if its double negation is derivable in the
intuitionistic calculus ({prf:ref}`thm-glivenko`). The completeness of the classical calculus is a
consequence ({prf:ref}`cor-classical-propositional-completeness`).

Heyting algebras, their implication $\Rightarrow$, and their pseudocomplement $\neg$ are as in
{prf:ref}`def-heyting-algebra`; the least and the greatest element are $0$ and $1$. The arrow
$\to$ is a symbol of formulas and $\Rightarrow$ an operation on elements of an algebra, while
$\vee$, $\wedge$, and $\neg$ are used for both. The two-element chain $\{0,1\}$ is a Boolean algebra,
and hence a Heyting algebra ({prf:ref}`prop-heyting-examples`). For a topological space $X$,
$\mathcal{O}(X)$ is the Heyting algebra of its open subsets ({prf:ref}`thm-open-sets-heyting`).

(sec-intuitionistic-formulas-derivations)=
## Formulas, values, and derivations

:::{prf:definition} Propositional formula
:label: def-propositional-formula

Fix a countably infinite set, whose elements are called *propositional variables*. The
*propositional formulas* are the expressions built from the variables with the connectives
$\to$, $\vee$, $\wedge$, and $\neg$: every variable is a formula, and if $\alpha$ and $\beta$ are
formulas, then so are $(\alpha\to\beta)$, $(\alpha\vee\beta)$, $(\alpha\wedge\beta)$, and
$\neg\alpha$. Outer brackets are left out. The *subformulas* of a formula are defined by
recursion: the only subformula of a variable is the variable itself; the subformulas of
$\alpha\to\beta$, $\alpha\vee\beta$, and $\alpha\wedge\beta$ are the formula itself and the
subformulas of $\alpha$ and of $\beta$; and those of $\neg\alpha$ are $\neg\alpha$ and the
subformulas of $\alpha$.
:::

:::{prf:definition} Valuation, valid formula, classical tautology
:label: def-propositional-valuation

A *valuation* in a Heyting algebra $H$ is a map $v$ from the set of propositional variables to
$H$. It extends to all propositional formulas by recursion:
$$
v(\alpha\to\beta)=v(\alpha)\Rightarrow v(\beta),\quad
v(\alpha\vee\beta)=v(\alpha)\vee v(\beta),\quad
v(\alpha\wedge\beta)=v(\alpha)\wedge v(\beta),\quad
v(\neg\alpha)=\neg v(\alpha).
$$
A formula $\alpha$ is *valid* in $H$ if $v(\alpha)=1$ for every valuation $v$ in $H$. A
*classical tautology* is a formula that is valid in the two-element Heyting algebra $\{0,1\}$.
:::

:::{prf:lemma} Valuations and homomorphisms
:label: lem-valuation-homomorphism

Let $f\colon H\to K$ be a homomorphism of Heyting algebras and let $v$ be a valuation in $H$. The
valuation $f\circ v$ in $K$, defined on the variables, satisfies $(f\circ v)(\alpha)=f(v(\alpha))$ for
every propositional formula $\alpha$.
:::

:::{prf:proof}
This holds for the variables, and it passes from $\alpha$ and $\beta$ to $\alpha\to\beta$,
$\alpha\vee\beta$, $\alpha\wedge\beta$, and $\neg\alpha$, since $f$ preserves $\Rightarrow$, $\vee$,
$\wedge$, and $\neg$ ({prf:ref}`def-heyting-homomorphism`).
:::

:::{prf:definition} Intuitionistic propositional calculus
:label: def-intuitionistic-calculus

The *axioms* of the intuitionistic propositional calculus are the formulas of the following
forms, for all propositional formulas $\alpha$, $\beta$, and $\gamma$:
$$
\begin{array}{ll}
\text{(A1)} & \alpha\to(\beta\to\alpha),\\
\text{(A2)} & (\alpha\to(\beta\to\gamma))\to((\alpha\to\beta)\to(\alpha\to\gamma)),\\
\text{(A3)} & \alpha\to(\alpha\vee\beta),\\
\text{(A4)} & \beta\to(\alpha\vee\beta),\\
\text{(A5)} & (\alpha\to\gamma)\to((\beta\to\gamma)\to((\alpha\vee\beta)\to\gamma)),\\
\text{(A6)} & (\alpha\wedge\beta)\to\alpha,\\
\text{(A7)} & (\alpha\wedge\beta)\to\beta,\\
\text{(A8)} & (\alpha\to\beta)\to((\alpha\to\gamma)\to(\alpha\to(\beta\wedge\gamma))),\\
\text{(A9)} & (\alpha\to\neg\beta)\to(\beta\to\neg\alpha),\\
\text{(A10)} & \neg(\alpha\to\alpha)\to\beta.
\end{array}
$$
Let $\Gamma$ be a set of propositional formulas. A *derivation* from $\Gamma$ is a finite
sequence of formulas each of which is an axiom, or an element of $\Gamma$, or a formula $\beta$ that
follows in the sequence two formulas $\alpha$ and $\alpha\to\beta$, in either order; the last
possibility is the rule of *modus ponens*. A formula $\alpha$ is *derivable* from $\Gamma$,
written $\Gamma\vdash\alpha$, if it is the last formula of a derivation from $\Gamma$. It is
*derivable*, written $\vdash\alpha$, if it is derivable from the empty set.
:::

:::{prf:theorem} Deduction theorem
:label: thm-intuitionistic-deduction-theorem

Let $\Gamma$ be a set of propositional formulas and let $\alpha$ and $\beta$ be propositional
formulas. Then $\Gamma\cup\{\alpha\}\vdash\beta$ if and only if $\Gamma\vdash\alpha\to\beta$.
:::

:::{prf:proof}
If $\Gamma\vdash\alpha\to\beta$, then modus ponens with $\alpha$ gives
$\Gamma\cup\{\alpha\}\vdash\beta$.

For the converse, we first show that $\vdash\alpha\to\alpha$. By (A1),
$\alpha\to((\alpha\to\alpha)\to\alpha)$ and $\alpha\to(\alpha\to\alpha)$ are axioms, and by (A2) so is
$$
(\alpha\to((\alpha\to\alpha)\to\alpha))\to((\alpha\to(\alpha\to\alpha))\to(\alpha\to\alpha)).
$$
Two applications of modus ponens give $\alpha\to\alpha$.

Let $\beta_1,\dots,\beta_n$ be a derivation from $\Gamma\cup\{\alpha\}$ with $\beta_n=\beta$. We show
by induction on $i$ that $\Gamma\vdash\alpha\to\beta_i$. If $\beta_i$ is an axiom or an element of
$\Gamma$, this follows by modus ponens from $\beta_i$ and the axiom $\beta_i\to(\alpha\to\beta_i)$. If
$\beta_i=\alpha$, it was just proved. Otherwise there are $j,k<i$ with
$\beta_k=\beta_j\to\beta_i$. By the induction hypothesis $\Gamma\vdash\alpha\to\beta_j$ and
$\Gamma\vdash\alpha\to(\beta_j\to\beta_i)$, and two applications of modus ponens to the axiom
$(\alpha\to(\beta_j\to\beta_i))\to((\alpha\to\beta_j)\to(\alpha\to\beta_i))$ give
$\Gamma\vdash\alpha\to\beta_i$.
:::

(sec-intuitionistic-completeness)=
## The algebra of formulas and completeness

:::{prf:theorem} Lindenbaum algebra
:label: thm-lindenbaum-heyting-algebra

For propositional formulas $\alpha$ and $\beta$ write $\alpha\preceq\beta$ if
$\vdash\alpha\to\beta$.

1. The relation $\preceq$ is reflexive and transitive. Hence the relation "$\alpha\preceq\beta$ and
   $\beta\preceq\alpha$" is an equivalence relation, and the set $L$ of its classes $[\alpha]$ is
   partially ordered by $[\alpha]\leq[\beta]$ if $\alpha\preceq\beta$.
1. The partially ordered set $L$ is a Heyting algebra, in which
   $$
   [\alpha]\vee[\beta]=[\alpha\vee\beta],\quad
   [\alpha]\wedge[\beta]=[\alpha\wedge\beta],\quad
   [\alpha]\Rightarrow[\beta]=[\alpha\to\beta],\quad
   \neg[\alpha]=[\neg\alpha].
   $$
1. A formula $\alpha$ is derivable if and only if $[\alpha]=1$.
1. The valuation $c$ in $L$ with $c(p)=[p]$ for every variable $p$ satisfies $c(\alpha)=[\alpha]$ for
   every propositional formula $\alpha$.

The Heyting algebra $L$ is called the *Lindenbaum algebra* of the calculus.
:::

:::{prf:proof}
By the deduction theorem ({prf:ref}`thm-intuitionistic-deduction-theorem`), $\alpha\preceq\beta$ if
and only if $\{\alpha\}\vdash\beta$.

(1) Clearly $\{\alpha\}\vdash\alpha$. If $\{\alpha\}\vdash\beta$ and $\vdash\beta\to\gamma$, then
$\{\alpha\}\vdash\gamma$ by modus ponens. So $\preceq$ is reflexive and transitive, and the rest
follows.

(2) *Join.* By (A3) and (A4), $[\alpha\vee\beta]$ lies above $[\alpha]$ and $[\beta]$. If
$\vdash\alpha\to\gamma$ and $\vdash\beta\to\gamma$, then (A5) and modus ponens give
$\vdash(\alpha\vee\beta)\to\gamma$. So $[\alpha\vee\beta]$ is the join of $[\alpha]$ and $[\beta]$.

*Meet.* By (A6) and (A7), $[\alpha\wedge\beta]$ lies below $[\alpha]$ and $[\beta]$. If
$\vdash\gamma\to\alpha$ and $\vdash\gamma\to\beta$, then (A8) and modus ponens give
$\vdash\gamma\to(\alpha\wedge\beta)$. So $[\alpha\wedge\beta]$ is the meet of $[\alpha]$ and
$[\beta]$.

*Least element.* Fix a formula $\tau$ of the form $\delta\to\delta$. By (A10),
$\vdash\neg\tau\to\beta$ for every $\beta$, so $0=[\neg\tau]$ is the least element of $L$.

*Implication.* We show that $[\gamma]\leq[\alpha\to\beta]$ if and only if
$[\gamma]\wedge[\alpha]\leq[\beta]$. Suppose that $\vdash\gamma\to(\alpha\to\beta)$. From
$\gamma\wedge\alpha$ one derives $\gamma$ and $\alpha$ by (A6) and (A7), and then $\beta$ by modus
ponens twice, so $\vdash(\gamma\wedge\alpha)\to\beta$. Suppose conversely that
$\vdash(\gamma\wedge\alpha)\to\beta$. The formula $\tau$ is derivable, by
{prf:ref}`thm-intuitionistic-deduction-theorem`. From $\gamma$ and $\alpha$ one derives
$\tau\to\gamma$ and $\tau\to\alpha$ by (A1), then $\tau\to(\gamma\wedge\alpha)$ by (A8), then
$\gamma\wedge\alpha$ and $\beta$ by modus ponens. So $\{\gamma,\alpha\}\vdash\beta$, and two
applications of {prf:ref}`thm-intuitionistic-deduction-theorem` give
$\vdash\gamma\to(\alpha\to\beta)$. So $[\alpha\to\beta]$ is the largest element of $L$ whose
meet with $[\alpha]$ lies below $[\beta]$. Thus $L$ is a Heyting algebra with
$[\alpha]\Rightarrow[\beta]=[\alpha\to\beta]$.

*Pseudocomplement.* By definition $\neg[\alpha]=[\alpha]\Rightarrow0=[\alpha\to\neg\tau]$. From
$\neg\alpha$ one derives $\tau\to\neg\alpha$ by (A1), and then $\alpha\to\neg\tau$ by the instance
$(\tau\to\neg\alpha)\to(\alpha\to\neg\tau)$ of (A9). From $\alpha\to\neg\tau$ one derives
$\tau\to\neg\alpha$ by the instance $(\alpha\to\neg\tau)\to(\tau\to\neg\alpha)$ of (A9), and then
$\neg\alpha$, since $\tau$ is derivable. So $[\alpha\to\neg\tau]=[\neg\alpha]$.

(3) By {prf:ref}`prop-heyting-adjunction`(2), $1=[\alpha]\Rightarrow[\alpha]$ for every $\alpha$,
so $1=[\tau]$. If $\vdash\alpha$, then $\vdash\tau\to\alpha$ by (A1), so $1\leq[\alpha]$. If
$[\alpha]=1$, then $\vdash\tau\to\alpha$, and $\vdash\alpha$ since $\tau$ is derivable.

(4) This holds for the variables, and by (2) it passes from $\alpha$ and $\beta$ to $\alpha\to\beta$,
$\alpha\vee\beta$, $\alpha\wedge\beta$, and $\neg\alpha$.
:::

:::{prf:theorem} Completeness of the intuitionistic propositional calculus
:label: thm-intuitionistic-completeness

For every propositional formula $\alpha$ the following are equivalent:

1. $\alpha$ is derivable in the intuitionistic propositional calculus;
1. $\alpha$ is valid in every Heyting algebra;
1. $\alpha$ is valid in the Heyting algebra $\mathcal{O}(X)$ for every topological space $X$;
1. $\alpha$ is valid in every Heyting algebra with at most $2^{2^n}$ elements, where $n$ is the
   number of subformulas of $\alpha$.

:::

:::{prf:proof}
(1) implies (2). Let $v$ be a valuation in a Heyting algebra $H$. In this part of the proof
$\alpha$, $\beta$, and $\gamma$ are arbitrary formulas, and $a=v(\alpha)$, $b=v(\beta)$, and $c=v(\gamma)$. By {prf:ref}`prop-heyting-adjunction`(2), $v(\alpha\to\beta)=1$
if and only if $a\leq b$. So every axiom has the value $1$:

* (A1) $a\leq b\Rightarrow a$ by {prf:ref}`prop-implication-rules`(1).
* (A2) It is enough that
  $(a\Rightarrow(b\Rightarrow c))\wedge(a\Rightarrow b)\wedge a\leq c$. By
  {prf:ref}`prop-heyting-adjunction`(1), $(a\Rightarrow(b\Rightarrow c))\wedge a\leq b\Rightarrow c$
  and $(a\Rightarrow b)\wedge a\leq b$, and $(b\Rightarrow c)\wedge b\leq c$.
* (A3), (A4), (A6), and (A7) hold since $a,b\leq a\vee b$ and $a\wedge b\leq a,b$.
* (A5) and (A8) It is enough that
  $(a\Rightarrow c)\wedge(b\Rightarrow c)\leq(a\vee b)\Rightarrow c$ and
  $(a\Rightarrow b)\wedge(a\Rightarrow c)\leq a\Rightarrow(b\wedge c)$, and equality holds in both by
  {prf:ref}`prop-implication-rules`(3).
* (A9) It is enough that $(a\Rightarrow\neg b)\wedge b\wedge a=0$, since $x\leq\neg a$ if and only
  if $x\wedge a=0$. This holds since
  $(a\Rightarrow\neg b)\wedge a\wedge b\leq\neg b\wedge b=0$, by
  {prf:ref}`prop-heyting-adjunction`(1) and {prf:ref}`prop-pseudocomplement-rules`(1).
* (A10) $\neg(a\Rightarrow a)=\neg1=0\leq b$ by {prf:ref}`prop-heyting-adjunction`(2) and {prf:ref}`prop-pseudocomplement-rules`(1).

If $v(\alpha)=1$ and $v(\alpha\to\beta)=1$, then $1=v(\alpha)\leq v(\beta)$, so $v(\beta)=1$. By
induction along a derivation, every derivable formula has the value $1$.

(2) implies (3) and (4), which are special cases.

(3) implies (2). Let $v$ be a valuation in a Heyting algebra $H$. By
{prf:ref}`thm-heyting-representation` there are a topological space $X$ and an embedding
$h\colon H\to\mathcal{O}(X)$ of Heyting algebras. By {prf:ref}`lem-valuation-homomorphism`,
$h(v(\alpha))=(h\circ v)(\alpha)=X=h(1)$, and $h$ is injective, so $v(\alpha)=1$.

(2) implies (1). By {prf:ref}`thm-lindenbaum-heyting-algebra`(4), the valuation $c$ in the Lindenbaum
algebra $L$ gives $[\alpha]=c(\alpha)=1$, so $\alpha$ is derivable by
{prf:ref}`thm-lindenbaum-heyting-algebra`(3).

(4) implies (2). Suppose that there is a valuation $v$ in a Heyting algebra $H$ with $v(\alpha)\neq1$.
Let $S$ be the set of the values $v(\beta)$ of the subformulas $\beta$ of $\alpha$; it has at most $n$
elements. For $T\subseteq S$ let $m_T$ be the meet of the elements of $T$, with $m_\emptyset=1$, and
let $D$ be the set of the joins of the sets of elements $m_T$, with the join of the empty set equal
to $0$. There are at most $2^n$ elements $m_T$, so $D$ has at most $2^{2^n}$ elements. It contains
$S$, $0$, and $1$; it is closed under joins; and since $m_T\wedge m_{T'}=m_{T\cup T'}$, the
distributive law shows that it is closed under meets. So $D$ is a finite distributive lattice with the
order, the joins, and the meets of $H$, and by {prf:ref}`cor-finite-distributive-heyting` it is a
Heyting algebra. Write $\Rightarrow_D$ and $\neg_D$ for its implication and its pseudocomplement, which
need not be those of $H$. If, however, $a,b\in D$ and $a\Rightarrow b\in D$, then
$a\Rightarrow b$ is the largest $x\in H$ with $x\wedge a\leq b$, and therefore also the largest
$x\in D$ with this property, so $a\Rightarrow_Db=a\Rightarrow b$. In particular, with $b=0$,
$\neg_Da=\neg a$ if $\neg a\in D$.

Let $w$ be the valuation in $D$ with $w(p)=v(p)$ if the variable $p$ is a subformula of $\alpha$, and
$w(p)=0$ otherwise. Then $w(\beta)=v(\beta)$ for every subformula $\beta$ of $\alpha$, by induction on
$\beta$. This is clear for variables. If it holds for $\beta$ and $\gamma$ and $\beta\to\gamma$ is a
subformula of $\alpha$, then $v(\beta)\Rightarrow v(\gamma)=v(\beta\to\gamma)\in S\subseteq D$, so
$w(\beta\to\gamma)=v(\beta)\Rightarrow_Dv(\gamma)=v(\beta\to\gamma)$; the case of $\neg\beta$ is the
same, and those of $\beta\vee\gamma$ and $\beta\wedge\gamma$ hold because $D$ has the joins and the
meets of $H$. So $w(\alpha)=v(\alpha)\neq1$, and $\alpha$ is not valid in the Heyting algebra $D$, which
has at most $2^{2^n}$ elements.
:::

:::{prf:corollary} Decidability
:label: cor-intuitionistic-decidable

There is an algorithm that decides, for every propositional formula, whether it is derivable in the
intuitionistic propositional calculus.
:::

:::{prf:proof}
Let $\alpha$ be a formula with $n$ subformulas. Whether $\alpha$ is valid in a Heyting algebra does not
change when the algebra is replaced by an isomorphic one ({prf:ref}`lem-valuation-homomorphism`). So by
{prf:ref}`thm-intuitionistic-completeness`, $\alpha$ is derivable if and only if it is valid in every
Heyting algebra whose underlying set is $\{1,\dots,m\}$ for some $m$ with $1\leq m\leq2^{2^n}$. There are finitely many
partial orders on these sets, and for each of them one can check whether it makes the set a Heyting
algebra and compute the operations, which are determined by the order. The value of $\alpha$ depends only on the values of the finitely many
variables that occur in it, so it remains to compute finitely many values.
:::

:::{prf:example} Excluded middle and double negation
:label: ex-excluded-middle

Let $p$ be a propositional variable. The formulas $p\vee\neg p$ and $\neg\neg p\to p$ are classical
tautologies, since $x\vee\neg x=1$ and $\neg\neg x=x$ for $x\in\{0,1\}$. Neither is derivable in the
intuitionistic propositional calculus. In the Heyting algebra $\mathcal{O}(\mathbb{R})$, a valuation
$v$ with $v(p)=(0,\infty)$ has
$$
v(p\vee\neg p)=(0,\infty)\cup(-\infty,0)=\mathbb{R}\setminus\{0\},
$$
and a valuation $w$ with $w(p)=\mathbb{R}\setminus\{0\}$ has $w(\neg\neg p)=\mathbb{R}$, as computed in
{prf:ref}`ex-heyting-not-boolean`, and so
$$
w(\neg\neg p\to p)=\mathbb{R}\Rightarrow(\mathbb{R}\setminus\{0\})=\mathbb{R}\setminus\{0\}.
$$
Neither value is the greatest element $\mathbb{R}$, so by
{prf:ref}`thm-intuitionistic-completeness` the two formulas are not derivable. The chain
$\{0,h,1\}$ with $0<h<1$ shows the same: if $v(p)=h$, then $v(\neg p)=0$ and
$v(\neg\neg p)=1$, so that both formulas have the value $h$.
:::

:::{prf:remark} Completeness for a single space
:label: rem-completeness-euclidean-space

In condition (3) of {prf:ref}`thm-intuitionistic-completeness` one space is enough: for every
$d\geq1$, a propositional formula is derivable in the intuitionistic propositional calculus if and only
if it is valid in $\mathcal{O}(\mathbb{R}^d)$. This is given here without proof. By contrast, no finite
Heyting algebra is enough ({prf:ref}`cor-no-finite-characteristic-algebra`).
:::

(sec-intuitionistic-disjunction-property)=
## The disjunction property

:::{prf:theorem} Disjunction property
:label: thm-intuitionistic-disjunction-property

Let $\alpha$ and $\beta$ be propositional formulas. If $\alpha\vee\beta$ is derivable in the
intuitionistic propositional calculus, then $\alpha$ is derivable or $\beta$ is derivable.
:::

:::{prf:proof}
Let $H$ be a Heyting algebra with greatest element $1$, and let $H^+=H\cup\{\omega\}$, where
$\omega\notin H$ is a new element that lies above every element of $H$. Then $H^+$ is a lattice, in
which $H$ has its old joins and meets, $\omega\vee a=\omega$, and $\omega\wedge a=a$ for $a\in H^+$. It
is a Heyting algebra with the implication
$$
a\Rightarrow^+b=
\begin{cases}
\omega&\text{if }a\leq b,\\
a\Rightarrow b&\text{if }a,b\in H\text{ and }a\not\leq b,\\
b&\text{if }a=\omega\text{ and }b\in H.
\end{cases}
$$
Indeed, let $c\in H^+$; we check that $c\leq a\Rightarrow^+b$ if and only if $c\wedge a\leq b$. In the
first case both always hold. In the second case this is the definition of $a\Rightarrow b$ if $c\in H$,
and for $c=\omega$ both fail, since $a\Rightarrow b\in H$ and $\omega\wedge a=a\not\leq b$. In the third
case $c\wedge\omega=c$.

Let $\pi\colon H^+\to H$ be the map with $\pi(\omega)=1$ and $\pi(a)=a$ for $a\in H$. It is a
homomorphism of Heyting algebras. It preserves $0$, joins, and meets, since $1\vee a=1$ and
$1\wedge a=a$ for $a\in H$. It preserves the implication: if $a\leq b$, then $\pi(a)\leq\pi(b)$, so
$\pi(a)\Rightarrow\pi(b)=1=\pi(\omega)$ by {prf:ref}`prop-heyting-adjunction`(2); the second case
is clear; and in the third case $\pi(\omega)\Rightarrow\pi(b)=1\Rightarrow b=b$ by
{prf:ref}`prop-implication-rules`(2).

Now let $H=L$ be the Lindenbaum algebra, and let $u$ be the valuation in $L^+$ with $u(p)=[p]\in L$ for
every variable $p$. Then $\pi\circ u$ is the valuation $c$ of
{prf:ref}`thm-lindenbaum-heyting-algebra`(4), so
$\pi(u(\gamma))=c(\gamma)=[\gamma]$ for every formula $\gamma$, by
{prf:ref}`lem-valuation-homomorphism`. Suppose that $\alpha\vee\beta$ is derivable. By
{prf:ref}`thm-intuitionistic-completeness`, $u(\alpha)\vee u(\beta)=\omega$, the greatest element of
$L^+$. The join of two elements of $L$ belongs to $L$, so $u(\alpha)=\omega$ or $u(\beta)=\omega$. In the
first case $[\alpha]=\pi(\omega)=1$, and $\alpha$ is derivable by
{prf:ref}`thm-lindenbaum-heyting-algebra`(3); in the second case $\beta$ is derivable in the same way.
:::

:::{prf:corollary} No finite algebra is enough
:label: cor-no-finite-characteristic-algebra

For every finite Heyting algebra $H$ there is a propositional formula that is valid in $H$ but not
derivable in the intuitionistic propositional calculus.
:::

:::{prf:proof}
Let $m$ be the number of elements of $H$, and let $p_0,\dots,p_m$ be different variables. Let $\alpha$ be
the disjunction, bracketed in any way, of the formulas $p_i\to p_j$ with $0\leq i,j\leq m$ and
$i\neq j$. For every valuation $v$ in $H$ there are $i\neq j$ with $v(p_i)=v(p_j)$, so that
$v(p_i\to p_j)=1$ by {prf:ref}`prop-heyting-adjunction`(2), and $v(\alpha)=1$. So $\alpha$ is
valid in $H$.

Suppose that $\alpha$ is derivable. By {prf:ref}`thm-intuitionistic-disjunction-property`, applied
repeatedly, $p_i\to p_j$ is derivable for some $i\neq j$. But a valuation in $\{0,1\}$ with $v(p_i)=1$ and
$v(p_j)=0$ has $v(p_i\to p_j)=0$, which contradicts {prf:ref}`thm-intuitionistic-completeness`.
:::

(sec-intuitionistic-classical-comparison)=
## Comparison with classical logic

:::{prf:lemma} Two-valued homomorphisms of Boolean algebras
:label: lem-boolean-two-valued-homomorphism

Let $B$ be a Boolean algebra and let $b\in B$ with $b\neq1$. There is a homomorphism of Heyting algebras
$h\colon B\to\{0,1\}$ with $h(b)=0$.
:::

:::{prf:proof}
Since $1\not\leq b$, {prf:ref}`lem-prime-filter` gives a prime filter $P$ in $B$ with $1\in P$ and
$b\notin P$. Let $h(a)=1$ if $a\in P$ and $h(a)=0$ otherwise; then $h(b)=0$. A filter contains $a\wedge a'$ if
and only if it contains $a$ and $a'$, and a prime filter contains $a\vee a'$ if and only if it contains $a$ or
$a'$, so $h$ is a lattice homomorphism, and $h(1)=1$. As $P$ is proper and closed upwards, $0\notin P$, so
$h(0)=0$. Since $a\vee\neg a=1\in P$ and $a\wedge\neg a=0\notin P$, exactly one of $a$ and $\neg a$ belongs to
$P$, so $h(\neg a)=\neg h(a)$. By {prf:ref}`thm-boolean-heyting`,
$a\Rightarrow a'=\neg a\vee a'$ in $B$ and in $\{0,1\}$, so $h$ also preserves the implication.
:::

:::{prf:theorem} Glivenko's theorem
:label: thm-glivenko

A propositional formula $\alpha$ is a classical tautology if and only if $\neg\neg\alpha$ is derivable
in the intuitionistic propositional calculus.
:::

:::{prf:proof}
Suppose that $\neg\neg\alpha$ is derivable, and let $v$ be a valuation in $\{0,1\}$. By
{prf:ref}`thm-intuitionistic-completeness`, $\neg\neg v(\alpha)=1$, and $\neg\neg x=x$ in the Boolean
algebra $\{0,1\}$ by {prf:ref}`thm-boolean-heyting`, so $v(\alpha)=1$.

Conversely, suppose that $\neg\neg\alpha$ is not derivable. Let $L$ be the Lindenbaum algebra and let
$r\colon L\to\mathrm{Reg}(L)$, $r(a)=\neg\neg a$, be the homomorphism onto the Boolean algebra of the
regular elements of $L$ ({prf:ref}`thm-regular-boolean`). By
{prf:ref}`thm-lindenbaum-heyting-algebra`, $r([\alpha])=\neg\neg[\alpha]=[\neg\neg\alpha]\neq1$. So by
{prf:ref}`lem-boolean-two-valued-homomorphism` there is a homomorphism of Heyting algebras
$h\colon\mathrm{Reg}(L)\to\{0,1\}$ with $h(r([\alpha]))=0$. With the valuation $c$ of
{prf:ref}`thm-lindenbaum-heyting-algebra`(4), $h\circ r\circ c$ is a valuation in $\{0,1\}$, and by
{prf:ref}`lem-valuation-homomorphism` its value at $\alpha$ is $h(r(c(\alpha)))=h(r([\alpha]))=0$. So
$\alpha$ is not a classical tautology.
:::

:::{prf:corollary} Negated formulas
:label: cor-glivenko-negations

Let $\alpha$ be a propositional formula. Then $\neg\alpha$ is a classical tautology if and only if it is
derivable in the intuitionistic propositional calculus.
:::

:::{prf:proof}
By {prf:ref}`thm-glivenko`, $\neg\alpha$ is a classical tautology if and only if $\neg\neg\neg\alpha$ is
derivable. By {prf:ref}`thm-lindenbaum-heyting-algebra` and
{prf:ref}`prop-pseudocomplement-rules`(2),
$[\neg\neg\neg\alpha]=\neg\neg\neg[\alpha]=\neg[\alpha]=[\neg\alpha]$, so $\neg\neg\neg\alpha$ is derivable if and
only if $\neg\alpha$ is.
:::

:::{prf:corollary} Completeness of the classical propositional calculus
:label: cor-classical-propositional-completeness

A propositional formula is a classical tautology if and only if it is derivable, in the sense of
{prf:ref}`def-intuitionistic-calculus`, from the set of all formulas $\neg\neg\beta\to\beta$, where
$\beta$ is a propositional formula.
:::

:::{prf:proof}
Let $\Delta$ be the set of the formulas $\neg\neg\beta\to\beta$. If $\alpha$ is a classical tautology, then
$\vdash\neg\neg\alpha$ by {prf:ref}`thm-glivenko`, and modus ponens with $\neg\neg\alpha\to\alpha$ gives
$\Delta\vdash\alpha$. Conversely, let $v$ be a valuation in $\{0,1\}$. The axioms of the calculus have the
value $1$ by {prf:ref}`thm-intuitionistic-completeness`, and so have the elements of $\Delta$, since
$\neg\neg x=x$ for $x\in\{0,1\}$ by {prf:ref}`thm-boolean-heyting`. If $v(\beta)=1$ and
$v(\beta\to\gamma)=1$, then $v(\gamma)=1$ by {prf:ref}`prop-heyting-adjunction`(2). So
$v(\alpha)=1$ for every $\alpha$ with $\Delta\vdash\alpha$.
:::

% history

Glivenko stated in 1929 thirteen axioms for the propositional logic of Brouwer, nine of them taken from a note
that the same author published in 1928 (p. 225 of {cite}`Glivenko1928`), and proved that the double negation of every
classically provable propositional formula is provable in this logic
(pp. 183–188 of {cite}`Glivenko1929`). The thirteen axioms are valid in every Heyting algebra, and (A1) to (A10) can be
derived from them, so they give the same derivable formulas as {prf:ref}`def-intuitionistic-calculus`.
Glivenko credits Heyting with showing that two of them, $p\to(q\to p)$ and $\neg q\to(q\to p)$, are suitable
for this logic (p. 185, first footnote of {cite}`Glivenko1929`). Heyting published a formal system of intuitionistic
logic in 1930 {cite:p}`Heyting1930`. Tarski calls this system the first for the intuitionistic calculus
(p. 133, note 4 of {cite}`Tarski1938Topologie`).

The interpretation of the formulas by open sets was found in the second half of the 1930s, by Stone
{cite:p}`Stone1937Lattices` and by Tarski, who showed in 1938 that for many spaces, among them the real line,
the formulas that always take the whole space as their value are those provable in intuitionistic logic
(Bemerkung 3.11, p. 114, and Satz 4.24, p. 124 of {cite}`Tarski1938Topologie`). The proof uses a theorem of
Jaśkowski, cited there without proof: a formula is provable if and only if it is valid in each algebra of
a certain sequence of finite algebras
(Satz 2.18, p. 108, and p. 134, note 12 of {cite}`Tarski1938Topologie`). McKinsey and Tarski continued this study
in 1946 with the algebras dual to
Heyting algebras {cite:p}`McKinseyTarski1946`. Rasiowa attributes {prf:ref}`thm-intuitionistic-completeness`
to Tarski and to McKinsey and Tarski, and the idea of treating the formulas of a formal language as an
algebra to Lindenbaum and Tarski (p. 265, footnote 17, and p. 172 of {cite}`Rasiowa1974`). For the decidability of
the calculus Rasiowa names Jaśkowski, and adds that it also follows from the work of Gentzen
(p. 266, footnote 19 of {cite}`Rasiowa1974`). That no finite algebra characterises the calculus is due to Gödel
(pp. 274–275, footnote 24 of {cite}`Rasiowa1974`), who also announced the disjunction property without proof; it
follows from the work of Gentzen, and an algebraic proof by Rasiowa and Sikorski is a modification of one by
McKinsey and Tarski
(p. 267, footnote 21 of {cite}`Rasiowa1974`).

The axioms are those of Rasiowa's book (Section XI.7 of {cite}`Rasiowa1974`), which credits Mostowski with the
observation that (A1) to (A10) axiomatise the calculus (p. 264, footnote 15 of {cite}`Rasiowa1974`). The book
leaves to the reader the proofs of the implication from (4) to (1) in
{prf:ref}`thm-intuitionistic-completeness`, of the disjunction property, for which it refers to an analogous
proof, and of Glivenko's theorem; they are written out here. Kleene derives Glivenko's theorem by
induction on the length of a classical derivation
(pp. 492–493 of {cite}`Kleene1952`). Avigad's book treats the same logic with natural deduction, and proves its
completeness for Heyting algebras and topological spaces through Kripke models
(Section 3.4 of {cite}`Avigad2023`).

% formalisation-note

Mathlib has the Heyting algebras, the open sets of a topological space, and the regular elements on which
this page rests, with the links given on the page on Heyting algebras ([](#sec-heyting-algebras)). It has
no intuitionistic propositional calculus with valuations in Heyting algebras, so the results of this page are not
linked to it. Its tactic `itauto`, in `Mathlib/Tactic/ITauto.lean` (by Mario Carneiro), proves
intuitionistic tautologies of Lean's own logic.
