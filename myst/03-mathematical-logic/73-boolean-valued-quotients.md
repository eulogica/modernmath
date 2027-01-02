(sec-boolean-valued-quotients)=
# Quotients of Boolean-valued structures by filters

A set $D$ of Boolean-valued names with the values of equality and membership in a complete Boolean
algebra $B$ is not a structure in the sense of model theory, since a sentence can have a value
between $0$ and $1$. A filter $F$ in $B$ turns it into one: two names are identified if the value of
their equality belongs to $F$, and membership holds if its value belongs to $F$. If $F$ is an
ultrafilter, one can hope that a formula holds in this quotient exactly if its value belongs to $F$.
This is true for the connectives, but for an existential quantifier it can fail, because an
ultrafilter can contain a supremum without containing any of the elements of which it is the
supremum. It is true if the suprema that arise from formulas are maxima; the set $D$ is then called
full.

The maximum principle ({prf:ref}`thm-maximum-principle`) provides full sets, and the quotients of a
full set by ultrafilters are ordinary models. In this way a Boolean value different from $0$ is
enough to show that a sentence is consistent with the sentences of value $1$. The construction is
analogous to that of ultraproducts ({prf:ref}`def-ultraproduct`), where the names are functions on
the index set and the values are subsets of it.

This page contains:

- [](#sec-names-filter-quotients): the quotient of a set of names by a filter;
- [](#sec-full-sets): full sets of names;
- [](#sec-los-names): Łoś's theorem for names, and an example that shows that fullness is needed;
- [](#sec-two-valued-names): valuations, and names over the algebra $\{0,1\}$.

On this page $B$ is a complete Boolean algebra, and the conventions of Pages
[](#sec-boolean-valued-names) and [](#sec-boolean-values-formulas) are in force. Filters
in $B$, which may be equal to $B$, and prime filters are as in {prf:ref}`def-lattice-filter`. The
prime filters in $B$ are also called ultrafilters: a proper filter $F$ is prime if and only if for
every $b\in B$ it contains $b$ or $\neg b$. Indeed, $b\vee\neg b=1\in F$; and if $a\vee b\in F$ and
$\neg a\in F$, then $b\in F$, since $b\geq(a\vee b)\wedge\neg a$. If $F$ is prime, then
$\neg b\in F$ if and only if $b\notin F$, because $0\notin F$.

(sec-names-filter-quotients)=
## The quotient by a filter

:::{prf:proposition} Equality modulo a filter
:label: prop-names-modulo-filter

Let $D$ be a class of $B$-names and $F$ a filter in $B$.

1. The relation $\lVert x=y\rVert\in F$ is an equivalence relation on $D$.
1. Let $\varphi$ be an $L_\in$-formula, and let $a$ and $a'$ be assignments in $D$ such that
   $\lVert a(x)=a'(x)\rVert\in F$ for every free variable $x$ of $\varphi$. Then
   $\lVert\varphi[a]\rVert_D\in F$ if and only if $\lVert\varphi[a']\rVert_D\in F$.
:::

:::{prf:proof}
(1) A filter contains $1=\lVert x=x\rVert$, and with $\lVert x=y\rVert$ and $\lVert y=z\rVert$ it
contains the larger element $\lVert x=z\rVert$ of $\lVert x=y\rVert\wedge\lVert y=z\rVert$. The
relation is symmetric because the values are.

(2) Let $b$ be the meet of the elements $\lVert a(x)=a'(x)\rVert$ for the finitely many free
variables $x$ of $\varphi$. Then $b\in F$, and
$b\wedge\lVert\varphi[a]\rVert_D=b\wedge\lVert\varphi[a']\rVert_D$ by
{prf:ref}`thm-boolean-value-extensionality`.
:::

:::{prf:definition} Quotient by a filter
:label: def-names-filter-quotient

Let $D$ be a set of $B$-names and $F$ a filter in $B$. The *quotient* $D/F$ is the following
$L_\in$-structure. Its underlying set is the set of the classes
$[x]_F=\{y\in D:\lVert x=y\rVert\in F\}$ of the elements $x$ of $D$, and the symbol $\in$ is
interpreted by the relation $E$ with
$$
[x]_F\mathrel{E}[y]_F\quad\text{if and only if}\quad\lVert x\in y\rVert\in F .
$$
:::

By {prf:ref}`prop-names-modulo-filter`(2), applied to the formula $x\in y$, the relation $E$ does
not depend on the choice of the representatives. If $F=\{1\}$, two names have the same class if and
only if the value of their equality is $1$. If $D$ is a proper class, one can replace the class of a
name $x$ by the set of those of its elements that have the least possible rank, and obtain in this
way a class with a binary relation.

(sec-full-sets)=
## Full sets of names

:::{prf:definition} Full set of names
:label: def-full-set-names

A set $D$ of $B$-names is *full* if for every $L_\in$-formula $\varphi$, every variable $x$, and
every assignment $a\colon X\to D$ such that the free variables of $\varphi$ belong to $X\cup\{x\}$
there is $d\in D$ with
$$
\lVert\varphi[a(x/d)]\rVert_D=\lVert(\exists x\,\varphi)[a]\rVert_D .
$$
:::

The right-hand side is the supremum of the values on the left-hand side, for all $d\in D$
({prf:ref}`prop-boolean-value-connectives`(2)). So $D$ is full if and only if all these suprema are
maxima. A full set is not empty.

:::{prf:theorem} Fullness
:label: thm-fullness-names

Let $D$ be a set of $B$-names.

1. If $D$ is closed under disjoint mixtures, then $D$ is full. In particular, $V^B_{\alpha+1}$ is full
   for every ordinal $\alpha$.
1. If $B=\{0,1\}$ and $D$ is not empty, then $D$ is full.
1. If $D$ is full, $\varphi$ is an $L_\in$-formula, and $a\colon X\to D$ is an assignment such that the
   free variables of $\varphi$ belong to $X\cup\{x\}$, then there is $d\in D$ with
   $\lVert\varphi[a(x/d)]\rVert_D=\lVert(\forall x\,\varphi)[a]\rVert_D$.
:::

:::{prf:proof}
(1) The function $d\mapsto\lVert\varphi[a(x/d)]\rVert_D$ satisfies the hypothesis of the maximum
principle ({prf:ref}`thm-maximum-principle`(2)) by {prf:ref}`thm-boolean-value-extensionality`, so
it attains its supremum. The sets $V^B_{\alpha+1}$ are closed under disjoint mixtures by
{prf:ref}`thm-maximum-principle`(1).

(2) The supremum of a nonempty subset of $\{0,1\}$ belongs to this subset.

(3) As $D$ is full, there is $d\in D$ such that $\lVert\neg\varphi[a(x/d)]\rVert_D$ is equal to
$\bigvee_{d'\in D}\neg\lVert\varphi[a(x/d')]\rVert_D$. Take complements.
:::

The same argument shows that $\lVert(\exists x\,\varphi)[a]\rVert_{V^B}$ is attained for the class
$V^B$ of all names, for every formula $\varphi$.

(sec-los-names)=
## Łoś's theorem for names

:::{prf:theorem} Łoś's theorem for names
:label: thm-los-names

Let $D$ be a set of $B$-names and $F$ a filter in $B$. Let $\varphi$ be an $L_\in$-formula and $a$
an assignment in $D$ whose domain contains the free variables of $\varphi$, and let $[a]_F$ be the
assignment $x\mapsto[a(x)]_F$ in $D/F$. If $\varphi$ is atomic, or if $D$ is full and $F$ is prime,
then
$$
D/F\models\varphi\bigl[[a]_F\bigr]\quad\text{if and only if}\quad\lVert\varphi[a]\rVert_D\in F .
$$
:::

:::{prf:proof}
For atomic formulas this is the definition of $D/F$. Let $D$ be full and $F$ prime. The proof is by
induction on $\varphi$. Neither side holds for $\bot$, because $0\notin F$. Let $\varphi$ be
$\psi\to\chi$, and let $b$ and $c$ be the values of $\psi$ and $\chi$ under $a$. The element
$b\Rightarrow c=\neg b\vee c$ belongs to $F$ if and only if $\neg b\in F$ or $c\in F$, that is,
$b\notin F$ or $c\in F$. By the inductive assumption this means that
$D/F\models(\psi\to\chi)[[a]_F]$.

Let $\varphi$ be $\forall x\,\psi$. By the inductive assumption $D/F\models\varphi[[a]_F]$ if and
only if $\lVert\psi[a(x/d)]\rVert_D\in F$ for every $d\in D$. This is so if the infimum
$\lVert\varphi[a]\rVert_D$ belongs to $F$. Conversely, by {prf:ref}`thm-fullness-names`(3) the
infimum is equal to $\lVert\psi[a(x/d)]\rVert_D$ for some $d\in D$.
:::

For the class $V^B$ of all names, the theorem holds for each single formula and every prime filter
in $B$, with the same proof: the quotient is formed in the same way, with the set of the names of
the least possible rank in place of a class of identified names, and the suprema that belong to the
subformulas are attained.

:::{prf:corollary} Models from Boolean values
:label: cor-models-from-boolean-values

Let $D$ be a full set of $B$-names, let $T$ be the set of the $L_\in$-sentences $\sigma$ with
$\lVert\sigma\rVert_D=1$, and let $\varphi$ be an $L_\in$-sentence.

1. If $\lVert\varphi\rVert_D\neq0$, then there is a prime filter $F$ in $B$ with
   $\lVert\varphi\rVert_D\in F$, and for every such $F$ the structure $D/F$ is a model of
   $T\cup\{\varphi\}$.
1. $\varphi\in T$ if and only if $D/F\models\varphi$ for every prime filter $F$ in $B$. So $T$ contains
   every sentence that is a consequence of $T$.
:::

:::{prf:proof}
(1) Such a filter exists by {prf:ref}`lem-prime-filter`, applied to
$\lVert\varphi\rVert_D\not\leq0$. Every filter contains $1$, so $D/F$ is a model of
$T\cup\{\varphi\}$ by {prf:ref}`thm-los-names`.

(2) If $\varphi\in T$, then $D/F\models\varphi$ for every $F$ by {prf:ref}`thm-los-names`. If
$\varphi\notin T$, then $\lVert\neg\varphi\rVert_D=\neg\lVert\varphi\rVert_D\neq0$, and by (1) there
is $F$ with $D/F\models\neg\varphi$. Now let $\varphi$ be a consequence of $T$. The structures $D/F$
are nonempty models of $T$, so $\varphi$ holds in all of them, and $\varphi\in T$.
:::

:::{prf:example} Fullness is needed
:label: ex-fullness-needed

Let $B$ be the algebra of all subsets of $\mathbb{N}$, and let $z$ be the $B$-name with the domain
$\{\check{n}:n\in\mathbb{N}\}$ and $z(\check{n})=\{n\}$. Let
$D=\{\check{n}:n\in\mathbb{N}\}\cup\{z\}$, and let $\varphi(x)$ be the formula $\exists y\;y\in x$.

By {prf:ref}`thm-canonical-names`(2), $\lVert\check{n}\in z\rVert=\{n\}$ for every $n$. So
$\lVert\varphi(z)\rVert_D=\mathbb{N}$, the element $1$ of $B$. As $n=\{0,\dots,n-1\}$,
$\lVert z=\check{n}\rVert\leq\lVert z\subseteq\check{n}\rVert=\bigwedge_{m\in\mathbb{N}}(\{m\}\Rightarrow\lVert\check{m}\in\check{n}\rVert)=\{0,\dots,n-1\}$,
so $\{n\}\wedge\lVert z=\check{n}\rVert=\emptyset$, and $\lVert z\in z\rVert$ is the supremum of
these elements, which is $\emptyset$.

Let $F$ be a nonprincipal ultrafilter on $\mathbb{N}$, which exists by
{prf:ref}`lem-ultrafilter-lemma`(4). It contains no finite set, so $\lVert d\in z\rVert\notin F$ for
every $d\in D$. Hence $\varphi$ does not hold in $D/F$ of $[z]_F$, although
$\lVert\varphi(z)\rVert_D\in F$. In particular, $D$ is not full. The larger set $V^B_{\omega+1}$ is
full by {prf:ref}`thm-fullness-names`(1), and there the supremum is attained, for example by the
mixture of the names $\check{n}$ with the coefficients $\{n\}$.
:::

(sec-two-valued-names)=
## Valuations and two-valued names

:::{prf:definition} Valuation of a name
:label: def-name-valuation

Let $U$ be a subset of $B$. The *valuation* $x^U$ of a $B$-name $x$ at $U$ is the set defined by
recursion on the rank of $x$ by
$$
x^U=\{t^U:t\in\operatorname{dom}(x),\ x(t)\in U\}.
$$
:::

:::{prf:proposition} Rules for valuations
:label: prop-name-valuation-rules

1. If $U\subseteq B$ and $1\in U$, then $\check{x}^U=x$ for every set $x$.
1. Let $f\colon B\to C$ be an injective complete homomorphism of complete Boolean algebras, and let
   $U\subseteq C$. Then $f_*(x)^U=x^{f^{-1}(U)}$ for every $B$-name $x$.
:::

:::{prf:proof}
(1) By induction on $x$, $\check{x}^U=\{\check{y}^U:y\in x\}=\{y:y\in x\}=x$.

(2) First, $f_*$ is injective. Let $f_*(x)=f_*(y)$, and assume that $f_*(t)=f_*(t')$ implies $t=t'$
for all $t\in\operatorname{dom}(x)$ and all $B$-names $t'$. The domains of $f_*(x)$ and $f_*(y)$ are
the images under $f_*$ of those of $x$ and $y$, so $\operatorname{dom}(x)=\operatorname{dom}(y)$.
For $t$ in this domain, $f_*(x)(f_*(t))=f(x(t))$ and $f_*(y)(f_*(t))=f(y(t))$, because $f_*(t)$ has
only one preimage in the domain. So $x(t)=y(t)$. This proves by induction on $x$ that $f_*$ is
injective.

It follows that $f_*(x)$ has the domain $\{f_*(t):t\in\operatorname{dom}(x)\}$ and the weights
$f_*(x)(f_*(t))=f(x(t))$. So $f_*(x)^U=\{f_*(t)^U:t\in\operatorname{dom}(x),\ f(x(t))\in U\}$, and
by induction on $x$ this is
$\{t^{f^{-1}(U)}:t\in\operatorname{dom}(x),\ x(t)\in f^{-1}(U)\}=x^{f^{-1}(U)}$.
:::

:::{prf:theorem} Two-valued names
:label: thm-two-valued-names

Let $B=\{0,1\}$ with $0\neq1$, and write $v(x)=x^{\{1\}}$ for the valuation of a $B$-name $x$ at
$\{1\}$.

1. For all $B$-names $x$ and $y$, $\lVert x=y\rVert=1$ if and only if $v(x)=v(y)$,
   $\lVert x\in y\rVert=1$ if and only if $v(x)\in v(y)$, and $\lVert x\subseteq y\rVert=1$ if and only
   if $v(x)\subseteq v(y)$.
1. For every $B$-name $x$, the canonical name $\check{s}$ of the set $s=v(x)$ satisfies
   $\lVert x=\check{s}\rVert=1$.
1. Let $D$ be a set of $B$-names. The map $[x]_{\{1\}}\mapsto v(x)$ is an isomorphism from $D/\{1\}$ to
   the set $v(D)=\{v(x):x\in D\}$ with the membership relation.
1. Let $D$ be a set of $B$-names, $\varphi$ an $L_\in$-formula, and $a$ an assignment in $D$ whose
   domain contains the free variables of $\varphi$. Then $\lVert\varphi[a]\rVert_D=1$ if and only if
   $v(D)\models\varphi[v\circ a]$.
:::

:::{prf:proof}
(1) The statement about equality is proved by induction on the larger of the ranks of $x$ and $y$.
By definition, $\lVert x\subseteq y\rVert=1$ if and only if for every $s\in\operatorname{dom}(x)$
with $x(s)=1$ there is $t\in\operatorname{dom}(y)$ with $y(t)=1$ and $\lVert s=t\rVert=1$. By the
inductive assumption the last condition is $v(s)=v(t)$. So $\lVert x\subseteq y\rVert=1$ if and only
if $v(x)\subseteq v(y)$. The same holds with $x$ and $y$ exchanged, and the statement about equality
follows by {prf:ref}`prop-boolean-values-rules`(1). Finally, $\lVert x\in y\rVert=1$ if and only if
there is $t\in\operatorname{dom}(y)$ with $y(t)=1$ and $\lVert x=t\rVert=1$, that is, $v(x)=v(t)$,
and this means that $v(x)\in v(y)$.

(2) By {prf:ref}`prop-name-valuation-rules`(1), $v(\check{s})=s=v(x)$. So the statement follows from (1).

(3) follows from (1).

(4) For atomic formulas this is (1), and the cases of $\bot$ and of implications are clear. If
$\varphi$ is $\forall x\,\psi$, then $\lVert\varphi[a]\rVert_D=1$ if and only if
$\lVert\psi[a(x/d)]\rVert_D=1$ for every $d\in D$. By the inductive assumption this holds if and
only if $v(D)\models\psi[(v\circ a)(x/v(d))]$ for every $d\in D$, that is,
$v(D)\models\varphi[v\circ a]$.
:::

For $B=\{0,1\}$ every set $s$ is the valuation of a name, namely of $\check{s}$. So the two-valued
names, with names of equal valuation identified, are the sets, and the class $V^B$ for an arbitrary
complete Boolean algebra $B$ is a generalisation of the class of all sets. The pre-sets of
{prf:ref}`def-pre-set`, with the extensional equivalence, are a similar description of sets.

% history

The construction of a two-valued structure from the values in a complete Boolean algebra and an
ultrafilter is in Vopěnka's paper of 1967. It begins with the remark that the parameters of the
models of set theory constructed in Vopěnka's earlier papers can be reduced to two, a complete
Boolean algebra and an ultrafilter on it (p. 145 of {cite}`Vopenka1967`). The paper proves the
theorem that a formula holds in the quotient if and only if its value belongs to the ultrafilter,
for every class with values in $B$ that is closed under disjoint mixtures and in which $x\in z$ and
$x=y$ imply $y\in z$ with the value $1$; its proof contains the maximum principle (Section 2,
Definition 3, Definition 4, and Metatheorem 1, p. 150 of {cite}`Vopenka1967`). It also defines the
valuation of a name at an ultrafilter that the paper calls free, and that is now called generic
(Section 8, Definition 3, p. 166, and Section 9, Definition 1, p. 168 of {cite}`Vopenka1967`), and
states that over the algebra $\{0,1\}$ the names are the canonical names of the sets, because there
the weights of a name are not allowed to be $0$ (Section 4, p. 157 of {cite}`Vopenka1967`). Scott's
paper of the same year names Vopěnka for the passage to ordinary models by a homomorphism from the
Boolean algebra to $\{0,1\}$, and says that an arbitrary homomorphism gives models that are not
well-founded (p. 110 of {cite}`Scott1967BooleanValued`).

The theorem is the analogue of Łoś's theorem on ultraproducts ({prf:ref}`thm-los`); the History of
Page [](#sec-ultraproducts-compactness) treats the origin of that theorem. The word *full*,
and the remark that a sentence whose value is not $0$ is consistent, are taken from Jech (p. 208 of
{cite}`Jech2003`). Kunen mentions the quotients $V^B/G$ by an ultrafilter that need not be generic,
and says that they are almost never well-founded (p. 235 of {cite}`Kunen1980`). Hamkins and Seabold
emphasise that the ultrafilter need not be generic (Section 2, p. 6 of {cite}`HamkinsSeabold2012`),
and they study the elementary embedding of the universe of sets into a part of the quotient, the
Boolean ultrapower (Section 3, Definition 14 and Theorem 15, p. 7 of {cite}`HamkinsSeabold2012`).
The restriction to a full set $D$, for which all definitions take place inside set theory, follows
the formalisation in Tau Ceti.

% formalisation-note

Apart from the exceptions named below, the propositions and theorems on this page are formalised in
Tau Ceti by the Tau Ceti contributors, in the files `FilterQuotient.lean`, `Check.lean`, `Map.lean`,
and `TwoValued.lean` of the folder `TauCeti/SetTheory/Forcing/BName`. Filters are there the filters
of preordered sets in Mathlib (`Mathlib/Order/PFilter.lean`, by Mathieu Guay-Paquet), and the
algebra $\{0,1\}$ is the type of propositions. {prf:ref}`prop-names-modulo-filter`(2), the statement
on the sets $V^B_{\alpha+1}$ in {prf:ref}`thm-fullness-names`(1), and the statement on inclusion in
{prf:ref}`thm-two-valued-names`(1) are not stated there. {prf:ref}`cor-models-from-boolean-values`
and {prf:ref}`ex-fullness-needed` are not formalised.
