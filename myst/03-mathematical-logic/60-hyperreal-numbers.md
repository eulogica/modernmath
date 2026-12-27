(sec-hyperreal-numbers)=
# Hyperreal numbers

The hyperreal numbers form an ordered field that contains the real numbers together with
infinitely large and infinitely small numbers; it is the field in which nonstandard
analysis does calculus with infinitesimals. It is built as an ultrapower of
the real numbers: real sequences are identified when they agree on a set that belongs to
a fixed nonprincipal ultrafilter on $\mathbb{N}$, and they are added, multiplied, and
compared term by term. For example, the class $\Omega$ of the sequence $(0,1,2,\dots)$ is
larger than every real number, and its inverse $\varepsilon$, the class of a sequence
whose $n$-th term is $1/n$ for $n\geq1$, is positive and smaller than every positive real
number. Every hyperreal number that is not infinite is infinitely close to exactly one
real number, its standard part, and the standard part of the class of a convergent
sequence is its limit.

This page first treats an arbitrary ordered field. It defines its infinitesimal, finite,
and infinite elements ({prf:ref}`def-infinitesimal`), gives their arithmetic, and
shows that the finite elements form a valuation ring whose maximal ideal is the set of
infinitesimals ({prf:ref}`prop-finite-elements`), and characterises the
Archimedean ordered fields as those without nonzero infinitesimals
({prf:ref}`prop-archimedean-infinitesimals`). For an ordered field that contains
$\mathbb{R}$ it proves the theorem of the standard part
({prf:ref}`thm-standard-part`), shows that the standard part is the quotient map onto
the residue field of the finite elements, which is an Archimedean ordered field
({prf:ref}`prop-finite-residue-field`), and gives the rules of computation of the
standard part ({prf:ref}`prop-standard-part-rules`). It then defines the hyperreal
numbers as an ultrapower ({prf:ref}`def-hyperreals`), shows that they form an
ordered field that extends $\mathbb{R}$ ({prf:ref}`prop-hyperreals-ordered-field`)
and that this field is not Archimedean, with the infinite element $\Omega$ and the
infinitesimal $\varepsilon$ ({prf:ref}`prop-omega-epsilon`). It relates the
standard part to limits of sequences along the ultrafilter
({prf:ref}`prop-hyperreal-limits`) and proves the transfer principle, which says
that the real numbers and the hyperreal numbers satisfy the same first-order properties
({prf:ref}`thm-transfer-principle`). {prf:ref}`rem-hyperreals-history` discusses the
choice of the ultrafilter.

Ordered fields are as in {prf:ref}`def-ordered-field`, and the Archimedean ones as
in {prf:ref}`def-archimedean-ring`. In an ordered field $F$ a natural number $n$ is
identified with the sum $1+\dots+1$ of $n$ terms, and $|x|$ is the larger of $x$ and $-x$.
An ordered field $F$ *contains $\mathbb{R}$ as an ordered subfield* if $\mathbb{R}$
is a subfield of $F$ and the order of $F$ restricts to the usual order of $\mathbb{R}$.
Ultrafilters and ultrapowers are as in [](#sec-ultraproducts-compactness). The
letter $\omega$ stands for the first infinite ordinal, as everywhere in this area, so the
infinite hyperreal number above is called $\Omega$.

:::{prf:definition} Infinitesimal, finite, and infinite elements
:label: def-infinitesimal

Let $F$ be an ordered field. An element $x\in F$ is *infinitesimal* if
$-1/n<x<1/n$ for every integer $n\geq1$. It is *infinite* if $x>n$ for every
$n\in\mathbb{N}$ or $x<-n$ for every $n\in\mathbb{N}$, and *finite* if it is not
infinite. Two elements
$x,y\in F$ are *infinitely close* if $x-y$ is infinitesimal.
:::

:::{prf:proposition} Finite and infinitesimal elements
:label: prop-finite-elements

Let $F$ be an ordered field, let $\mathcal{O}$ be the set of its finite elements, and
$\mathfrak{m}$ the set of its infinitesimal elements, and let $x,y\in F$.

1. The element $x$ is finite if and only if $|x|\leq n$ for some $n\in\mathbb{N}$, and
   infinitesimal if and only if $|x|<1/n$ for every integer $n\geq1$. If $|y|\leq|x|$ and
   $x$ is finite, or infinitesimal, then so is $y$. Every rational number is finite, and
   the only rational infinitesimal is $0$.
1. If $x$ and $y$ are finite, then $x+y$, $-x$, and $xy$ are finite. If $x$ and $y$ are
   infinitesimal, then $x+y$ is infinitesimal. If $x$ is infinitesimal and $y$ is finite,
   then $xy$ is infinitesimal. Thus $\mathcal{O}$ is a subring of $F$ and $\mathfrak{m}$ is
   an ideal of $\mathcal{O}$.
1. If $x\neq0$, then $x$ is infinite if and only if $x^{-1}$ is infinitesimal. Hence,
   for every $x\neq0$, $x\in\mathcal{O}$ or $x^{-1}\in\mathcal{O}$, so that $\mathcal{O}$
   is a valuation ring of $F$ ({prf:ref}`def-valuation-ring`); the units of $\mathcal{O}$ are its elements that are not
   infinitesimal, and $\mathfrak{m}$ is the unique maximal ideal of $\mathcal{O}$.
1. If $x$ is infinite and $y$ is not infinitesimal, then $xy$ is infinite. If $x$ is
   infinitesimal and $y$ is not infinitesimal, then $x/y$ is infinitesimal. If $x$ is
   infinite and $y$ is finite and nonzero, then $x/y$ is infinite.

:::

:::{prf:proof}
(1) If $x$ is finite, then $x>m$ fails for some $m\in\mathbb{N}$ and $x<-k$ fails for some
$k\in\mathbb{N}$, so $-k\leq x\leq m$ and $|x|\leq\max(m,k)$. Conversely, if $|x|\leq n$,
then $-(n+1)<x<n+1$, so $x$ is not infinite. The element $x$ is infinitesimal if and only
if $|x|<1/n$ for all $n\geq1$, by the definition of $|x|$. The assertion on $|y|\leq|x|$
follows from these two descriptions. A rational number $p/q$ with $p,q\in\mathbb{Z}$ and
$q\geq1$ satisfies $|p/q|\leq|p|$, so it is finite; if $p\neq0$, then $|p/q|\geq1/q$, so
it is not infinitesimal.

(2) If $|x|\leq m$ and $|y|\leq n$, then $|x+y|\leq|x|+|y|\leq m+n$, $|-x|\leq m$, and
$|xy|=|x||y|\leq mn$. If $x$ and $y$ are infinitesimal and $n\geq1$, then
$|x|,|y|<1/(2n)$, so $|x+y|<1/n$. If $x$ is infinitesimal and $|y|\leq m$ with $m\geq1$,
then $|xy|\leq m|x|<m\cdot1/(mn)=1/n$ for every $n\geq1$. With $0,1\in\mathcal{O}$ by (1),
this shows that $\mathcal{O}$ is a subring and $\mathfrak{m}$ an ideal of $\mathcal{O}$.

(3) Let $x\neq0$. Then $|x|>n$ for all $n\in\mathbb{N}$ if and only if
$|x^{-1}|=|x|^{-1}<1/n$ for all integers $n\geq1$, since $|x|>0$; by (1) this says that
$x$ is infinite if and only if $x^{-1}$ is infinitesimal. So if $x\notin\mathcal{O}$, then
$x^{-1}$ is infinitesimal, and in particular finite. Let $x\in\mathcal{O}$. If $x$ is
infinitesimal, then $x$ is not a unit of $\mathcal{O}$: either $x=0$, or $x^{-1}$ is
infinite. If $x$ is not infinitesimal, there is an integer $k\geq1$ with $|x|\geq1/k$, by
(1); then $x\neq0$ and $|x^{-1}|\leq k$, so $x^{-1}\in\mathcal{O}$ and $x$ is a unit.
Thus the non-units of $\mathcal{O}$ form the ideal $\mathfrak{m}$. Every proper ideal of
$\mathcal{O}$ consists of non-units, so it is contained in $\mathfrak{m}$, and
$\mathfrak{m}$ is the unique maximal ideal.

(4) Let $x$ be infinite and $y$ not infinitesimal, with $|y|\geq1/k$ for an integer
$k\geq1$. For $n\in\mathbb{N}$ we have $|x|>nk$, so $|xy|\geq|x|/k>n$. If $x$ is
infinitesimal and $y$ is not, then $y^{-1}$ is finite, as in the proof of (3), so
$x/y=xy^{-1}$ is infinitesimal by (2). If $x$ is infinite and $y$ is finite and nonzero,
then $y^{-1}$ is not infinitesimal, by (3), so $x/y=xy^{-1}$ is infinite by the first
assertion.
:::

:::{prf:proposition} Archimedean fields and infinitesimals
:label: prop-archimedean-infinitesimals

For an ordered field $F$ the following are equivalent:

1. $F$ is Archimedean;
1. every element of $F$ is finite;
1. the set $\mathbb{N}$ has no upper bound in $F$;
1. the only infinitesimal element of $F$ is $0$.

:::

:::{prf:proof}
By {prf:ref}`def-archimedean-ring`, $F$ is Archimedean if and only if for every
$a\in F$ there is $n\in\mathbb{N}$ with $a<n$, that is, if and only if no element of $F$
is an upper bound of $\mathbb{N}$; so (1) and (3) are equivalent. If every element is
finite, every $a\in F$ satisfies $a\leq|a|\leq n<n+1$ for some $n$, so (2) implies (3).
If $\mathbb{N}$ has no upper bound, then for every $x$ there are $m,k$ with $x<m$ and
$-x<k$, so $x$ is finite; thus (3) implies (2). By
{prf:ref}`prop-finite-elements`(3), a nonzero $x$ is infinite if and only if
$x^{-1}$ is a nonzero infinitesimal, so (2) and (4) are equivalent.
:::

:::{prf:theorem} Standard part
:label: thm-standard-part

Let $F$ be an ordered field that contains $\mathbb{R}$ as an ordered subfield. Every
finite $x\in F$ is infinitely close to exactly one real number, the *standard part*
$\operatorname{st}(x)$ of $x$, and
$$
\operatorname{st}(x)=\inf\{r\in\mathbb{R}:x<r\}=\sup\{r\in\mathbb{R}:r<x\}.
$$
Thus every finite $x$ is $\operatorname{st}(x)+\delta$ with $\delta$ infinitesimal, in
exactly one way.
:::

:::{prf:proof}
Let $x$ be finite, with $|x|\leq n$, and put $A=\{r\in\mathbb{R}:r<x\}$ and
$B=\{r\in\mathbb{R}:x<r\}$. Then $-n-1\in A$ and $n+1\in B$, and $r<s$ for all $r\in A$
and $s\in B$. So $A$ has a supremum $a$ and $B$ an infimum $b$ in $\mathbb{R}$, and
$a\leq b$. A real number $u$ with $a<u<b$ lies neither in $A$ nor in $B$, so $u=x$. If
$a<b$, there are two such numbers, which is impossible; so $a=b$.

Let $k\geq1$ be an integer. As $a-1/k<a=\sup A$, there is $r\in A$ with $a-1/k<r<x$. As
$a+1/k>b$, there is $s\in B$ with $x<s<a+1/k$. Hence $|x-a|<1/k$ for every $k$, and $x$
is infinitely close to $a$. If the real numbers $a$ and $a'$ are both infinitely close to
$x$, then $a-a'$ is a real infinitesimal, by {prf:ref}`prop-finite-elements`(2);
since $\mathbb{R}$ is Archimedean, $a=a'$ by
{prf:ref}`prop-archimedean-infinitesimals`. The last sentence restates this with
$\delta=x-\operatorname{st}(x)$.
:::

:::{prf:proposition} The residue field of the finite elements
:label: prop-finite-residue-field

Let $F$ be an ordered field, let $\mathcal{O}$ and $\mathfrak{m}$ be its sets of finite and
of infinitesimal elements, and let $\pi\colon\mathcal{O}\to\mathcal{O}/\mathfrak{m}$ be the
quotient map onto the residue field.

1. There is exactly one order of the field $\mathcal{O}/\mathfrak{m}$ for which $\pi$
   is order-preserving: $\pi(a)\leq\pi(b)$ if and only if $a\leq b$ or $a-b\in\mathfrak{m}$.
   With it, $\mathcal{O}/\mathfrak{m}$ is an Archimedean ordered field.
1. If $F$ contains $\mathbb{R}$ as an ordered subfield, the restriction of $\pi$ to
   $\mathbb{R}$ is an isomorphism $\varphi\colon\mathbb{R}\to\mathcal{O}/\mathfrak{m}$ of
   ordered fields, and $\operatorname{st}(x)=\varphi^{-1}(\pi(x))$ for every finite
   $x\in F$.

:::

:::{prf:proof}
(1) The quotient $\mathcal{O}/\mathfrak{m}$ is a field because $\mathfrak{m}$ is a maximal
ideal ({prf:ref}`prop-finite-elements`(3)). Each class $a+\mathfrak{m}$ is convex:
if $a\leq c\leq a'$ with $a'-a\in\mathfrak{m}$, then $|c-a|\leq|a'-a|$, so
$c-a\in\mathfrak{m}$ by {prf:ref}`prop-finite-elements`(1). Let $X\neq Y$ be
classes, $x,x'\in X$, and $y,y'\in Y$ with $x<y$. If $y'\leq x'$, then either $y\leq x'$,
and $y\in X$ by convexity since $x<y\leq x'$, or $x'<y$, and $x'\in Y$ by convexity since
$y'\leq x'<y$; both contradict $X\cap Y=\emptyset$. So $x<y$ for some $x\in X$, $y\in Y$
implies $x'<y'$ for all $x'\in X$, $y'\in Y$, and then we put $X<Y$. Since $F$ is totally
ordered, exactly one of $X<Y$, $X=Y$, $Y<X$ holds. If $X<Y<Z$, choose $x\in X$, $y\in Y$,
$z\in Z$; then $x<y<z$, and $X\neq Z$, as otherwise $y\in X$ by convexity; so $X<Z$. This
is a total order, the only one for which $\pi$ is order-preserving, and
$\pi(a)\leq\pi(b)$ if and only if $a\leq b$ or $\pi(a)=\pi(b)$. If $X<Y$ and $Z$ is a
class, choose $x\in X$, $y\in Y$, $z\in Z$: then $x+z<y+z$ and $X+Z\neq Y+Z$, so
$X+Z<Y+Z$. If $0<X$ and $0<Y$, then $x,y>0$ for $x\in X$, $y\in Y$, so $xy>0$, and
$XY\neq0$ since $\mathcal{O}/\mathfrak{m}$ is a field; so $0<XY$. Thus
$\mathcal{O}/\mathfrak{m}$ is an ordered field. For $X=\pi(x)$ choose $n$ with
$|x|\leq n$ ({prf:ref}`prop-finite-elements`(1)); then $X\leq\pi(n)<\pi(n+1)$,
where the last inequality holds since $n<n+1$ and $1\notin\mathfrak{m}$. As
$\pi(n+1)$ is the natural number $n+1$ of $\mathcal{O}/\mathfrak{m}$, the field
$\mathcal{O}/\mathfrak{m}$ is Archimedean by {prf:ref}`def-archimedean-ring`.

(2) Every real number is finite, so $\varphi$ is defined; it is a homomorphism of fields,
hence injective, and it is order-preserving by (1). If $x$ is finite, then
$x-\operatorname{st}(x)\in\mathfrak{m}$ by {prf:ref}`thm-standard-part`, so
$\pi(x)=\varphi(\operatorname{st}(x))$. Hence $\varphi$ is surjective, and
$\operatorname{st}(x)=\varphi^{-1}(\pi(x))$. An order-preserving bijection between totally
ordered sets has an order-preserving inverse, so $\varphi$ is an isomorphism of ordered
fields.
:::

:::{prf:proposition} Rules for the standard part
:label: prop-standard-part-rules

Let $F$ be an ordered field that contains $\mathbb{R}$ as an ordered subfield, and let
$x,y\in F$ be finite.

1. $\operatorname{st}(r)=r$ for every $r\in\mathbb{R}$, and $\operatorname{st}(x)=0$ if
   and only if $x$ is infinitesimal.
1. If $\operatorname{st}(x)<\operatorname{st}(y)$, then $x<y$; if $x\leq y$, then
   $\operatorname{st}(x)\leq\operatorname{st}(y)$. In particular $x\geq0$ implies
   $\operatorname{st}(x)\geq0$, and for $r\in\mathbb{R}$, $r<\operatorname{st}(x)$ implies
   $r<x$, and $x\leq r$ implies $\operatorname{st}(x)\leq r$.
1. $\operatorname{st}(x+y)=\operatorname{st}(x)+\operatorname{st}(y)$,
   $\operatorname{st}(-x)=-\operatorname{st}(x)$, and
   $\operatorname{st}(xy)=\operatorname{st}(x)\operatorname{st}(y)$.
1. If $y$ is not infinitesimal, then $\operatorname{st}(y)\neq0$, $y^{-1}$ is finite,
   $\operatorname{st}(y^{-1})=\operatorname{st}(y)^{-1}$, and
   $\operatorname{st}(x/y)=\operatorname{st}(x)/\operatorname{st}(y)$.

:::

:::{prf:proof}
By {prf:ref}`prop-finite-residue-field`(2), $\operatorname{st}=\varphi^{-1}\circ\pi$
on the ring $\mathcal{O}$ of finite elements, a composite of two order-preserving ring
homomorphisms. For (1), $\operatorname{st}(r)=\varphi^{-1}(\pi(r))=r$, and
$\operatorname{st}(x)=0$ if and only if $\pi(x)=0$, that is, $x\in\mathfrak{m}$. The
second assertion of (2) holds because $\operatorname{st}$ is order-preserving; the first
is its contrapositive, since the orders are total, and the others are the cases where $x$
or $y$ is $0$ or a real number, by (1). Assertion (3) holds because $\operatorname{st}$ is
a ring homomorphism. For (4),
$\operatorname{st}(y)\neq0$ by (1), and $y$ is a unit of $\mathcal{O}$ by
{prf:ref}`prop-finite-elements`(3); so
$\operatorname{st}(y)\operatorname{st}(y^{-1})=\operatorname{st}(1)=1$ by (3), and
$\operatorname{st}(x/y)=\operatorname{st}(x)\operatorname{st}(y^{-1})$.
:::

:::{prf:definition} Hyperreal numbers
:label: def-hyperreals

Fix a nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$; one exists by
{prf:ref}`lem-ultrafilter-lemma`(4). For sequences $f,g\colon\mathbb{N}\to\mathbb{R}$
write $f\equiv_{\mathcal{U}}g$ if $\{n:f(n)=g(n)\}\in\mathcal{U}$. The set of
*hyperreal numbers* is the ultrapower
$$
{}^{*}\mathbb{R}=\mathbb{R}^{\mathbb{N}}/\mathcal{U},
$$
the set of the classes $[f]$ of the sequences $f\colon\mathbb{N}\to\mathbb{R}$ under
$\equiv_{\mathcal{U}}$, with the operations
$$
[f]+[g]=[f+g],\qquad [f]\cdot[g]=[f\cdot g],\qquad -[f]=[-f]
$$
and the relation
$$
[f]\leq[g]\iff\{n:f(n)\leq g(n)\}\in\mathcal{U},
$$
where $f+g$, $f\cdot g$, and $-f$ are taken term by term, and with $0$ and $1$ the classes
of the constant sequences $c_0$ and $c_1$. This is the ultrapower of
{prf:ref}`def-ultraproduct` of the structure $(\mathbb{R},+,\cdot,-,0,1,\leq)$. The
*diagonal embedding* $d\colon\mathbb{R}\to{}^{*}\mathbb{R}$ sends $r$ to the class
$[c_r]$ of the constant sequence with value $r$. One can also define the strict order instead: $[f]<[g]$ if and only if
$\{n:f(n)<g(n)\}\in\mathcal{U}$.
:::

:::{prf:proposition} The hyperreal numbers form an ordered field
:label: prop-hyperreals-ordered-field

Let $\mathcal{U}$ be a nonprincipal ultrafilter on $\mathbb{N}$ and
${}^{*}\mathbb{R}=\mathbb{R}^{\mathbb{N}}/\mathcal{U}$, as in {prf:ref}`def-hyperreals`.

1. With the operations and the order of {prf:ref}`def-hyperreals`,
   ${}^{*}\mathbb{R}$ is an ordered field, and $[f]<[g]$ if and only if
   $\{n:f(n)<g(n)\}\in\mathcal{U}$.
1. The diagonal embedding $d$ is an injective homomorphism of fields that preserves the
   order. Identifying each $r\in\mathbb{R}$ with $d(r)$, the field ${}^{*}\mathbb{R}$
   contains $\mathbb{R}$ as an ordered subfield.

:::

:::{prf:proof}
(1) Let $L$ be the language with the constant symbols $0$ and $1$, the binary function
symbols $+$ and $\cdot$, the unary function symbol $-$, and the binary relation symbol
$\leq$. By {prf:ref}`def-ultraproduct`, ${}^{*}\mathbb{R}$ with the operations and
the relation of {prf:ref}`def-hyperreals` is the ultrapower of the $L$-structure
$\mathbb{R}$. The axioms of commutative rings with $0\neq1$, the sentence
$\forall x\,(\neg\,x=0\to\exists y\,(x\cdot y=1))$, the axioms of total orders for $\leq$,
and the sentences $\forall x\,\forall y\,\forall z\,(x\leq y\to x+z\leq y+z)$ and
$\forall x\,\forall y\,((0\leq x\wedge0\leq y)\to0\leq x\cdot y)$ are $L$-sentences true in
$\mathbb{R}$. By {prf:ref}`thm-los`(2) they are true in ${}^{*}\mathbb{R}$. So
${}^{*}\mathbb{R}$ is a field with a total order $\leq$; its strict order $<$ satisfies
$x+z<y+z$ when $x<y$, by cancellation, and $0<xy$ when $0<x$ and $0<y$, since a field has
no zero divisors. Thus ${}^{*}\mathbb{R}$ is an ordered field. Moreover $[f]<[g]$ if and
only if $\{n:f(n)\leq g(n)\}\in\mathcal{U}$ and $\{n:f(n)=g(n)\}\notin\mathcal{U}$, that
is, by {prf:ref}`prop-ultrafilter-properties`(2), if and only if
$\{n:f(n)\leq g(n)\}$ and $\{n:f(n)\neq g(n)\}$ belong to $\mathcal{U}$. As $\mathcal{U}$
is a filter, this holds if and only if their intersection $\{n:f(n)<g(n)\}$ belongs to
$\mathcal{U}$.

(2) The map $d$ is the diagonal map of {prf:ref}`def-ultraproduct`, so it is an
elementary embedding by {prf:ref}`cor-ultrapower-elementary`. Applied to the formulas
$x_1=x_2$, $x_1+x_2=x_3$, $x_1\cdot x_2=x_3$, $-x_1=x_2$, $x_1=0$, $x_1=1$, and
$x_1\leq x_2$, this shows that $d$ is injective, preserves the operations and the
constants, and preserves and reflects the order.
:::

:::{prf:proposition} Infinite and infinitesimal hyperreal numbers
:label: prop-omega-epsilon

Let $\Omega=[\iota]$ be the class of the sequence $\iota(n)=n$, and $\varepsilon=\Omega^{-1}$.

1. $r<\Omega$ for every $r\in\mathbb{R}$, so $\Omega$ is positive and infinite. The
   number $\varepsilon$ is the class of every sequence $f$ with $f(n)=1/n$ for all
   $n\geq1$; it is a positive infinitesimal, and $0<\varepsilon<r$ for every real $r>0$.
1. The field ${}^{*}\mathbb{R}$ is a proper extension of $\mathbb{R}$, it is not
   Archimedean, and it has nonzero infinitesimals and infinite elements.
1. The set of the infinitesimals of ${}^{*}\mathbb{R}$ is nonempty and bounded above,
   and it has no least upper bound. So ${}^{*}\mathbb{R}$ is not Dedekind complete.

:::

:::{prf:proof}
(1) Let $r\in\mathbb{R}$ and choose $m\in\mathbb{N}$ with $r<m$. The set $\{n:r<n\}$
contains every $n\geq m$, so it is cofinite, and it belongs to $\mathcal{U}$ by
{prf:ref}`prop-ultrafilter-properties`(4), as $\mathcal{U}$ is nonprincipal. By
{prf:ref}`prop-hyperreals-ordered-field`(1), $r<\Omega$. In particular $\Omega>n$
for every $n\in\mathbb{N}$, so $\Omega$ is positive and infinite. If $f(n)=1/n$ for
$n\geq1$, then $\iota(n)f(n)=1$ for all $n$ in the cofinite set $\{n:n\geq1\}$, so
$\Omega\cdot[f]=1$ and $[f]=\varepsilon$. As $\Omega>0$, also $\varepsilon>0$, and
$\varepsilon$ is infinitesimal by {prf:ref}`prop-finite-elements`(3). For a real
$r>0$ choose an integer $k\geq1$ with $1/k<r$; then $\varepsilon<1/k<r$.

(2) By (1), $\Omega$ is not a real number, since $\Omega>\Omega$ fails, and $\Omega$ is an
upper bound of $\mathbb{N}$. By {prf:ref}`prop-archimedean-infinitesimals`,
${}^{*}\mathbb{R}$ is not Archimedean, and it has the nonzero infinitesimal $\varepsilon$
and the infinite element $\Omega$.

(3) The set $\mathfrak{m}$ of infinitesimals contains $\varepsilon$ and is bounded above by
$1$. Let $s$ be an upper bound of $\mathfrak{m}$. Then $s\geq\varepsilon>0$. If $s$ were
infinitesimal, so would be $2s$, by {prf:ref}`prop-finite-elements`(2), and $2s>s$
would contradict the choice of $s$. So $s$ is not infinitesimal, and there is an integer
$k\geq1$ with $s\geq1/k$. Every infinitesimal $x$ satisfies $x<1/(2k)\leq s/2$, so $s/2$
is an upper bound of $\mathfrak{m}$ smaller than $s$. Hence $\mathfrak{m}$ has no least
upper bound.
:::

:::{prf:proposition} Standard parts and limits
:label: prop-hyperreal-limits

A sequence $f\colon\mathbb{N}\to\mathbb{R}$ *converges to $r\in\mathbb{R}$ along
$\mathcal{U}$* if $\{n:|f(n)-r|<\delta\}\in\mathcal{U}$ for every real $\delta>0$, and it
*tends to $+\infty$ along $\mathcal{U}$* if $\{n:f(n)>t\}\in\mathcal{U}$ for every
$t\in\mathbb{R}$. Let $f\colon\mathbb{N}\to\mathbb{R}$, $x=[f]$, and $r\in\mathbb{R}$; the
standard part is taken in ${}^{*}\mathbb{R}$, which contains $\mathbb{R}$ as an ordered
subfield ({prf:ref}`prop-hyperreals-ordered-field`).

1. The sequence $f$ converges to $r$ along $\mathcal{U}$ if and only if $s\leq x\leq t$
   for all real numbers $s<r<t$, and if and only if $x$ is finite and
   $\operatorname{st}(x)=r$. So $f$ converges along $\mathcal{U}$ to some real number if
   and only if $x$ is finite, and then to $\operatorname{st}(x)$ only.
1. If $\lim_{n\to\infty}f(n)=r$, then $f$ converges to $r$ along $\mathcal{U}$, and
   $\operatorname{st}([f])=r$.
1. The sequence $f$ tends to $+\infty$ along $\mathcal{U}$ if and only if $x$ is
   positive and infinite.
1. Let $g\colon\mathbb{R}\to\mathbb{R}$ be continuous at $r$. If $x$ is finite and
   $\operatorname{st}(x)=r$, then $[g\circ f]$ is finite and
   $\operatorname{st}([g\circ f])=g(r)$.

:::

:::{prf:proof}
(1) Suppose that $f$ converges to $r$ along $\mathcal{U}$, and let $s<r$. The set
$\{n:|f(n)-r|<r-s\}$ belongs to $\mathcal{U}$ and is contained in $\{n:s\leq f(n)\}$,
which therefore belongs to $\mathcal{U}$; so $s\leq x$. In the same way $x\leq t$ for
$t>r$. Conversely, suppose that $s\leq x\leq t$ for all real $s<r<t$, and let $\delta>0$.
Then $\{n:r-\delta/2\leq f(n)\}$ and $\{n:f(n)\leq r+\delta/2\}$ belong to $\mathcal{U}$,
and so does their intersection, which is contained in $\{n:|f(n)-r|<\delta\}$. So $f$
converges to $r$ along $\mathcal{U}$.

If $s\leq x\leq t$ for all real $s<r<t$, then $|x|\leq|r|+1$, so $x$ is finite, and
$|x-r|\leq1/(2k)<1/k$ for every integer $k\geq1$, so $x$ is infinitely close to $r$ and
$\operatorname{st}(x)=r$ by {prf:ref}`thm-standard-part`. Conversely, if $x$ is finite
and $\operatorname{st}(x)=r$, then $x-r$ is infinitesimal; for $s<r<t$ there is an
integer $k\geq1$ with $1/k<\min(r-s,t-r)$, so $s<r-1/k<x<r+1/k<t$. The last sentence
follows, as the standard part is unique.

(2) If $\lim_{n\to\infty}f(n)=r$ and $\delta>0$, the set $\{n:|f(n)-r|<\delta\}$ is
cofinite, so it belongs to $\mathcal{U}$ by
{prf:ref}`prop-ultrafilter-properties`(4). Then (1) applies.

(3) By {prf:ref}`prop-hyperreals-ordered-field`(1), $\{n:f(n)>t\}\in\mathcal{U}$ if
and only if $t<x$. So $f$ tends to $+\infty$ along $\mathcal{U}$ if and only if $x$ is
larger than every real number. This holds if and only if $x>n$ for every $n\in\mathbb{N}$,
since every real number is smaller than some natural number, that is, if and only if $x$
is positive and infinite.

(4) By (1), $f$ converges to $r$ along $\mathcal{U}$. Let $\delta>0$, and choose $\eta>0$
such that $|g(u)-g(r)|<\delta$ whenever $|u-r|<\eta$. Then
$\{n:|f(n)-r|<\eta\}\in\mathcal{U}$ is contained in $\{n:|g(f(n))-g(r)|<\delta\}$, which
therefore belongs to $\mathcal{U}$. So $g\circ f$ converges to $g(r)$ along $\mathcal{U}$,
and (1) applies to it.
:::

:::{prf:theorem} Transfer principle
:label: thm-transfer-principle

Let $L_{\mathbb{R}}$ be the language with a relation symbol $R_A$ of arity $k$ for every
integer $k\geq1$ and every set $A\subseteq\mathbb{R}^k$, and a function symbol $F_g$ of
arity $k$ for every $k\in\mathbb{N}$ and every function $g\colon\mathbb{R}^k\to\mathbb{R}$.
Make $\mathbb{R}$ an $L_{\mathbb{R}}$-structure by interpreting $R_A$ as $A$ and $F_g$ as
$g$, and ${}^{*}\mathbb{R}=\mathbb{R}^{\mathbb{N}}/\mathcal{U}$ the ultrapower
$L_{\mathbb{R}}$-structure. Write ${}^{*}\!A$ and ${}^{*}g$ for the interpretations of
$R_A$ and $F_g$ in ${}^{*}\mathbb{R}$.

1. For sequences $f_1,\dots,f_k\colon\mathbb{N}\to\mathbb{R}$,
   $([f_1],\dots,[f_k])\in{}^{*}\!A$ if and only if
   $\{n:(f_1(n),\dots,f_k(n))\in A\}\in\mathcal{U}$, and
   ${}^{*}g([f_1],\dots,[f_k])$ is the class of the sequence
   $n\mapsto g(f_1(n),\dots,f_k(n))$.
1. The diagonal embedding $d\colon\mathbb{R}\to{}^{*}\mathbb{R}$ is an elementary
   embedding of $L_{\mathbb{R}}$-structures: for every $L_{\mathbb{R}}$-formula
   $\varphi(x_1,\dots,x_k)$ and all $r_1,\dots,r_k\in\mathbb{R}$,
   $$
   \mathbb{R}\models\varphi[r_1,\dots,r_k]\quad\Longleftrightarrow\quad
   {}^{*}\mathbb{R}\models\varphi[d(r_1),\dots,d(r_k)].
   $$
   In particular $(r_1,\dots,r_k)\in A$ if and only if $(d(r_1),\dots,d(r_k))\in{}^{*}\!A$,
   and ${}^{*}g(d(r_1),\dots,d(r_k))=d(g(r_1,\dots,r_k))$.
1. The symbols $F_+$, $F_\cdot$, $F_-$ for addition, multiplication, and negation, $F_0$
   and $F_1$ for the constant functions with values $0$ and $1$, and $R_A$ for
   $A=\{(u,v):u\leq v\}$ are interpreted in ${}^{*}\mathbb{R}$ by the operations, the
   constants, and the order of {prf:ref}`def-hyperreals`.

Assertion (2) is the transfer principle for the ultrapower model.
:::

:::{prf:proof}
(1) This is {prf:ref}`def-ultraproduct` for the ultrapower of the
$L_{\mathbb{R}}$-structure $\mathbb{R}$.

(2) The structure $\mathbb{R}$ is nonempty, so the diagonal map is an elementary embedding
by {prf:ref}`cor-ultrapower-elementary`. The two particular cases are the formulas
$R_A(x_1,\dots,x_k)$ and $F_g(x_1,\dots,x_k)=x_{k+1}$.

(3) By (1), the interpretations of these symbols are given by the same formulas as the
operations, the constants, and the order of {prf:ref}`def-hyperreals`.
:::

:::{prf:remark} Choice of the ultrafilter
:label: rem-hyperreals-history

The ordered field ${}^{*}\mathbb{R}$ depends a
priori on the ultrafilter $\mathcal{U}$; under the continuum hypothesis, the ultrapowers
$\mathbb{R}^{\mathbb{N}}/\mathcal{U}$ and $\mathbb{R}^{\mathbb{N}}/\mathcal{V}$ are
isomorphic ordered fields for any two nonprincipal ultrafilters $\mathcal{U}$ and
$\mathcal{V}$ on $\mathbb{N}$. This is given here without proof. The
ultrafilter must be nonprincipal: for the principal ultrafilter generated by $\{j\}$, every
sequence $f$ is equivalent to the constant sequence with value $f(j)$, and the diagonal
embedding is a bijection.
:::

% history

Leibniz argued that calculus with infinitely small quantities calls for ideal numbers with the
same properties as the real numbers, but no such system was developed at the time, and the
infinitesimals gave way to the theory of limits (pp. 1–2 of {cite}`RobinsonA1966`). Ordered
systems of numbers with infinite and infinitesimal elements were studied for their own sake by
Levi-Civita in 1894 {cite:p}`LeviCivita1894` and by Hahn in 1907 {cite:p}`Hahn1907`, among
others.

The construction of {prf:ref}`def-hyperreals` arose outside logic. Hewitt studied the residue
fields of rings of real-valued continuous functions in 1948 {cite:p}`Hewitt1948`. Both the word
hyper-real and the first ultrapower that gives such a field are due to that paper
{cite:p}`KatzLeichtnam2013`. Łoś proved in 1955 the theorem on ultraproducts ({cite}`Los1955`;
p. 475 of {cite}`Hodges1993`) from which the transfer principle follows. In the same year Erdős, Gillman, and Henriksen showed
that, under the continuum hypothesis, the fields $\mathbb{R}^{\mathbb{N}}/\mathcal{U}$ are
isomorphic for all nonprincipal ultrafilters $\mathcal{U}$ {cite:p}`ErdosGillmanHenriksen1955`,
as stated in {prf:ref}`rem-hyperreals-history`. Schmieden and Laugwitz founded a calculus with
infinitesimals in 1958 on sequences that are identified when they agree at all but finitely many
places; these form a ring with zero divisors and not a field {cite:p}`SchmiedenLaugwitz1958`.

Robinson had the idea in the fall of 1960 to found analysis on infinitesimals by the methods of
model theory (Preface, p. VII of {cite}`RobinsonA1966`), and published it in 1961
({cite}`Robinson1961`; Section 3.9, p. 88 of {cite}`RobinsonA1966`). The name nonstandard
analysis was chosen after the nonstandard models of arithmetic, whose existence Skolem had shown
{cite:p}`Skolem1934`. Robinson's book of 1966 {cite:p}`RobinsonA1966` develops the subject from
the compactness theorem. Luxemburg soon proposed the approach by ultrapowers, in lectures and in
a paper of 1962 {cite:p}`Luxemburg1962`. It is still one of the most common ways to present the
subject (Notes and References to Chapter 2, pp. 42–43 of {cite}`DiNassoGoldbringLupini2019`).

The text follows the book of Di Nasso, Goldbring, and Lupini
{cite:p}`DiNassoGoldbringLupini2019`. The theorem on the standard part is Theorem 2.6 and its
proof of {cite}`DiNassoGoldbringLupini2019`, stated there for the hyperreal numbers. The rules
of {prf:ref}`prop-finite-elements`, {prf:ref}`prop-archimedean-infinitesimals`, and
{prf:ref}`prop-standard-part-rules` are in part exercises of that book (Exercises 2.2, 2.3, and
2.7 of {cite}`DiNassoGoldbringLupini2019`). The strict order is taken there as the basic
relation. The book lists the properties of ${}^{*}\!A$ and ${}^{*}g$ that follow from
{prf:ref}`thm-transfer-principle`(1), and remarks that they essentially state the transfer
principle (Theorem 2.37 and the remark after it of {cite}`DiNassoGoldbringLupini2019`).

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/Algebra/Order/Archimedean/Class.lean` (by Weiyi Wang),
`Mathlib/Algebra/Order/Ring/Archimedean.lean` (by Weiyi Wang and Violeta
Hernández Palacios), `Mathlib/Algebra/Order/Ring/StandardPart.lean` (by Violeta
Hernández Palacios), `Mathlib/Order/Filter/FilterProduct.lean` (by Abhimanyu
Pallavi Sudhir and Yury Kudryashov), `Mathlib/Analysis/Real/Hyperreal.lean` (by
Abhimanyu Pallavi Sudhir and Violeta Hernández Palacios), and
`Mathlib/ModelTheory/Ultraproducts.lean` (by Aaron Anderson). Mathlib expresses
that an element is finite, infinitesimal, or infinite through its Archimedean class, and it
defines the standard part of every element of an ordered field, with the value $0$ at the
infinite ones. It fixes one nonprincipal ultrafilter on $\mathbb{N}$, the ultrafilter
`hyperfilter` chosen to contain the cofinite sets, and lists the transfer principle
for the hyperreal numbers as still to be done; {prf:ref}`thm-transfer-principle` follows
from its theorem of Łoś.
