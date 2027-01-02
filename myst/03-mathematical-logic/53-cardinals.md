(sec-cardinals)=
# Cardinals

A cardinal measures the size of a set: two sets have the same cardinality when there is a
bijection between them. As every set can be well-ordered, every set is in bijection with an
ordinal, and the cardinality of a set is the least such ordinal. Cardinals are therefore certain
ordinals, and they are compared as ordinals: a set has an injective function into another if and
only if its cardinality is at most that of the other. The Schröder–Bernstein theorem says that
injective functions in both directions give a bijection. This page proves that theorem without the
axiom of choice ({prf:ref}`thm-schroeder-bernstein`), defines cardinality
({prf:ref}`def-cardinality` and {prf:ref}`prop-cardinality-basic`), shows that the cardinals are
well-ordered ({prf:ref}`thm-cardinal-comparability`), and introduces the sum, the product, and
the power of cardinals, with infinite sums and products ({prf:ref}`def-cardinal-operations` and
{prf:ref}`prop-cardinality-set-operations` and {prf:ref}`prop-cardinal-operations-laws`). It
proves the two classical strict inequalities, Cantor's theorem
({prf:ref}`thm-cantor-cardinality` and {prf:ref}`cor-cardinals-unbounded`) and König's theorem
({prf:ref}`thm-koenig-sum-product`); it defines successor, limit, and strong limit cardinals and
the weak powers $\kappa^{<\lambda}$ ({prf:ref}`def-successor-cardinal`,
{prf:ref}`def-strong-limit-cardinal`, and {prf:ref}`def-weak-cardinal-power` and
{prf:ref}`prop-limit-cardinals` and {prf:ref}`prop-weak-cardinal-power`); and it treats the
finite cardinals, which are the natural numbers ({prf:ref}`prop-finite-cardinals`,
{prf:ref}`def-number-of-elements`, and {prf:ref}`prop-number-of-elements` and
{prf:ref}`prop-extending-finite-injections`), and the countable sets
({prf:ref}`prop-countable-sets`). {prf:ref}`rem-choice-cardinals` says where the axiom of choice
is used.

Ordinals are von Neumann ordinals: $\alpha=\{\beta:\beta<\alpha\}$, and for
ordinals $\alpha\leq\beta$ means $\alpha\subseteq\beta$. The least infinite ordinal
is $\omega$, which is the set $\mathbb{N}$, and $n=\{0,\dots,n-1\}$ for
$n\in\mathbb{N}$. For sets $X$ and $Y$, $\mathcal{P}(X)$ is the set of all subsets
of $X$ and ${}^{X}Y$ is the set of all functions from $X$ to $Y$; the letters
$\kappa,\lambda,\mu,\nu$ stand for cardinals. The supremum of a set $A$ of ordinals
is $\sup A=\bigcup A$, so $\sup\emptyset=0$.

(sec-cardinality-comparison)=
## Comparison of cardinalities

:::{prf:theorem} Schröder–Bernstein theorem
:label: thm-schroeder-bernstein

Let $X$ and $Y$ be sets and let $f\colon X\to Y$ and $g\colon Y\to X$ be injective
functions. There is a bijection $h\colon X\to Y$ such that, for every $x\in X$,
$h(x)=f(x)$ or $x=g(h(x))$. In particular, if $R\subseteq X\times Y$ contains
$(x,f(x))$ for every $x\in X$ and $(g(y),y)$ for every $y\in Y$, then
$(x,h(x))\in R$ for every $x\in X$.
:::

:::{prf:proof}
For $A\subseteq X$ put $\Phi(A)=X\setminus g(Y\setminus f(A))$. If
$A\subseteq B\subseteq X$, then $\Phi(A)\subseteq\Phi(B)$. Let $A$ be the union of
all sets $D\subseteq X$ with $D\subseteq\Phi(D)$. For every such $D$ we have
$D\subseteq\Phi(D)\subseteq\Phi(A)$, so $A\subseteq\Phi(A)$. Hence
$\Phi(A)\subseteq\Phi(\Phi(A))$, so $\Phi(A)$ is one of the sets $D$ and
$\Phi(A)\subseteq A$. Thus $A=\Phi(A)$, that is,
$$
X\setminus A=g(Y\setminus f(A)).
$$
Since $g$ is injective, every $x\in X\setminus A$ is $g(y)$ for exactly one
$y\in Y$, and this $y$ lies in $Y\setminus f(A)$. Define $h(x)=f(x)$ for $x\in A$,
and for $x\in X\setminus A$ let $h(x)$ be the $y$ with $g(y)=x$. Then $h$ maps $A$
bijectively onto $f(A)$, as $f$ is injective, and it maps $X\setminus A$
bijectively onto $Y\setminus f(A)$, as $g$ maps $Y\setminus f(A)$ bijectively onto
$X\setminus A$. So $h$ is a bijection of $X$ onto $Y$, with $h(x)=f(x)$ or
$x=g(h(x))$ for every $x$. In the first case $(x,h(x))=(x,f(x))\in R$, and in the
second $(x,h(x))=(g(h(x)),h(x))\in R$.
:::

:::{prf:definition} Cardinality, cardinal
:label: def-cardinality

Two sets are *equinumerous* if there is a bijection between them. Every set can
be well-ordered ({prf:ref}`thm-well-ordering`) and every well-ordered set is
isomorphic to an ordinal ({prf:ref}`thm-order-type`), so every set is
equinumerous with some ordinal. The *cardinality* $|X|$ of a set $X$ is the
least ordinal equinumerous with $X$. An ordinal $\kappa$ is a *cardinal* if
$|\kappa|=\kappa$, that is, if $\kappa$ is not equinumerous with any
$\alpha<\kappa$. Cardinals are compared as ordinals, by $\leq$ and $<$.

A set is *finite* if it is equinumerous with some $n\in\mathbb{N}$, and
*infinite* otherwise; it is *countable* if it is finite or equinumerous
with $\mathbb{N}$, and *uncountable* otherwise. Elsewhere *countable* sometimes
means equinumerous with $\mathbb{N}$, and the sets called countable here are then
called *at most countable*. A cardinal is finite, infinite, countable, or uncountable if
it is so as a set. The cardinality of $\mathbb{N}$ is $\aleph_0$.
:::

:::{prf:proposition}
:label: prop-cardinality-basic

Let $X$ and $Y$ be sets.

1. The set $X$ is equinumerous with $|X|$, and $|X|$ is a cardinal. The sets $X$
   and $Y$ are equinumerous if and only if $|X|=|Y|$.
1. $|X|\leq|Y|$ if and only if there is an injective function $X\to Y$. If there
   is a surjective function $Y\to X$, then $|X|\leq|Y|$; conversely, if
   $|X|\leq|Y|$ and $X\neq\emptyset$, there is a surjective function $Y\to X$.
1. If $A\subseteq X$, then $|A|\leq|X|$. If $f\colon X\to Y$ is a function and
   $A\subseteq X$, then $|f(A)|\leq|A|$, with equality if $f$ is injective on $A$.
   If $B\subseteq Y$, then $|f^{-1}(B)|\leq|B|$ if $f$ is injective, and
   $|B|\leq|f^{-1}(B)|$ if $B\subseteq f(X)$.
1. A cardinal $\kappa$ satisfies $\kappa\leq|X|$ if and only if $X$ has a subset
   of cardinality $\kappa$.
1. Let $\alpha$ and $\beta$ be ordinals and $\kappa$ a cardinal. Then
   $|\alpha|\leq\alpha$; if $\alpha\leq\beta$, then $|\alpha|\leq|\beta|$; and
   $\kappa\leq|\alpha|$ if and only if $\kappa\leq\alpha$, so $|\alpha|<\kappa$ if and
   only if $\alpha<\kappa$.
:::

:::{prf:proof}
(1) The set $X$ is equinumerous with $|X|$ by definition. If $|X|$ were equinumerous
with some $\alpha<|X|$, so would be $X$, against the choice of $|X|$; so $|X|$ is a
cardinal. If $X$ and $Y$ are equinumerous, they are equinumerous with the same
ordinals, so $|X|=|Y|$; conversely, if $|X|=|Y|$, composing bijections
$X\to|X|=|Y|\to Y$ shows that $X$ and $Y$ are equinumerous.

(2) Put $\kappa=|X|$ and $\lambda=|Y|$. If $\kappa\leq\lambda$, then
$\kappa\subseteq\lambda$, and the composite of bijections $X\to\kappa$ and
$\lambda\to Y$ with the inclusion of $\kappa$ in $\lambda$ is an injective function
$X\to Y$. Conversely, let $X\to Y$ be injective; composing with bijections, we get an
injective function $\kappa\to\lambda$. Suppose that $\lambda<\kappa$. Then
$\lambda\subseteq\kappa$, and the inclusion $\lambda\to\kappa$ is injective, so
$\kappa$ and $\lambda$ are equinumerous by {prf:ref}`thm-schroeder-bernstein`,
although $\lambda<\kappa$ and $\kappa$ is a cardinal. This is a contradiction, so
$\kappa\leq\lambda$.
If $s\colon Y\to X$ is surjective, choose for each $x\in X$ an element
$i(x)\in s^{-1}(\{x\})$; then $i\colon X\to Y$ is injective. Conversely, let
$i\colon X\to Y$ be injective and $x_0\in X$; put $s(y)=x$ if $y=i(x)$, and
$s(y)=x_0$ if $y\notin i(X)$. Then $s\colon Y\to X$ is surjective.

(3) The inclusion of $A$ in $X$ is injective, $f$ maps $A$ onto $f(A)$, and
bijectively so if $f$ is injective on $A$. The function $f$ maps $f^{-1}(B)$ into
$B$, injectively if $f$ is injective, and onto $B$ if $B\subseteq f(X)$. So all the
assertions follow from (1) and (2).

(4) If $A\subseteq X$ has cardinality $\kappa$, then $\kappa\leq|X|$ by (3). If
$\kappa\leq|X|$, then $|\kappa|=\kappa\leq|X|$, so by (2) there is an injective
function $f\colon\kappa\to X$, and $|f(\kappa)|=|\kappa|=\kappa$ by (3).

(5) The ordinal $\alpha$ is equinumerous with itself, so the least ordinal
equinumerous with it satisfies $|\alpha|\leq\alpha$. If $\alpha\leq\beta$, then
$\alpha\subseteq\beta$ and $|\alpha|\leq|\beta|$ by (3). If
$\kappa\leq|\alpha|$, then $\kappa\leq|\alpha|\leq\alpha$; if $\kappa\leq\alpha$,
then $\kappa=|\kappa|\leq|\alpha|$. The last assertion follows, as the ordinals are
linearly ordered.
:::

:::{prf:theorem} Comparability of cardinals
:label: thm-cardinal-comparability

1. For any two sets $X$ and $Y$ there is an injective function $X\to Y$ or an
   injective function $Y\to X$, and exactly one of the relations $|X|<|Y|$,
   $|X|=|Y|$, and $|Y|<|X|$ holds.
1. For every nonempty family $(X_i)_{i\in I}$ of sets there is an $i\in I$ such
   that for every $j\in I$ there is an injective function $X_i\to X_j$. In other
   words, every nonempty set of cardinals has a least element.
1. If $A$ is a set of cardinals, the ordinal $\sup A$ is a cardinal; so it is the
   least cardinal $\kappa$ with $\lambda\leq\kappa$ for every $\lambda\in A$.
:::

:::{prf:proof}
(1) The ordinals are linearly ordered, so exactly one of the three relations holds;
and $|X|\leq|Y|$ or $|Y|\leq|X|$, which gives an injective function by
{prf:ref}`prop-cardinality-basic`(2).

(2) The set $\{|X_i|:i\in I\}$ of ordinals is nonempty, so it has a least element
$|X_i|$ ({prf:ref}`thm-order-type`). For $j\in I$, $|X_i|\leq|X_j|$, and there is
an injective function $X_i\to X_j$ by {prf:ref}`prop-cardinality-basic`(2).

(3) Put $\sigma=\sup A$. If $\sigma$ were not a cardinal, then $|\sigma|<\sigma$ by
{prf:ref}`prop-cardinality-basic`(5), and as $\sigma$ is the least upper bound
of $A$ there would be $\kappa\in A$ with $|\sigma|<\kappa\leq\sigma$. But then
$\kappa\leq|\sigma|$ by {prf:ref}`prop-cardinality-basic`(5), a
contradiction. So $\sigma$ is a cardinal, and it is the least ordinal, hence the
least cardinal, that bounds $A$.
:::

(sec-cardinal-operations)=
## Sums, products, and powers

:::{prf:definition} Sums, products, and powers of cardinals
:label: def-cardinal-operations

Let $\kappa$ and $\lambda$ be cardinals and $(\kappa_i)_{i\in I}$ a family of
cardinals. The *sum*, the *product*, and the *power* of $\kappa$ and
$\lambda$ are
$$
\kappa+\lambda=|(\{0\}\times\kappa)\cup(\{1\}\times\lambda)|,\qquad
\kappa\cdot\lambda=|\kappa\times\lambda|,\qquad
\kappa^{\lambda}=|{}^{\lambda}\kappa|,
$$
and the *sum* and the *product* of the family are

$$
\sum_{i\in I}\kappa_i=|\{(i,\xi):i\in I,\ \xi\in\kappa_i\}|,\qquad
\prod_{i\in I}\kappa_i=|\{f:f\text{ is a function on }I\text{ and }
f(i)\in\kappa_i\text{ for all }i\in I\}|.
$$

For cardinals, the symbols $\kappa+\lambda$, $\kappa\cdot\lambda$, and $\kappa^{\lambda}$ always
denote these operations, and not those of ordinal arithmetic, unless it is said otherwise. The
ordinals $0$, $1$, and $2$ are cardinals, since no two of them are equinumerous.
:::

:::{prf:proposition}
:label: prop-cardinality-set-operations

Let $X$ and $Y$ be sets and $(X_i)_{i\in I}$ a family of sets.

1. $|X\cup Y|+|X\cap Y|=|X|+|Y|$. In particular
   $|X\cup Y|\leq|X|+|Y|$, with equality if $X\cap Y=\emptyset$, and
   $|A|+|X\setminus A|=|X|$ for every $A\subseteq X$.
1. $|X\times Y|=|X|\cdot|Y|$, $|{}^{Y}X|=|X|^{|Y|}$, and
   $|\mathcal{P}(X)|=2^{|X|}$.
1. $|\{(i,x):i\in I,\ x\in X_i\}|=\sum_{i\in I}|X_i|$ and
   $|\prod_{i\in I}X_i|=\prod_{i\in I}|X_i|$, where $\prod_{i\in I}X_i$ is the set of
   functions $f$ on $I$ with $f(i)\in X_i$ for all $i\in I$.
1. $\bigl|\bigcup_{i\in I}X_i\bigr|\leq\sum_{i\in I}|X_i|\leq|I|\cdot
  \sup_{i\in I}|X_i|$, and the first inequality is an equality if the sets $X_i$ are
   pairwise disjoint.
1. If $f\colon X\to Y$ is a function and $\kappa$ is a cardinal with
   $|f^{-1}(\{y\})|\leq\kappa$ for every $y\in Y$, then $|X|\leq|Y|\cdot\kappa$.
:::

:::{prf:proof}
(1) to (3). Bijections $X\to|X|$ and $Y\to|Y|$ induce bijections of
$(\{0\}\times X)\cup(\{1\}\times Y)$ onto
$(\{0\}\times|X|)\cup(\{1\}\times|Y|)$, of $X\times Y$ onto $|X|\times|Y|$, and of
${}^{Y}X$ onto ${}^{|Y|}|X|$. Choosing a bijection $X_i\to|X_i|$ for every $i\in I$,
we get in the same way bijections of $\{(i,x):i\in I,\ x\in X_i\}$ onto
$\{(i,\xi):i\in I,\ \xi\in|X_i|\}$ and of $\prod_{i\in I}X_i$ onto
$\prod_{i\in I}|X_i|$, the set of functions $f$ on $I$ with $f(i)\in|X_i|$ for all
$i$. This proves (3) and the first two equalities of (2), and shows that
$|X|+|Y|=|(\{0\}\times X)\cup(\{1\}\times Y)|$ for all sets $X$ and $Y$. Sending a
subset of $X$ to its characteristic function $X\to2=\{0,1\}$ is a bijection of
$\mathcal{P}(X)$ onto ${}^{X}2$, so $|\mathcal{P}(X)|=2^{|X|}$. For (1), the function

$$
(\{0\}\times(X\cup Y))\cup(\{1\}\times(X\cap Y))\to
(\{0\}\times X)\cup(\{1\}\times Y)
$$

that sends $(0,x)$ to $(0,x)$ if $x\in X$ and to $(1,x)$ if $x\in Y\setminus X$, and
$(1,x)$ to $(1,x)$, is a bijection, since $\{1\}\times Y$ is the disjoint union of
$\{1\}\times(Y\setminus X)$ and $\{1\}\times(X\cap Y)$. The other assertions of (1)
follow, as $\{0\}\times(X\cup Y)$ is a subset of the first set, and equal to it if
$X\cap Y=\emptyset$; the last one is the case of the disjoint sets $A$ and
$X\setminus A$.

(4) The function $(i,x)\mapsto x$ maps $\{(i,x):i\in I,\ x\in X_i\}$ onto
$\bigcup_{i\in I}X_i$, and it is injective if the sets $X_i$ are pairwise disjoint.
So the first inequality and the case of equality follow from (3) and
{prf:ref}`prop-cardinality-basic`. Put $\sigma=\sup_{i\in I}|X_i|$, a cardinal
by {prf:ref}`thm-cardinal-comparability`(3). As $|X_i|\subseteq\sigma$ for every
$i$, the set $\{(i,\xi):i\in I,\ \xi\in|X_i|\}$ is contained in $I\times\sigma$,
whose cardinality is $|I|\cdot\sigma$ by (2).

(5) The set $X$ is the union of the pairwise disjoint sets $f^{-1}(\{y\})$, for
$y\in Y$. With $\sigma=\sup_{y\in Y}|f^{-1}(\{y\})|\leq\kappa$, (4) gives
$|X|\leq|Y|\cdot\sigma=|Y\times\sigma|\leq|Y\times\kappa|=|Y|\cdot\kappa$.
:::

:::{prf:proposition}
:label: prop-cardinal-operations-laws

Let $\kappa,\lambda,\mu,\kappa',\lambda'$ be cardinals and $(\kappa_i)_{i\in I}$,
$(\lambda_i)_{i\in I}$ families of cardinals.

1. Addition and multiplication of cardinals are commutative and associative,
   $\kappa\cdot(\lambda+\mu)=\kappa\cdot\lambda+\kappa\cdot\mu$,
   $\kappa+0=\kappa$, $\kappa\cdot1=\kappa$, and $\kappa\cdot0=0$; and
   $\kappa\cdot\lambda=0$ if and only if $\kappa=0$ or $\lambda=0$.
1. $\kappa^{\lambda+\mu}=\kappa^{\lambda}\cdot\kappa^{\mu}$,
   $(\kappa\cdot\lambda)^{\mu}=\kappa^{\mu}\cdot\lambda^{\mu}$, and
   $(\kappa^{\lambda})^{\mu}=\kappa^{\lambda\cdot\mu}$; moreover $\kappa^{0}=1$,
   $\kappa^{1}=\kappa$, $1^{\kappa}=1$, and $0^{\kappa}=0$ if $\kappa\neq0$.
1. If $\kappa\leq\kappa'$ and $\lambda\leq\lambda'$, then
   $\kappa+\lambda\leq\kappa'+\lambda'$,
   $\kappa\cdot\lambda\leq\kappa'\cdot\lambda'$, and
   $\kappa^{\lambda}\leq\kappa'^{\lambda}$; if also $\kappa\neq0$, then
   $\kappa^{\lambda}\leq\kappa^{\lambda'}$. Moreover $\kappa\leq\lambda$ if and only if
   $\lambda=\kappa+\nu$ for some cardinal $\nu$.
1. $\sum_{i\in I}\kappa=|I|\cdot\kappa$ and $\prod_{i\in I}\kappa=\kappa^{|I|}$;
   $\sum_{i\in I}(\kappa_i+\lambda_i)=\sum_{i\in I}\kappa_i+\sum_{i\in I}\lambda_i$;
   $\prod_{i\in I}\kappa^{\lambda_i}=\kappa^{\sum_{i\in I}\lambda_i}$; and
   $\prod_{i\in I}\kappa_i=0$ if and only if $\kappa_i=0$ for some $i\in I$.
1. If $\kappa_i\leq\lambda_i$ for every $i\in I$, then
   $\sum_{i\in I}\kappa_i\leq\sum_{i\in I}\lambda_i$ and
   $\prod_{i\in I}\kappa_i\leq\prod_{i\in I}\lambda_i$. Moreover
   $\sup_{i\in I}\kappa_i\leq\sum_{i\in I}\kappa_i\leq|I|\cdot\sup_{i\in I}\kappa_i$.

:::

:::{prf:proof}
By {prf:ref}`prop-cardinality-set-operations`(1) to (3), the sum, the product,
and the power of $|X|$ and $|Y|$ may be computed with the sets $X$ and $Y$, and sums
of families with disjoint sets of the given cardinalities; write
$X\sqcup Y=(\{0\}\times X)\cup(\{1\}\times Y)$. So each equality follows from a
bijection, and each inequality from an injective function
({prf:ref}`prop-cardinality-basic`).

(1) The bijections are $(0,x)\mapsto(1,x)$, $(1,y)\mapsto(0,y)$ of $X\sqcup Y$ onto
$Y\sqcup X$; the bijections of $(X\sqcup Y)\sqcup Z$ and of $X\sqcup(Y\sqcup Z)$ onto
$(\{0\}\times X)\cup(\{1\}\times Y)\cup(\{2\}\times Z)$ that keep the elements of $X$,
$Y$, and $Z$ and change the labels;
$(x,y)\mapsto(y,x)$; $((x,y),z)\mapsto(x,(y,z))$;
$(x,(0,y))\mapsto(0,(x,y))$, $(x,(1,z))\mapsto(1,(x,z))$ of $X\times(Y\sqcup Z)$ onto
$(X\times Y)\sqcup(X\times Z)$; $x\mapsto(0,x)$ of $X$ onto $X\sqcup\emptyset$; and
$x\mapsto(x,0)$ of $X$ onto $X\times1$. The product of two sets is empty if and only
if one of them is empty, and $0=\emptyset$ is the only cardinal of an empty set.

(2) A function $f$ on $\lambda\sqcup\mu$ with values in $\kappa$ corresponds to the
pair of functions $\xi\mapsto f(0,\xi)$ on $\lambda$ and $\eta\mapsto f(1,\eta)$ on
$\mu$; a function from $\mu$ to $\kappa\times\lambda$ corresponds to the pair of its
components; and a function $f$ from $\lambda\times\mu$ to $\kappa$ corresponds to the
function from $\mu$ to ${}^{\lambda}\kappa$ that sends $\eta$ to
$\xi\mapsto f(\xi,\eta)$. There is one function on the empty set, the empty function;
a function on $1=\{0\}$ corresponds to its value; there is one function from $\kappa$
to $1$; and there is none from a nonempty set to $\emptyset$.

(3) If $\kappa\subseteq\kappa'$ and $\lambda\subseteq\lambda'$, then
$\kappa\sqcup\lambda\subseteq\kappa'\sqcup\lambda'$ and
$\kappa\times\lambda\subseteq\kappa'\times\lambda'$, and a function from $\lambda$ to
$\kappa$ is a function from $\lambda$ to $\kappa'$. If $\kappa\neq0$, extending a
function $\lambda\to\kappa$ by the value $0$ on $\lambda'\setminus\lambda$ gives an
injective function ${}^{\lambda}\kappa\to{}^{\lambda'}\kappa$. If
$\kappa\leq\lambda$, then $\lambda=\kappa+|\lambda\setminus\kappa|$ by
{prf:ref}`prop-cardinality-set-operations`(1); conversely
$\kappa=\kappa+0\leq\kappa+\nu$.

(4) The set $\{(i,\xi):i\in I,\ \xi\in\kappa\}$ is $I\times\kappa$, and the functions
on $I$ with values in $\kappa$ form ${}^{I}\kappa$. For the sum of the cardinals
$\kappa_i+\lambda_i$ use $(i,(0,\xi))\mapsto(0,(i,\xi))$ and
$(i,(1,\xi))\mapsto(1,(i,\xi))$. For the product of the powers $\kappa^{\lambda_i}$, a
function $f$ on $\{(i,\xi):i\in I,\ \xi\in\lambda_i\}$ with values in $\kappa$
corresponds to the family $(f_i)_{i\in I}$ with $f_i(\xi)=f(i,\xi)$, an element of
$\prod_{i\in I}{}^{\lambda_i}\kappa$, and this set has cardinality
$\prod_{i\in I}\kappa^{\lambda_i}$ by
{prf:ref}`prop-cardinality-set-operations`(3). If $\kappa_i=0$ for some $i$,
no function $f$ on $I$ has $f(i)\in\kappa_i$, so the product is $0$; if
$\kappa_i\neq0$, that is, $0\in\kappa_i$, for every $i$, the function on $I$ with
constant value $0$ belongs to the product, which is not $0$.

(5) The inequalities between sums and products hold because
$\kappa_i\subseteq\lambda_i$ for every $i$. For $i\in I$, the function
$\xi\mapsto(i,\xi)$ shows that $\kappa_i\leq\sum_{j\in I}\kappa_j$, so the supremum
is at most the sum. The last inequality is
{prf:ref}`prop-cardinality-set-operations`(4) with $X_i=\kappa_i$.
:::

(sec-cantor-koenig)=
## Cantor's theorem and König's theorem

:::{prf:theorem} Cantor's theorem
:label: thm-cantor-cardinality

1. For every set $X$ there is no surjective function $X\to\mathcal{P}(X)$ and no
   injective function $\mathcal{P}(X)\to X$.
1. For every cardinal $\kappa$, $\kappa<2^{\kappa}$; more generally
   $\kappa<\lambda^{\kappa}$ for every cardinal $\lambda>1$.

:::

:::{prf:proof}
(1) Let $f\colon X\to\mathcal{P}(X)$ and put $D=\{x\in X:x\notin f(x)\}$. If
$D=f(x)$ for some $x\in X$, then $x\in D$ if and only if $x\notin f(x)=D$, which is
absurd. So $D\notin f(X)$, and $f$ is not surjective. If
$g\colon\mathcal{P}(X)\to X$ were injective, the function $f$ that sends $g(A)$ to
$A$, for $A\subseteq X$, and the elements of $X\setminus g(\mathcal{P}(X))$ to
$\emptyset$ would be a surjective function $X\to\mathcal{P}(X)$.

(2) The function $\xi\mapsto\{\xi\}$ is an injective function
$\kappa\to\mathcal{P}(\kappa)$, and $|\mathcal{P}(\kappa)|=2^{\kappa}$ by
{prf:ref}`prop-cardinality-set-operations`(2), so $\kappa\leq2^{\kappa}$.
Equality would give a bijection between $\kappa$ and $\mathcal{P}(\kappa)$, against
(1). If $\lambda>1$, then $\lambda\geq2$ and $2^{\kappa}\leq\lambda^{\kappa}$ by
{prf:ref}`prop-cardinal-operations-laws`(3).
:::

:::{prf:corollary}
:label: cor-cardinals-unbounded

For every set $A$ of cardinals there is a cardinal $\kappa$ with $\lambda<\kappa$ for
every $\lambda\in A$. In particular the cardinals do not form a set, and a class of
cardinals is a set if and only if some cardinal is an upper bound of it.
:::

:::{prf:proof}
By {prf:ref}`thm-cardinal-comparability`(3), $\sigma=\sup A$ is a cardinal, and
$\kappa=2^{\sigma}$ satisfies $\lambda\leq\sigma<\kappa$ for every $\lambda\in A$, by
{prf:ref}`thm-cantor-cardinality`(2). If the cardinals formed a set $A$, the
cardinal $\kappa$ would belong to $A$ and satisfy $\kappa<\kappa$. A class of
cardinals that has the cardinal $\mu$ as an upper bound is contained in the set
$\mu\cup\{\mu\}$ of ordinals, so it is a set; and a set of cardinals has an upper
bound by the first assertion.
:::

:::{prf:theorem} König's theorem
:label: thm-koenig-sum-product

Let $(\kappa_i)_{i\in I}$ and $(\lambda_i)_{i\in I}$ be families of cardinals with
$\kappa_i<\lambda_i$ for every $i\in I$. Then

$$
\sum_{i\in I}\kappa_i<\prod_{i\in I}\lambda_i.
$$
:::

:::{prf:proof}
Let $S=\{(i,\xi):i\in I,\ \xi\in\kappa_i\}$ and let $P$ be the set of functions $f$ on
$I$ with $f(i)\in\lambda_i$ for all $i\in I$, so that $|S|$ is the sum and $|P|$ the
product. No function $h\colon S\to P$ is surjective. To see this, let $i\in I$. The
set $\{h(i,\xi)(i):\xi\in\kappa_i\}$ is a subset of $\lambda_i$ of cardinality at most
$\kappa_i<\lambda_i$, so it is not all of $\lambda_i$; let $f(i)$ be the least
element of $\lambda_i$ that does not belong to it. This defines an $f\in P$, and
$f\neq h(i,\xi)$ for every $(i,\xi)\in S$, since $f(i)\neq h(i,\xi)(i)$.

Every $\lambda_i$ is different from $0$, so $P\neq\emptyset$ by
{prf:ref}`prop-cardinal-operations-laws`(4). If $|P|\leq|S|$ held, there
would be a surjective function $S\to P$ by
{prf:ref}`prop-cardinality-basic`(2). So $|S|<|P|$ by
{prf:ref}`thm-cardinal-comparability`(1).
:::

Cantor's inequality $\kappa<2^{\kappa}$ is the case $I=\kappa$, $\kappa_i=1$, and
$\lambda_i=2$ of {prf:ref}`thm-koenig-sum-product`, and the empty family gives
$0<1$.

(sec-successor-limit-cardinals)=
## Successor and limit cardinals

:::{prf:definition} Successor cardinal, limit cardinal
:label: def-successor-cardinal

Let $\kappa$ be a cardinal. By {prf:ref}`thm-cantor-cardinality` there are
cardinals greater than $\kappa$; the least of them is the *successor*
$\kappa^{+}$ of $\kappa$. A cardinal is a *successor cardinal* if it is
$\kappa^{+}$ for some cardinal $\kappa$. A cardinal $\lambda$ is a *limit
cardinal* if $\lambda\neq0$ and $\kappa^{+}<\lambda$ for every cardinal
$\kappa<\lambda$; equivalently, if it is neither $0$ nor a successor cardinal, since
$\kappa<\lambda$ implies $\kappa^{+}\leq\lambda$.
:::

:::{prf:definition} Strong limit cardinal
:label: def-strong-limit-cardinal

A cardinal $\lambda$ is a *strong limit cardinal* if $\lambda\neq0$ and
$2^{\kappa}<\lambda$ for every cardinal $\kappa<\lambda$.
:::

:::{prf:proposition}
:label: prop-finite-cardinals

Let $X$ and $Y$ be sets, $n\in\mathbb{N}$, and $\kappa,\lambda$ cardinals.

1. The natural numbers and $\omega$ are cardinals, so $\aleph_0=\omega$. The
   natural numbers are the finite cardinals, and $\aleph_0$ is the least infinite
   cardinal: $X$ is finite if and only if $|X|<\aleph_0$, and infinite if and only if
   $\aleph_0\leq|X|$.
1. $X$ is infinite if and only if there is an injective function
   $\mathbb{N}\to X$, and if and only if $X$ is equinumerous with a proper subset of
   itself. If $X$ is finite and $A$ is a proper subset of $X$, then $|A|<|X|$.
1. $n^{+}=n+1$, so $\kappa<n+1$ if and only if $\kappa\leq n$, and
   $n+1\leq\kappa$ if and only if $n<\kappa$. Moreover $n\leq|X|$ if and only if $X$
   has a subset with exactly $n$ elements, and $|X|\leq n$ if and only if every finite
   subset of $X$ has at most $n$ elements.
1. If $X$ and $Y$ are finite and $|X|=|Y|$, a function $f\colon X\to Y$ is
   injective if and only if it is surjective, and if and only if it is bijective.
1. For $m,n\in\mathbb{N}$ the cardinals $m+n$, $m\cdot n$, and $m^{n}$ are the
   natural numbers denoted by the same symbols. The cardinal $\kappa+\lambda$ is finite
   if and only if $\kappa$ and $\lambda$ are finite; $\kappa\cdot\lambda$ is finite if
   and only if $\kappa=0$, or $\lambda=0$, or $\kappa$ and $\lambda$ are finite; and
   $\kappa^{\lambda}$ is finite if $\kappa$ and $\lambda$ are finite.
1. Every infinite cardinal is a limit ordinal.
:::

:::{prf:proof}
(1) We show by induction on $n$ that every injective function $f\colon n\to n$ is
surjective. This is so for $n=0$. Suppose it holds for $n$, and let
$f\colon n+1\to n+1$ be injective. Composing $f$ with the permutation of $n+1$ that
exchanges $f(n)$ and $n$, we get an injective $g\colon n+1\to n+1$ with $g(n)=n$, and
$f$ is surjective if $g$ is. As $g$ is injective, it maps $n$ into $n$, hence onto
$n$ by the induction hypothesis, so $g$ is surjective.

Consequently there is no injective function $n+1\to n$: as a function into $n+1$, it
would be injective and omit the value $n$. If $m<n$, then $m+1\subseteq n$, so there
is no injective function $n\to m$ either, and none from $\omega$ to $m$, as its
restriction to $m+1$ would be an injective function $m+1\to m$. So neither $n$ nor
$\omega$ is equinumerous with a smaller ordinal: they are cardinals, and
$\aleph_0=|\mathbb{N}|=|\omega|=\omega$. A set $X$ is finite if and only if it is
equinumerous with some $n\in\omega$, that is, if and only if $|X|\in\omega$, or
$|X|<\omega=\aleph_0$. The rest of (1) follows.

(2) By (1) and {prf:ref}`prop-cardinality-basic`(2), $X$ is infinite if and
only if there is an injective function $e\colon\mathbb{N}\to X$. Given such an $e$,
the function that sends $e(n)$ to $e(n+1)$ and fixes the points of
$X\setminus e(\mathbb{N})$ is a bijection of $X$ onto $X\setminus\{e(0)\}$. If $X$ is
finite, with a bijection $X\to n$, and equinumerous with a proper subset of itself,
there is an injective function $n\to n$ that is not surjective, against the proof of
(1). In particular, if $X$ is finite and $A\subsetneq X$, then $|A|\neq|X|$, and
$|A|\leq|X|$ by {prf:ref}`prop-cardinality-basic`(3).

(3) The ordinal $n+1=n\cup\{n\}$ is a cardinal by (1) and no ordinal lies strictly
between $n$ and $n+1$, so it is the least cardinal greater than $n$; the next two
equivalences follow. The criterion for $n\leq|X|$ is
{prf:ref}`prop-cardinality-basic`(4). If $|X|\leq n$, every subset of $X$ has
cardinality at most $n$; if $|X|>n$, then $n+1\leq|X|$, and $X$ has a subset with
$n+1$ elements.

(4) If $f$ is injective, then $|f(X)|=|X|=|Y|$, so $f(X)=Y$ by (2). If $f$ is
surjective, choose $g\colon Y\to X$ with $f(g(y))=y$ for every $y\in Y$. Then $g$ is
injective, hence bijective by the first case, and $f=g^{-1}$ is bijective.

(5) The ordinal $n+1=n\cup\{n\}$ is the union of two disjoint sets with $n$ elements
and one element, so it is the sum of the cardinals $n$ and $1$. By the laws of
{prf:ref}`prop-cardinal-operations-laws`, the operations on cardinals satisfy

$$
m+0=m,\quad m+(n+1)=(m+n)+1,\quad m\cdot0=0,\quad
m\cdot(n+1)=m\cdot n+m,\quad m^{0}=1,\quad m^{n+1}=m^{n}\cdot m
$$

for $m,n\in\mathbb{N}$. These are the recursive definitions of the operations on
$\mathbb{N}$, so by induction on $n$ the values are the same, and they are finite. If
$\kappa+\lambda$ is finite, so are $\kappa\leq\kappa+\lambda$ and
$\lambda\leq\kappa+\lambda$. If $\kappa\cdot\lambda$ is finite and
$\kappa,\lambda\neq0$, then $\kappa=\kappa\cdot1\leq\kappa\cdot\lambda$ and
$\lambda\leq\kappa\cdot\lambda$ are finite; and $\kappa\cdot0=0\cdot\lambda=0$.

(6) Let $\kappa$ be an infinite cardinal and suppose that $\kappa=\alpha+1$ for an
ordinal $\alpha$. Then $\alpha$ is infinite, since otherwise $\kappa\in\mathbb{N}$. By
(2) there is an injective function $e\colon\mathbb{N}\to\alpha$. The function
$\alpha\cup\{\alpha\}\to\alpha$ that sends $\alpha$ to $e(0)$ and $e(n)$ to $e(n+1)$
and fixes every other element is injective, so $\kappa=|\kappa|\leq|\alpha|\leq\alpha
<\kappa$, a contradiction. As $\kappa\neq0$, $\kappa$ is a limit ordinal.
:::

:::{prf:proposition}
:label: prop-limit-cardinals

1. Every strong limit cardinal is a limit cardinal.
1. Every limit cardinal is infinite, and $\aleph_0$ is a strong limit cardinal. So
   $\aleph_0$ is the least limit cardinal and the least strong limit cardinal.
1. A cardinal $\lambda\neq0$ is not a strong limit cardinal if and only if
   $\kappa<\lambda\leq2^{\kappa}$ for some cardinal $\kappa$.
:::

:::{prf:proof}
(1) If $\lambda$ is a strong limit cardinal and $\kappa<\lambda$, then
$\kappa^{+}\leq2^{\kappa}<\lambda$ by {prf:ref}`thm-cantor-cardinality`.
(2) A finite cardinal is $0$ or $n+1=n^{+}$ for some $n\in\mathbb{N}$
({prf:ref}`prop-finite-cardinals`(3)), so it is not a limit cardinal. If
$\kappa<\aleph_0$, then $\kappa$ is a natural number, and so is $2^{\kappa}$, by
{prf:ref}`prop-finite-cardinals`(5). Hence $\aleph_0$ is a strong limit
cardinal, and a limit cardinal by (1).
(3) This is the negation of the definition, as $2^{\kappa}<\lambda$ fails if and only
if $\lambda\leq2^{\kappa}$.
:::

:::{prf:definition} Weak power
:label: def-weak-cardinal-power

For cardinals $\kappa$ and $\lambda$, the *weak power* of $\kappa$ and $\lambda$
is the cardinal

$$
\kappa^{<\lambda}=\sup\{\kappa^{\mu}:\mu\text{ is a cardinal and }\mu<\lambda\}.
$$
:::

:::{prf:proposition}
:label: prop-weak-cardinal-power

Let $\kappa,\lambda,\lambda',\nu$ be cardinals.

1. $\kappa^{<\lambda}\leq\nu$ if and only if $\kappa^{\mu}\leq\nu$ for every
   cardinal $\mu<\lambda$.
1. If $\lambda\leq\lambda'$, then $\kappa^{<\lambda}\leq\kappa^{<\lambda'}$.
1. If $\kappa\neq0$, then $\kappa^{<\lambda^{+}}=\kappa^{\lambda}$.
1. $\kappa^{<0}=0$, and $0^{<\lambda}=1$ if $\lambda\neq0$.
:::

:::{prf:proof}
(1) and (2) hold because the supremum is the least upper bound.
(3) The cardinals $\mu<\lambda^{+}$ are the cardinals $\mu\leq\lambda$, and for them
$\kappa^{\mu}\leq\kappa^{\lambda}$ by
{prf:ref}`prop-cardinal-operations-laws`(3). So the supremum is
$\kappa^{\lambda}$.
(4) The supremum of the empty set is $0$. If $\lambda\neq0$, the supremum runs over
$0^{0}=1$ and, for $0<\mu<\lambda$, over $0^{\mu}=0$, by
{prf:ref}`prop-cardinal-operations-laws`(2).
:::

(sec-finite-countable-sets)=
## Finite and countable sets

:::{prf:definition} Number of elements
:label: def-number-of-elements

Extend the order, the addition, and the multiplication of $\mathbb{N}$ to
$\mathbb{N}\cup\{\infty\}$ by letting $\infty$ be the greatest element,
$a+\infty=\infty+a=\infty$ for every $a$, $a\cdot\infty=\infty\cdot a=\infty$ for
$a\neq0$, and $0\cdot\infty=\infty\cdot0=0$. For a cardinal $\kappa$ let
$\varepsilon(\kappa)=\kappa$ if $\kappa$ is finite, and
$\varepsilon(\kappa)=\infty$ if $\kappa$ is infinite. The *number of elements*
of a set $X$ is $\#X=\varepsilon(|X|)\in\mathbb{N}\cup\{\infty\}$.
:::

:::{prf:proposition}
:label: prop-number-of-elements

Let $\kappa$ and $\lambda$ be cardinals, $n\in\mathbb{N}$, and let $X$ and $Y$ be sets.

1. If $\kappa\leq\lambda$, then $\varepsilon(\kappa)\leq\varepsilon(\lambda)$.
   Moreover $\varepsilon(\kappa+\lambda)=\varepsilon(\kappa)+\varepsilon(\lambda)$ and
   $\varepsilon(\kappa\cdot\lambda)=\varepsilon(\kappa)\cdot\varepsilon(\lambda)$.
1. $n\leq\varepsilon(\kappa)$ if and only if $n\leq\kappa$, and
   $\varepsilon(\kappa)\leq n$ if and only if $\kappa\leq n$.
1. The function $\varepsilon$ maps the set of cardinals $\kappa\leq\aleph_0$
   bijectively onto $\mathbb{N}\cup\{\infty\}$, and it preserves and reflects the order
   there.
1. If there is an injective function $X\to Y$, then $\#X\leq\#Y$. If
   $X\cap Y=\emptyset$, then $\#(X\cup Y)=\#X+\#Y$; and $\#(X\times Y)=\#X\cdot\#Y$.
:::

:::{prf:proof}
(1) If $\kappa\leq\lambda$ and $\lambda$ is infinite, then
$\varepsilon(\lambda)=\infty$; if $\lambda$ is finite, so is $\kappa$, and the values
are $\kappa$ and $\lambda$. By {prf:ref}`prop-finite-cardinals`(5), if
$\kappa$ and $\lambda$ are finite, so are $\kappa+\lambda$ and $\kappa\cdot\lambda$,
and they are the sum and the product in $\mathbb{N}$; if one of $\kappa$ and
$\lambda$ is infinite, so is $\kappa+\lambda$, and $\kappa\cdot\lambda$ is infinite if
both are different from $0$ and equal to $0$ if one of them is $0$. This is how the
operations on $\mathbb{N}\cup\{\infty\}$ are defined.
(2) If $\kappa$ is finite, $\varepsilon(\kappa)=\kappa$. If $\kappa$ is infinite, then
$n\leq\infty$ and $n\leq\kappa$ hold, and $\infty\leq n$ and $\kappa\leq n$ fail.
(3) The cardinals $\kappa\leq\aleph_0$ are the natural numbers, which $\varepsilon$
fixes, and $\aleph_0$, the greatest of them, with $\varepsilon(\aleph_0)=\infty$.
(4) This follows from (1), {prf:ref}`prop-cardinality-basic`(2), and
{prf:ref}`prop-cardinality-set-operations`(1) and (2).
:::

:::{prf:proposition}
:label: prop-extending-finite-injections

Let $X$ be a set and $m,n\in\mathbb{N}$.

1. If $S\subseteq X$ is finite and $|S|+n\leq|X|$, there is an injective function
   $n\to X\setminus S$.
1. If $m\leq n\leq|X|$, every injective function $m\to X$ extends to an injective
   function $n\to X$.
:::

:::{prf:proof}
(1) We have $|S|+|X\setminus S|=|X|$ by
{prf:ref}`prop-cardinality-set-operations`(1). If $k=|X\setminus S|$ were less
than $n$, then $|X|=|S|+k<|S|+n\leq|X|$, an inequality between natural numbers, which
is absurd. So $n\leq|X\setminus S|$, and
{prf:ref}`prop-cardinality-basic`(2) gives the injective function.
(2) Let $f\colon m\to X$ be injective and put $S=f(m)$, so that
$|S|+(n-m)=n\leq|X|$. By (1) there is an injective function from $n-m$ to
$X\setminus S$, hence an injective function $g\colon n\setminus m\to X\setminus S$,
as $|n\setminus m|=n-m$. The function that agrees with $f$ on $m$ and with $g$ on
$n\setminus m$ is injective and extends $f$.
:::

:::{prf:proposition}
:label: prop-countable-sets

Let $X$ be a set.

1. $X$ is countable if and only if $|X|\leq\aleph_0$, if and only if there is an
   injective function $X\to\mathbb{N}$, and if and only if $X=\emptyset$ or there is a
   surjective function $\mathbb{N}\to X$. $X$ is countable and infinite if and only if
   $|X|=\aleph_0$, and uncountable if and only if $|X|>\aleph_0$.
1. Every subset of a countable set is countable, and so is every image of a
   countable set under a function.
1. $\aleph_0+n=\aleph_0$ for every $n\in\mathbb{N}$, $n\cdot\aleph_0=\aleph_0$ for
   every $n\geq1$, and $\aleph_0+\aleph_0=\aleph_0\cdot\aleph_0=\aleph_0$. So the
   product of two countable sets is countable.
1. The union of a countable family of countable sets is countable.
1. The sets $\mathbb{Z}$ and $\mathbb{Q}$ are countable and infinite.
:::

:::{prf:proof}
(1) By definition and {prf:ref}`prop-finite-cardinals`(1), $X$ is countable if
and only if $|X|<\aleph_0$ or $|X|=\aleph_0$, and infinite if and only if
$\aleph_0\leq|X|$. The conditions with functions are those of
{prf:ref}`prop-cardinality-basic`(2) for $Y=\mathbb{N}$.
(2) This follows from (1) and {prf:ref}`prop-cardinality-basic`(3).
(3) Every positive integer is $2^{a}(2b+1)$ for exactly one pair
$(a,b)\in\mathbb{N}\times\mathbb{N}$, so $(a,b)\mapsto2^{a}(2b+1)-1$ is a bijection of
$\mathbb{N}\times\mathbb{N}$ onto $\mathbb{N}$, and $\aleph_0\cdot\aleph_0=\aleph_0$.
For $n\geq1$, by the laws of {prf:ref}`prop-cardinal-operations-laws`,

$$
\aleph_0\leq n\cdot\aleph_0\leq\aleph_0\cdot\aleph_0=\aleph_0,\qquad
\aleph_0\leq\aleph_0+n\leq\aleph_0+\aleph_0=2\cdot\aleph_0=\aleph_0,
$$

and $\aleph_0+0=\aleph_0$. If $|X|,|Y|\leq\aleph_0$, then
$|X\times Y|\leq\aleph_0\cdot\aleph_0=\aleph_0$.
(4) Let $I$ be countable, and let $X_i$ be countable for every $i\in I$. There is an
injective function $e\colon I\to\mathbb{N}$, and for every $i\in I$ choose an injective
function $g_i\colon X_i\to\mathbb{N}$. For $x\in\bigcup_{i\in I}X_i$ let $i(x)$ be the
element $i$ of $I$ with $x\in X_i$ for which $e(i)$ is least. The function
$x\mapsto(e(i(x)),g_{i(x)}(x))$ into $\mathbb{N}\times\mathbb{N}$ is injective: its first
component determines $i(x)$, and then the second determines $x$. As
$\mathbb{N}\times\mathbb{N}$ is countable by (3), so is the union.
(5) Both sets contain $\mathbb{N}$, so they are infinite. The set $\mathbb{Z}$ is the
union of $\mathbb{N}$ and its image under $n\mapsto-n$, so it is countable, and
$(a,b)\mapsto a/b$ maps the countable set $\mathbb{Z}\times(\mathbb{Z}\setminus\{0\})$
onto $\mathbb{Q}$.
:::

:::{prf:remark}
:label: rem-choice-cardinals

The proofs of {prf:ref}`thm-schroeder-bernstein` and of
{prf:ref}`thm-cantor-cardinality`(1) make no use of the axiom of choice.

The axiom of choice enters first in the definition of $|X|$ for an arbitrary set $X$
({prf:ref}`def-cardinality`), through the theorem that every set can be
well-ordered, and so in the comparability of any two sets
({prf:ref}`thm-cardinal-comparability`(1)).
It is also used to choose a point in each fibre of a surjective function
({prf:ref}`prop-cardinality-basic`(2)), to choose a bijection for each member
of a family of sets ({prf:ref}`prop-cardinality-set-operations`(3) and (4)) and
in the proof that an infinite set has a countable infinite subset
({prf:ref}`prop-finite-cardinals`(2)). The countability of a countable union of
countable sets ({prf:ref}`prop-countable-sets`(4)) follows already from
the axiom of choice for countable families of sets, which the proof uses to choose the
functions $g_i$. If Zermelo–Fraenkel set theory is consistent, it cannot be proved there
without some form of the axiom of choice: there is a model in which $\omega_1$ is the
supremum, and so the union, of a countable set of countable ordinals.
:::

% history

The comparison of infinite sets by means of bijections is the starting point of Cantor's theory
of sets. Cantor proved in 1874 that the real algebraic numbers can be enumerated and that the real
numbers cannot {cite:p}`Cantor1874`. In 1878 Cantor showed that the points of the line and those of
a space of $n$ dimensions correspond to each other one to one {cite:p}`Cantor1878`. The same paper
states, without a proof, that an infinite subset of a countable set is equinumerous with
$\mathbb{N}$, and so is the union of a nonempty finite or countable family of sets that are
equinumerous with $\mathbb{N}$ (p. 243 of {cite}`Cantor1878`). The diagonal argument is in a short paper of 1892,
which uses it to show that for every set there is a set of greater cardinality. It carries the
argument out for the interval $[0,1]$ and the set of the functions on it with two values, and says
that the principle extends to the general case (p. 77 of {cite}`Cantor1892`). Borel gave the
argument for the functions with two values on an arbitrary set ({prf:ref}`thm-cantor-cardinality`)
in 1898 (pp. 107–108 of {cite}`Borel1898`). The calculus of cardinals was set out in 1895, with
their order, their sums, products, and powers, and the notation $\aleph_0$ {cite:p}`Cantor1895`.

Cantor stated there, without a direct proof, that two sets are equinumerous if each of them is
equinumerous with a subset of the other (§2, p. 484 of {cite}`Cantor1895`). Dedekind had found a
proof in 1887, which appeared in print only in the collected works (p. 1 of {cite}`Sieg2019`).
Borel's book of 1898 has the proof that Bernstein had given in Cantor's seminar, modified by Borel
so as to avoid the transfinite numbers (pp. 103–106 of {cite}`Borel1898`). Schröder published a
proof in the same year {cite:p}`Schroeder1898`. Korselt found a gap in it: the proof forms two
decreasing sequences of sets and takes for granted that their intersections are equinumerous with
the terms of the sequences, which can fail. Schröder agreed in a letter of 1902, and Korselt's note,
with another proof, appeared in 1911 (pp. 294–296 of {cite}`Korselt1911`). The theorem is named
after Cantor and Bernstein or after Schröder and Bernstein. Banach gave a more general form of it in
1924 {cite:p}`Banach1924`, and Knaster showed in 1928 how to obtain such results from theorems on
monotone functions of sets {cite:p}`Knaster1928`. The proof of {prf:ref}`thm-schroeder-bernstein` in
the text is of this last kind.

König's theorem comes from an attempt on the continuum problem. In a lecture to the congress in
Heidelberg in 1904 König proved that the sum of a strictly increasing sequence of infinite cardinals
is smaller than its product (pp. 178–179 of {cite}`Konig1905`). {prf:ref}`thm-koenig-sum-product` is
the form for arbitrary families. Zermelo reported having communicated it to the Mathematical
Society in Göttingen at the end of 1904, and published the proof in 1908 (no. 33, pp. 277–279 of
{cite}`Zermelo1908`). That any two sets are comparable was asserted by Cantor and follows from the
well-ordering theorem, which Zermelo proved in 1904 {cite:p}`Zermelo1904`. Hartogs showed in 1915
that conversely the comparability of all sets implies that every set can be well-ordered
{cite:p}`Hartogs1915`. The definition of a cardinal as an ordinal rests on that of the ordinals by
von Neumann {cite:p}`vonNeumann1923`, who gave it in 1928, with the proof that every set is
equinumerous with exactly one cardinal (pp. 385–386 of {cite}`vonNeumann1928Induktion`).

The definitions and most of the results follow Chapters 3 and 5 of Jech's book
{cite:p}`Jech2003`, where {prf:ref}`thm-schroeder-bernstein` is called the Cantor–Bernstein
theorem; the inequality $\kappa<2^\kappa$ is also in Enderton's book (Theorem 6B(b), p. 132, and
p. 146 of {cite}`Enderton1977`).

% formalisation-note

The statements on this page are formalised in Mathlib, in files of the directory
`Mathlib/SetTheory/Cardinal`. These are `Defs.lean`,
`Order.lean`, and `Basic.lean` (by Johannes Hölzl, Mario Carneiro, and
Floris van Doorn), `SchroederBernstein.lean` (by Johannes Hölzl and Mario
Carneiro), `Finite.lean` and `ToNat.lean` (by Aaron Anderson),
`NatCard.lean` (by Kyle Miller), `ENat.lean` (by Yury Kudryashov),
`Embedding.lean` (by Antoine Chambert-Loir), and `Rat.lean` (by Chris
Hughes and Floris van Doorn). There a cardinal is a class of equinumerous types of a
fixed universe, not an ordinal; the cardinals of this page are the least ordinals of
given cardinality, which Mathlib treats in the file
`Mathlib/SetTheory/Ordinal/Basic.lean` (by Mario Carneiro and Floris van
Doorn).
