(sec-group-extensions)=
# Group extensions with abelian kernel

A group extension describes a group by means of a normal subgroup, which is called the kernel of the extension, and the quotient by this
subgroup. The kernel and the quotient do not determine the group. For example, the cyclic group of order $4$ and the product of two groups
of order $2$ both have a normal subgroup of order $2$ with a quotient of order $2$.

If the kernel is abelian, the quotient acts on it by conjugation. The extensions of a group $Q$ by an abelian group $A$ with a given action
of $Q$ are described by functions $\beta\colon Q\times Q\to A$ that satisfy an identity, which expresses the associative law. Up to
equivalence they correspond to the elements of the cohomology group $H^2(Q;A)$. The same calculation with cocycles describes the
homomorphisms between two extensions, so that questions on groups become questions on modules and on cohomology classes. For instance, let
$E$ and $E'$ be extensions of the same group $Q$ by abelian groups $A$ and $A'$. A homomorphism $A\to A'$ extends to a homomorphism $E\to
E'$ that is the identity on $Q$ if and only if it is compatible with the actions of $Q$ and maps the class of $E$ to the class of $E'$.
Extensions with a kernel that is not abelian are treated here only as far as definitions, semidirect products, and presentations are
concerned.

This page contains, as its main results, the classification of the extensions with abelian kernel by the second cohomology group
({prf:ref}`thm-extensions-second-cohomology`); the description of all homomorphisms between two such extensions with a given restriction to
the kernels and a given map of the quotients ({prf:ref}`prop-homomorphisms-of-extensions`), with a criterion for isomorphism
({prf:ref}`cor-isomorphic-extensions`); and a presentation of an extension that is built from presentations of the kernel and of the
quotient ({prf:ref}`prop-presentation-of-extension`), with an explicit form for free abelian kernels
({prf:ref}`cor-presentation-from-cocycle`).

It also contains the definitions of semidirect products ({prf:ref}`def-semidirect-product`), of group extensions, their sections, and their
splittings ({prf:ref}`def-group-extension`), and of normalised $2$-cocycles ({prf:ref}`def-two-cocycle`); a criterion for injective and for
surjective homomorphisms between extensions ({prf:ref}`lem-homomorphisms-between-extensions`); the relation between split extensions,
semidirect products, and complements ({prf:ref}`prop-split-extensions`); the normalisation of cocycles ({prf:ref}`lem-normalised-cocycles`)
and the group that belongs to a cocycle ({prf:ref}`lem-group-of-a-cocycle`); the splittings of a semidirect product
({prf:ref}`prop-splittings-first-cohomology`); pull-backs, push-forwards, and sums of extensions, with the obstruction to lifting a
homomorphism ({prf:ref}`prop-change-of-kernel-and-quotient`); extensions of finite groups ({prf:ref}`prop-extensions-of-finite-groups` and
{prf:ref}`cor-extensions-invertible-order`) and of finite cyclic groups ({prf:ref}`prop-extensions-cyclic-quotient` and
{prf:ref}`ex-extensions-cyclic-quotient`); and the groups $\mathbb{Z}^s\rtimes C_2$ in which an element of order $2$ inverts $\mathbb{Z}^s$
({prf:ref}`ex-semidirect-dihedral`).

**Conventions.** Groups are written multiplicatively with identity $1$. Abelian groups that serve as kernels are called $A$ or $M$ and are
written additively. A $\mathbb{Z}Q$-module is an abelian group with an action of the group $Q$ by automorphisms ({prf:ref}`def-g-module`),
and the cohomology groups $H^n(Q;A)$ are those of {prf:ref}`def-group-homology`. For a function $b\colon Q\to A$ we have

$$
(\delta^1b)(q,t)=b(q)+qb(t)-b(qt)\qquad(q,t\in Q).
$$

We write $C_m$ for a cyclic group of order $m$. For a set $X$ let $F(X)$ be the free group with basis $X$. We speak of extensions of the
quotient by the kernel. The names are also used in the opposite order.

(sec-extensions-and-semidirect-products)=
## Extensions and semidirect products

:::{prf:definition} Semidirect product
:label: def-semidirect-product

Let $N$ and $Q$ be groups, and let $\varphi\colon Q\to\operatorname{Aut}(N)$ be a homomorphism. The *semidirect product* $N\rtimes_\varphi
Q$ is the set $N\times Q$ with the multiplication

$$
(x,q)(y,t)=(x\,\varphi(q)(y),\,qt).
$$

If $A$ is a $\mathbb{Z}Q$-module, the semidirect product for the given action is written $A\rtimes Q$. Its multiplication is
$(x,q)(y,t)=(x+qy,qt)$.
:::

This multiplication makes $N\times Q$ a group, as {prf:ref}`prop-split-extensions`(1) shows. If $\varphi$ is trivial, the semidirect product
is the direct product.

:::{prf:definition} Group extensions, sections, and splittings
:label: def-group-extension

Let $N$ and $Q$ be groups.

1. An *extension of $Q$ by $N$* is an exact sequence

   $$
   1\to N\xrightarrow{\ \iota\ }E\xrightarrow{\ \pi\ }Q\to1
   $$

   of groups. This means that $E$ is a group, $\iota$ is an injective homomorphism, $\pi$ is a surjective homomorphism, and
   $\iota(N)=\ker\pi$. The group $N$ is the *kernel* of the extension, and $Q$ is its *quotient*. Often the extension is denoted by $E$
   alone.
1. Two extensions $E$ and $E'$ of $Q$ by $N$, with the maps $\iota,\pi$ and $\iota',\pi'$, are *equivalent* if there is an isomorphism
   $F\colon E\to E'$ with $F\circ\iota=\iota'$ and $\pi'\circ F=\pi$. Such an $F$ is an *equivalence*.
1. A *section* of the extension is a map $s\colon Q\to E$ with $\pi(s(q))=q$ for all $q\in Q$. It is *normalised* if $s(1)=1$. A *splitting*
   is a section that is a homomorphism. The extension *splits* if it has a splitting.
1. Suppose that the kernel is an abelian group $A$, written additively. For $q\in Q$ and $a\in A$ choose $e\in E$ with $\pi(e)=q$, and let
   $qa$ be the element of $A$ with

   $$
   \iota(qa)=e\,\iota(a)\,e^{-1}.
   $$

   It does not depend on $e$, because two choices differ by an element of $\iota(A)$, which commutes with $\iota(a)$. This is an action of
   $Q$ on $A$ by automorphisms, since $ef$ lies over $qt$ if $e$ lies over $q$ and $f$ over $t$. So $A$ is a $\mathbb{Z}Q$-module. If $A$ is
   given as a $\mathbb{Z}Q$-module, an *extension of $Q$ by the $\mathbb{Z}Q$-module $A$* is an extension of $Q$ by $A$ for which this
   action is the given one.
1. The extension is *central* if $\iota(N)$ is contained in the centre of $E$. By (4) this means that $N$ is abelian and that $Q$ acts
   trivially on $N$.
:::

Equivalent extensions with abelian kernel give the same action, because an equivalence $F$ maps $e\,\iota(a)\,e^{-1}$ to
$F(e)\,\iota'(a)\,F(e)^{-1}$ and $F(e)$ lies over $\pi(e)$. Every extension has a normalised section: one takes $s(1)=1$ and chooses an
element of $\pi^{-1}(q)$ for every $q\ne1$.

:::{prf:lemma} Homomorphisms between extensions
:label: lem-homomorphisms-between-extensions

Let $1\to N\xrightarrow{\iota}E\xrightarrow{\pi}Q\to1$ and $1\to N'\xrightarrow{\iota'}E'\xrightarrow{\pi'}Q'\to1$ be extensions. Let
$F\colon E\to E'$, $f\colon N\to N'$, and $\theta\colon Q\to Q'$ be homomorphisms with $F\circ\iota=\iota'\circ f$ and $\pi'\circ
F=\theta\circ\pi$.

1. If $f$ and $\theta$ are injective, then $F$ is injective. If $f$ and $\theta$ are surjective, then $F$ is surjective. In particular, a
   homomorphism $F$ between two extensions of $Q$ by $N$ with $F\circ\iota=\iota'$ and $\pi'\circ F=\pi$ is an equivalence.
1. Let $\theta$ be injective. Then $F$ is injective if and only if $f$ is injective, and $F$ is surjective if and only if $f$ and $\theta$
   are surjective.
:::

:::{prf:proof}
(1) Let $f$ and $\theta$ be injective, and let $F(e)=1$. Then $\theta(\pi(e))=\pi'(F(e))=1$, so $\pi(e)=1$ and $e=\iota(n)$ for some $n\in
N$. Now $\iota'(f(n))=F(e)=1$ gives $f(n)=1$ and $n=1$. Hence $e=1$.

Let $f$ and $\theta$ be surjective, and let $e'\in E'$. There is an $e\in E$ with $\theta(\pi(e))=\pi'(e')$. Then $F(e)^{-1}e'$ is in
$\ker\pi'=\iota'(N')=\iota'(f(N))=F(\iota(N))$. So $e'$ is in the image of $F$.

(2) If $F$ is injective, then so is $\iota'\circ f=F\circ\iota$, and hence $f$ is injective. If $F$ is surjective, then so is
$\theta\circ\pi=\pi'\circ F$, and hence $\theta$ is surjective. Moreover, for $n'\in N'$ there is an $e\in E$ with $F(e)=\iota'(n')$. Then
$\theta(\pi(e))=\pi'(\iota'(n'))=1$, and $\pi(e)=1$ because $\theta$ is injective. So $e=\iota(n)$ for some $n\in N$, and
$\iota'(f(n))=F(e)=\iota'(n')$ gives $f(n)=n'$. The converse implications are in (1).
:::

:::{prf:proposition} Split extensions and semidirect products
:label: prop-split-extensions

Let $N$ and $Q$ be groups.

1. Let $\varphi\colon Q\to\operatorname{Aut}(N)$ be a homomorphism. Then $N\rtimes_\varphi Q$ is a group. With the maps $n\mapsto(n,1)$ and
   $(n,q)\mapsto q$ it is an extension of $Q$ by $N$, and $q\mapsto(1,q)$ is a splitting. We have $(1,q)(n,1)(1,q)^{-1}=(\varphi(q)(n),1)$.
1. Let $1\to N\xrightarrow{\iota}E\xrightarrow{\pi}Q\to1$ be an extension with a splitting $s$. For $q\in Q$ and $n\in N$ let
   $\varphi_s(q)(n)$ be the element of $N$ with $\iota(\varphi_s(q)(n))=s(q)\iota(n)s(q)^{-1}$. Then $\varphi_s$ is a homomorphism from $Q$
   to $\operatorname{Aut}(N)$, and

   $$
   N\rtimes_{\varphi_s}Q\to E,\qquad(n,q)\mapsto\iota(n)s(q),
   $$

   is an equivalence of extensions.
1. Let $E$ be an extension as in (2). The map $s\mapsto s(Q)$ is a bijection from the set of the splittings of $E$ to the set of the
   *complements* of $\iota(N)$ in $E$. These are the subgroups $K$ of $E$ with $K\cap\iota(N)=\{1\}$ and $\iota(N)K=E$.
:::

:::{prf:proof}
(1) For $x,y,z\in N$ and $q,t,u\in Q$ we have

$$
\bigl((x,q)(y,t)\bigr)(z,u)=\bigl(x\,\varphi(q)(y)\,\varphi(qt)(z),\,qtu\bigr)=(x,q)\bigl((y,t)(z,u)\bigr),
$$

because $\varphi(q)(y\,\varphi(t)(z))=\varphi(q)(y)\,\varphi(qt)(z)$. The element $(1,1)$ is a two-sided identity, and
$(\varphi(q^{-1})(x^{-1}),q^{-1})$ is a right inverse of $(x,q)$. So $N\rtimes_\varphi Q$ is a group. The two maps are homomorphisms, the
first one is injective, the second one is surjective, and the image of the first is the kernel of the second. The map $q\mapsto(1,q)$ is a
homomorphism and a section. Finally $(1,q)(n,1)=(\varphi(q)(n),q)=(\varphi(q)(n),1)(1,q)$.

(2) The subgroup $\iota(N)$ is normal in $E$. So conjugation by $s(q)$ gives an automorphism of $N$, and $\varphi_s$ is a homomorphism
because $s$ is one. We have

$$
\iota(x)s(q)\,\iota(y)s(t)=\iota(x)\,\bigl(s(q)\iota(y)s(q)^{-1}\bigr)\,s(q)s(t)=\iota(x\,\varphi_s(q)(y))\,s(qt).
$$

So the map is a homomorphism. It maps $(n,1)$ to $\iota(n)$, and $\pi(\iota(n)s(q))=q$. By
{prf:ref}`lem-homomorphisms-between-extensions`(1) it is an equivalence.

(3) Let $s$ be a splitting and $K=s(Q)$. If $s(q)\in\iota(N)=\ker\pi$, then $q=\pi(s(q))=1$ and $s(q)=1$. For $e\in E$ the element
$e\,s(\pi(e))^{-1}$ is in $\ker\pi$, so $e\in\iota(N)K$. Hence $K$ is a complement. Conversely, let $K$ be a complement. The restriction of
$\pi$ to $K$ is injective because $K\cap\ker\pi=\{1\}$, and it is surjective because $\pi(K)=\pi(\iota(N)K)=Q$. Its inverse $Q\to K$ is a
splitting with image $K$. It is the only one, since a splitting with image $K$ is an inverse of $\pi|_K$.
:::

(sec-extension-cocycles)=
## Cocycles

:::{prf:definition} Normalised cocycles
:label: def-two-cocycle

Let $Q$ be a group and $A$ a $\mathbb{Z}Q$-module. A *normalised $2$-cocycle*, or *factor set*, of $Q$ with values in $A$ is a function
$\beta\colon Q\times Q\to A$ with

$$
\begin{aligned}
\beta(q,1)&=\beta(1,q)=0&&(q\in Q),
\end{aligned}
$$ (eq-normalised-cocycle)

$$
\begin{aligned}
q\beta(t,u)-\beta(qt,u)+\beta(q,tu)-\beta(q,t)&=0&&(q,t,u\in Q).
\end{aligned}
$$ (eq-cocycle-identity)

The left side of {eq}`eq-cocycle-identity` is $(\delta^2\beta)(q,t,u)$. So $\beta$ has a class $[\beta]\in H^2(Q;A)$. We write
$A\times_\beta Q$ for the set $A\times Q$ with the multiplication

$$
(x,q)(y,t)=(x+qy+\beta(q,t),\,qt).
$$ (eq-cocycle-multiplication)
:::

For $\beta=0$ this is the semidirect product $A\rtimes Q$. The definition of $H^2(Q;A)$ admits all functions on $Q\times Q$ that satisfy
{eq}`eq-cocycle-identity`. The first lemma shows that the condition {eq}`eq-normalised-cocycle` is no restriction for the cohomology
classes.

:::{prf:lemma} Normalisation of cocycles
:label: lem-normalised-cocycles

Let $Q$ be a group, $A$ a $\mathbb{Z}Q$-module, and $\gamma\colon Q\times Q\to A$ a function with $\delta^2\gamma=0$. Let $a=\gamma(1,1)$.

1. We have $\gamma(1,q)=a$ and $\gamma(q,1)=qa$ for all $q\in Q$.
1. Let $c\colon Q\to A$ be the constant function with the value $a$. For all $q,t\in Q$ we have $(\delta^1c)(q,t)=qa$, and
   $\gamma-\delta^1c$ is a normalised $2$-cocycle. In particular every class in $H^2(Q;A)$ contains a normalised $2$-cocycle.
1. Let $\beta$ be a normalised $2$-cocycle and $b\colon Q\to A$ a function. Then $\beta+\delta^1b$ is a normalised $2$-cocycle if and only
   if $b(1)=0$. In particular, if $\beta$ and $\beta'$ are normalised $2$-cocycles in the same class, then $\beta'-\beta=\delta^1b$ for a
   function $b$ with $b(1)=0$.
:::

:::{prf:proof}
(1) We put $q=t=1$ in the equation $(\delta^2\gamma)(q,t,u)=0$ and obtain $\gamma(1,u)-\gamma(1,u)+\gamma(1,u)-\gamma(1,1)=0$, that is,
$\gamma(1,u)=a$. We put $t=u=1$ and obtain $q\gamma(1,1)-\gamma(q,1)+\gamma(q,1)-\gamma(q,1)=0$, that is, $\gamma(q,1)=qa$.

(2) We have $(\delta^1c)(q,t)=a+qa-a=qa$. Since $\delta^2\circ\delta^1=0$, the function $\beta=\gamma-\delta^1c$ satisfies
{eq}`eq-cocycle-identity`, and by (1) we have $\beta(1,q)=a-a=0$ and $\beta(q,1)=qa-qa=0$. The functions $\gamma$ and $\beta$ have the same
class.

(3) The function $\beta+\delta^1b$ satisfies {eq}`eq-cocycle-identity`. Moreover $(\delta^1b)(1,q)=b(1)$ and $(\delta^1b)(q,1)=qb(1)$. So it
satisfies {eq}`eq-normalised-cocycle` if and only if $b(1)=0$. If $\beta$ and $\beta'$ are in the same class, there is a function $b$ with
$\beta'-\beta=\delta^1b$, and $b(1)=0$ because $\beta'=\beta+\delta^1b$ is normalised.
:::

:::{prf:lemma} The group of a cocycle
:label: lem-group-of-a-cocycle

Let $Q$ be a group, $A$ a $\mathbb{Z}Q$-module, and $\beta\colon Q\times Q\to A$ a function with $\beta(q,1)=\beta(1,q)=0$ for all $q\in Q$.
The multiplication {eq}`eq-cocycle-multiplication` on $A\times Q$ is associative if and only if $\beta$ is a normalised $2$-cocycle. In this
case:

1. $A\times_\beta Q$ is a group with the identity $(0,1)$ and the inverses $(x,q)^{-1}=\bigl(-q^{-1}x-q^{-1}\beta(q,q^{-1}),\,q^{-1}\bigr)$;
1. with the maps $\iota(x)=(x,1)$ and $\pi(x,q)=q$ it is an extension of $Q$ by the $\mathbb{Z}Q$-module $A$;
1. $s(q)=(0,q)$ is a normalised section with $(x,q)=\iota(x)s(q)$ and $s(q)s(t)=\iota(\beta(q,t))s(qt)$ for all $x\in A$ and $q,t\in Q$.
:::

:::{prf:proof}
We compute

$$
\begin{aligned}
\bigl((x,q)(y,t)\bigr)(z,u)&=\bigl(x+qy+qtz+\beta(q,t)+\beta(qt,u),\,qtu\bigr),\\
(x,q)\bigl((y,t)(z,u)\bigr)&=\bigl(x+qy+qtz+q\beta(t,u)+\beta(q,tu),\,qtu\bigr).
\end{aligned}
$$

The two elements are equal for all $x,y,z\in A$ and $q,t,u\in Q$ if and only if {eq}`eq-cocycle-identity` holds.

Let $\beta$ be a normalised $2$-cocycle. The multiplication is associative, and $(0,1)$ is a two-sided identity by
{eq}`eq-normalised-cocycle`. The product of $(x,q)$ and the element in (1) is $(x-x-\beta(q,q^{-1})+\beta(q,q^{-1}),1)=(0,1)$. So every
element has a right inverse, and $A\times_\beta Q$ is a group with these inverses. Since $\beta(1,1)=0$, the map $\iota$ is a homomorphism.
It is injective, $\pi$ is a surjective homomorphism, and $\ker\pi=\iota(A)$. The equations in (3) follow from
{eq}`eq-cocycle-multiplication` and {eq}`eq-normalised-cocycle`. Finally

$$
s(q)\iota(a)=(qa+\beta(q,1),q)=(qa,q)=\iota(qa)s(q)
$$

for $a\in A$. So the action of $Q$ on $A$ that belongs to the extension is the given one.
:::

:::{prf:theorem} Extensions and the second cohomology group
:label: thm-extensions-second-cohomology

Let $Q$ be a group and $A$ a $\mathbb{Z}Q$-module. Let $1\to A\xrightarrow{\iota}E\xrightarrow{\pi}Q\to1$ be an extension of $Q$ by the
$\mathbb{Z}Q$-module $A$.

1. Let $s$ be a normalised section of $E$. There is exactly one function $\beta_s\colon Q\times Q\to A$ with

   $$
   s(q)s(t)=\iota(\beta_s(q,t))\,s(qt)\qquad(q,t\in Q).
   $$

   It is a normalised $2$-cocycle, and the map $A\times_{\beta_s}Q\to E$, $(x,q)\mapsto\iota(x)s(q)$, is an equivalence of extensions.
1. The normalised sections of $E$ are the maps $s'(q)=\iota(b(q))s(q)$, where $b\colon Q\to A$ is a function with $b(1)=0$. For such a
   section $\beta_{s'}=\beta_s+\delta^1b$. So the class $[E]=[\beta_s]\in H^2(Q;A)$ does not depend on the choice of $s$.
1. Two extensions of $Q$ by the $\mathbb{Z}Q$-module $A$ are equivalent if and only if they have the same class, and every element of
   $H^2(Q;A)$ is the class of an extension. So the map $E\mapsto[E]$ induces a bijection from the set of the equivalence classes of
   extensions of $Q$ by the $\mathbb{Z}Q$-module $A$ to $H^2(Q;A)$.
1. The extension $E$ splits if and only if $[E]=0$, and if and only if it is equivalent to $A\rtimes Q$.
:::

:::{prf:proof}
(1) The elements $s(q)s(t)$ and $s(qt)$ have the same image $qt$ in $Q$. So $s(q)s(t)s(qt)^{-1}$ is in $\iota(A)$, and $\beta_s$ exists and
is unique. Since $s(1)=1$, we have $\beta_s(q,1)=\beta_s(1,q)=0$. Every $e\in E$ can be written in exactly one way as $\iota(x)s(q)$ with
$x\in A$ and $q\in Q$, namely with $q=\pi(e)$. So $F(x,q)=\iota(x)s(q)$ defines a bijection $F\colon A\times Q\to E$. By the definition of
the action,

$$
\begin{aligned}
F(x,q)F(y,t)&=\iota(x)\,\bigl(s(q)\iota(y)s(q)^{-1}\bigr)\,s(q)s(t)\\
&=\iota\bigl(x+qy+\beta_s(q,t)\bigr)s(qt)=F(x+qy+\beta_s(q,t),qt).
\end{aligned}
$$

Hence $F$ is multiplicative for the multiplication {eq}`eq-cocycle-multiplication` with $\beta=\beta_s$. The multiplication of $E$ is
associative, and so this one is associative too. By {prf:ref}`lem-group-of-a-cocycle`, $\beta_s$ is a normalised $2$-cocycle. The map $F$ is
an equivalence, since $F(x,1)=\iota(x)$ and $\pi(F(x,q))=q$.

(2) A map $s'\colon Q\to E$ is a section if and only if $s'(q)s(q)^{-1}\in\iota(A)$ for all $q$, that is, if and only if
$s'(q)=\iota(b(q))s(q)$ for a function $b\colon Q\to A$. It is normalised if and only if $b(1)=0$. In this case

$$
\begin{aligned}
s'(q)s'(t)&=\iota\bigl(b(q)+qb(t)\bigr)s(q)s(t)=\iota\bigl(b(q)+qb(t)+\beta_s(q,t)\bigr)s(qt)\\
&=\iota\bigl(b(q)+qb(t)-b(qt)+\beta_s(q,t)\bigr)s'(qt),
\end{aligned}
$$

so $\beta_{s'}=\beta_s+\delta^1b$.

(3) Let $F\colon E\to E'$ be an equivalence, and let $s$ be a normalised section of $E$. Then $F\circ s$ is a normalised section of $E'$. If
we apply $F$ to the equation in (1), we see that $\beta_{F\circ s}=\beta_s$. So $[E']=[E]$. Conversely, let $[E]=[E']$, and let $s$ and $s'$
be normalised sections of $E$ and of $E'$. By {prf:ref}`lem-normalised-cocycles`(3) there is a function $b\colon Q\to A$ with $b(1)=0$ and
$\beta_{s'}=\beta_s+\delta^1b$. By (2) the right side is $\beta_{s''}$ for the section $s''(q)=\iota(b(q))s(q)$ of $E$. So by (1) both $E$
and $E'$ are equivalent to $A\times_{\beta_{s'}}Q$. Finally, every class in $H^2(Q;A)$ contains a normalised $2$-cocycle $\beta$ by
{prf:ref}`lem-normalised-cocycles`(2), and it is the class of $A\times_\beta Q$ by {prf:ref}`lem-group-of-a-cocycle`.

(4) A splitting $s$ is a normalised section with $\beta_s=0$. So $[E]=0$ if $E$ splits. The group $A\rtimes Q$ is $A\times_\beta Q$ with
$\beta=0$, and its class is $0$. So $[E]=0$ implies by (3) that $E$ is equivalent to $A\rtimes Q$. If $F\colon A\rtimes Q\to E$ is an
equivalence, then $q\mapsto F(0,q)$ is a splitting of $E$.
:::

If $Q$ acts trivially on $A$, the extensions in the theorem are the central extensions of $Q$ by $A$. A split extension can have many
splittings. The next result describes them.

:::{prf:proposition} Splittings and the first cohomology group
:label: prop-splittings-first-cohomology

Let $Q$ be a group and $A$ a $\mathbb{Z}Q$-module.

1. The splittings of $A\rtimes Q$ are the maps $s_D(q)=(D(q),q)$, where $D\colon Q\to A$ is a crossed homomorphism.
1. For $a\in A$ and $D\in\mathrm{Der}(Q,A)$ we have $(a,1)\,s_D(q)\,(a,1)^{-1}=s_{D'}(q)$ with $D'(q)=D(q)-(qa-a)$. So $D\mapsto s_D$
   induces a bijection from $H^1(Q;A)$ to the set of the classes of splittings of $A\rtimes Q$ under conjugation by elements of $A$.
:::

:::{prf:proof}
(1) A section has the form $q\mapsto(D(q),q)$ with a function $D\colon Q\to A$. Since $(D(q),q)(D(t),t)=(D(q)+qD(t),qt)$, it is a
homomorphism if and only if $D(qt)=D(q)+qD(t)$ for all $q,t\in Q$.

(2) We have $(a,1)(D(q),q)(-a,1)=(a+D(q)-qa,q)$. So $s_D$ and $s_{D'}$ are conjugate by an element of $A$ if and only if $D-D'$ is a
principal crossed homomorphism. By {prf:ref}`thm-group-homology-degree-one`(1) we have $H^1(Q;A)=\mathrm{Der}(Q,A)/\mathrm{PDer}(Q,A)$.
:::

(sec-homomorphisms-of-extensions)=
## Homomorphisms between extensions

By {prf:ref}`thm-extensions-second-cohomology`(1) every extension with abelian kernel is equivalent to a group $A\times_\beta Q$. So it is
enough to describe the homomorphisms between these groups. A homomorphism $\theta\colon P\to Q$ makes every $\mathbb{Z}Q$-module $A$ a
$\mathbb{Z}P$-module, on which $p\in P$ acts as $\theta(p)$. By {prf:ref}`prop-group-homology-functoriality`(2) it induces a homomorphism
$\theta^*\colon H^2(Q;A)\to H^2(P;A)$, and a homomorphism $f\colon M\to A$ of $\mathbb{Z}P$-modules induces a homomorphism $f_*\colon
H^2(P;M)\to H^2(P;A)$. On cocycles these are the maps $\beta\mapsto\beta\circ(\theta\times\theta)$ and $\alpha\mapsto f\circ\alpha$. Both
preserve normalised cocycles.

:::{prf:proposition} Homomorphisms of extensions
:label: prop-homomorphisms-of-extensions

Let $\theta\colon P\to Q$ be a homomorphism of groups, $M$ a $\mathbb{Z}P$-module, $A$ a $\mathbb{Z}Q$-module, and $f\colon M\to A$ a
homomorphism of abelian groups. Let $\alpha$ be a normalised $2$-cocycle of $P$ with values in $M$, and let $\beta$ be a normalised
$2$-cocycle of $Q$ with values in $A$. We regard $A$ also as a $\mathbb{Z}P$-module by means of $\theta$.

1. Let $F\colon M\times_\alpha P\to A\times_\beta Q$ be a homomorphism that restricts to $f$ and induces $\theta$. This means that
   $F(x,1)=(f(x),1)$ for all $x\in M$ and that the second component of $F(x,p)$ is $\theta(p)$ for all $x\in M$ and $p\in P$. Then there is
   exactly one function $b\colon P\to A$ with

   $$
   F(x,p)=\bigl(f(x)+b(p),\,\theta(p)\bigr)\qquad(x\in M,\ p\in P).
   $$ (eq-homomorphism-of-extensions)
1. For a function $b\colon P\to A$ the formula {eq}`eq-homomorphism-of-extensions` defines a homomorphism if and only if $f$ is a
   homomorphism of $\mathbb{Z}P$-modules, that is, $f(px)=\theta(p)f(x)$ for all $p\in P$ and $x\in M$, and

   $$
   f(\alpha(p,r))-\beta(\theta(p),\theta(r))=b(p)+\theta(p)b(r)-b(pr)\qquad(p,r\in P).
   $$ (eq-homomorphism-cocycles)

   In this case $b(1)=0$, and the homomorphism satisfies the conditions in (1).
1. There is a homomorphism as in (1) if and only if $f$ is a homomorphism of $\mathbb{Z}P$-modules and

   $$
   f_*[\alpha]=\theta^*[\beta]\quad\text{in }H^2(P;A).
   $$

   If $F$ is one of them and belongs to $b$, then the homomorphisms as in (1) are exactly those that belong to the functions $b+D$ with
   $D\in\mathrm{Der}(P,A)$.
1. Let $\theta$ be injective, and let $F$ be as in (1). Then $F$ is injective if and only if $f$ is injective, and $F$ is surjective if and
   only if $f$ and $\theta$ are surjective.

In particular, let $P=Q$ and $\theta=\mathrm{id}_Q$. A homomorphism $F\colon M\times_\alpha Q\to A\times_\beta Q$ that induces the identity
map of $Q$ and restricts to $f$ exists if and only if $f$ is a homomorphism of $\mathbb{Z}Q$-modules with $f_*[\alpha]=[\beta]$. It has the
form $(x,q)\mapsto(f(x)+b(q),q)$ with $f\circ\alpha-\beta=\delta^1b$. It is injective if and only if $f$ is injective, and surjective if and
only if $f$ is surjective.
:::

:::{prf:proof}
(1) For $p\in P$ we have $F(0,p)=(b(p),\theta(p))$ with exactly one $b(p)\in A$. Since $(x,p)=(x,1)(0,p)$, we get
$F(x,p)=(f(x),1)(b(p),\theta(p))=(f(x)+b(p),\theta(p))$. Conversely, the formula with $x=0$ determines $b$.

(2) Let $F$ be the map {eq}`eq-homomorphism-of-extensions`. The multiplication {eq}`eq-cocycle-multiplication` gives

$$
\begin{aligned}
F\bigl((x,p)(y,r)\bigr)&=\bigl(f(x)+f(py)+f(\alpha(p,r))+b(pr),\ \theta(pr)\bigr),\\
F(x,p)F(y,r)&=\bigl(f(x)+b(p)+\theta(p)f(y)+\theta(p)b(r)+\beta(\theta(p),\theta(r)),\ \theta(p)\theta(r)\bigr).
\end{aligned}
$$

So $F$ is a homomorphism if and only if

$$
\begin{aligned}
\bigl(f(py)-\theta(p)f(y)\bigr)+f(\alpha(p,r))-\beta(\theta(p),\theta(r))&\\
{}=b(p)+\theta(p)b(r)-b(pr)&
\end{aligned}
$$

for all $p,r\in P$ and $y\in M$. For $y=0$ this is {eq}`eq-homomorphism-cocycles`, and then the other equations say that
$f(py)=\theta(p)f(y)$. Since $\alpha$ and $\beta$ are normalised, {eq}`eq-homomorphism-cocycles` with $p=r=1$ gives $b(1)=0$. Hence
$F(x,1)=(f(x),1)$, and $F$ induces $\theta$ by its definition.

(3) Let $f$ be a homomorphism of $\mathbb{Z}P$-modules. The right side of {eq}`eq-homomorphism-cocycles` is $(\delta^1b)(p,r)$ for the
$\mathbb{Z}P$-module $A$. So a function $b$ with {eq}`eq-homomorphism-cocycles` exists if and only if the cocycles $f\circ\alpha$ and
$\beta\circ(\theta\times\theta)$ of $P$ have the same class in $H^2(P;A)$. These classes are $f_*[\alpha]$ and $\theta^*[\beta]$. Together
with (1) and (2) this proves the first statement. If $b$ is a solution of {eq}`eq-homomorphism-cocycles`, then $b'$ is a solution if and
only if $\delta^1(b'-b)=0$, that is, $(b'-b)(pr)=(b'-b)(p)+p(b'-b)(r)$ for all $p,r\in P$. This means that $b'-b\in\mathrm{Der}(P,A)$.

(4) This is {prf:ref}`lem-homomorphisms-between-extensions`(2), and the last paragraph is the special case $\theta=\mathrm{id}_Q$ of (1) to
(4).
:::

An isomorphism between two extensions need not map one kernel to the other. If it does, for instance because the kernels are characteristic
subgroups that are defined in the same way, then the groups can be compared by means of their classes.

:::{prf:corollary} Isomorphisms that preserve the kernels
:label: cor-isomorphic-extensions

Let $E$ be an extension of a group $Q$ by a $\mathbb{Z}Q$-module $A$, and let $E'$ be an extension of a group $Q'$ by a
$\mathbb{Z}Q'$-module $A'$, with the maps $\iota\colon A\to E$ and $\iota'\colon A'\to E'$. There is an isomorphism $F\colon E\to E'$ with
$F(\iota(A))=\iota'(A')$ if and only if there are an isomorphism $\theta\colon Q\to Q'$ of groups and an isomorphism $f\colon A\to A'$ of
abelian groups with $f(qa)=\theta(q)f(a)$ for all $q\in Q$ and $a\in A$ and

$$
f_*[E]=\theta^*[E']\quad\text{in }H^2(Q;A'),
$$

where $q\in Q$ acts on $A'$ as $\theta(q)$.
:::

:::{prf:proof}
By {prf:ref}`thm-extensions-second-cohomology`(1) we can take $E=A\times_\alpha Q$ and $E'=A'\times_\beta Q'$ with normalised $2$-cocycles
$\alpha$ and $\beta$, and then $[E]=[\alpha]$ and $[E']=[\beta]$. An isomorphism $F$ with $F(\iota(A))=\iota'(A')$ restricts to an
isomorphism $f\colon A\to A'$ of the kernels and induces an isomorphism $\theta\colon Q\to Q'$ of the quotients.
{prf:ref}`prop-homomorphisms-of-extensions`(3) shows that $f$ and $\theta$ have the stated properties. Conversely, for $f$ and $\theta$ with
these properties the same proposition gives a homomorphism $F\colon E\to E'$ with $F\circ\iota=\iota'\circ f$ that induces $\theta$. By
{prf:ref}`lem-homomorphisms-between-extensions`(1) it is an isomorphism, and $F(\iota(A))=\iota'(f(A))=\iota'(A')$.
:::

:::{prf:proposition} Pull-backs, push-forwards, and sums
:label: prop-change-of-kernel-and-quotient

Let $Q$ be a group, $A$ a $\mathbb{Z}Q$-module, and $1\to A\xrightarrow{\iota}E\xrightarrow{\pi}Q\to1$ an extension of $Q$ by the
$\mathbb{Z}Q$-module $A$.

1. Let $\theta\colon P\to Q$ be a homomorphism of groups. The group

   $$
   \theta^*E=\{(e,p)\in E\times P:\pi(e)=\theta(p)\}
   $$

   with the maps $a\mapsto(\iota(a),1)$ and $(e,p)\mapsto p$ is an extension of $P$ by $A$, on which $p\in P$ acts as $\theta(p)$. Its class
   is $\theta^*[E]\in H^2(P;A)$. If $\theta$ is the inclusion of a subgroup $P$ of $Q$, then $(e,p)\mapsto e$ is an isomorphism from
   $\theta^*E$ to $\pi^{-1}(P)$.
1. Let $\theta\colon P\to Q$ be a homomorphism of groups. There is a homomorphism $\lambda\colon P\to E$ with $\pi\circ\lambda=\theta$ if
   and only if $\theta^*[E]=0$ in $H^2(P;A)$.
1. Let $f\colon A\to A'$ be a homomorphism of $\mathbb{Z}Q$-modules. There are an extension $E'$ of $Q$ by the $\mathbb{Z}Q$-module $A'$ and
   a homomorphism $F\colon E\to E'$ that restricts to $f$ on the kernels and induces the identity map of $Q$. The extension $E'$ is unique
   up to equivalence, and its class is $f_*[E]$.
1. Let $E_1$ be another extension of $Q$ by the $\mathbb{Z}Q$-module $A$, with the projection $\pi_1\colon E_1\to Q$. Then $\{(e,e_1)\in
   E\times E_1:\pi(e)=\pi_1(e_1)\}$ is an extension of $Q$ by $A\oplus A$, and (3) for the homomorphism $A\oplus A\to A$, $(x,y)\mapsto
   x+y$, gives an extension of $Q$ by $A$ with the class $[E]+[E_1]$.
:::

:::{prf:proof}
(1) The set $\theta^*E$ is a subgroup of $E\times P$. The projection to $P$ is surjective because $\pi$ is, and its kernel is
$\{(e,1):\pi(e)=1\}$, which is the image of $A$. For $(e,p)\in\theta^*E$ we have $(e,p)(\iota(a),1)(e,p)^{-1}=(\iota(\theta(p)a),1)$. So $p$
acts as $\theta(p)$. Let $s$ be a normalised section of $E$. Then $s_1(p)=(s(\theta(p)),p)$ is a normalised section of $\theta^*E$, and

$$
s_1(p)s_1(r)=\bigl(\iota(\beta_s(\theta(p),\theta(r))),1\bigr)\,s_1(pr).
$$

Its cocycle is $\beta_s\circ(\theta\times\theta)$, and so the class is $\theta^*[E]$. If $\theta$ is an inclusion, then the elements of
$\theta^*E$ are the pairs $(e,\pi(e))$ with $e\in\pi^{-1}(P)$.

(2) The splittings of $\theta^*E$ are the maps $p\mapsto(\lambda(p),p)$, where $\lambda\colon P\to E$ is a homomorphism with
$\pi\circ\lambda=\theta$. By (1) and {prf:ref}`thm-extensions-second-cohomology`(4) a splitting exists if and only if $\theta^*[E]=0$.

(3) By {prf:ref}`thm-extensions-second-cohomology`(1) we can take $E=A\times_\beta Q$ with a normalised $2$-cocycle $\beta$. The function
$f\circ\beta$ is a normalised $2$-cocycle with values in $A'$. By {prf:ref}`prop-homomorphisms-of-extensions`(2), with
$\theta=\mathrm{id}_Q$ and $b=0$, the map $(x,q)\mapsto(f(x),q)$ is a homomorphism from $E$ to $E'=A'\times_{f\circ\beta}Q$. The class of
$E'$ is $[f\circ\beta]=f_*[E]$. Let $E''$ be any extension of $Q$ by the $\mathbb{Z}Q$-module $A'$ with such a homomorphism $E\to E''$. We
can take $E''=A'\times_{\beta''}Q$, and {prf:ref}`prop-homomorphisms-of-extensions`(3) gives $[E'']=f_*[E]$. So $E''$ is equivalent to $E'$
by {prf:ref}`thm-extensions-second-cohomology`(3).

(4) The set is a subgroup of $E\times E_1$ that maps onto $Q$, and the kernel of this map is $\iota(A)\times\iota_1(A)$, where $\iota_1$ is
the inclusion that belongs to $E_1$. The action of $Q$ on $A\oplus A$ is the given one on both summands. Let $s$ and $s_1$ be normalised
sections of $E$ and $E_1$ with the cocycles $\beta$ and $\beta_1$. Then $q\mapsto(s(q),s_1(q))$ is a normalised section with the cocycle
$(\beta,\beta_1)$. By (3) the extension of $Q$ by $A$ has the class of $\beta+\beta_1$, which is $[E]+[E_1]$.
:::

The extension in (4) is called the *Baer sum* of $E$ and $E_1$. It is determined up to equivalence by (3), without the use of sections or
cocycles.

(sec-extensions-of-finite-groups)=
## Extensions of finite groups

:::{prf:proposition} Extensions of a finite group
:label: prop-extensions-of-finite-groups

Let $Q$ be a finite group of order $m$, let $A$ be a $\mathbb{Z}Q$-module, and let $\beta$ be a normalised $2$-cocycle of $Q$ with values in
$A$. Let

$$
b(q)=\sum_{u\in Q}\beta(q,u)\qquad(q\in Q).
$$

1. We have $b(1)=0$ and $m\beta=\delta^1b$. In particular $m[E]=0$ in $H^2(Q;A)$ for every extension $E$ of $Q$ by the $\mathbb{Z}Q$-module
   $A$.
1. The map

   $$
   A\times_\beta Q\to A\rtimes Q,\qquad(x,q)\mapsto(mx+b(q),q),
   $$

   is a homomorphism. It is injective if and only if $A$ has no element $a\ne0$ with $ma=0$. The index of its image in $A\rtimes Q$ is equal
   to the index of $mA$ in $A$. If $A$ is a free abelian group of finite rank $r$, the map is injective, and the index is $m^r$.
1. If the abelian group $A$ is finitely generated, there are only finitely many extensions of $Q$ by the $\mathbb{Z}Q$-module $A$ up to
   equivalence.
:::

:::{prf:proof}
(1) We have $\beta(1,u)=0$ for all $u$, and so $b(1)=0$. We take the sum of the equations {eq}`eq-cocycle-identity` over all $u\in Q$. Since
$tu$ runs through $Q$ with $u$, it is

$$
qb(t)-b(qt)+b(q)-m\beta(q,t)=0.
$$

This says that $m\beta=\delta^1b$. By {prf:ref}`thm-extensions-second-cohomology`(1) every extension of $Q$ by the $\mathbb{Z}Q$-module $A$
has the class of such a cocycle.

(2) Multiplication by $m$ is a homomorphism $f\colon A\to A$ of $\mathbb{Z}Q$-modules, and $f\circ\beta-0=\delta^1b$ by (1). By
{prf:ref}`prop-homomorphisms-of-extensions`, applied to the cocycles $\beta$ and $0$ and to $\theta=\mathrm{id}_Q$, the map is a
homomorphism, and it is injective if and only if $f$ is. Let $J$ be its image, and identify $A$ with the subgroup $A\times\{1\}$ of
$A\rtimes Q$. Since the map induces the identity of $Q$, we have $AJ=A\rtimes Q$ and $A\cap J=mA$. The map $A/(A\cap J)\to(A\rtimes Q)/J$ of
the sets of left cosets that is induced by the inclusion is injective, and it is surjective because $AJ=A\rtimes Q$. So the index of $J$ is
that of $mA$ in $A$. For $A\cong\mathbb{Z}^r$ it is $m^r$.

(3) By {prf:ref}`thm-homology-finite-groups`(3) the group $H^2(Q;A)$ is finite. The assertion follows from
{prf:ref}`thm-extensions-second-cohomology`(3).
:::

:::{prf:corollary} Kernels on which the order of the quotient is invertible
:label: cor-extensions-invertible-order

Let $Q$ be a finite group, and let $A$ be a $\mathbb{Z}Q$-module on which multiplication by the order of $Q$ is bijective. This holds for
example if $A$ is finite and the orders of $A$ and $Q$ are coprime. Then every extension of $Q$ by the $\mathbb{Z}Q$-module $A$ splits, and
any two complements of the kernel are conjugate by an element of the kernel.
:::

:::{prf:proof}
Let $m$ be the order of $Q$. If $A$ is finite and its order is coprime to $m$, then an element $a\in A$ with $ma=0$ has an order that
divides $m$ and the order of $A$, so $a=0$. Hence multiplication by $m$ is injective on the finite set $A$, and it is bijective. In general,
$H^1(Q;A)=0$ and $H^2(Q;A)=0$ by {prf:ref}`thm-homology-finite-groups`(2). So an extension $E$ splits by
{prf:ref}`thm-extensions-second-cohomology`(4), and we can take $E=A\rtimes Q$. By {prf:ref}`prop-splittings-first-cohomology`(2) any two
splittings are conjugate by an element of $A$. The complements of the kernel are the images of the splittings by
{prf:ref}`prop-split-extensions`(3).
:::

For a finite cyclic quotient and a given action on the kernel, an extension is determined up to equivalence by one element of the kernel. If
$Q$ is infinite cyclic, every extension of $Q$ splits: one maps a generator $t$ to an element of $\pi^{-1}(t)$.

:::{prf:proposition} Extensions of a finite cyclic group
:label: prop-extensions-cyclic-quotient

Let $Q$ be a cyclic group of finite order $m\ge1$ with the generator $t$, and let $A$ be a $\mathbb{Z}Q$-module. For $a\in A$ let
$Na=a+ta+\dots+t^{m-1}a$. Then $NA=\{Na:a\in A\}$ is a subgroup of $A^Q=\{a\in A:ta=a\}$.

1. Let $1\to A\xrightarrow{\iota}E\xrightarrow{\pi}Q\to1$ be an extension of $Q$ by the $\mathbb{Z}Q$-module $A$, and let $e\in E$ with
   $\pi(e)=t$. Then $e^m=\iota(d)$ for an element $d\in A^Q$, and $(\iota(a)e)^m=\iota(Na+d)$ for all $a\in A$. So the class $d(E)=d+NA$ in
   $A^Q/NA$ does not depend on $e$.
1. Two extensions $E$ and $E'$ of $Q$ by the $\mathbb{Z}Q$-module $A$ are equivalent if and only if $d(E)=d(E')$, and every element of
   $A^Q/NA$ is equal to $d(E)$ for some $E$.
1. The extension $E$ splits if and only if there is an element $e\in E$ with $\pi(e)=t$ and $e^m=1$, and if and only if $d(E)=0$.
:::

:::{prf:proof}
Since $t^m=1$, we have $t(Na)=Na$. So $NA\subseteq A^Q$.

(1) We have $\pi(e^m)=t^m=1$, so $e^m=\iota(d)$ for some $d\in A$. The elements $e$ and $e^m$ commute, and hence
$\iota(td)=e\,\iota(d)\,e^{-1}=\iota(d)$ and $d\in A^Q$. Moreover

$$
(\iota(a)e)^m=\iota(a)\cdot e\iota(a)e^{-1}\cdot e^2\iota(a)e^{-2}\cdots e^{m-1}\iota(a)e^{-(m-1)}\cdot e^m=\iota(Na+d).
$$

The elements of $\pi^{-1}(t)$ are the elements $\iota(a)e$ with $a\in A$.

(2) Let $F\colon E\to E'$ be an equivalence. Then $\pi'(F(e))=t$ and $F(e)^m=F(\iota(d))=\iota'(d)$, so $d(E')=d(E)$. Conversely, let
$d(E)=d(E')$. By (1) we can choose $e\in E$ and $e'\in E'$ over $t$ with $e^m=\iota(d)$ and $e'^m=\iota'(d)$ for the same $d\in A^Q$. Every
element of $E$ is equal to $\iota(x)e^i$ for exactly one pair $(x,i)$ with $x\in A$ and $0\le i<m$. For $0\le i,j<m$ we have

$$
\iota(x)e^i\,\iota(y)e^j=
\begin{cases}
\iota(x+t^iy)\,e^{i+j}&\text{if }i+j<m,\\
\iota(x+t^iy+d)\,e^{i+j-m}&\text{if }i+j\ge m.
\end{cases}
$$

The same formula holds in $E'$. So $F(\iota(x)e^i)=\iota'(x)e'^i$ for $x\in A$ and $0\le i<m$ defines a homomorphism $F\colon E\to E'$, and
it is an equivalence by {prf:ref}`lem-homomorphisms-between-extensions`(1).

It remains to find an extension for a given $d\in A^Q$. If $m=1$, then $A^Q/NA=0$ and there is nothing to prove. Let $m\ge2$. For $0\le
i,j<m$ let $\beta(t^i,t^j)=0$ if $i+j<m$, and $\beta(t^i,t^j)=d$ if $i+j\ge m$. For $q=t^i$ with $0\le i<m$ we write $\varrho(q)=i$. Then
$\beta(q,u)=c(q,u)d$ with the integer $c(q,u)=(\varrho(q)+\varrho(u)-\varrho(qu))/m$. We have $c(q,1)=c(1,q)=0$, and in the sum

$$
c(u,v)-c(qu,v)+c(q,uv)-c(q,u)
$$

all values of $\varrho$ cancel, so it is $0$. Since $qd=d$ for all $q\in Q$, the function $\beta$ is a normalised $2$-cocycle. Let
$E=A\times_\beta Q$ and $e=(0,t)$. By induction $e^i=(0,t^i)$ for $1\le i<m$, and $e^m=(0,t^{m-1})(0,t)=(\beta(t^{m-1},t),1)=(d,1)$. So
$d(E)=d+NA$.

(3) If $s$ is a splitting, then $e=s(t)$ satisfies $e^m=s(t^m)=1$. If such an $e$ exists, then $d(E)=0$ by (1). If $d(E)=0$, let
$e\in\pi^{-1}(t)$ and $e^m=\iota(d)$. There is an $a\in A$ with $Na=-d$, and $e_1=\iota(a)e$ satisfies $\pi(e_1)=t$ and $e_1^m=1$ by (1). So
$t^i\mapsto e_1^i$ is a well-defined homomorphism from $Q$ to $E$, and it is a splitting.
:::

By {prf:ref}`thm-extensions-second-cohomology` the proposition is in accordance with the isomorphism $H^2(Q;A)\cong A^Q/NA$ for finite
cyclic groups (compare {prf:ref}`ex-homology-cyclic-groups`).

:::{prf:example} Equivalence classes and isomorphism classes
:label: ex-extensions-cyclic-quotient

1. Let $p$ be a prime number, and let $C_p$ act trivially on $A=\mathbb{Z}/p$. Then $A^{C_p}=A$ and $NA=pA=0$. By
   {prf:ref}`prop-extensions-cyclic-quotient` there are $p$ classes of extensions of $C_p$ by $A$. For $d(E)=0$ the extension splits, and
   $E\cong C_p\times C_p$. For $d(E)\ne0$ an element $e$ over the generator has $e^p\ne1$ and $e^{p^2}=1$. So $E$ is cyclic of order $p^2$.
   The $p-1$ classes with $d(E)\ne0$ are different, but the groups $E$ are isomorphic.
1. Let the element $t$ of order $2$ in $C_2$ act on $A=\mathbb{Z}/4$ by $ta=-a$. Then $A^{C_2}=\{0,2\}$ and $NA=0$, so there are two
   classes. The class $0$ belongs to the dihedral group $A\rtimes C_2$ of order $8$. The quaternion group $\{\pm1,\pm i,\pm j,\pm k\}$ is an
   extension with $\iota(1)=i$, in which $j$ lies over $t$, since $jij^{-1}=i^{-1}$. Here $j^2=-1=\iota(2)$, so it belongs to the other
   class. By {prf:ref}`prop-extensions-cyclic-quotient`(1) all elements $e$ over $t$ satisfy $e^2=\iota(2)$, so $-1$ is its only element of
   order $2$.
1. Let $m\ge1$, and let $C_m$ act trivially on $\mathbb{Z}$. Then $NA=m\mathbb{Z}$, and the classes are the elements of $\mathbb{Z}/m$. Let
   $E$ be the extension of the class of $d\in\mathbb{Z}$, let $a=\iota(1)$, and let $e$ be an element over the generator with $e^m=a^d$. The
   group $E$ is generated by the commuting elements $a$ and $e$. If $a^xe^i=1$ with $x,i\in\mathbb{Z}$, then $i=mj$ for some
   $j\in\mathbb{Z}$, and $x=-dj$. So $E\cong\mathbb{Z}^2/\mathbb{Z}(-d,m)$. Let $g>0$ be the greatest common divisor of $d$ and $m$. The
   vector $(-d/g,m/g)$ is an element of a basis of $\mathbb{Z}^2$, and hence $E\cong\mathbb{Z}\times\mathbb{Z}/g$. So $E$ is torsion-free if
   and only if $d$ and $m$ are coprime. For $d=1$ this is the extension $0\to\mathbb{Z}\xrightarrow{m}\mathbb{Z}\to\mathbb{Z}/m\to0$.
:::

:::{prf:example} Inversion on a free abelian group
:label: ex-semidirect-dihedral

Let $s\ge1$, and let $C_2=\{1,t\}$ act on $\mathbb{Z}^s$ by $tv=-v$. Let $H=\mathbb{Z}^s\rtimes C_2$. For $s=1$ this is the infinite
dihedral group.

1. We have $(v,t)^2=(v-v,1)=(0,1)$ for all $v\in\mathbb{Z}^s$, and $(v,1)^2=(2v,1)$. So the elements of order $2$ in $H$ are exactly the
   elements $(v,t)$ with $v\in\mathbb{Z}^s$.
1. For $v,w\in\mathbb{Z}^s$ we have $(v,t)(w,t)=(v-w,1)$ and $(w,t)(v,t)=(w-v,1)$. So two elements of order $2$ commute if and only if they
   are equal, and $H$ has no subgroup that is isomorphic to $C_2\times C_2$.
1. Let $k\ge1$, let $v_1,\dots,v_k\in\mathbb{Z}^s$, and let $J$ be the subgroup of $H$ that is generated by $(v_1,t),\dots,(v_k,t)$. Let $U$
   be the subgroup of $\mathbb{Z}^s$ that is generated by the differences $v_i-v_1$ with $2\le i\le k$. Then

   $$
   J=\{(u,1):u\in U\}\cup\{(u+v_1,t):u\in U\}.
   $$

   Indeed, the right side contains $(v_i,t)$ for all $i$, and it is closed under multiplication and inversion, because
   $(u+v_1,t)(w,1)=(u-w+v_1,t)$ and $(u+v_1,t)(w+v_1,t)=(u-w,1)$. It is contained in $J$, since $(v_i-v_1,1)=(v_i,t)(v_1,t)$. So the
   elements $v$ with $(v,1)\in J$ form the free abelian group $U$, whose rank is at most $k-1$.
1. We have $(\mathbb{Z}^s)^{C_2}=0$. So every extension of $C_2$ by the module $\mathbb{Z}^s$ with this action splits by
   {prf:ref}`prop-extensions-cyclic-quotient`(3), and it is equivalent to $H$ by {prf:ref}`thm-extensions-second-cohomology`(4). The
   complements of $\mathbb{Z}^s$ in $H$ are the images of the splittings by {prf:ref}`prop-split-extensions`(3). These are the groups
   $\{(0,1),(v,t)\}$, and $(a,1)(v,t)(a,1)^{-1}=(v+2a,t)$. So they form $2^s$ classes under conjugation by elements of $\mathbb{Z}^s$. This
   is the order of $H^1(C_2;\mathbb{Z}^s)$, in accordance with {prf:ref}`prop-splittings-first-cohomology`.
:::

(sec-presentations-of-extensions)=
## Presentations

A presentation of an extension can be written down if presentations of the kernel and of the quotient are known, together with the values of
some words. In the following statement the kernel need not be abelian.

:::{prf:proposition} Presentation of an extension
:label: prop-presentation-of-extension

Let $1\to N\xrightarrow{\iota}E\xrightarrow{\pi}Q\to1$ be an extension of groups. Let $\langle X\mid R\rangle$ be a presentation of $N$ with
the homomorphism $\kappa\colon F(X)\to N$, and let $\langle Y\mid S\rangle$ be a presentation of $Q$ with the homomorphism $\mu\colon
F(Y)\to Q$, where $X$ and $Y$ are disjoint. For every $y\in Y$ choose $e_y\in E$ with $\pi(e_y)=\mu(y)$, and let $\varepsilon\colon F(Y)\to
E$ be the homomorphism with $\varepsilon(y)=e_y$. Choose

1. for every $\sigma\in S$ an element $u_\sigma\in F(X)$ with $\iota(\kappa(u_\sigma))=\varepsilon(\sigma)$;
1. for every $x\in X$ and $y\in Y$ an element $v_{x,y}\in F(X)$ with $\iota(\kappa(v_{x,y}))=e_y\,\iota(\kappa(x))\,e_y^{-1}$.

These elements exist, and $E$ has the presentation

$$
\bigl\langle X\cup Y\bigm|R\cup\{\sigma u_\sigma^{-1}:\sigma\in S\}\cup\{yxy^{-1}v_{x,y}^{-1}:x\in X,\ y\in Y\}\bigr\rangle
$$

with the homomorphism $F(X\cup Y)\to E$ that maps $x\in X$ to $\iota(\kappa(x))$ and $y\in Y$ to $e_y$. If the presentations of $N$ and $Q$
are finite, then so is this one.
:::

:::{prf:proof}
We have $\pi\circ\varepsilon=\mu$, and so $\varepsilon(\sigma)\in\ker\pi=\iota(N)$ for $\sigma\in S$. The subgroup $\iota(N)$ is normal in
$E$. Since $\kappa$ is surjective, the elements $u_\sigma$ and $v_{x,y}$ exist.

Let $T\subseteq F(X\cup Y)$ be the set of the relators in the statement, and let $G$ be the quotient of $F(X\cup Y)$ by the normal closure
of $T$. We write $\overline w$ for the image of $w\in F(X\cup Y)$ in $G$. The homomorphism $F(X\cup Y)\to E$ in the statement maps the
elements of $T$ to $1$. So it induces a homomorphism $\rho\colon G\to E$. We show that $\rho$ is bijective.

*The subgroup generated by $X$.* Since $R\subseteq T$, {prf:ref}`thm-von-dyck` gives a homomorphism $j\colon N\to G$ with
$j(\kappa(x))=\overline x$ for $x\in X$. Let $B=j(N)$. It is the subgroup of $G$ that is generated by the elements $\overline x$ with $x\in
X$, and it contains $\overline w$ for all $w\in F(X)$. The homomorphisms $\rho\circ j$ and $\iota$ agree on the generators $\kappa(x)$ of
$N$. So $\rho\circ j=\iota$. Hence $\rho$ is injective on $B$, and $\rho(B)=\iota(N)$.

*$B$ is normal in $G$.* Let $y\in Y$. For $x\in X$ we have $\overline y\,\overline x\,\overline y^{-1}=\overline{v_{x,y}}\in B$. So
$\overline yB\overline y^{-1}\subseteq B$. Conversely let $g\in B$. The element $\rho(\overline y^{-1}g\overline y)=e_y^{-1}\rho(g)e_y$ is
in $\iota(N)=\rho(B)$, so it is equal to $\rho(g')$ for some $g'\in B$. Then $\rho(g)=\rho(\overline yg'\overline y^{-1})$, where $g$ and
$\overline yg'\overline y^{-1}$ are in $B$. Since $\rho$ is injective on $B$, we get $g=\overline yg'\overline y^{-1}$. Therefore $\overline
yB\overline y^{-1}=B$. The elements $\overline x\in B$ also normalise $B$, and $G$ is generated by all $\overline x$ and $\overline y$. So
$B$ is normal in $G$.

*The kernel of $\rho$.* The homomorphism $\pi\circ\rho$ maps $B$ to $1$. It induces a homomorphism $\tau\colon G/B\to Q$ with
$\tau(\overline yB)=\mu(y)$ for $y\in Y$. For $\sigma\in S$ we have $\overline\sigma=\overline{u_\sigma}\in B$. So by
{prf:ref}`thm-von-dyck` there is a homomorphism $\lambda\colon Q\to G/B$ with $\lambda(\mu(y))=\overline yB$ for $y\in Y$. It is surjective,
because the elements $\overline yB$ generate $G/B$. Since $\tau\circ\lambda$ is the identity on the generators $\mu(y)$ of $Q$, it is the
identity map of $Q$. So $\lambda$ is also injective, and $\tau=\lambda^{-1}$ is injective. Let $g\in G$ with $\rho(g)=1$. Then $\tau(gB)=1$,
so $g\in B$, and $g=1$ because $\rho$ is injective on $B$.

*The image of $\rho$.* It contains $\iota(N)$, and it is mapped onto $Q$ by $\pi$, because it contains all $e_y$. So it is equal to $E$.
:::

In the notation of the proof, the relators $yxy^{-1}v_{x,y}^{-1}$ alone say only that $\overline yB\overline y^{-1}\subseteq B$. For
arbitrary elements $v_{x,y}\in F(X)$ this inclusion can be proper. For example, let $X=\{x\}$, $Y=\{y\}$, and $v_{x,y}=x^2$, and let $R$ and
$S$ be empty. The maps $\xi(z)=z+1$ and $\eta(z)=2z$ of $\mathbb{Q}$ satisfy $\eta\xi\eta^{-1}=\xi^2$, but $\eta^{-1}\xi\eta$ is the map
$z\mapsto z+1/2$, which is not a power of $\xi$. So $\overline y^{-1}\,\overline x\,\overline y$ is not in $B$. In the proposition the
elements $v_{x,y}$ come from an extension, and equality holds because conjugation by $e_y$ is an automorphism of $\iota(N)$.

:::{prf:corollary} Presentation from a cocycle
:label: cor-presentation-from-cocycle

Let $Q$ be a group, and let $A$ be a $\mathbb{Z}Q$-module that is a free abelian group with the basis $e_1,\dots,e_n$, where $n\ge0$. Let
$\beta$ be a normalised $2$-cocycle of $Q$ with values in $A$. For $v=\sum_iv_ie_i\in A$ with $v_i\in\mathbb{Z}$ we write
$a^v=a_1^{v_1}a_2^{v_2}\cdots a_n^{v_n}$. The group $A\times_\beta Q$ has the presentation with the generators $a_1,\dots,a_n$ and $t_q$ for
$q\in Q$ and the relations

$$
\begin{aligned}
a_ia_j&=a_ja_i&&(1\le i<j\le n),\\
t_qa_it_q^{-1}&=a^{qe_i}&&(1\le i\le n,\ q\in Q),\\
t_qt_r&=a^{\beta(q,r)}\,t_{qr}&&(q,r\in Q),
\end{aligned}
$$

where $a_i$ is mapped to $(e_i,1)$ and $t_q$ to $(0,q)$. It is finite if $Q$ is finite. In the presented group $t_1=1$, and every element is
equal to $a^vt_q$ for exactly one $v\in A$ and one $q\in Q$.
:::

:::{prf:proof}
A relation $w=w'$ stands for the relator $ww'^{-1}$. Let $X=\{a_1,\dots,a_n\}$, and let $R$ be the set of the relators $a_ia_j(a_ja_i)^{-1}$
with $i<j$. The group $\langle X\mid R\rangle$ is abelian. So each of its elements is equal to $a^v$ for some $v\in A$, and the homomorphism
to $A$ that maps $a_i$ to $e_i$ maps $a^v$ to $v$. So it is an isomorphism, and $\langle X\mid R\rangle$ is a presentation of $A$.

Let $Y=\{t_q:q\in Q\}$, and let $S$ be the set of the relators $t_qt_rt_{qr}^{-1}$ with $q,r\in Q$. In the group $\langle Y\mid S\rangle$ we
have $t_1t_1=t_1$, so $t_1=1$, and $t_qt_{q^{-1}}=1$. Hence every product of generators and their inverses is equal to one of the elements
$t_q$. The homomorphism to $Q$ that maps $t_q$ to $q$ is therefore an isomorphism, and $\langle Y\mid S\rangle$ is a presentation of $Q$.

We apply {prf:ref}`prop-presentation-of-extension` to the extension $A\times_\beta Q$ with the elements $(0,q)$ over $q$. By
{prf:ref}`lem-group-of-a-cocycle`(3) we have $(0,q)(0,r)(0,qr)^{-1}=(\beta(q,r),1)$, and $(0,q)(e_i,1)(0,q)^{-1}=(qe_i,1)$ by
{prf:ref}`lem-group-of-a-cocycle`(2). So we can take the words $a^{\beta(q,r)}$ and $a^{qe_i}$ in the proposition. Its relators are
$a_ia_j(a_ja_i)^{-1}$, $t_qt_rt_{qr}^{-1}(a^{\beta(q,r)})^{-1}$, and $t_qa_it_q^{-1}(a^{qe_i})^{-1}$. These are the relators of the
statement.

The relation with $q=r=1$ gives $t_1=1$, since $\beta(1,1)=0$. The isomorphism with $A\times_\beta Q$ maps $a^vt_q$ to $(v,1)(0,q)=(v,q)$.
This proves the last statement.
:::

% history

The idea of factor sets appears in Hölder's paper of 1893 on the groups of order $p^3$, $pq^2$, $pqr$, and $p^4$ {cite:p}`Holder1893`, and
again in Schur's paper of 1904 on projective representations {cite:p}`Schur1904`. The first systematic treatment is that of Schreier in 1926
{cite:p}`Schreier1926`, who did not assume that the kernel is abelian. This account follows Weibel (p. 806 of {cite}`Weibel1999`). Robinson
also says that the classical theory of group extensions was developed by Hölder and Schreier (p. 310 of {cite}`Robinson1996`).

Baer treated extensions in 1934 without factor sets and observed that for an abelian kernel the factor sets can be added, so that the
extensions form an abelian group {cite:p}`Baer1934`, (p. 806 of {cite}`Weibel1999`). Eilenberg and Mac Lane studied the extensions of one
abelian group by another in 1942, with applications to the homology of spaces (Chapter II, pp. 766–771 of
{cite}`EilenbergMacLane1942Extensions`). They defined the cohomology of groups in an announcement of 1943 and in a paper of 1945
{cite:p}`EilenbergMacLane1945Relations`. Independently Eckmann defined it in 1945 {cite:p}`Eckmann1945`. By the account of Weibel (p. 807 of
{cite}`Weibel1999`), both papers show that $H^2(Q;A)$ classifies the extensions. So the content of
{prf:ref}`thm-extensions-second-cohomology` is older than the notion of cohomology in terms of which it is stated here. Extensions with a
kernel that is not abelian were treated by Eilenberg and Mac Lane in 1947 {cite:p}`EilenbergMacLane1947`, and the book of Brown contains an
account (Section IV.6, pp. 104–106 of {cite}`Brown1982`).

The proofs of {prf:ref}`lem-group-of-a-cocycle`, {prf:ref}`thm-extensions-second-cohomology`, and
{prf:ref}`prop-splittings-first-cohomology` follow the books of Brown (Sections IV.2 and IV.3 of {cite}`Brown1982`) and Mac Lane (Section
IV.4 of {cite}`MacLane1995`). The functorial properties of {prf:ref}`prop-change-of-kernel-and-quotient` are exercises in these books and in
the book of Weibel (Section 6.6 of {cite}`Weibel1994`). For finite kernels, {prf:ref}`cor-extensions-invertible-order` is the abelian case
of the theorem of Schur and Zassenhaus, which says that a normal subgroup of a finite group whose order is coprime to its index has a
complement, and that any two complements are conjugate (9.1.2, p. 253 of {cite}`Robinson1996`). The direct construction for cyclic quotients
in {prf:ref}`prop-extensions-cyclic-quotient` is in the book of Mac Lane (p. 110 of {cite}`MacLane1995`). That an extension of a finitely
presented group by a finitely presented group is finitely presented is attributed to P. Hall by Robinson (2.2.4, p. 53 of
{cite}`Robinson1996`).

The description of homomorphisms between extensions with free abelian kernels in {prf:ref}`prop-homomorphisms-of-extensions`, the
presentation of {prf:ref}`cor-presentation-from-cocycle` for finite quotients, and the first three items of
{prf:ref}`ex-semidirect-dihedral` are taken from a preprint of Lupini on epimorphisms onto finitely generated groups with an abelian
subgroup of finite index {cite:p}`LupiniEpimorphism2026`. This preprint has not been refereed. The statements are proved here in full.

% formalisation-note

In Lean, Mathlib defines semidirect products in `Mathlib/GroupTheory/SemidirectProduct.lean` by Chris Hughes. It defines group extensions,
their equivalences, sections, and splittings, and proves that a split extension is equivalent to a semidirect product, in the files
`Mathlib/GroupTheory/GroupExtension/Defs.lean` and `Mathlib/GroupTheory/GroupExtension/Basic.lean` by Yudai Yamazaki. The values of a
cocycle in {prf:ref}`lem-normalised-cocycles`(1) are in `Homological/GroupCohomology/LowDegree.lean` by Amelia Livingston and Joël Riou, in
the part of Mathlib on representation theory. The file `Mathlib/GroupTheory/SchurZassenhaus.lean` by Thomas Browning proves the existence of
complements in the theorem of Schur and Zassenhaus. For solvable kernels the conjugacy is in `TauCeti/GroupTheory/Complement/Conjugacy.lean`
by the Tau Ceti contributors. The files of the directory `TauCeti/GroupTheory/GroupExtension`, by the same contributors, contain normalised
cocycles under the name of factor sets, the group of a factor set (`Of/FactorSet.lean`), the factor set of a section
(`FactorSetOfSection.lean`), the classification of extensions by cohomology classes (`Cohomology.lean`), the images of splittings as
complements (`Splitting.lean`), the relation between splittings and the first cohomology set (`NonabelianH1.lean`), pull-backs
(`Pullback.lean`), a splitting criterion for cyclic quotients (`Cyclic.lean`), and, in `LiftObstruction.lean`, the obstruction to lifting a
homomorphism through a central extension. In this code the kernel is written multiplicatively, and the class in the second cohomology group
is defined for groups and modules in the lowest universe. The description of all homomorphisms in
{prf:ref}`prop-homomorphisms-of-extensions`, the Baer sum, and the presentations of the last section are not covered by the linked
declarations.
