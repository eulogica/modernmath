(sec-types)=
# Types and type spaces

The complete type of a tuple in a structure is the set of all formulas that the tuple
satisfies. It is everything that first-order logic can say about the tuple. The complete
types of a theory $T$ are the sets of formulas that arise in this way in the nonempty
models of $T$, and they form a compact space whose topology reflects the formulas. This page
defines complete types ({prf:ref}`def-complete-type`) and the types of tuples
({prf:ref}`prop-type-of-tuple`), relates them to maximal theories in a language
with additional constants ({prf:ref}`prop-types-as-maximal-theories`), and gives
the rules for membership of formulas ({prf:ref}`prop-complete-type-membership`).
Types can be constructed by compactness ({prf:ref}`thm-types-realised`), all complete
types of a complete theory are realised in one model
({prf:ref}`cor-all-types-realised`), and the types over a set of parameters are
realised in an elementary extension
({prf:ref}`cor-types-realised-elementary-extension` and
{prf:ref}`ex-types-natural-numbers`). The second part is on the type space
({prf:ref}`def-type-space`) and the subsets of it that are given by formulas
({prf:ref}`prop-type-sets` and {prf:ref}`prop-type-space-basis`). The space is compact,
totally separated, and a Baire space ({prf:ref}`thm-type-space-compact`), and its closed
and clopen subsets are described by sets of formulas and by single formulas
({prf:ref}`prop-clopen-sets-type-space`). The last part treats isolated types
({prf:ref}`def-isolated-type` and {prf:ref}`prop-isolated-types`) and deduces
the omitting types theorem from the Baire property
({prf:ref}`thm-omitting-types` and {prf:ref}`rem-omitting-types`).

Throughout, $L$ is a first-order language, $T$ is an $L$-theory, and $I$ is a set, with a
family $(x_i)_{i\in I}$ of distinct variables. A *formula in the variables
$(x_i)_{i\in I}$* is an $L$-formula whose free variables are among the $x_i$. The set $I$
may be infinite, but a formula contains only finitely many variables. For an $L$-structure
$M$ and $b=(b_i)_{i\in I}\in M^I$, $M\models\varphi[b]$ means that $\varphi$ holds in $M$
under the assignment $x_i\mapsto b_i$. For $n\in\mathbb{N}$ the family of the variables
$x_1,\dots,x_n$ belongs to the set $I=\{1,\dots,n\}$. Let $(c_i)_{i\in I}$ be distinct
constants that are not in $L$, and let $L(c)$ be $L$ with these constants added. For a
formula $\varphi$ in the variables $(x_i)_{i\in I}$, $\varphi(c)$ is the $L(c)$-sentence
obtained by substituting $c_i$ for $x_i$, and $\Phi(c)=\{\varphi(c):\varphi\in\Phi\}$ for a
set $\Phi$ of such formulas. The nonempty models of $T\cup\Phi(c)$ are the expansions
$(M,b)$, in which $c_i$ is interpreted by $b_i$, of the nonempty models $M$ of $T$ by the
families $b\in M^I$ with $M\models\varphi[b]$ for all $\varphi\in\Phi$
({prf:ref}`prop-satisfaction-expansion`).

(sec-complete-types)=
## Complete types and their realisation

:::{prf:definition} Complete type
:label: def-complete-type

Let $M$ be an $L$-structure and $\Phi$ a set of formulas in the variables
$(x_i)_{i\in I}$. A family $b\in M^I$ *realises* $\Phi$ if $M\models\varphi[b]$ for
all $\varphi\in\Phi$. The structure $M$ *realises* $\Phi$ if some $b\in M^I$ does, and
otherwise it *omits* $\Phi$.

A *complete type* of $T$ in the variables $(x_i)_{i\in I}$ is a set $p$ of formulas in
these variables such that some nonempty model of $T$ realises $p$, and such that
$\varphi\in p$ or $\neg\varphi\in p$ for every formula $\varphi$ in the variables
$(x_i)_{i\in I}$. For $I=\{1,\dots,n\}$ it is called a *complete $n$-type* of $T$.

Let $M$ be a nonempty $L$-structure and $A\subseteq M$. The *complete types over $A$*
are the complete types of the $L(A)$-theory $\mathrm{Th}(M_A)$, where $M_A$ is $M$ with the
elements of $A$ as constants ({prf:ref}`def-language-expansion`).
:::

:::{prf:proposition} Type of a tuple
:label: prop-type-of-tuple

Let $T$ be an $L$-theory, $(x_i)_{i\in I}$ a family of distinct variables, $M$ a nonempty
model of $T$, and $b\in M^I$. Let
$$
\mathrm{tp}^M(b)=\{\varphi:\varphi\text{ is a formula in the variables }(x_i)_{i\in I}
\text{ and }M\models\varphi[b]\}.
$$

1. The set $\mathrm{tp}^M(b)$ is a complete type of $T$, the *type* of $b$ in $M$.
1. A complete type $p$ of $T$ in the variables $(x_i)_{i\in I}$ is realised by $b$ if
   and only if $p=\mathrm{tp}^M(b)$.
:::

:::{prf:proof}
(1) The family $b$ realises $\mathrm{tp}^M(b)$, and for every $\varphi$ one of $\varphi$ and
$\neg\varphi$ holds in $M$ under $b$.

(2) If $b$ realises $p$, then $p\subseteq\mathrm{tp}^M(b)$. Let
$\varphi\in\mathrm{tp}^M(b)$. Then $M\not\models\neg\varphi[b]$, so $\neg\varphi\notin p$,
and $\varphi\in p$ since $p$ is complete. The converse holds by definition.
:::

:::{prf:proposition} Types as maximal theories
:label: prop-types-as-maximal-theories

Let $T$ be an $L$-theory and $(x_i)_{i\in I}$ a family of distinct variables.
For a maximal $L(c)$-theory $\Sigma$ that contains $T$, let $p_\Sigma$ be the set of the
formulas $\varphi$ in the variables $(x_i)_{i\in I}$ with $\varphi(c)\in\Sigma$. The map
$\Sigma\mapsto p_\Sigma$ is a bijection from the set of the maximal $L(c)$-theories that
contain $T$ to the set of the complete types of $T$ in the variables $(x_i)_{i\in I}$.
:::

:::{prf:proof}
Let $\Sigma$ be a maximal $L(c)$-theory that contains $T$. It has a nonempty model $(M,b)$,
where $M$ is a model of $T$ and $b\in M^I$, and $\Sigma=\mathrm{Th}((M,b))$ by
{prf:ref}`prop-maximal-theories`(3). For a formula $\varphi$ in the variables
$(x_i)_{i\in I}$, $\varphi(c)\in\Sigma$ if and only if $M\models\varphi[b]$, by
{prf:ref}`prop-satisfaction-expansion`(3). So $p_\Sigma=\mathrm{tp}^M(b)$ is a
complete type of $T$. Conversely, let $p$ be a complete type of $T$. It is realised by a
family $b$ in a nonempty model $M$ of $T$, and $p=\mathrm{tp}^M(b)$ by
{prf:ref}`prop-type-of-tuple`(2). The theory $\Sigma=\mathrm{Th}((M,b))$ is maximal
by {prf:ref}`prop-maximal-theories`(1) and contains $T$, and $p_\Sigma=p$ as before.
So the map is surjective.

Let $\Sigma$ and $\Sigma'$ be maximal $L(c)$-theories that contain $T$, with
$p_\Sigma=p_{\Sigma'}$, and let $\sigma\in\Sigma$. Rename the bound variables of $\sigma$ so
that they are different from the finitely many $x_i$ for which $c_i$ occurs in
$\sigma$, and then replace each such constant $c_i$ by $x_i$. The
formula $\varphi$ obtained is an $L$-formula in the variables $(x_i)_{i\in I}$, and
$\varphi(c)$ arises from $\sigma$ by renaming bound variables. So $\varphi(c)$ and $\sigma$
have the same models, by {prf:ref}`lem-renaming-bound-variables`(1), and a maximal theory
contains one of them if and only if it contains the other, by
{prf:ref}`prop-maximal-theories`(2). Hence $\varphi\in p_\Sigma=p_{\Sigma'}$ and
$\sigma\in\Sigma'$. By symmetry $\Sigma=\Sigma'$.
:::

:::{prf:proposition} Membership of formulas
:label: prop-complete-type-membership

Let $T$ be an $L$-theory, $(x_i)_{i\in I}$ a family of distinct variables, $p$ a complete
type of $T$ in these variables, and let $\varphi$ and $\psi$ be formulas in the same
variables.

1. Exactly one of $\varphi$ and $\neg\varphi$ belongs to $p$.
1. If $T\models\varphi$, then $\varphi\in p$. More generally, if
   $\varphi_1,\dots,\varphi_n\in p$ and
   $T\models(\varphi_1\wedge\dots\wedge\varphi_n)\to\varphi$, then $\varphi\in p$.
1. $\varphi\wedge\psi\in p$ if and only if $\varphi\in p$ and $\psi\in p$;
   $\varphi\vee\psi\in p$ if and only if $\varphi\in p$ or $\psi\in p$; and
   $\varphi\to\psi\in p$ if and only if $\varphi\notin p$ or $\psi\in p$. The conjunction of
   finitely many formulas belongs to $p$ if and only if all of them do.
:::

:::{prf:proof}
Let $b$ realise $p$ in a nonempty model $M$ of $T$. By
{prf:ref}`prop-type-of-tuple`(2), a formula in the variables $(x_i)_{i\in I}$ belongs
to $p$ if and only if it holds in $M$ under the assignment $x_i\mapsto b_i$. So (1) and (3)
are the rules of {prf:ref}`prop-satisfaction-basic`(2) for satisfaction. In (2), the
formulas $(\varphi_1\wedge\dots\wedge\varphi_n)\to\varphi$ and
$\varphi_1,\dots,\varphi_n$ hold in $M$ under this assignment, and therefore $\varphi$ does.
:::

:::{prf:theorem} Existence and realisation of types
:label: thm-types-realised

Let $T$ be an $L$-theory and $(x_i)_{i\in I}$ a family of distinct variables.

1. Every complete type of $T$ in the variables $(x_i)_{i\in I}$ is realised in some
   nonempty model of $T$, that is, it is the type of a family of elements of such a model.
1. Let $\Phi$ be a set of formulas in the variables $(x_i)_{i\in I}$ such that every finite
   subset of $\Phi$ is realised in some nonempty model of $T$. There is a complete type of $T$
   that contains $\Phi$, and so $\Phi$ is realised in a nonempty model of $T$.
:::

:::{prf:proof}
(1) A complete type is realised by definition, and it is the type of the family that realises
it, by {prf:ref}`prop-type-of-tuple`(2).

(2) A finite subset of the $L(c)$-theory $T\cup\Phi(c)$ is contained in $T\cup\Phi_0(c)$ for a
finite subset $\Phi_0$ of $\Phi$. By assumption there are a nonempty model $M$ of $T$ and
$b\in M^I$ that realises $\Phi_0$, and $(M,b)$ is a model of $T\cup\Phi_0(c)$. So
$T\cup\Phi(c)$ is finitely satisfiable, and by {prf:ref}`thm-compactness-first-order` it has
a nonempty model $(N,b')$. Then $N$ is a nonempty model of $T$ and $b'$ realises $\Phi$ in
$N$, and $\mathrm{tp}^N(b')$ is a complete type of $T$ that contains $\Phi$, by
{prf:ref}`prop-type-of-tuple`(1).
:::

:::{prf:corollary}
:label: cor-all-types-realised

Let $T$ be a complete $L$-theory and $(x_i)_{i\in I}$ a family of distinct variables.
There is a nonempty model of $T$ in which every complete type of $T$ in
the variables $(x_i)_{i\in I}$ is realised.
:::

:::{prf:proof}
Let $S$ be the set of the complete types of $T$ in the variables $(x_i)_{i\in I}$. Let
$c^p_i$, for $p\in S$ and $i\in I$, be distinct constants that are not in $L$. For $p\in S$ let
$p(c^p)$ be the set of the sentences $\varphi(c^p)$, $\varphi\in p$, obtained by substituting
$c^p_i$ for $x_i$. We show that
$$
\Sigma=T\cup\bigcup_{p\in S}p(c^p)
$$
is finitely satisfiable. Let $\Delta$ be a finite subset of $\Sigma$ and let $M$ be a nonempty
model of $T$. For $\sigma\in\Delta\setminus T$ choose $p_\sigma\in S$ and a formula
$\varphi_\sigma\in p_\sigma$ from which $\sigma$ arises by substituting $c^{p_\sigma}_i$ for
$x_i$. Let $p_1,\dots,p_m$ be the distinct types among the $p_\sigma$, and let $\varphi_k$ be
the conjunction of the $\varphi_\sigma$ with $p_\sigma=p_k$, for $1\leq k\leq m$. By
{prf:ref}`prop-complete-type-membership`(3), $\varphi_k\in p_k$, so $\varphi_k$
is realised in a nonempty model of $T$. Let $\theta_k$ be the sentence obtained by placing
$\exists x_i$ in front of $\varphi_k$ for all variables $x_i$ that are free in $\varphi_k$.
The sentence $\neg\theta_k$ fails in a nonempty model of $T$, so $T\models\theta_k$, as $T$ is
complete, and hence $M\models\theta_k$. So there is $b^k\in M^I$ with
$M\models\varphi_k[b^k]$, where the coordinates that do not matter are arbitrary elements of
the nonempty set $M$. Interpret $c^{p_k}_i$ by $b^k_i$ for $1\leq k\leq m$ and $i\in I$, and
all other new constants by any element of $M$. This expansion of $M$ is a model of $\Delta$.

By {prf:ref}`thm-compactness-first-order`, $\Sigma$ has a nonempty model. Its reduct to $L$
is a nonempty model of $T$, and $p$ is realised in it by the interpretations of the constants
$(c^p_i)_{i\in I}$, for every $p\in S$.
:::

:::{prf:corollary} Types over a set of parameters
:label: cor-types-realised-elementary-extension

Let $M$ be a nonempty $L$-structure, $A\subseteq M$, and $(x_i)_{i\in I}$ a family of distinct
variables.

1. If $h\colon M\to N$ is an elementary embedding, then $h$ is an elementary embedding of
   $L(A)$-structures from $M_A$ to $(N,h|_A)$, the two $L(A)$-structures have the same
   complete theory, and $\mathrm{tp}^{M_A}(b)=\mathrm{tp}^{(N,h|_A)}(h(b))$ for $b\in M^I$,
   where $h(b)=(h(b_i))_{i\in I}$. So the complete types over $A$ are the complete types of
   $\mathrm{Th}((N,h|_A))$.
1. There are an $L$-structure $N$ and an elementary embedding $h\colon M\to N$ such that
   every complete type over $A$ in the variables $(x_i)_{i\in I}$ is realised in
   $(N,h|_A)$.

:::

:::{prf:proof}
(1) Let $\varphi(x_1,\dots,x_n,y_1,\dots,y_m)$ be an $L$-formula, $\bar a\in A^n$, and
$\bar b\in M^m$. By {prf:ref}`prop-satisfaction-expansion`(3), the $L(A)$-formula
$\varphi(\bar a,\bar y)$ is satisfied by $\bar b$ in $M_A$ if and only if
$M\models\varphi[\bar a,\bar b]$, and it is satisfied by $h(\bar b)$ in $(N,h|_A)$ if and only
if $N\models\varphi[h(\bar a),h(\bar b)]$. These conditions are equivalent, since $h$ is
elementary. Every $L(A)$-formula is of the form $\varphi(\bar a,\bar y)$, by
{prf:ref}`prop-satisfaction-expansion`(4). This proves all the claims; the case $m=0$
gives the equality of the theories.

(2) Let $T'=\mathrm{Th}(M_M)$, a complete $L(M)$-theory that contains $\mathrm{Th}(M_A)$. Let
$p$ be a complete type over $A$. A finite subset of $p$ is realised in $M_A$: let $\varphi$ be
the conjunction of its members and let $\theta$ be the sentence obtained by placing
$\exists x_i$ in front of $\varphi$ for all $x_i$ that are free in $\varphi$. As $\varphi$ is
realised in a model of $\mathrm{Th}(M_A)$, the sentence $\neg\theta$ does not belong to
$\mathrm{Th}(M_A)$, so $M_A\models\theta$. Hence every finite subset of $p$ is realised in
$M_M$, which is a nonempty model of $T'$, and by {prf:ref}`thm-types-realised`(2) there is
a complete type $q_p$ of $T'$ with $p\subseteq q_p$. By
{prf:ref}`cor-all-types-realised` there is a nonempty model $N'$ of $T'$ in which all
the types $q_p$ are realised. Let $N$ be the reduct of $N'$ to $L$ and let $h(m)$ be the
interpretation in $N'$ of the constant $m$, for $m\in M$; so $N'=(N,h)$. For an $L$-formula
$\varphi(x_1,\dots,x_n)$ and $\bar m\in M^n$, if $M\models\varphi[\bar m]$, then
$\varphi(\bar m)\in T'$, so $N'\models\varphi(\bar m)$ and $N\models\varphi[h(\bar m)]$, by
{prf:ref}`prop-satisfaction-expansion`(3). The same holds for $\neg\varphi$. So $h$ is
an elementary embedding. A family that realises $q_p$ in $N'$ realises $p$ in $(N,h|_A)$,
which is a reduct of $N'$.
:::

:::{prf:example}
:label: ex-types-natural-numbers

Let $T=\mathrm{Th}(\mathbb{N})$ be the theory of $\mathbb{N}$ in the language of
{prf:ref}`ex-nonstandard-arithmetic`, with the terms $\underline{n}$ defined there. Every
finite subset of $\Phi=\{\underline{n}<x_1:n\in\mathbb{N}\}$ is realised in $\mathbb{N}$, by a
number that is large enough. By {prf:ref}`thm-types-realised`(2) some complete $1$-type
$p$ of $T$ contains $\Phi$. No element of $\mathbb{N}$ is greater than all natural numbers, so
$\mathbb{N}$ omits $\Phi$ and $p$. The types of the elements $n$ of $\mathbb{N}$ contain the
formulas $x_1=\underline{n}$, and they are different from each other and from $p$.
:::

(sec-type-space-topology)=
## The topology of the type space

:::{prf:definition} Type space
:label: def-type-space

The set of the complete types of $T$ in the variables $(x_i)_{i\in I}$ is denoted by
$S_I(T)$, and by $S_n(T)$ for $I=\{1,\dots,n\}$. For a formula $\varphi$ in the variables
$(x_i)_{i\in I}$ let
$$
[\varphi]=\{p\in S_I(T):\varphi\in p\}.
$$
The *type space* of $T$ in these variables is the set $S_I(T)$ with the topology generated
by the sets $[\varphi]$, that is, the coarsest topology in which they are open. For a nonempty
$L$-structure $M$ and $A\subseteq M$, the space $S_I(\mathrm{Th}(M_A))$ of the complete types
over $A$ is also written $S_I(A)$.
:::

:::{prf:proposition} Sets of types
:label: prop-type-sets

Let $T$ be an $L$-theory, let $(x_i)_{i\in I}$ be a family of distinct variables, and let
$\varphi$ and $\psi$ be formulas and $\Phi$ a set of formulas in these variables.

1. $[\varphi\wedge\psi]=[\varphi]\cap[\psi]$,
   $[\neg\varphi]=S_I(T)\setminus[\varphi]$, and $[\top]=S_I(T)$. If $\varphi\in T$, then
   $[\varphi]=S_I(T)$.
1. The set $\{p\in S_I(T):\Phi\subseteq p\}$ is empty if and only if the $L(c)$-theory
   $T\cup\Phi(c)$ is not satisfiable, that is, if and only if no nonempty model of $T$ realises
   $\Phi$.
1. The set $\{p\in S_I(T):\Phi\subseteq p\}$ is equal to $S_I(T)$ if and only if
   $T\models\varphi$ for all $\varphi\in\Phi$. In particular $[\varphi]=S_I(T)$ if and only if
   $T\models\varphi$.
1. If $(\Phi_k)_{k\in K}$ is a family of sets of formulas in the variables
   $(x_i)_{i\in I}$, the intersection of the sets $\{p\in S_I(T):\Phi_k\subseteq p\}$ is
   $\{p\in S_I(T):\bigcup_{k\in K}\Phi_k\subseteq p\}$.
1. $S_I(T)$ is nonempty if and only if $T$ is satisfiable.
:::

:::{prf:proof}
(1) These are cases of {prf:ref}`prop-complete-type-membership`.

(2) If $\Phi\subseteq p$ for some $p\in S_I(T)$, then a family that realises $p$ in a nonempty
model of $T$ realises $\Phi$. Conversely, if $b$ realises $\Phi$ in a nonempty model $M$ of
$T$, then $\Phi\subseteq\mathrm{tp}^M(b)\in S_I(T)$. The nonempty models of $T\cup\Phi(c)$ are
the expansions $(M,b)$ where $M$ is a nonempty model of $T$ and $b$ realises $\Phi$ in $M$, by
{prf:ref}`prop-satisfaction-expansion`.

(3) If $T\models\varphi$ for all $\varphi\in\Phi$, then $\Phi\subseteq p$ for all $p$ by
{prf:ref}`prop-complete-type-membership`(2). If $T\models\varphi$ is false for some
$\varphi\in\Phi$, there are a nonempty model $M$ of $T$ and an assignment under which
$\varphi$ fails in $M$. The restriction of the assignment to the free variables of
$\varphi$ extends to a family $b\in M^I$, as $M$ is nonempty. So
$M\not\models\varphi[b]$, by {prf:ref}`prop-satisfaction-basic`(1), and
$\varphi\notin\mathrm{tp}^M(b)$.

(4) A set $p$ contains the union of the $\Phi_k$ if and only if it contains every $\Phi_k$.

(5) This is (2) for $\Phi=\emptyset$, since $T$ is satisfiable as an $L(c)$-theory if and only
if it is satisfiable as an $L$-theory, by {prf:ref}`prop-satisfaction-expansion`(2).
:::

:::{prf:proposition} Basis of the type space
:label: prop-type-space-basis

Let $T$ be an $L$-theory and $(x_i)_{i\in I}$ a family of distinct variables.
The sets $[\varphi]$, where $\varphi$ is a formula in these variables, form a
basis of the topology of $S_I(T)$, and each of them is open and closed.
:::

:::{prf:proof}
By {prf:ref}`prop-type-sets`(1), the set of the sets $[\varphi]$ is closed under finite
intersections and contains $S_I(T)$, so it is a basis of the topology that it generates. Each
$[\varphi]$ is open by definition, and closed since its complement is $[\neg\varphi]$.
:::

:::{prf:theorem} Compactness of the type space
:label: thm-type-space-compact

Let $T$ be an $L$-theory and $I$ a set. The space $S_I(T)$ is compact. Any two distinct
points $p$ and $q$ of it are separated by a set that is open and closed, contains $p$,
and does not contain $q$; in particular $S_I(T)$ is a Hausdorff space. The space
$S_I(T)$ is a Baire space.
:::

:::{prf:proof}
If $p\neq q$, then some formula $\varphi$ belongs to exactly one of them. If $\varphi\in p$,
then $[\varphi]$ contains $p$ and not $q$; otherwise $\neg\varphi\in p$ and $\varphi\in q$, so
$[\neg\varphi]$ contains $p$ and not $q$. Both sets are open and closed by
{prf:ref}`prop-type-space-basis`.

Let an open cover of $S_I(T)$ be given. By {prf:ref}`prop-type-space-basis` every point
lies in a set $[\varphi]$ that is contained in a member of the cover. Let $\Psi$ be the set of
the formulas $\varphi$ such that $[\varphi]$ is contained in a member of the cover, so that the
sets $[\varphi]$, $\varphi\in\Psi$, cover $S_I(T)$, and let
$\Phi=\{\neg\varphi:\varphi\in\Psi\}$. By {prf:ref}`prop-type-sets`(1) no element of
$S_I(T)$ contains $\Phi$. By {prf:ref}`thm-types-realised`(2) there is a finite subset of
$\Phi$ that is realised in no nonempty model of $T$, say
$\{\neg\varphi_1,\dots,\neg\varphi_n\}$ with $\varphi_1,\dots,\varphi_n\in\Psi$. By
{prf:ref}`prop-type-sets`(2) no element of $S_I(T)$ contains this subset, that is,
$S_I(T)=[\varphi_1]\cup\dots\cup[\varphi_n]$. Hence finitely many members of the cover cover
$S_I(T)$.

A compact Hausdorff space is a Baire space by {prf:ref}`thm-baire-locally-compact`.
:::

:::{prf:proposition} Closed and clopen sets of types
:label: prop-clopen-sets-type-space

Let $T$ be an $L$-theory, let $(x_i)_{i\in I}$ be a family of distinct variables, and let
$\varphi$ and $\psi$ be formulas in these variables.

1. $[\varphi]\subseteq[\psi]$ if and only if $T\models\varphi\to\psi$, and
   $[\varphi]=[\psi]$ if and only if $\varphi$ and $\psi$ are equivalent modulo $T$.
1. The closed subsets of $S_I(T)$ are the sets $\{p:\Phi\subseteq p\}$, where $\Phi$ is a
   set of formulas in the variables $(x_i)_{i\in I}$.
1. The subsets of $S_I(T)$ that are open and closed are the sets $[\varphi]$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-complete-type-membership`(3) a type contains $\varphi\to\psi$ if
and only if it is not in $[\varphi]$ or is in $[\psi]$. So $[\varphi]\subseteq[\psi]$ if and
only if $[\varphi\to\psi]=S_I(T)$, which by {prf:ref}`prop-type-sets`(3) means that
$T\models\varphi\to\psi$. The second claim follows by
{prf:ref}`prop-equivalence-modulo-theory`(1).

(2) The set $\{p:\Phi\subseteq p\}$ is the intersection of the closed sets $[\varphi]$,
$\varphi\in\Phi$. Conversely, let $C$ be closed. Its complement is a union of sets
$[\varphi]$, so $C$ is the intersection of their complements $[\neg\varphi]$, and it is the set
of the types that contain all these formulas $\neg\varphi$.

(3) The sets $[\varphi]$ are open and closed by {prf:ref}`prop-type-space-basis`. Let
$C$ be open and closed. As $C$ is open, it is a union of sets $[\varphi]$; as a closed subset
of a compact space it is compact, by {prf:ref}`thm-type-space-compact`. So
$C=[\varphi_1]\cup\dots\cup[\varphi_n]$ for some formulas, and
$C=[\varphi_1\vee\dots\vee\varphi_n]$ by {prf:ref}`prop-complete-type-membership`(3).
:::

:::{prf:remark}
:label: rem-type-space-stone

By {prf:ref}`prop-clopen-sets-type-space`(1) and (3) the formulas in the variables
$(x_i)_{i\in I}$ up to equivalence modulo $T$ form a Boolean algebra that is isomorphic to the
algebra of the open and closed subsets of $S_I(T)$, and $S_I(T)$ is the Stone space of this
algebra. See also
{prf:ref}`rem-stone-duality`.
:::

(sec-isolated-omitting-types)=
## Isolated types and omitting types

:::{prf:definition} Isolated type
:label: def-isolated-type

Let $n\in\mathbb{N}$, and let $\Phi$ be a set of formulas in the variables $x_1,\dots,x_n$. A
formula $\theta$ in these variables *isolates* $\Phi$ over $T$ if the theory
$T\cup\{\exists x_1\dots\exists x_n\,\theta\}$ is satisfiable and $T\models\theta\to\varphi$
for every $\varphi\in\Phi$. The set $\Phi$ is *isolated* over $T$ if some formula
isolates it. Elsewhere the formula
$\theta$ is called a support of $\Phi$.
:::

:::{prf:proposition} Isolated types
:label: prop-isolated-types

Let $T$ be an $L$-theory and $n\in\mathbb{N}$.

1. For $p\in S_n(T)$ the following are equivalent: $p$ is isolated over $T$;
   $[\theta]=\{p\}$ for some formula $\theta$ in the variables $x_1,\dots,x_n$; and $p$ is an
   isolated point of the space $S_n(T)$.
1. Let $T$ be complete, and let $\Phi$ be a set of formulas in the variables
   $x_1,\dots,x_n$ that is isolated over $T$. Every nonempty model of $T$ realises $\Phi$.
:::

:::{prf:proof}
(1) Let $\theta$ isolate $p$ over $T$. Some nonempty model of $T$ contains a tuple that
satisfies $\theta$, so $[\theta]$ is nonempty by {prf:ref}`prop-type-sets`(2). Let
$q\in[\theta]$. For $\varphi\in p$ we have $T\models\theta\to\varphi$, so $\varphi\in q$ by
{prf:ref}`prop-complete-type-membership`(2). So $p\subseteq q$, and $p=q$, since
$\varphi\in q\setminus p$ would give $\neg\varphi\in p\subseteq q$. Hence $[\theta]=\{p\}$. If
$[\theta]=\{p\}$ for some $\theta$, then $\{p\}$ is open. Finally, let $\{p\}$ be open. By
{prf:ref}`prop-type-space-basis` there is $\theta$ with $[\theta]=\{p\}$. A tuple that
realises $p$ in a nonempty model of $T$ shows that
$T\cup\{\exists x_1\dots\exists x_n\,\theta\}$ is satisfiable, and for $\varphi\in p$ we have
$[\theta]\subseteq[\varphi]$, so $T\models\theta\to\varphi$ by
{prf:ref}`prop-clopen-sets-type-space`(1). So $\theta$ isolates $p$ over $T$.

(2) Let $\theta$ isolate $\Phi$ over $T$. The sentence $\exists x_1\dots\exists x_n\,\theta$
holds in some nonempty model of $T$, so it is a consequence of the complete theory $T$. If $M$
is a nonempty model of $T$, there is $\bar b\in M^n$ with $M\models\theta[\bar b]$, by
{prf:ref}`prop-satisfaction-basic`(3), and $\bar b$ realises $\Phi$.
:::

:::{prf:theorem} Omitting types
:label: thm-omitting-types

Let $L$ have at most countably many symbols and let $T$ be a satisfiable $L$-theory. For
$k\in\mathbb{N}$ let $\Phi_k$ be a set of formulas in the variables $x_1,\dots,x_{n_k}$, with
$n_k\in\mathbb{N}$, that is not isolated over $T$. There is a nonempty countable model of $T$
that omits all the sets $\Phi_k$.
:::

:::{prf:proof}
Let $(z_i)_{i\in\mathbb{N}}$ be distinct variables, different from the $x_i$, and consider the
space $S=S_{\mathbb{N}}(T)$ of the complete types of $T$ in these variables. It is nonempty by
{prf:ref}`prop-type-sets`(5), and it is a Baire space by
{prf:ref}`thm-type-space-compact`. We define countably many dense open subsets of $S$. Let
$V$ be a countably infinite set of variables that contains all $z_i$ and infinitely many
other variables. By {prf:ref}`thm-number-of-formulas`(3) there are countably many
$L$-formulas with variables in $V$.

Let $\varphi$ be a formula with variables in $V$ and let $v\in V$ be a variable that is
different from all $z_i$, such that the free variables of $\varphi$ are among $v$ and the
$z_i$. Let $\varphi(z_j)$ be the formula obtained by substituting $z_j$ for $v$, and let
$$
H_{\varphi,v}=[\neg\exists v\,\varphi]\cup\bigcup_{j\in\mathbb{N}}[\varphi(z_j)].
$$
This set is open. To see that it is dense, let $[\psi]$ be a nonempty basic open set, and let
$b$ realise in a nonempty model $M$ of $T$ a type that contains $\psi$. If
$M\not\models\exists v\,\varphi[b]$, then $\mathrm{tp}^M(b)\in[\psi]\cap H_{\varphi,v}$.
Otherwise there is $d\in M$ such that $\varphi$ holds in $M$ when $v$ has the value $d$ and
each $z_i$ the value $b_i$. Choose $j$ such that $z_j$ is free neither in $\psi$ nor in
$\varphi$, and let $b'$ be obtained from $b$ by replacing $b_j$ by $d$. Then
$M\models\psi[b']$ and $M\models\varphi(z_j)[b']$, by
{prf:ref}`prop-satisfaction-basic`(1) and
{prf:ref}`lem-renaming-bound-variables`(2), and
$\mathrm{tp}^M(b')\in[\psi]\cap H_{\varphi,v}$.

Let $k\in\mathbb{N}$, $n=n_k$, and $s=(s_1,\dots,s_n)\in\mathbb{N}^n$. For $\theta\in\Phi_k$ let
$\theta(z_s)$ be the formula obtained by substituting $z_{s_l}$ for $x_l$, $1\leq l\leq n$,
and let
$$
O_{k,s}=\bigcup_{\theta\in\Phi_k}[\neg\theta(z_s)].
$$
This set is open. Suppose that it is not dense. There is a formula $\psi$ in the variables
$(z_i)_{i\in\mathbb{N}}$ such that $[\psi]$ is nonempty and disjoint from $O_{k,s}$. Let $m$ be
so large that the free variables of $\psi$ are among $z_0,\dots,z_m$ and
$s_1,\dots,s_n\leq m$. Let $\chi$ be the formula
$$
\exists z_0\dots\exists z_m\,\Bigl(\psi\wedge\bigwedge_{l=1}^n x_l=z_{s_l}\Bigr)
$$
in the variables $x_1,\dots,x_n$. We show that $\chi$ isolates $\Phi_k$ over $T$, which is a
contradiction. As $[\psi]$ is nonempty, there are a nonempty model $M$ of $T$ and
$b\in M^{\mathbb{N}}$ with $M\models\psi[b]$, and the tuple $(b_{s_1},\dots,b_{s_n})$ satisfies
$\chi$ in $M$. Now let $M$ be any nonempty model of $T$ and let $\bar e\in M^n$ satisfy
$\chi$. There are $b_0,\dots,b_m\in M$ that satisfy $\psi$, with $e_l=b_{s_l}$ for all $l$.
Put $b_i=b_0$ for $i>m$. The type $\mathrm{tp}^M(b)$ of $b=(b_i)_{i\in\mathbb{N}}$ is in
$[\psi]$, so it is not in $O_{k,s}$, and it contains $\theta(z_s)$ for all
$\theta\in\Phi_k$. Hence $M\models\theta[\bar e]$ for all $\theta\in\Phi_k$, by
{prf:ref}`lem-renaming-bound-variables`(2). So
$T\models\chi\to\theta$ for all $\theta\in\Phi_k$.

There are countably many sets $H_{\varphi,v}$ and $O_{k,s}$. Since $S$ is a nonempty Baire
space, some $p\in S$ belongs to all of them. Let $b$ realise $p$ in a nonempty model $M$ of
$T$, and let $N=\{b_i:i\in\mathbb{N}\}$, a nonempty countable subset of $M$. Let
$\varphi$ and $v$ be as in the definition of $H_{\varphi,v}$. If there is $d\in M$ such that
$\varphi$ holds in $M$ when $v$ has the value $d$ and each $z_i$ the value $b_i$, then, as
$p\in H_{\varphi,v}$, there is $j$ with $M\models\varphi(z_j)[b]$, and such a $d$ can be found
in $N$, namely $d=b_j$. For the formula $v=f(z_{i_1},\dots,z_{i_r})$, where $f$ is a function
symbol of $L$ of arity $r$, this shows that $f^M(b_{i_1},\dots,b_{i_r})\in N$. So $N$ is a
substructure of $M$. Every $L$-formula with parameters from $N$ and one further free variable
is, after renaming variables, given by such a formula $\varphi$ with values $b_i$ for the
$z_i$. So $N$ is an elementary substructure of $M$ by the Tarski–Vaught test
({prf:ref}`thm-tarski-vaught`(2)), and in particular a model of $T$. Finally, let
$k\in\mathbb{N}$ and let $\bar e\in N^{n_k}$. There is $s\in\mathbb{N}^{n_k}$ with
$e_l=b_{s_l}$ for $1\leq l\leq n_k$. As $p\in O_{k,s}$, there is $\theta\in\Phi_k$ with
$M\models\neg\theta[\bar e]$, and $N\models\neg\theta[\bar e]$, since $N$ is an elementary
substructure. So $\bar e$ does not realise $\Phi_k$ in $N$, and $N$ omits $\Phi_k$.
:::

:::{prf:remark}
:label: rem-omitting-types

By {prf:ref}`prop-isolated-types`(2), for a complete theory $T$ only sets of formulas
that are not isolated can be omitted in a nonempty model of $T$. The proof above applies the Baire
category theorem to a compact Hausdorff space of types.

The theorem fails for uncountable languages: let the symbols of $L$ be the constants of two disjoint sets
$C$ and $D$, where $C$ is uncountable and $D$ is countably infinite, let $T$ be the set of the
sentences $\neg(c=d)$ for distinct $c,d\in C$, and let $\Phi=\{\neg(x_1=d):d\in D\}$. Every
model of $T$ is uncountable, so it realises $\Phi$. But $\Phi$ is not isolated over $T$. For
if $\theta$ is a formula in $x_1$ that is satisfied by an element $a$ of a nonempty model $M$
of $T$, choose $d\in D$ that does not occur in $\theta$, and change the interpretation of $d$
to $a$. The structure obtained is a model of $T$ in which $a$ satisfies $\theta$ and $x_1=d$,
so that $T\models\theta\to\neg(x_1=d)$ is false.
:::

% history

Tarski attached Boolean algebras to theories in the calculus of deductive systems of 1935 and
1936 ({cite}`Tarski1935Systemenkalkuel`; p. 319 of {cite}`Hodges1993`). Mostowski, Tarski's
student, continued this in 1937. The complete extensions of a theory are identified there with
the prime ideals of its Boolean algebra, a topological space is formed from the prime ideals of
any Boolean algebra, and the possible numbers of complete extensions are studied
{cite:p}`Mostowski1937`. These algebras were later named after Lindenbaum (pp. 319–320 of
{cite}`Hodges1993`). In a lecture of 1950 Tarski pointed out that the complete theories in a
language form a topological space, and that the compactness theorem of first-order logic says
exactly that this space is compact ({cite}`Tarski1952`; Appendix of
{cite}`FrayneMorelScott1962`). The spaces of complete theories are the case of no variables in
{prf:ref}`thm-type-space-compact`.

Types in several variables were perhaps first treated systematically by Vaught, in a paper for a
symposium of 1959 on the countable models of complete theories ({cite}`Vaught1961`; p. 320 of
{cite}`Hodges1993`). Morley's paper of 1965 on categoricity in uncountable cardinals
{cite:p}`Morley1965` gave further conditions under which there are many types or many isolated
types, in terms of the rank that is now called Morley rank (p. 320 of {cite}`Hodges1993`).

The omitting types theorem is due to Ehrenfeucht, for complete types of a complete theory, and
was published in Vaught's paper ({cite}`Vaught1961`; p. 358 of {cite}`Hodges1993`). The Baire
category theorem had been used for a similar purpose in 1950, when Rasiowa and Sikorski derived
from it the completeness theorem for a countable first-order language
({cite}`RasiowaSikorski1950`; p. 358 of {cite}`Hodges1993`). Hodges remarks that the omitting
types theorem is itself an application of the Baire theorem for compact Hausdorff spaces (p. 358
of {cite}`Hodges1993`). The proof given here is of this kind and follows an exercise of Tent and
Ziegler (Exercise 4.2.3 of {cite}`TentZiegler2012`).

The general part follows the fourth chapters of Marker {cite:p}`Marker2002` and of Tent and
Ziegler {cite:p}`TentZiegler2012`. Marker starts from types over a set of parameters in a
structure (Definitions 4.1.1 and 4.1.2 of {cite}`Marker2002`), and Tent and Ziegler from types
of a theory (Section 4.2 of {cite}`TentZiegler2012`); both use finitely many variables. The
realisation of all types in one model is stated by Tent and Ziegler for one variable (Corollary
2.2.9 of {cite}`TentZiegler2012`), and Marker realises a single type with finitely many
variables over a set in an elementary extension (Proposition 4.1.3 of {cite}`Marker2002`). A
formula that isolates a set of formulas is called a support of it by Hodges (p. 333 of
{cite}`Hodges1993`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/ModelTheory/Types.lean` (by Aaron Anderson) and
`Mathlib/ModelTheory/Topology/Types.lean` (by Jonas van der Schaaf and Anish
Rajeev). There a complete type is a maximal theory in the language with the constants
$c_i$. Not in Mathlib are {prf:ref}`prop-types-as-maximal-theories`,
{prf:ref}`cor-all-types-realised`
and {prf:ref}`cor-types-realised-elementary-extension`,
{prf:ref}`prop-clopen-sets-type-space`, and the results on isolated types and on
the omission of types.
