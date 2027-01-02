(sec-products-of-alternating-maps)=
# Products of alternating maps

The product of an alternating map of $p$ variables and an alternating map of $q$ variables is an alternating map of $p+q$ variables: the
variables are distributed to the two factors in all possible ways, and the resulting terms are added with signs. For two linear forms
$\varphi$ and $\psi$ this gives

$$
(\varphi\wedge\psi)(x,y)=\varphi(x)\psi(y)-\varphi(y)\psi(x),
$$

a determinant with two rows. For more linear forms the product is a larger determinant.

The sum over all permutations of the variables gives an alternating map as well, but it counts every term of the product $p!\,q!$ times.
The product is defined here by a sum that has each term only once. So nothing has to be divided by a factorial, and the product makes sense
for modules over every commutative ring, also in positive characteristic.

This page contains the alternatisation of a multilinear map ({prf:ref}`def-alternatisation-of-a-multilinear-map`) and its rules
({prf:ref}`prop-alternatisation-of-multilinear-maps`); the product of alternating maps with values in modules
({prf:ref}`def-product-of-alternating-maps`), which is alternating and is related to the alternatisation by the factor $p!\,q!$
({prf:ref}`thm-product-of-alternating-maps`); the exchange of the factors and the associative law
({prf:ref}`prop-exchange-and-associativity-of-products-of-alternating-maps`); products of linear maps, their relation to
determinants, and the expansion of an alternating map with respect to a basis
({prf:ref}`prop-products-of-linear-maps-and-determinants`); the contraction with a vector and its product rule
({prf:ref}`prop-contraction-of-alternating-maps`); alternating sums over the place of a variable
({prf:ref}`prop-alternating-sums-of-alternating-maps`); and the comparison of the algebra of alternating forms with the exterior
algebra of the dual module ({prf:ref}`thm-exterior-algebra-of-the-dual-and-alternating-forms`).

The exterior algebra of a module is the topic of [](#sec-exterior-algebra). Bounded alternating maps on normed spaces, with the norms
of the alternatisation, of the contraction, and of the alternating sum, are on [](#sec-bounded-alternating-maps). The statements of
this page are algebraic and hold over every commutative ring. The product of alternating maps is on neither of these two pages.

**Conventions.** On this page $R$ is a commutative ring with unit element, which may be the zero ring, and modules are modules over
$R$. The module of the linear maps from $M$ to $N$ is $\operatorname{Hom}(M,N)$, and $M^*=\operatorname{Hom}(M,R)$ is the dual module. The
tensor product is $N\otimes P=N\otimes_RP$. The number of elements of a finite set $S$ is $|S|$, and $\operatorname{sgn}(\sigma)$ is the
sign of a permutation $\sigma$ of a finite set ({prf:ref}`def-alternating-group`). The only permutation of the empty set has the sign
$1$. A hat over a variable or a factor means that it is left out. An empty sum is $0$, and an empty product in $R$ is $1$.

(sec-alternatisation)=
## Alternatisation

:::{prf:definition} Alternatisation of a multilinear map
:label: def-alternatisation-of-a-multilinear-map

Let $M$ and $N$ be modules, and let $I$ be a finite set. Let $M^I$ be the set of the families $x=(x_i)_{i\in I}$ in $M$, and let
$\operatorname{Mult}^I(M;N)$ be the module of the multilinear maps $M^I\to N$. A map $f\in\operatorname{Mult}^I(M;N)$ is *alternating*
if $f(x)=0$ for every $x\in M^I$ with $x_i=x_j$ for two different indices $i,j\in I$. The alternating maps form a submodule
$\operatorname{Alt}^I(M;N)$ of $\operatorname{Mult}^I(M;N)$. For $I=\{1,\dots,n\}$ we write $\operatorname{Mult}^n(M;N)$ and
$\operatorname{Alt}^n(M;N)$.

Let $S_I$ be the group of the permutations of $I$. For $x\in M^I$ and $\sigma\in S_I$ let $x\circ\sigma=(x_{\sigma(i)})_{i\in I}$. The
*alternatisation* of $f\in\operatorname{Mult}^I(M;N)$ is the map $Af\colon M^I\to N$ with

$$
(Af)(x)=\sum_{\sigma\in S_I}\operatorname{sgn}(\sigma)\,f(x\circ\sigma)\qquad(x\in M^I).
$$
:::

For $I=\{1,\dots,n\}$ these are the alternating maps of {prf:ref}`def-alternating-multilinear-map`. For $n=2$ we have
$(Af)(x,y)=f(x,y)-f(y,x)$. If $I$ is empty, then $M^I$ has one element, all maps $M^I\to N$ are alternating, and
$\operatorname{Alt}^\emptyset(M;N)=\operatorname{Alt}^0(M;N)$ is identified with $N$ by the value at the empty family. If $I$ has one
element, the alternating maps are the linear maps. In both cases $Af=f$.

A family $x\in M^I$ is a map from $I$ to $M$, so $x\circ\sigma$ is a composition of maps, and $(x\circ\sigma)\circ\tau=x\circ(\sigma\tau)$
for $\sigma,\tau\in S_I$. A numbering of $I$ carries statements on alternating maps from $\{1,\dots,n\}$ to $I$. So
{prf:ref}`prop-alternating-maps`(2) gives the *sign rule*

$$
f(x\circ\sigma)=\operatorname{sgn}(\sigma)f(x)\qquad(f\in\operatorname{Alt}^I(M;N),\ x\in M^I,\ \sigma\in S_I).
$$

The sign rule alone does not imply that a multilinear map is alternating: over the field with two elements the map $(a,b)\mapsto ab$
satisfies it, but its value at $(1,1)$ is not $0$.

:::{prf:proposition} Rules for the alternatisation
:label: prop-alternatisation-of-multilinear-maps

Let $M$ and $N$ be modules, let $I$ be a finite set, and let $f\in\operatorname{Mult}^I(M;N)$.

1. The map $Af$ is alternating, and $f\mapsto Af$ is a linear map from $\operatorname{Mult}^I(M;N)$ to $\operatorname{Alt}^I(M;N)$.
1. If $f$ is alternating, then $Af=|I|!\,f$.
1. For $\pi\in S_I$ let $f^\pi(x)=f(x\circ\pi)$ for $x\in M^I$. Then $f^\pi$ is multilinear, and
   $A(f^\pi)=\operatorname{sgn}(\pi)Af$. If $f^\pi=f$ for some odd permutation $\pi$, then $Af=0$.
1. Let $u\colon M'\to M$ and $v\colon N\to N'$ be linear maps, and let $f'(x)=v\bigl(f((u(x_i))_{i\in I})\bigr)$ for $x\in M'^I$. Then
   $f'\in\operatorname{Mult}^I(M';N')$ and $(Af')(x)=v\bigl((Af)((u(x_i))_{i\in I})\bigr)$.
:::

:::{prf:proof}
(1) Each summand $f(x\circ\sigma)$ is linear in every variable $x_i$, so $Af$ is multilinear. Let $x\in M^I$ with $x_i=x_j$ for some
$i\neq j$, and let $\tau$ be the transposition of $i$ and $j$. Then $x\circ\tau=x$, so $x\circ(\tau\sigma)=x\circ\sigma$ for every
$\sigma\in S_I$. The map $\sigma\mapsto\tau\sigma$ is a bijection from the even permutations to the odd ones. So the summands of $\sigma$
and $\tau\sigma$ cancel, and $(Af)(x)=0$. The formula for $Af$ is linear in $f$.

(2) By the sign rule ({prf:ref}`prop-alternating-maps`(2), after a numbering of $I$) each of the $|I|!$ summands is
$\operatorname{sgn}(\sigma)^2f(x)=f(x)$.

(3) The map $f^\pi$ is multilinear by {prf:ref}`prop-currying-on-a-family`(2). We have $f^\pi(x\circ\sigma)=f(x\circ(\sigma\pi))$,
so

$$
A(f^\pi)(x)=\sum_{\sigma\in S_I}\operatorname{sgn}(\sigma)f(x\circ(\sigma\pi))
=\operatorname{sgn}(\pi)\sum_{\sigma\in S_I}\operatorname{sgn}(\sigma\pi)f(x\circ(\sigma\pi))=\operatorname{sgn}(\pi)(Af)(x).
$$

If $\pi$ is odd and $f^\pi=f$, then $f(x\circ(\sigma\pi))=f(x\circ\sigma)$. The map $\sigma\mapsto\sigma\pi$ is a bijection from the even
permutations to the odd ones, so the summands of $\sigma$ and $\sigma\pi$ in $(Af)(x)$ cancel.

(4) The map $f'$ is multilinear because $u$ and $v$ are linear. The family $(u(x_i))_{i\in I}\circ\sigma$ is the image under $u$ of
$x\circ\sigma$, so the formula follows from the additivity of $v$.
:::

If $|I|!$ is invertible in $R$, then (2) says that every alternating map $f$ is the alternatisation of $\frac1{|I|!}f$, and $\frac1{|I|!}A$
is a projection of $\operatorname{Mult}^I(M;N)$ onto $\operatorname{Alt}^I(M;N)$. For bounded maps on normed spaces (1) and (2) are
contained in {prf:ref}`thm-alternatization`, which also has the norm of this projection.

(sec-the-product-of-alternating-maps)=
## The product

:::{prf:definition} Product of alternating maps
:label: def-product-of-alternating-maps

Let $M$, $N$, and $P$ be modules, and let the finite set $I$ be the union of two disjoint sets $J$ and $K$. For $x\in M^I$ let
$x|_J=(x_j)_{j\in J}$ and $x|_K=(x_k)_{k\in K}$. For $f\in\operatorname{Mult}^J(M;N)$ and $g\in\operatorname{Mult}^K(M;P)$ let $f\otimes g$
be the multilinear map from $M^I$ to $N\otimes P$ with

$$
(f\otimes g)(x)=f(x|_J)\otimes g(x|_K)\qquad(x\in M^I).
$$

For every subset $S\subseteq I$ with $|S|=|J|$ choose a permutation $\sigma_S\in S_I$ with $\sigma_S(J)=S$. If $f$ and $g$ are alternating,
their *product* is the map $f\wedge g\colon M^I\to N\otimes P$ with

$$
(f\wedge g)(x)=\sum_{\substack{S\subseteq I\\|S|=|J|}}\operatorname{sgn}(\sigma_S)\,(f\otimes g)(x\circ\sigma_S)\qquad(x\in M^I).
$$

It does not depend on the choice of the permutations $\sigma_S$.

For $f\in\operatorname{Alt}^p(M;N)$ and $g\in\operatorname{Alt}^q(M;P)$ with $p,q\geq0$ let $I=\{1,\dots,p+q\}$, $J=\{1,\dots,p\}$, and
$K=\{p+1,\dots,p+q\}$, and regard $g$ as a map on $M^K$ by means of the bijection $i\mapsto p+i$ from $\{1,\dots,q\}$ to $K$. Then

$$
(f\wedge g)(x_1,\dots,x_{p+q})=\sum_\sigma\operatorname{sgn}(\sigma)\,
f(x_{\sigma(1)},\dots,x_{\sigma(p)})\otimes g(x_{\sigma(p+1)},\dots,x_{\sigma(p+q)}),
$$

where $\sigma$ runs through the $(p,q)$-*shuffles*. These are the permutations $\sigma$ of $\{1,\dots,p+q\}$ with
$\sigma(1)<\dots<\sigma(p)$ and $\sigma(p+1)<\dots<\sigma(p+q)$.

If $N=R$ or $P=R$, the isomorphisms $R\otimes P\to P$, $a\otimes z\mapsto az$, and $N\otimes R\to N$, $y\otimes a\mapsto ay$, are used to
regard $f\wedge g$ as a map to $P$ or to $N$. In particular the product of two alternating forms is a map to $R$.
:::

The map $f\otimes g$ is multilinear by {prf:ref}`prop-regrouping-tensor-products-of-families`(5). To see that the choice of
$\sigma_S$ does not matter, let $\rho\in S_I$ be another permutation with $\rho(J)=S$. Then $\sigma_S^{-1}\rho$ maps $J$ to $J$ and $K$ to
$K$. Let $\alpha\in S_J$ and $\beta\in S_K$ be its restrictions. We have
$\operatorname{sgn}(\rho)=\operatorname{sgn}(\sigma_S)\operatorname{sgn}(\alpha)\operatorname{sgn}(\beta)$,
$(x\circ\rho)|_J=(x\circ\sigma_S)|_J\circ\alpha$, and $(x\circ\rho)|_K=(x\circ\sigma_S)|_K\circ\beta$. By the sign rule for $f$ and for $g$
each of the signs of $\alpha$ and $\beta$ occurs twice, so $\rho$ and $\sigma_S$ give the same summand. For a set
$S\subseteq\{1,\dots,p+q\}$ with the elements $s_1<\dots<s_p$ there is exactly one shuffle that takes $\{1,\dots,p\}$ to $S$. Its sign is
$(-1)^{(s_1-1)+\dots+(s_p-p)}$, because $s_i-i$ is the number of elements smaller than $s_i$ that are not in $S$. So the sum has
$\binom{p+q}p$ terms.

For $p=q=1$ we have $(f\wedge g)(x,y)=f(x)\otimes g(y)-f(y)\otimes g(x)$, and for $p=2$ and $q=1$

$$
(f\wedge g)(x,y,z)=f(x,y)\otimes g(z)-f(x,z)\otimes g(y)+f(y,z)\otimes g(x).
$$

A bilinear map $\beta\colon N\times P\to Q$ gives a linear map $\bar\beta\colon N\otimes P\to Q$, and $\bar\beta\circ(f\wedge g)$ is given
by the same formulas with $\beta(y,z)$ in place of $y\otimes z$. An example is the multiplication of an algebra $N=P=Q$.

:::{prf:theorem} The product is alternating
:label: thm-product-of-alternating-maps

Let $M$, $N$, and $P$ be modules, and let the finite set $I$ be the union of two disjoint sets $J$ and $K$.

1. If $f\in\operatorname{Alt}^J(M;N)$ and $g\in\operatorname{Alt}^K(M;P)$, then $f\wedge g\in\operatorname{Alt}^I(M;N\otimes P)$. The
   map $(f,g)\mapsto f\wedge g$ is bilinear.
1. For all $f\in\operatorname{Mult}^J(M;N)$ and $g\in\operatorname{Mult}^K(M;P)$ we have $A(f\otimes g)=(Af)\wedge(Ag)$. If $f$ and $g$
   are alternating, then

   $$
   A(f\otimes g)=|J|!\,|K|!\;f\wedge g.
   $$
1. Let $u\colon M'\to M$, $v\colon N\to N'$, and $w\colon P\to P'$ be linear maps, and let $f\in\operatorname{Alt}^J(M;N)$ and
   $g\in\operatorname{Alt}^K(M;P)$. Let $f'(x)=v\bigl(f((u(x_j))_{j\in J})\bigr)$ for $x\in M'^J$ and
   $g'(x)=w\bigl(g((u(x_k))_{k\in K})\bigr)$ for $x\in M'^K$. Then $f'$ and $g'$ are alternating, and
   $(f'\wedge g')(x)=(v\otimes w)\bigl((f\wedge g)((u(x_i))_{i\in I})\bigr)$ for $x\in M'^I$.
1. Let $K$ be empty, and let $g\in\operatorname{Alt}^\emptyset(M;P)$ be the constant $c\in P$. Then $(f\wedge g)(x)=f(x)\otimes c$ for
   $f\in\operatorname{Alt}^I(M;N)$ and $x\in M^I$. If $J$ is empty and $f$ is the constant $c\in N$, then $(f\wedge g)(x)=c\otimes g(x)$ for
   $g\in\operatorname{Alt}^I(M;P)$ and $x\in M^I$. In particular $1\wedge g=g$ and $f\wedge1=f$ for the constant $1\in R$.
:::

:::{prf:proof}
(1) Each summand of $f\wedge g$ is multilinear in $x$, because $f\otimes g$ is. Let $x\in M^I$ with $x_i=x_j$ for some $i\neq j$, and let
$\tau$ be the transposition of $i$ and $j$, so that $x\circ\tau=x$. Let $S\subseteq I$ with $|S|=|J|$. If $i,j\in S$, then the family
$(x\circ\sigma_S)|_J$ has equal members at the two different indices $\sigma_S^{-1}(i),\sigma_S^{-1}(j)\in J$. So $f$ vanishes at this
family, and the summand of $S$ is $0$. If $i,j\notin S$, then the summand is $0$ for the same reason, with $K$ and $g$ in place of $J$ and
$f$.

The remaining sets $S$ contain exactly one of $i$ and $j$. For them $\tau(S)$ is another set of this kind, and $\tau(\tau(S))=S$, so they
form pairs $\{S,\tau(S)\}$. The summand of $\tau(S)$ can be computed with the permutation $\tau\sigma_S$, which takes $J$ to $\tau(S)$. It
is $-\operatorname{sgn}(\sigma_S)(f\otimes g)(x\circ\tau\sigma_S)=-\operatorname{sgn}(\sigma_S)(f\otimes g)(x\circ\sigma_S)$, which is the
negative of the summand of $S$. So $(f\wedge g)(x)=0$. The bilinearity holds because $y\otimes z$ is linear in $y$ and in $z$.

(2) Every $\sigma\in S_I$ can be written in exactly one way as $\sigma=\sigma_S\gamma$, where $S=\sigma(J)$ and $\gamma\in S_I$ maps $J$ to
$J$ and $K$ to $K$. The permutations $\gamma$ of this kind correspond to the pairs $(\alpha,\beta)\in S_J\times S_K$ of their restrictions,
and $\operatorname{sgn}(\gamma)=\operatorname{sgn}(\alpha)\operatorname{sgn}(\beta)$. Put $y=(x\circ\sigma_S)|_J$ and
$z=(x\circ\sigma_S)|_K$. Then $(f\otimes g)(x\circ\sigma)=f(y\circ\alpha)\otimes g(z\circ\beta)$. For a fixed set $S$ the sum over all
$\alpha$ and $\beta$ is

$$
\operatorname{sgn}(\sigma_S)\sum_{\alpha\in S_J}\sum_{\beta\in S_K}\operatorname{sgn}(\alpha)\operatorname{sgn}(\beta)\,
f(y\circ\alpha)\otimes g(z\circ\beta)=\operatorname{sgn}(\sigma_S)\,(Af)(y)\otimes(Ag)(z).
$$

The sum of these elements over all $S$ is $((Af)\wedge(Ag))(x)$, since $Af$ and $Ag$ are alternating by
{prf:ref}`prop-alternatisation-of-multilinear-maps`(1). If $f$ and $g$ are alternating, then $Af=|J|!\,f$ and $Ag=|K|!\,g$ by
{prf:ref}`prop-alternatisation-of-multilinear-maps`(2), and the second formula follows from the bilinearity in (1).

(3) The maps $f'$ and $g'$ are alternating, because equal members of a family have equal images under $u$. The formula holds for each
summand of the product separately, by the definition of $v\otimes w$.

(4) If $K$ is empty, then $J=I$, and the only set $S$ is $I$. We can choose $\sigma_I=\mathrm{id}$. If $J$ is empty, the only set $S$ is
the empty set, and again we can choose $\sigma_\emptyset=\mathrm{id}$.
:::

The second formula in (2) cannot be used to define the product over every ring. Let $R$ be the field with two elements, let $e_1,\dots,e_4$
be the standard basis of $R^4$, and let $e_1^*,\dots,e_4^*$ be the coordinate forms. For $f=e_1^*\wedge e_2^*$ and $g=e_3^*\wedge e_4^*$ we
have $A(f\otimes g)=4\,f\wedge g=0$, but $(f\wedge g)(e_1,e_2,e_3,e_4)=1$, because $\{1,2\}$ is the only set $S$ with a summand different
from $0$. If $p!$ and $q!$ are invertible in $R$, then $f\wedge g=\frac1{p!\,q!}A(f\otimes g)$ for $f\in\operatorname{Alt}^p(M;N)$ and
$g\in\operatorname{Alt}^q(M;P)$.

:::{prf:proposition} Exchange of the factors and associativity
:label: prop-exchange-and-associativity-of-products-of-alternating-maps

Let $M$, $N$, $P$, and $Q$ be modules, and let $s\colon N\otimes P\to P\otimes N$ be the linear map with $s(y\otimes z)=z\otimes y$.

1. Let the finite set $I$ be the union of two disjoint sets $J$ and $K$, and let $f\in\operatorname{Alt}^J(M;N)$ and
   $g\in\operatorname{Alt}^K(M;P)$. Then $g\wedge f=s\circ(f\wedge g)$ as maps on $M^I$.
1. Let $p,q\geq0$, $f\in\operatorname{Alt}^p(M;N)$, and $g\in\operatorname{Alt}^q(M;P)$. Then

   $$
   g\wedge f=(-1)^{pq}\,s\circ(f\wedge g)
   $$

   as maps on $M^{p+q}$. In particular $g\wedge f=(-1)^{pq}f\wedge g$ if $N=P=R$.
1. If $p$ is odd and $f\in\operatorname{Alt}^p(M;R)$, then $f\wedge f=0$.
1. Let the finite set $I$ be the union of pairwise disjoint sets $J$, $K$, and $L$, and let $f\in\operatorname{Alt}^J(M;N)$,
   $g\in\operatorname{Alt}^K(M;P)$, and $h\in\operatorname{Alt}^L(M;Q)$. The isomorphism
   $(N\otimes P)\otimes Q\to N\otimes(P\otimes Q)$ with $(y\otimes z)\otimes w\mapsto y\otimes(z\otimes w)$ takes $(f\wedge g)\wedge h$ to
   $f\wedge(g\wedge h)$. The same is true for $f\in\operatorname{Alt}^p(M;N)$, $g\in\operatorname{Alt}^q(M;P)$, and
   $h\in\operatorname{Alt}^r(M;Q)$ with $p,q,r\geq0$. In particular $(f\wedge g)\wedge h=f\wedge(g\wedge h)$ if $N=P=Q=R$.
:::

:::{prf:proof}
(1) For $T\subseteq I$ with $|T|=|K|$ let $S=I\setminus T$. Then $\sigma_S(K)=T$, so $\sigma_S$ can be used for the summand of $T$ in
$g\wedge f$. This summand is $\operatorname{sgn}(\sigma_S)\,g((x\circ\sigma_S)|_K)\otimes f((x\circ\sigma_S)|_J)$, which is the image under
$s$ of the summand of $S$ in $f\wedge g$.

(2) Let $\omega$ be the permutation of $\{1,\dots,p+q\}$ with $\omega(i)=p+i$ for $i\leq q$ and $\omega(q+i)=i$ for $i\leq p$. The pairs
$i<j$ with $\omega(i)>\omega(j)$ are the $pq$ pairs with $i\leq q<j$, so $\operatorname{sgn}(\omega)=(-1)^{pq}$. The map
$\sigma\mapsto\sigma\omega$ is a bijection from the $(p,q)$-shuffles to the $(q,p)$-shuffles, because $\sigma\omega$ has the values
$\sigma(p+1),\dots,\sigma(p+q),\sigma(1),\dots,\sigma(p)$. So the summand of $\sigma\omega$ in $(g\wedge f)(x_1,\dots,x_{p+q})$ is

$$
(-1)^{pq}\operatorname{sgn}(\sigma)\,g(x_{\sigma(p+1)},\dots,x_{\sigma(p+q)})\otimes f(x_{\sigma(1)},\dots,x_{\sigma(p)}).
$$

This is $(-1)^{pq}$ times the image under $s$ of the summand of $\sigma$ in $f\wedge g$. For $N=P=R$ the map $s$ becomes the identity of
$R$, because $ab=ba$.

(3) In (2) let $q=p$ and $g=f$. The bijection $\sigma\mapsto\sigma\omega$ is now a map from the set of the $(p,p)$-shuffles to itself, and
$\omega\omega=\mathrm{id}$. It has no fixed points, because $p\geq1$. So the $(p,p)$-shuffles form pairs $\{\sigma,\sigma\omega\}$. As
$p^2$ is odd, we have $\operatorname{sgn}(\sigma\omega)=-\operatorname{sgn}(\sigma)$. The two summands of a pair are the products of these
signs with the same element $f(x_{\sigma(1)},\dots,x_{\sigma(p)})f(x_{\sigma(p+1)},\dots,x_{\sigma(2p)})$ of $R$, so their sum is $0$.

(4) Consider the triples $(S,T,U)$ of pairwise disjoint subsets of $I$ with $|S|=|J|$, $|T|=|K|$, and $|U|=|L|$. Their union is $I$. For
such a triple choose $\sigma\in S_I$ with $\sigma(J)=S$, $\sigma(K)=T$, and $\sigma(L)=U$. The element

$$
\operatorname{sgn}(\sigma)\,\bigl(f((x\circ\sigma)|_J)\otimes g((x\circ\sigma)|_K)\bigr)\otimes h((x\circ\sigma)|_L)
$$

does not depend on the choice of $\sigma$, by the sign rule for $f$, $g$, and $h$. We claim that $((f\wedge g)\wedge h)(x)$ is the sum of
these elements over all triples.

For $V\subseteq I$ with $|V|=|J\cup K|$ let $\sigma_V\in S_I$ with $\sigma_V(J\cup K)=V$. For $W\subseteq J\cup K$ with $|W|=|J|$ let
$\tau_W\in S_I$ be a permutation with $\tau_W(J)=W$ that fixes the elements of $L$. By the definition of the two products,
$((f\wedge g)\wedge h)(x)$ is the sum over all pairs $(V,W)$ of the element above for $\sigma=\sigma_V\tau_W$. This permutation belongs to
the triple $(\sigma_V(W),\,V\setminus\sigma_V(W),\,I\setminus V)$, and $(V,W)\mapsto(\sigma_V(W),V\setminus\sigma_V(W),I\setminus V)$ is a
bijection from the set of the pairs to the set of the triples: the inverse takes $(S,T,U)$ to $V=S\cup T$ and $W=\sigma_V^{-1}(S)$. This
proves the claim. In the same way $(f\wedge(g\wedge h))(x)$ is the sum over all triples of the same elements with the other brackets.

For $f\in\operatorname{Alt}^p(M;N)$, $g\in\operatorname{Alt}^q(M;P)$, and $h\in\operatorname{Alt}^r(M;Q)$ take $J=\{1,\dots,p\}$,
$K=\{p+1,\dots,p+q\}$, and $L=\{p+q+1,\dots,p+q+r\}$, and regard $g$ and $h$ as maps on $M^K$ and $M^L$ by the bijections $i\mapsto p+i$
and $i\mapsto p+q+i$. These are the identifications in the definition of all four products. For $N=P=Q=R$ the isomorphism is the identity
of $R$.
:::

The symbol $g\wedge f$ stands for different maps in (1) and in (2). In (1) every index of $I$ belongs to the same factor in $g\wedge f$ as
in $f\wedge g$, and there is no sign. In (2) the first $q$ variables belong to $g$ in $g\wedge f$, and the sign comes from this new
numbering. For example, let $p=q=1$. The map $f\wedge g$ takes $(x,y)$ to $f(x)\otimes g(y)-f(y)\otimes g(x)$, and $g\wedge f$ takes it to
$g(x)\otimes f(y)-g(y)\otimes f(x)$, which is $-s((f\wedge g)(x,y))$.

If $2$ is not a zero divisor in $R$, then (3) follows from (2). For even $p$ it is false: over a ring in which $2\neq0$ the form
$f=e_1^*\wedge e_2^*+e_3^*\wedge e_4^*$ on $R^4$ satisfies $(f\wedge f)(e_1,e_2,e_3,e_4)=2$. By (4) brackets can be left out in products of
more than two alternating maps, if the iterated tensor products of the modules of values are identified. The product of no factors is the
constant $1\in\operatorname{Alt}^0(M;R)$.

(sec-products-of-linear-maps-and-determinants)=
## Products of linear maps and determinants

:::{prf:proposition} Products of linear maps and expansion with respect to a basis
:label: prop-products-of-linear-maps-and-determinants

Let $M$ be a module and $n\geq0$. The products of $n$ linear maps in (1), (2), and (3) are written without brackets, as
{prf:ref}`prop-exchange-and-associativity-of-products-of-alternating-maps`(4) allows. For $n=0$ the product is the constant
$1\in\operatorname{Alt}^0(M;R)$.

1. Let $N_1,\dots,N_n$ be modules, let $f_i\colon M\to N_i$ be linear maps, and let $x_1,\dots,x_n\in M$. In
   $N_1\otimes\dots\otimes N_n$, which is $R$ for $n=0$, we have

   $$
   (f_1\wedge\dots\wedge f_n)(x_1,\dots,x_n)=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\,
   f_1(x_{\sigma(1)})\otimes\dots\otimes f_n(x_{\sigma(n)}).
   $$

   So $f_1\wedge\dots\wedge f_n$ is the alternatisation of the map
   $(x_1,\dots,x_n)\mapsto f_1(x_1)\otimes\dots\otimes f_n(x_n)$.
1. For $\varphi_1,\dots,\varphi_n\in M^*$ and $x_1,\dots,x_n\in M$ the product with values in $R$ is

   $$
   (\varphi_1\wedge\dots\wedge\varphi_n)(x_1,\dots,x_n)=\det\bigl(\varphi_i(x_j)\bigr)_{1\leq i,j\leq n}.
   $$
1. Let $(e_1,\dots,e_r)$ be a finite basis of $M$ with the coordinate forms $e_1^*,\dots,e_r^*\in M^*$. For a set
   $H=\{h_1<\dots<h_n\}\subseteq\{1,\dots,r\}$ with $n$ elements put $e_H^*=e_{h_1}^*\wedge\dots\wedge e_{h_n}^*$. Let $N$ be a module, and
   let $(y_H)_H$ be a family of elements of $N$, with one element for each of these sets $H$. Then there is exactly one map
   $f\in\operatorname{Alt}^n(M;N)$ with $f(e_{h_1},\dots,e_{h_n})=y_H$ for all $H$. It is given by

   $$
   f(x)=\sum_He_H^*(x)\,y_H\qquad(x\in M^n).
   $$
:::

:::{prf:proof}
(1) For $n=0$ both sides are $1$, and for $n=1$ both sides are $f_1(x_1)$. Let $n\geq2$, and assume that the statement is true for $n-1$
maps. Let $h(x_1,\dots,x_{n-1})=f_1(x_1)\otimes\dots\otimes f_{n-1}(x_{n-1})$. Then $f_1\wedge\dots\wedge f_{n-1}=Ah$ by assumption, and
$f_n=Af_n$, since $f_n$ has one variable. By {prf:ref}`thm-product-of-alternating-maps`(2) we have
$f_1\wedge\dots\wedge f_n=(Ah)\wedge(Af_n)=A(h\otimes f_n)$, and $(h\otimes f_n)(x_1,\dots,x_n)=f_1(x_1)\otimes\dots\otimes f_n(x_n)$.

(2) By (1) the left-hand side is $\sum_\sigma\operatorname{sgn}(\sigma)\varphi_1(x_{\sigma(1)})\cdots\varphi_n(x_{\sigma(n)})$. This is the
Leibniz formula for the determinant of the transpose of the matrix $(\varphi_i(x_j))$, and the transpose has the same determinant
({prf:ref}`prop-determinant-transpose`).

(3) Let $f$ be given by the formula. It is alternating, because the products $e_H^*$ are alternating forms by
{prf:ref}`thm-product-of-alternating-maps`(1). Let $H=\{h_1<\dots<h_n\}$ and $L=\{l_1<\dots<l_n\}$ be two of the sets. By (2) the value
of $e_H^*$ at $(e_{l_1},\dots,e_{l_n})$ is the determinant of the matrix with the entry $1$ in the place $(i,j)$ if $h_i=l_j$ and the entry
$0$ otherwise. For $H=L$ this is the unit matrix, with determinant $1$. If $H\neq L$, some $l_j$ is not in $H$, so the $j$-th column is
$0$, and the determinant is $0$. So $f(e_{l_1},\dots,e_{l_n})=y_L$.

Let $f_1$ and $f_2$ be two alternating maps with the given values, and let $d=f_1-f_2$. Then $d$ vanishes at $(e_{l_1},\dots,e_{l_n})$ for
$l_1<\dots<l_n$, so by the sign rule ({prf:ref}`prop-alternating-maps`(2)) it vanishes at $(e_{l_1},\dots,e_{l_n})$ for all choices
of pairwise different indices $l_1,\dots,l_n$. It also vanishes if two of the indices are equal, because $d$ is alternating. So $d=0$ by
{prf:ref}`prop-multilinear-maps-on-bases`(1).
:::

By (1) and (3), every alternating map $f$ on a module with a finite basis is an alternatisation, whether or not $n!$ is invertible: it is
the alternatisation of $x\mapsto\sum_He_{h_1}^*(x_1)\cdots e_{h_n}^*(x_n)\,y_H$. For $n=r$ there is only one set $H$, and (3) contains the
description of the determinant in {prf:ref}`thm-determinant-alternating-form`.

The associative law gives a rule for determinants. Let $0\leq p\leq n$, and let $B$ be a matrix with $n$ rows and $n$ columns over $R$. For
$S\subseteq\{1,\dots,n\}$ with the elements $s_1<\dots<s_p$ let $B_S$ be the matrix of the first $p$ rows and the columns with an index in
$S$, and let $B'_S$ be the matrix of the last $n-p$ rows and the other columns. If we apply (2) to the coordinate forms of $R^n$ and to the
columns of $B$, and write the product of these forms as the product of the first $p$ and the last $n-p$ of them, we obtain

$$
\det B=\sum_S(-1)^{(s_1-1)+\dots+(s_p-p)}\det B_S\,\det B'_S.
$$

For $p=1$ this is the expansion along the first row in {prf:ref}`thm-laplace-expansion`.

(sec-contraction-and-alternating-sums)=
## Contraction and alternating sums

:::{prf:proposition} Contraction with a vector
:label: prop-contraction-of-alternating-maps

Let $M$, $N$, and $P$ be modules, and let $x\in M$. For $n\geq1$ and $f\in\operatorname{Alt}^n(M;N)$ the *contraction* of $f$ with $x$
is the map $\iota_xf\colon M^{n-1}\to N$ with

$$
(\iota_xf)(x_1,\dots,x_{n-1})=f(x,x_1,\dots,x_{n-1})\qquad(x_1,\dots,x_{n-1}\in M).
$$

For $c\in\operatorname{Alt}^0(M;N)$ we put $\iota_xc=0$, and a product with this factor is read as $0$.

1. For $n\geq1$ and $f\in\operatorname{Alt}^n(M;N)$ we have $\iota_xf\in\operatorname{Alt}^{n-1}(M;N)$, and $\iota_xf$ depends linearly
   on $x$ and on $f$. For all $x,y\in M$ we have $\iota_x\iota_xf=0$ and $\iota_x\iota_yf=-\iota_y\iota_xf$.
1. Let $p,q\geq0$ with $p+q\geq1$, and let $f\in\operatorname{Alt}^p(M;N)$ and $g\in\operatorname{Alt}^q(M;P)$. Then

   $$
   \iota_x(f\wedge g)=(\iota_xf)\wedge g+(-1)^pf\wedge(\iota_xg).
   $$
1. For $n\geq1$ and $\varphi_1,\dots,\varphi_n\in M^*$ we have

   $$
   \iota_x(\varphi_1\wedge\dots\wedge\varphi_n)
   =\sum_{k=1}^n(-1)^{k-1}\varphi_k(x)\,\varphi_1\wedge\dots\wedge\widehat{\varphi_k}\wedge\dots\wedge\varphi_n.
   $$
:::

:::{prf:proof}
(1) The map $\iota_xf$ is alternating and depends linearly on $x$ and on $f$, because $f$ is alternating and multilinear. For $n=1$ the
other two statements say that $0=0$. For $n\geq2$ the first one holds because $f$ vanishes if its first two variables are equal, and the
second one because $f$ changes the sign if these variables are exchanged.

(2) Put $m=p+q$, $z_1=x$, and let $z_2,\dots,z_m\in M$. The value of $\iota_x(f\wedge g)$ at $(z_2,\dots,z_m)$ is
$(f\wedge g)(z_1,\dots,z_m)$, a sum over the $(p,q)$-shuffles $\sigma$.

Consider first the shuffles with $\sigma(1)=1$ and $p\geq1$. They correspond to the shuffles of $\{2,\dots,m\}$ in which the first block
has $p-1$ places and the second one has $q$ places, with the same sign. We have
$f(z_1,z_{\sigma(2)},\dots,z_{\sigma(p)})=(\iota_xf)(z_{\sigma(2)},\dots,z_{\sigma(p)})$. So the sum of their terms is the value of
$(\iota_xf)\wedge g$ at $(z_2,\dots,z_m)$. For $p=0$ there are no terms of this kind, and $\iota_xf=0$.

For the other shuffles $1$ is a value in the second block, so $q\geq1$ and $\sigma(p+1)=1$. Let $\kappa$ be the permutation with
$\kappa(1)=p+1$, $\kappa(i+1)=i$ for $1\leq i\leq p$, and $\kappa(i)=i$ for $i>p+1$. The pairs $i<j$ with $\kappa(i)>\kappa(j)$ are the $p$
pairs with $i=1$ and $2\leq j\leq p+1$, so $\operatorname{sgn}(\kappa)=(-1)^p$. The permutation $\sigma'=\sigma\kappa$ fixes $1$. It takes
$2,\dots,p+1$ to $\sigma(1)<\dots<\sigma(p)$ and $p+2,\dots,m$ to $\sigma(p+2)<\dots<\sigma(m)$. So the permutations $\sigma'$ correspond
to the shuffles of $\{2,\dots,m\}$ in which the first block has $p$ places and the second one has $q-1$ places. The term of $\sigma$ is

$$
(-1)^p\operatorname{sgn}(\sigma')\,f(z_{\sigma'(2)},\dots,z_{\sigma'(p+1)})\otimes(\iota_xg)(z_{\sigma'(p+2)},\dots,z_{\sigma'(m)}),
$$

and the sum of these terms is the value of $(-1)^pf\wedge(\iota_xg)$ at $(z_2,\dots,z_m)$. For $q=0$ there are no terms of this kind, and
$\iota_xg=0$.

(3) For $n=1$ both sides are $\varphi_1(x)$. For $n\geq2$ put $\psi=\varphi_2\wedge\dots\wedge\varphi_n$. By (2) and
{prf:ref}`thm-product-of-alternating-maps`(4) we have $\iota_x(\varphi_1\wedge\psi)=\varphi_1(x)\psi-\varphi_1\wedge\iota_x\psi$. If the
formula holds for $n-1$ forms, we can insert it for $\iota_x\psi$ and obtain the formula for $n$ forms.
:::

By (2), $\iota_x$ is what is called an antiderivation of the product. For $f=\varphi\in M^*$ it says that
$\iota_x(\varphi\wedge g)=\varphi(x)g-\varphi\wedge\iota_xg$. On normed spaces, item (1) and the norm of the map
$f\mapsto(x\mapsto\iota_xf)$ are in {prf:ref}`prop-alternating-currying`.

:::{prf:proposition} Alternating sums over the place of a variable
:label: prop-alternating-sums-of-alternating-maps

Let $M$ and $N$ be modules and $n\geq0$. For $T\in\operatorname{Hom}(M,\operatorname{Alt}^n(M;N))$ let $T^\wedge\colon M^{n+1}\to N$ be the
map with

$$
T^\wedge(x_0,\dots,x_n)=\sum_{i=0}^n(-1)^i\,T(x_i)(x_0,\dots,\widehat{x_i},\dots,x_n)\qquad(x_0,\dots,x_n\in M).
$$

1. We have $T^\wedge\in\operatorname{Alt}^{n+1}(M;N)$, and $T\mapsto T^\wedge$ is linear.
1. If $f\in\operatorname{Alt}^{n+1}(M;N)$ and $T(x)=\iota_xf$ for all $x\in M$, then $T^\wedge=(n+1)f$. If $\varphi\colon M\to N$ is
   linear, $P$ is a module, $g\in\operatorname{Alt}^n(M;P)$, and $T\in\operatorname{Hom}(M,\operatorname{Alt}^n(M;N\otimes P))$ takes
   $x\in M$ to the map $z\mapsto\varphi(x)\otimes g(z)$, then $T^\wedge=\varphi\wedge g$, where $T^\wedge$ is defined with $N\otimes P$ in
   place of $N$.
1. Let $B\colon M\to\operatorname{Hom}(M,\operatorname{Alt}^n(M;N))$ be linear, and let
   $B_1\in\operatorname{Hom}(M,\operatorname{Alt}^{n+1}(M;N))$ be the map with $B_1(x)=B(x)^\wedge$. For $x_0,\dots,x_{n+1}\in M$ and $i<j$
   let $r_{ij}\in M^n$ be the family $(x_0,\dots,x_{n+1})$ without $x_i$ and $x_j$. Then

   $$
   (B_1)^\wedge(x_0,\dots,x_{n+1})=\sum_{0\leq i<j\leq n+1}(-1)^{i+j}\bigl(B(x_j)(x_i)-B(x_i)(x_j)\bigr)(r_{ij}).
   $$

   In particular $(B_1)^\wedge=0$ if $B(x)(y)=B(y)(x)$ for all $x,y\in M$.
:::

:::{prf:proof}
(1) Each summand is linear in every variable. Let $x_a=x_b$ with $a<b$. For $i\neq a,b$ the summand of $i$ is $0$, because $T(x_i)$ is
alternating. The families $(x_0,\dots,\widehat{x_a},\dots,x_n)$ and $(x_0,\dots,\widehat{x_b},\dots,x_n)$ have the same members in another
order. In the first one the member $x_b$ comes after $x_{a+1},\dots,x_{b-1}$, and in the second one the equal member $x_a$ comes before
them. So $b-a-1$ exchanges of neighbours take the first family to the second one, and by {prf:ref}`prop-alternating-maps`(2) the
summand of $b$ is

$$
(-1)^b(-1)^{b-a-1}\,T(x_a)(x_0,\dots,\widehat{x_a},\dots,x_n)=-(-1)^a\,T(x_a)(x_0,\dots,\widehat{x_a},\dots,x_n).
$$

This is the negative of the summand of $a$, so $T^\wedge(x_0,\dots,x_n)=0$. The formula for $T^\wedge$ is linear in $T$.

(2) In the first case the summand of $i$ is $(-1)^if(x_i,x_0,\dots,\widehat{x_i},\dots,x_n)$. If $x_i$ is moved back over the $i$ members
$x_0,\dots,x_{i-1}$, the value of $f$ is multiplied by $(-1)^i$. So each of the $n+1$ summands is $f(x_0,\dots,x_n)$. In the second case
the summand of $i$ is $(-1)^i\varphi(x_i)\otimes g(x_0,\dots,\widehat{x_i},\dots,x_n)$. This is the summand of the shuffle that puts the
variable $x_i$ into the first block, because $i$ variables stand before $x_i$. So the sum is $(\varphi\wedge g)(x_0,\dots,x_n)$.

(3) The map $B_1$ is linear by (1). In the family $(x_0,\dots,\widehat{x_i},\dots,x_{n+1})$, with places counted from $0$, the member $x_k$
has the place $k$ if $k<i$, and the place $k-1$ if $k>i$. So

$$
(B_1)^\wedge(x_0,\dots,x_{n+1})=\sum_{k<i}(-1)^{i+k}B(x_i)(x_k)(r_{ki})-\sum_{i<k}(-1)^{i+k}B(x_i)(x_k)(r_{ik}).
$$

The first sum becomes $\sum_{i<j}(-1)^{i+j}B(x_j)(x_i)(r_{ij})$ if we write $i$ for $k$ and $j$ for $i$, and the second one becomes
$\sum_{i<j}(-1)^{i+j}B(x_i)(x_j)(r_{ij})$ if we write $j$ for $k$.
:::

For bounded maps on normed spaces, (1), the first formula in (2), and the case of a symmetric map $B$ are
{prf:ref}`prop-alternating-uncurrying` and {prf:ref}`thm-alternating-uncurrying-twice`. The formula in (3) does not need the
symmetry. For $n=0$ it says that $(B_1)^\wedge(x,y)=B(x)(y)-B(y)(x)$.

(sec-the-exterior-algebra-of-the-dual-module)=
## The exterior algebra of the dual module

:::{prf:theorem} Alternating forms and the exterior algebra
:label: thm-exterior-algebra-of-the-dual-and-alternating-forms

Let $M$ be a module, and let $\operatorname{Alt}(M)=\bigoplus_{n\geq0}\operatorname{Alt}^n(M;R)$. For $f=\sum_pf_p$ and $g=\sum_qg_q$ with
$f_p\in\operatorname{Alt}^p(M;R)$ and $g_q\in\operatorname{Alt}^q(M;R)$ let $f\wedge g=\sum_{p,q}f_p\wedge g_q$.

1. With this multiplication $\operatorname{Alt}(M)$ is an $\mathbb{N}$-graded algebra. Its unit element is the constant $1$.
1. There is exactly one homomorphism of algebras $\mu\colon\Lambda(M^*)\to\operatorname{Alt}(M)$ with $\mu(\varphi)=\varphi$ for all
   $\varphi\in M^*$. It is a homomorphism of graded algebras, and for $n\geq1$, $\varphi_1,\dots,\varphi_n\in M^*$, and $x_1,\dots,x_n\in M$

   $$
   \mu(\varphi_1\wedge\dots\wedge\varphi_n)(x_1,\dots,x_n)=\det\bigl(\varphi_i(x_j)\bigr)
   =\langle\varphi_1\wedge\dots\wedge\varphi_n,\,x_1\wedge\dots\wedge x_n\rangle,
   $$

   with the pairing of $\Lambda^n(M^*)$ and $\Lambda^n(M)$ in {prf:ref}`prop-exterior-power-duality`.
1. If $M$ has a finite basis, then $\mu$ is an isomorphism.
1. For $x\in M$ let $\varepsilon_x\in(M^*)^*$ be the linear form $\varphi\mapsto\varphi(x)$, let $i_{\varepsilon_x}$ be the contraction
   of $\Lambda(M^*)$ with $\varepsilon_x$ in {prf:ref}`prop-contraction-exterior-algebra`, and let $\iota_x$ be the linear map from
   $\operatorname{Alt}(M)$ to itself that is the contraction with $x$ on every $\operatorname{Alt}^n(M;R)$. Then
   $\iota_x\circ\mu=\mu\circ i_{\varepsilon_x}$.
:::

:::{prf:proof}
(1) The multiplication is bilinear by {prf:ref}`thm-product-of-alternating-maps`(1), and it takes
$\operatorname{Alt}^p(M;R)\times\operatorname{Alt}^q(M;R)$ to $\operatorname{Alt}^{p+q}(M;R)$. It is associative by
{prf:ref}`prop-exchange-and-associativity-of-products-of-alternating-maps`(4), and $1\in\operatorname{Alt}^0(M;R)$ is its unit
element by {prf:ref}`thm-product-of-alternating-maps`(4).

(2) For $\varphi\in M^*=\operatorname{Alt}^1(M;R)$ we have $\varphi\wedge\varphi=0$ by
{prf:ref}`prop-exchange-and-associativity-of-products-of-alternating-maps`(3). So
{prf:ref}`thm-exterior-algebra-universal-property`(1) gives exactly one homomorphism $\mu$ with $\mu(\varphi)=\varphi$ for all
$\varphi\in M^*$. It takes $\varphi_1\wedge\dots\wedge\varphi_n$ to the product of the forms $\varphi_i$ in $\operatorname{Alt}^n(M;R)$.
The elements $\varphi_1\wedge\dots\wedge\varphi_n$ generate the module $\Lambda^n(M^*)$, so $\mu$ is a homomorphism of graded algebras. The
first equation is {prf:ref}`prop-products-of-linear-maps-and-determinants`(2), and the second one is the definition of the pairing.

(3) In degree $0$ the map $\mu$ is the identity of $R$. Let $n\geq1$. By {prf:ref}`thm-exterior-algebra-universal-property`(3) the
linear map $\Lambda^n(M)^*\to\operatorname{Alt}^n(M;R)$ that takes $\lambda$ to $(x_1,\dots,x_n)\mapsto\lambda(x_1\wedge\dots\wedge x_n)$
is bijective. By (2) its composition with the map $\Lambda^n(M^*)\to\Lambda^n(M)^*$, $\omega\mapsto\langle\omega,\cdot\rangle$, is the part
of $\mu$ in degree $n$. The second map is an isomorphism by {prf:ref}`prop-exterior-power-duality`, since $M$ has a finite basis.

(4) Let $D=\iota_x\circ\mu-\mu\circ i_{\varepsilon_x}$. Then $D(1)=0$. Let $\varphi\in M^*$ and $a\in\Lambda(M^*)$.
{prf:ref}`prop-contraction-of-alternating-maps`(2) with $p=1$, applied to the homogeneous components of $\mu(a)$, gives
$\iota_x(\mu(\varphi\wedge a))=\varphi(x)\mu(a)-\varphi\wedge\iota_x(\mu(a))$. {prf:ref}`prop-contraction-exterior-algebra` gives
$\mu(i_{\varepsilon_x}(\varphi\wedge a))=\varphi(x)\mu(a)-\varphi\wedge\mu(i_{\varepsilon_x}(a))$. So
$D(\varphi\wedge a)=-\varphi\wedge D(a)$. By induction on $n$ the linear map $D$ vanishes on all products
$\varphi_1\wedge\dots\wedge\varphi_n$, and these generate $\Lambda(M^*)$ together with $1$.
:::

By (3) the exterior algebra of $M^*$ is another description of the alternating forms on $M$ if $M$ has a finite basis, and in this case
the rules for forms in {prf:ref}`prop-exchange-and-associativity-of-products-of-alternating-maps`(2) and (3) are those of
{prf:ref}`prop-exterior-product-rules`. In general $\mu$ is not surjective. For example, let $R$ be a field, and let $M$ be the
vector space of all sequences $x=(x_0,x_1,\dots)$ in $R$ with only finitely many members different from $0$. The form

$$
f(x,y)=\sum_{i\geq0}(x_{2i}y_{2i+1}-x_{2i+1}y_{2i})
$$

is alternating, and for every $x\neq0$ there is a $y$ with $f(x,y)\neq0$. An element of $\Lambda^2(M^*)$ is a finite sum of products
$\varphi_l\wedge\psi_l$. As $M$ has infinite dimension, there is an $x\neq0$ at which all the forms $\varphi_l$ and $\psi_l$ vanish. So the
image $g$ of the element satisfies $g(x,y)=0$ for all $y\in M$, and it is different from $f$.

% history

Élie Cartan computed in 1899 with symbolic products of differentials in which the order of the factors must be kept (no. 1, p. 244 of {cite}`Cartan1899`). The value of an expression of degree $h$ is by his definition a sum of $h!$ terms, one for each permutation of $h$
parameters, with the signs of the permutations (no. 4, p. 246 of {cite}`Cartan1899`). This is an alternatisation. The value of a product of
single differentials and a coefficient is the coefficient times a functional determinant (no. 6, p. 247 of {cite}`Cartan1899`). If two factors
of the degrees $h$ and $k$ are exchanged, and the factors between them have the total degree $p$, the value is multiplied by
$(-1)^{hk+(h+k)p}$, and a product with two equal factors of odd degree has the value $0$ (no. 9, pp. 248–249 of {cite}`Cartan1899`). For $p=0$
this is the sign in {prf:ref}`prop-exchange-and-associativity-of-products-of-alternating-maps`(2). Cartan says that his calculus has
many analogies with that of Grassmann (p. 242 of {cite}`Cartan1899`), whose product is described on [](#sec-exterior-algebra).

In a paper of 1950 on the cohomology of Lie algebras, Koszul works with finite-dimensional vector spaces over a field of characteristic
different from $2$ (p. 67, footnote 1 of {cite}`Koszul1950`). By means of determinants he identifies the exterior algebra of the dual space with
the dual of the exterior algebra (Section 2, (2.2), p. 69 of {cite}`Koszul1950`), and he defines the contraction as the transpose of a
multiplication (Section 2, p. 71 of {cite}`Koszul1950`). He obtains the formula in {prf:ref}`prop-contraction-of-alternating-maps`(3)
from the expansion of a determinant, and he concludes that the contraction with a vector is an antiderivation (Section 2, p. 72 of {cite}`Koszul1950`).

In a textbook of 1971, Warner works with finite-dimensional real vector spaces. Two identifications of the exterior algebra of the dual
space with the alternating forms give two products of a form of $p$ variables and a form of $q$ variables. One is the sum over the shuffles
in {prf:ref}`def-product-of-alternating-maps`, and the other one is the sum over all permutations, divided by $(p+q)!$
(2.10(b), p. 60 of {cite}`Warner1971`). The book uses only the first one, because it avoids such factors. The contraction is again defined as the
transpose of a multiplication, and the proof that the contraction with a vector is an antiderivation uses the expansion of a determinant
(2.11 and Proposition 2.12, pp. 61–62 of {cite}`Warner1971`).

Loomis and Sternberg treat multilinear forms on finite-dimensional real vector spaces. They divide the alternatisation of a form of $n$
variables by $n!$, which gives a projection $\Omega$ onto the alternating forms (Chapter 7, Theorem 5.1, p. 310 of {cite}`LoomisSternberg1990`),
and they find a basis of the space of the alternating forms (Chapter 7, Theorem 5.2 with its proof, p. 311 of {cite}`LoomisSternberg1990`). They
define the product of two alternating forms of $n$ and $l$ variables as $\binom{n+l}n\Omega(f\otimes g)$ (Chapter 7, Section 7, p. 316 of {cite}`LoomisSternberg1990`). By {prf:ref}`thm-product-of-alternating-maps`(2) this is the product of this page. They prove a formula
for products of several forms, which contains the associative law, and they conclude that their basis consists of products of linear forms
(Chapter 7, Lemma 7.1 and its corollary, p. 316 of {cite}`LoomisSternberg1990`). The bilinearity and the rule for the exchange of the factors
follow (Chapter 7, Theorem 7.2 and Lemma 7.2, p. 317 of {cite}`LoomisSternberg1990`).

For vector spaces over any field, Knapp identifies the alternating maps with values in a second space with the linear maps on the exterior
power, and he gives a basis of the exterior power (Corollary 6.31 and Proposition 6.33, pp. 292–293 of {cite}`Knapp2016a`). For a space of
finite dimension he identifies the exterior power of the dual space with the dual of the exterior power by means of determinants
(Corollary 6.34(b), p. 293 of {cite}`Knapp2016a`). Gallier and Quaintance define the product of two alternating forms on a vector space over a
field by the sum over the shuffles (Section 34.5, p. 1247 of {cite}`GallierQuaintance2026`), and they write it out for a linear form and a
second form (Section 34.5, p. 1248 of {cite}`GallierQuaintance2026`). For a space of finite dimension they state that the alternating forms are
an algebra, and that this algebra is isomorphic to the exterior algebra of the dual space, with a determinant as the value of a product of
linear forms (Section 34.5, p. 1248, and Proposition 34.14, p. 1249 of {cite}`GallierQuaintance2026`). For alternating maps whose values are
combined by a bilinear map they use the same sum and say that they follow Henri Cartan (Section 34.10, p. 1271 of {cite}`GallierQuaintance2026`), and they expand the alternating maps with values in a second space with respect to a basis
(Proposition 34.36, p. 1273 of {cite}`GallierQuaintance2026`). For finite dimension they describe the contraction of an alternating map by the
insertion of a vector, and they state the product rule with a reference to the book of Warner for the proof (Definition 34.12 and Proposition 34.22, p. 1261 of {cite}`GallierQuaintance2026`).

Gallier and Quaintance also report, with a reference to the Algèbre of Bourbaki (Chapter III, § 11, Section 5, Proposition 7), that the
isomorphism of the $n$-th exterior power of the dual with the alternating forms exists for every finitely generated projective module over
a commutative ring (Section 34.4, Remark 2, p. 1243 of {cite}`GallierQuaintance2026`). They report that some authors, such as Morita, divide the
determinant in {prf:ref}`prop-products-of-linear-maps-and-determinants`(2) by $n!$, and that then another factor is needed in the
definition of the product, while Warner, Knapp (in a book on Lie groups), Fulton and Harris, and Henri Cartan do not divide
(Section 34.4, Remark 3, p. 1243 of {cite}`GallierQuaintance2026`). The manuscript of Gallier and Quaintance has not been refereed.

% formalisation-note

The formalisation links to Mathlib on this page point to the directory `Mathlib/LinearAlgebra`. The alternatisation is in
`Alternating/Basic` (by Eric Wieser and Zhangir Azerbayev), the product is in `Alternating/DomCoprod` and the
contraction in `Alternating/Curry` (both by Eric Wieser), and the alternating sums are in `Alternating/Uncurry/Fin` (by
Yury Kudryashov). The determinant is defined as an alternatisation in `Matrix/Determinant/Basic` (by Kenny Lau, Chris Hughes, and
Anne Baanen). The comparison with the exterior powers of the dual module uses the files `Basic` (by Sophie Morel and Joël Riou),
`Basis` (by Sophie Morel and Daniel Morrison), and `Pairing` (by Joël Riou and Sophie Morel) of the folder
`ExteriorPower`. Mathlib forms the product of alternating maps over any two finite types of indices, with the disjoint sum of the
types as the new type of indices and with values in the tensor product of the modules. The sum runs over the cosets of the pairs of
permutations of the two types in the group of the permutations of the disjoint sum. These cosets correspond to the sets $S$ in
{prf:ref}`def-product-of-alternating-maps`. The scalars may form a commutative semiring. In Mathlib no declarations were found for
the sum over shuffles, for the exchange of the factors, for the associative law, for the product rule of the contraction, and for the
algebra of the alternating forms. Tau Ceti (by the Tau Ceti contributors) has the exchange of the factors, the associative law, and the
product rule over the real numbers, for continuous alternating maps on modules with a topology, in the folder
`TauCeti/Topology/Algebra/Module/Alternating/Wedge`. There the product of a map $f$ of $k$ variables and a map $g$ of $l$
variables is the alternatisation of $f\otimes g$ divided by $k!\,l!$, and the values are combined by a continuous bilinear map. By
{prf:ref}`thm-product-of-alternating-maps`(2) this is the product of this page. Other links to Tau Ceti point to the files
`TauCeti/Analysis/Normed/Module/Alternating/Wedge/Uncurry.lean` and `TauCeti/LinearAlgebra/ExteriorPower/Basis.lean`,
and to the folder `TauCeti/LinearAlgebra/Alternating`.
