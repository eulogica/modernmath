(sec-rays-and-orientations)=
# Rays and orientations

In a real vector space the ray of a nonzero vector is the set of its positive multiples, and an orientation of a space of dimension $n$ is a
ray of alternating forms in $n$ variables, which divides the bases of the space into positive and negative ones. For example, the bases
$(e_1,e_2)$ and $(e_2,e_1)$ of the plane have opposite orientations, because the determinant of the change from one to the other is $-1$. A
rotation of the plane takes every basis to a basis of the same orientation, and a reflection takes it to one of the opposite orientation.

Both notions need only a multiplication by positive scalars. So they make sense for modules over an ordered ring such as $\mathbb{Z}$, where
two vectors are on the same ray if some positive multiple of the first is a positive multiple of the second.

This page contains the definition of rays ({prf:ref}`def-ray`) and the rules for vectors on the same ray
({prf:ref}`prop-vectors-on-the-same-ray`), with a simpler description over ordered fields
({prf:ref}`prop-rays-over-an-ordered-field`); opposite rays, linear dependence, and the case of exactly two rays
({prf:ref}`prop-opposite-rays`), with examples which show that the hypotheses are needed
({prf:ref}`ex-rays-torsion-and-partial-orders`); the orientations of a free module of finite rank
({prf:ref}`def-orientation-of-a-module`), of which there are exactly two ({prf:ref}`thm-two-orientations`); the effect of
isomorphisms ({prf:ref}`prop-orientations-and-isomorphisms`); the description by the highest exterior power
({prf:ref}`prop-orientations-and-the-highest-exterior-power`); and the deformation of a basis into another one of the same
orientation, with the path components of the general linear group over $\mathbb{R}$ ({prf:ref}`thm-deformation-of-oriented-bases`).

An orientation of a manifold, as on [](#sec-orientations-and-fundamental-classes), is a compatible choice of a generator of a local
homology group at every point; this page treats the linear counterpart, the orientations of a single module, and is independent of that
page.

**Conventions.** Rings have a unit element, and $n$ is an integer $\geq0$. A basis of a module is here a finite sequence
$(b_1,\dots,b_n)$, so that its elements have an order. Linear independence, bases, permutations and their signs, alternating forms, and
determinants are as on [](#sec-determinants). Over a ring with $1\neq0$ the only basis of the zero module is the empty sequence.

(sec-rays)=
## Rays

:::{prf:definition} Rays
:label: def-ray

A *strictly ordered commutative ring* is a commutative ring $R$ with unit element that is a partially ordered ring in the sense of
{prf:ref}`def-po-ring`, such that $0<1$ and the order is strict in the sense of {prf:ref}`lem-strict-order`, that is, $rs>0$ for all
$r,s\in R$ with $r>0$ and $s>0$. If the order is total, then $R$ is called an *ordered domain*. It is an integral domain, because for
nonzero $r,s\in R$ one of the elements $rs$ and $-rs$ is a product of two positive elements.

Let $R$ be a strictly ordered commutative ring and let $M$ be an $R$-module. Two vectors $x,y\in M$ are *on the same ray* if $x=0$, or
$y=0$, or $rx=sy$ for some $r,s\in R$ with $r>0$ and $s>0$. On the set of the nonzero vectors of $M$ this is an equivalence relation. Its
classes are the *rays* of $M$, and the ray of a vector $x\neq0$ is written $[x]$.

Let $\rho=[x]$ be a ray of $M$, let $u$ be a unit of $R$, and let $h\colon M\to N$ be an isomorphism of $R$-modules. We put

$$
-\rho=[-x],\qquad u\rho=[ux],\qquad h(\rho)=[h(x)].
$$

These rays of $M$, $M$, and $N$ do not depend on the choice of $x$ in $\rho$. The ray $-\rho$ is the *opposite* of $\rho$.
:::

The relation is an equivalence relation: it is reflexive because $1>0$, it is symmetric, and if $rx=sy$ and $r'y=s'z$ with positive
$r,s,r',s'$, then $(r'r)x=s(r'y)=(ss')z$. If $rx=sy$, then $r\,h(x)=s\,h(y)$. So $h(\rho)$ is well defined, and $-\rho$ and $u\rho$ are the
special cases in which $h$ is the multiplication by $-1$ or by $u$ on $M$.

The zero vector is on the same ray as every vector, but it belongs to no ray, and the zero module has no rays. The ring $\mathbb{Z}$ and all
ordered fields ({prf:ref}`def-ordered-field`) are ordered domains. In the $\mathbb{Z}$-module $\mathbb{Z}$ the vectors $2$ and $3$ are
on the same ray, though neither is a multiple of the other, and the rays are the set of the positive integers and the set of the negative
integers. In an ordered domain a unit $u$ and its inverse have the same sign, since $uu^{-1}=1>0$.

:::{prf:proposition} Rules for vectors on the same ray
:label: prop-vectors-on-the-same-ray

Let $R$ be a strictly ordered commutative ring, let $M$ and $N$ be $R$-modules, and let $x,y,z\in M$.

1. If $x$ and $y$ are on the same ray, $y$ and $z$ are on the same ray, and $y\neq0$, then $x$ and $z$ are on the same ray.
1. If $x$ and $y$ are on the same ray, and $r,s\in R$ satisfy $r\geq0$ and $s\geq0$, then $rx$ and $sy$ are on the same ray.
1. If each of the vectors $x_1,\dots,x_n\in M$ is on the same ray as $z$, then so is $x_1+\dots+x_n$. If any two of the vectors
   $x_1,\dots,x_n$ are on the same ray, then each $x_i$ is on the same ray as $x_1+\dots+x_n$.
1. Let $f\colon M\to N$ be a linear map. If $x$ and $y$ are on the same ray, then so are $f(x)$ and $f(y)$. The converse holds if $f$ is
   injective. In particular $x$ and $y$ are on the same ray if and only if $-x$ and $-y$ are.
:::

:::{prf:proof}
(1) If $x=0$ or $z=0$, there is nothing to prove. Otherwise $x$, $y$, and $z$ are nonzero, and being on the same ray is an equivalence
relation on the set of the nonzero vectors.

(2) If $rx=0$ or $sy=0$, there is nothing to prove. Otherwise $r$ and $s$ are positive and $x$ and $y$ are not $0$, so $ax=by$ with
positive $a,b\in R$. Then $(as)(rx)=rs(ax)=rs(by)=(br)(sy)$, and $as$ and $br$ are positive.

(3) An empty sum is $0$. By induction on $n$ it suffices for the first statement to consider $n=2$, and we can suppose that $x_1$, $x_2$,
and $z$ are not $0$. Let $r_1x_1=s_1z$ and $r_2x_2=s_2z$ with positive $r_1,s_1,r_2,s_2\in R$. Then

$$
r_1r_2(x_1+x_2)=(r_2s_1+r_1s_2)z,
$$

and $r_2s_1+r_1s_2>r_1s_2>0$. The second statement is the first one for $z=x_i$, because $x_i$ is on the same ray as itself.

(4) We have $f(0)=0$, and $rx=sy$ implies $r\,f(x)=s\,f(y)$. If $f$ is injective, then $f(x)=0$ implies $x=0$, and $r\,f(x)=s\,f(y)$ implies
$rx=sy$. The last statement is the case of the map $M\to M$, $x\mapsto-x$.
:::

:::{prf:proposition} Rays over an ordered field
:label: prop-rays-over-an-ordered-field

Let $K$ be an ordered field, let $V$ be a vector space over $K$, and let $x,y\in V$.

1. Let $x\neq0$. Then $x$ and $y$ are on the same ray if and only if $y=cx$ for some $c\in K$ with $c\geq0$. So
   $[x]=\{cx:c\in K,\ c>0\}$.
1. The vectors $x$ and $y$ are on the same ray if and only if there are $v\in V$ and $a,b\in K$ with $a\geq0$, $b\geq0$, $x=av$, and
   $y=bv$. In this case one can choose $v=x+y$ and $a+b=1$.
:::

:::{prf:proof}
In an ordered field the inverse of a positive element $s$ is positive, since $ss^{-1}=1>0$.

(1) If $y=0$, both statements are true, with $c=0$. Let $y\neq0$. If $rx=sy$ with positive $r$ and $s$, then $y=(rs^{-1})x$ and $rs^{-1}>0$.
Conversely, if $y=cx$ with $c\geq0$, then $c>0$, because $y\neq0$, and $c\,x=1\,y$.

(2) If $x=av$ and $y=bv$ with $a,b\geq0$, then $x$ and $y$ are on the same ray by {prf:ref}`prop-vectors-on-the-same-ray`(2), since
$v$ is on the same ray as itself. Conversely, let $x$ and $y$ be on the same ray, and let $v=x+y$. If $x=0$, take $a=0$ and $b=1$, and if
$y=0$, take $a=1$ and $b=0$. Otherwise $rx=sy$ with positive $r$ and $s$. Let $a=s(r+s)^{-1}$ and $b=r(r+s)^{-1}$. Then $a+b=1$, and

$$
(r+s)x=sy+sx=s(x+y),\qquad(r+s)y=ry+rx=r(x+y),
$$

so $x=av$ and $y=bv$.
:::

:::{prf:proposition} Opposite rays
:label: prop-opposite-rays

Let $R$ be an ordered domain, and let $M$ be an $R$-module that is torsion-free ({prf:ref}`def-torsion-submodule`).

1. We have $\rho\neq-\rho$ for every ray $\rho$ of $M$.
1. Let $x\in M$ and $c\in R$ be nonzero. Then $cx\neq0$, and $[cx]=[x]$ if $c>0$, and $[cx]=-[x]$ if $c<0$. In particular, for a ray
   $\rho$ of $M$ and a unit $u$ of $R$ we have $u\rho=\rho$ if $u>0$, and $u\rho=-\rho$ if $u<0$.
1. Two vectors $x,y\in M$ are linearly dependent if and only if $x$ and $y$ are on the same ray or $x$ and $-y$ are on the same ray.
1. If $M\neq0$ and any two vectors of $M$ are linearly dependent, then $M$ has exactly two rays, and they are opposite to each other. In
   particular this holds if $M$ has a basis with one element.
:::

:::{prf:proof}
That $M$ is torsion-free means that $cx=0$ with $c\in R$ and $x\in M$ implies $c=0$ or $x=0$.

(1) Let $\rho=[x]$, and suppose that $rx=s(-x)$ with positive $r$ and $s$. Then $(r+s)x=0$ with $r+s>0$ and $x\neq0$, which is impossible in
a torsion-free module.

(2) We have $cx\neq0$, because $M$ is torsion-free. If $c>0$, then $1\,(cx)=c\,x$ shows that $[cx]=[x]$. If $c<0$, then $-c>0$ and
$1\,(cx)=(-c)(-x)$, so $[cx]=[-x]$. A unit is not $0$, and $u[x]=[ux]$.

(3) If $x=0$ or $y=0$, then $x$ and $y$ are linearly dependent and on the same ray. Let $x\neq0$ and $y\neq0$. If $rx=sy$ or $rx=s(-y)$ with
positive $r$ and $s$, then $x$ and $y$ are linearly dependent. Conversely, let $ax+by=0$ with $a,b\in R$ that are not both $0$. If one of
them were $0$, the other one would be $0$ too, because $M$ is torsion-free. So both are nonzero, and we can suppose that $a>0$, since
otherwise we replace $a$ and $b$ by $-a$ and $-b$. If $b<0$, then $ax=(-b)y$, and $x$ and $y$ are on the same ray. If $b>0$, then
$ax=b(-y)$, and $x$ and $-y$ are on the same ray.

(4) Let $x\in M$ with $x\neq0$. The rays $[x]$ and $-[x]$ are different by (1). If $y\in M$ is not $0$, then $[y]=[x]$ or $[-y]=[x]$ by (3),
that is, $[y]=[x]$ or $[y]=-[x]$. If $M$ has a basis with the one element $e$, then $M\neq0$. For two vectors $x=ae$ and $y=be$ we have
$bx-ay=0$, so they are linearly dependent if $a$ and $b$ are not both $0$; and if $a=b=0$, then $x=y=0$.
:::

By (2) and (1), for nonzero $c\in R$ and $x\in M$ the vectors $x$ and $cx$ are on the same ray if and only if $c>0$, and $-x$ and $cx$ are
on the same ray if and only if $c<0$. If $M$ contains two linearly independent vectors $x$ and $y$, then $M$ has infinitely many rays: if
$r(x+iy)=s(x+jy)$ with integers $i,j\geq0$ and positive $r$ and $s$, then $r=s$ and $r(i-j)=0$, so $i=j$, and the rays $[x+iy]$ with
$i\geq0$ are different.

:::{prf:example} Torsion and partial orders
:label: ex-rays-torsion-and-partial-orders

1. Let $R$ be an ordered domain, and let $M\neq0$ be a torsion module over $R$ ({prf:ref}`def-torsion-submodule`). Then $M$ has
   exactly one ray, which is its own opposite. This holds for the $\mathbb{Z}$-module $\mathbb{Z}/m\mathbb{Z}$ with $m\geq2$.
1. In the $\mathbb{Z}$-module $\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$ the vectors $x=(1,0)$ and $y=(0,1)$ are linearly dependent, but
   $x$ is neither on the same ray as $y$ nor on the same ray as $-y$.
1. The field $\mathbb{C}$ is a strictly ordered commutative ring if $w\leq z$ means that $z-w$ is a real number $\geq0$. This order is
   not total. Any two vectors of the $\mathbb{C}$-module $\mathbb{C}$ are linearly dependent, but its rays are the sets
   $\{rz:r\in\mathbb{R},\ r>0\}$ with $z\in\mathbb{C}$ and $\lvert z\rvert=1$, and these sets are different for different $z$.

So each of the items (1) to (4) of {prf:ref}`prop-opposite-rays` can fail for modules that are not torsion-free, and items (3)
and (4) can fail for orders that are not total.
:::

:::{prf:proof}
(1) Let $x,y\in M$ be nonzero, and let $ax=0$ and $by=0$ with nonzero $a,b\in R$. We replace $a$ and $b$ by their negatives if necessary, so
that they are positive. Then $ab>0$ and $(ab)x=0=(ab)y$. So all nonzero vectors belong to one ray $\rho$, and $-\rho=\rho$. The vectors of
$\mathbb{Z}/m\mathbb{Z}$ are annihilated by $m$.

(2) We have $0x+2y=0$, so $x$ and $y$ are linearly dependent. If $rx=sy$ or $rx=s(-y)$ with integers $r$ and $s$, then the first component
gives $r=0$. So $r$ is not positive, and $x$ and $y$ are not $0$.

(3) The set $P$ of the real numbers $\geq0$ satisfies $P\cap-P=\{0\}$, $P+P\subseteq P$, and $PP\subseteq P$. So it is the positive cone of
a partial order of the ring $\mathbb{C}$ by {prf:ref}`thm-ring-positive-cone`, and this is the given order. The positive elements are the
positive real numbers, so $0<1$, and products of positive elements are positive. The numbers $0$ and $i$ are not comparable. For
$w,z\in\mathbb{C}$ we have $w\,z-z\,w=0$; so $w$ and $z$ are linearly dependent if they are not both $0$, and also if both are $0$. Nonzero
$w$ and $z$ are on the same ray if and only if $w/z$ is a positive real number. So the ray of $z$ is $\{rz:r\in\mathbb{R},\ r>0\}$, and it
contains exactly one number of absolute value $1$.

For the last statement, consider first the module $\mathbb{Z}/m\mathbb{Z}$, and let $x$ be the class of $1$. Item (1) of the proposition
fails for the only ray of this module. Item (2) fails for $x$ and $c=m$, since $m\neq0$ and $mx=0$. Any two vectors $x'$ and $y'$ of the
module are linearly dependent, since $mx'+0y'=0$, but there is only one ray; so item (4) fails. Item (3) fails for the vectors in (2). For
the module in (3), the vectors $1$ and $i$ are linearly dependent, but $i$ and $-i$ are not in $[1]$, so item (3) of the proposition fails.
There are more than two rays, so item (4) fails.
:::

(sec-orientations-of-a-free-module)=
## Orientations of a free module

:::{prf:definition} Orientation of a module
:label: def-orientation-of-a-module

Let $R$ be an ordered domain, and let $M$ be an $R$-module that has a basis with $n$ elements. Let $\operatorname{Alt}^n(M)$ be the
$R$-module of the alternating forms $M^n\to R$; for $n=0$ these are the constants, and $\operatorname{Alt}^0(M)=R$. An *orientation* of
$M$ is a ray of the module $\operatorname{Alt}^n(M)$. The *opposite* orientation of $o$ is the opposite ray $-o$. An *oriented
module* is a module $M$ with a chosen orientation $o$.

Let $b=(b_1,\dots,b_n)$ be a basis of $M$. The form $\det_b\in\operatorname{Alt}^n(M)$ with $\det_b(b_1,\dots,b_n)=1$ of
{prf:ref}`thm-determinant-alternating-form`(3) is not $0$. Its ray $o_b=[\det_b]$ is the *orientation of the basis* $b$. If $M$ is
oriented by $o$, then $b$ is *positive* if $o_b=o$, and *negative* if $o_b=-o$.

Let $h\colon M\to M'$ be an isomorphism of $R$-modules. For $\omega\in\operatorname{Alt}^n(M)$ let $h_*\omega\in\operatorname{Alt}^n(M')$ be
the form with

$$
(h_*\omega)(w_1,\dots,w_n)=\omega\bigl(h^{-1}(w_1),\dots,h^{-1}(w_n)\bigr)\qquad(w_1,\dots,w_n\in M').
$$

The map $\omega\mapsto h_*\omega$ is an isomorphism, with the inverse $(h^{-1})_*$. For an orientation $o=[\omega]$ of $M$ let
$h_*o=[h_*\omega]$. This is an orientation of $M'$.
:::

The number $n$ is determined by $M$ ({prf:ref}`prop-bases-of-free-modules`(1)), because $R$ is not the zero ring. For $n=0$ the
module is $0$, the form $\det_b$ of the empty basis is the constant $1$, and $M$ has two orientations, the rays of the constants $1$ and
$-1$. The first one is the orientation of the only basis, and the second one is not the orientation of a basis. If orientations are defined
as classes of bases, the zero module has only one.

:::{prf:theorem} The two orientations of a free module
:label: thm-two-orientations

Let $R$ be an ordered domain, and let $M$ be an $R$-module with a basis $b=(b_1,\dots,b_n)$.

1. The module $M$ has exactly two orientations, $o_b$ and $-o_b$.
1. Let $c=(c_1,\dots,c_n)$ be a basis of $M$, and let $\omega\in\operatorname{Alt}^n(M)$ with $\omega\neq0$. Then
   $\omega(c_1,\dots,c_n)\neq0$. If this value is positive, then $[\omega]=o_c$, and if it is negative, then $[\omega]=-o_c$.
1. Let $c=(c_1,\dots,c_n)$ be a basis of $M$, and let $d=\det_b(c_1,\dots,c_n)$ be the determinant of the matrix whose $j$-th column
   consists of the coordinates of $c_j$ with respect to $b$. Then $d$ is a unit of $R$. We have $o_c=o_b$ if $d>0$, and $o_c=-o_b$ if $d<0$.
1. If $n\geq1$, then for every orientation $o$ of $M$ one of the bases $(b_1,b_2,\dots,b_n)$ and $(-b_1,b_2,\dots,b_n)$ has the
   orientation $o$. If $n=0$, then only the orientation $o_b$ is the orientation of a basis.
:::

:::{prf:proof}
By {prf:ref}`thm-determinant-alternating-form`(3), for every basis $c=(c_1,\dots,c_n)$ and every $\omega\in\operatorname{Alt}^n(M)$

$$
\omega=\omega(c_1,\dots,c_n)\,{\det}_c,
$$

and for every $y\in R$ the form $y\det_c$ has the value $y$ at $(c_1,\dots,c_n)$. So the form $\det_c$ is a basis of the module
$\operatorname{Alt}^n(M)$. As $R$ has no zero divisors, this module is torsion-free, and {prf:ref}`prop-opposite-rays` applies to it.

(1) This is {prf:ref}`prop-opposite-rays`(4). (2) If $\omega\neq0$, then $\omega(c_1,\dots,c_n)\neq0$ by the formula, and the rest is
{prf:ref}`prop-opposite-rays`(2).

(3) The element $d$ is a unit by {prf:ref}`prop-bases-of-free-modules`(2). By (2), for $\omega=\det_b$, we have $o_b=o_c$ if $d>0$,
and $o_b=-o_c$ if $d<0$.

(4) Let $n\geq1$. The sequence $c=(-b_1,b_2,\dots,b_n)$ is a basis, and $\det_b(c_1,\dots,c_n)=-1$. So $o_c=-o_b$ by (3), and (1) gives the
statement. For $n=0$ there is only the empty basis.
:::

For example, two bases of $\mathbb{Z}^n$ have the same orientation if and only if the determinant of the change from one to the other is
$1$, since the units of $\mathbb{Z}$ are $1$ and $-1$.

:::{prf:proposition} Orientations and isomorphisms
:label: prop-orientations-and-isomorphisms

Let $R$ be an ordered domain, and let $M$ be an $R$-module with a basis $b=(b_1,\dots,b_n)$.

1. Let $h\colon M\to M'$ and $g\colon M'\to M''$ be isomorphisms of $R$-modules, and let $h(b)=(h(b_1),\dots,h(b_n))$. Then
   $h_*o_b=o_{h(b)}$, and $h_*(-o)=-h_*o$ and $(gh)_*o=g_*(h_*o)$ for every orientation $o$ of $M$.
1. Let $f$ be an automorphism of $M$, and let $o$ be an orientation of $M$. Then $f_*o=o$ if $\det f>0$, and $f_*o=-o$ if $\det f<0$. The
   automorphisms with positive determinant form a normal subgroup of the group of all automorphisms of $M$. Its index is $2$ if $n\geq1$, and
   it is $1$ if $n=0$.
1. Let $\sigma\in S_n$, let $u_1,\dots,u_n$ be units of $R$, and let $c_j=u_jb_{\sigma(j)}$ for $j=1,\dots,n$. Then $c=(c_1,\dots,c_n)$
   is a basis of $M$. We have $o_c=o_b$ if $\operatorname{sgn}(\sigma)u_1\cdots u_n>0$, and $o_c=-o_b$ otherwise.
:::

:::{prf:proof}
(1) The sequence $h(b)$ is a basis of $M'$. The form $h_*\det_b$ has the value $\det_b(b_1,\dots,b_n)=1$ at $h(b)$, so it is
$\det_{h(b)}$ by the uniqueness in {prf:ref}`thm-determinant-alternating-form`(3). The other equations follow from
$h_*(-\omega)=-h_*\omega$ and $(gh)_*\omega=g_*(h_*\omega)$ for $\omega\in\operatorname{Alt}^n(M)$.

(2) Let $o=[\omega]$. By {prf:ref}`prop-determinant-endomorphism`(1) and (2) the element $u=\det(f^{-1})$ is the inverse of $\det f$,
and $f_*\omega=u\,\omega$. So $f_*o=u\,o$. As $u\det f=1>0$, the units $u$ and $\det f$ have the same sign. The module
$\operatorname{Alt}^n(M)$ is torsion-free, because $R$ has no zero divisors, so {prf:ref}`prop-opposite-rays`(2) gives the first
statement. The map that takes $f$ to $1$ if $\det f>0$ and to $-1$ if $\det f<0$ is a homomorphism from the group of automorphisms of $M$ to
$\{1,-1\}$, since $\det(fg)=\det(f)\det(g)$. Its kernel is the set of the automorphisms with positive determinant. If $n\geq1$, the
homomorphism is surjective, because the automorphism with $b_1\mapsto-b_1$ and $b_i\mapsto b_i$ for $i\geq2$ has the determinant $-1$. If
$n=0$, the only automorphism has the determinant $1$.

(3) By multilinearity and {prf:ref}`prop-alternating-maps`(2)

$$
{\det}_b(c_1,\dots,c_n)=u_1\cdots u_n\,{\det}_b(b_{\sigma(1)},\dots,b_{\sigma(n)})=\operatorname{sgn}(\sigma)\,u_1\cdots u_n.
$$

This is a unit, so $c$ is a basis by {prf:ref}`prop-bases-of-free-modules`(2), and {prf:ref}`thm-two-orientations`(3) gives the
rest.
:::

By (2), whether $f_*o=o$ holds does not depend on $o$. An automorphism with positive determinant *preserves* the orientations of $M$,
and one with negative determinant *reverses* them.

:::{prf:proposition} Orientations and the highest exterior power
:label: prop-orientations-and-the-highest-exterior-power

Let $R$ be an ordered domain, and let $M$ be an $R$-module that has a basis with $n$ elements. For $n=0$ the product $x_1\wedge\dots\wedge
x_n$ is the element $1$ of $\Lambda^0(M)=R$. For $\omega\in\operatorname{Alt}^n(M)$ let $\widehat\omega\colon\Lambda^n(M)\to R$ be the
linear map with $\widehat\omega(x_1\wedge\dots\wedge x_n)=\omega(x_1,\dots,x_n)$ for all $x_1,\dots,x_n\in M$.

1. There is exactly one bijection from the set of the rays of $\Lambda^n(M)$ to the set of the orientations of $M$ that takes
   $[c_1\wedge\dots\wedge c_n]$ to $o_c$ for every basis $c=(c_1,\dots,c_n)$ of $M$. It takes opposite rays to opposite orientations.
1. Let $\lambda\in\Lambda^n(M)$ and $\omega\in\operatorname{Alt}^n(M)$ be nonzero. The bijection takes $[\lambda]$ to $[\omega]$ if and
   only if $\widehat\omega(\lambda)>0$.
1. Let $\nu\colon\Lambda^n(M)\to R$ be an isomorphism of $R$-modules. The form $\omega_\nu$ with
   $\omega_\nu(x_1,\dots,x_n)=\nu(x_1\wedge\dots\wedge x_n)$ is not $0$, so $[\omega_\nu]$ is an orientation of $M$. Every orientation of $M$
   is $[\omega_\nu]$ for some isomorphism $\nu$. If $\nu'$ is another isomorphism, then $\nu'=u\nu$ with a unit $u$ of $R$, and
   $[\omega_{\nu'}]=[\omega_\nu]$ if and only if $u>0$.
:::

:::{prf:proof}
The map $\widehat\omega$ exists by {prf:ref}`thm-exterior-algebra-universal-property`(3) if $n\geq1$, and for $n=0$ it is the map
$y\mapsto y\omega$ of $R$ to $R$.

Let $b=(b_1,\dots,b_n)$ be a basis of $M$ and $e=b_1\wedge\dots\wedge b_n$. The element $e$ is a basis of the module $\Lambda^n(M)$, for
$n\geq1$ by {prf:ref}`thm-determinant-top-exterior-power`, and for $n=0$ because $\Lambda^0(M)=R$ and $e=1$. So $\Lambda^n(M)$ is
torsion-free, and by {prf:ref}`prop-opposite-rays`(4) its rays are $[e]$ and $-[e]$. By {prf:ref}`thm-two-orientations`(1) the
orientations of $M$ are $o_b$ and $-o_b$.

(1) Let $\beta$ be the bijection with $\beta([e])=o_b$ and $\beta(-[e])=-o_b$. Let $c$ be a basis of $M$ and $d=\det_b(c_1,\dots,c_n)$. For
$n\geq1$ we have $c_1\wedge\dots\wedge c_n=d\,e$ by {prf:ref}`thm-determinant-top-exterior-power`(1), and for $n=0$ both sides are $1$.
If $d>0$, then $[c_1\wedge\dots\wedge c_n]=[e]$ by {prf:ref}`prop-opposite-rays`(2) and $o_c=o_b$ by
{prf:ref}`thm-two-orientations`(3). If $d<0$, then $[c_1\wedge\dots\wedge c_n]=-[e]$ and $o_c=-o_b$. So $\beta$ has the required
property. A bijection between two sets with two elements is determined by its value at one element, so $\beta$ is the only one.

(2) Let $\lambda=ye$ with $y\in R$, and let $z=\omega(b_1,\dots,b_n)=\widehat\omega(e)$. Then $\widehat\omega(\lambda)=yz$, and $y$ and $z$
are nonzero, $z$ by {prf:ref}`thm-two-orientations`(2). The bijection takes $[\lambda]$ to $o_b$ if $y>0$, and to $-o_b$ if $y<0$, and
$[\omega]$ is $o_b$ if $z>0$, and $-o_b$ if $z<0$. So $[\lambda]$ goes to $[\omega]$ if and only if $y$ and $z$ have the same sign, that is,
$yz>0$.

(3) The form $\omega_\nu$ is alternating, for $n\geq1$ by {prf:ref}`prop-exterior-product-rules`(1). As $e$ is a basis of
$\Lambda^n(M)$, its image $\nu(e)=\omega_\nu(b_1,\dots,b_n)$ is a basis of $R$, so it is a unit, and $\omega_\nu\neq0$. For the isomorphisms
$\nu$ with $\nu(e)=1$ and $\nu(e)=-1$ we get the orientations $o_b$ and $-o_b$ by {prf:ref}`thm-two-orientations`(2), and these are all
orientations. If $\nu'$ is another isomorphism, let $u=\nu'(e)\nu(e)^{-1}$. This is a unit, $\nu'=u\nu$, and $\omega_{\nu'}=u\,\omega_\nu$.
By {prf:ref}`prop-opposite-rays`(1) and (2), applied to $\operatorname{Alt}^n(M)$, the rays $[u\,\omega_\nu]$ and $[\omega_\nu]$ are
equal if and only if $u>0$.
:::

(sec-deformation-of-bases)=
## Deformation of bases

:::{prf:theorem} Deformation of a basis with a fixed orientation
:label: thm-deformation-of-oriented-bases

Let $K$ be an ordered field, and let $V$ be a vector space over $K$ of finite dimension $n$. An *elementary change* of a basis
$(b_1,\dots,b_n)$ of $V$ replaces one of the vectors, $b_j$, by $rb_j+\sum_{i\neq j}a_ib_i$, where $r\in K$ is positive and the $a_i\in K$
are arbitrary.

1. An elementary change of a basis gives a basis. Two bases of $V$ have the same orientation if and only if one of them is obtained from
   the other one by finitely many elementary changes.
1. Let $K=\mathbb{R}$. Two bases $b$ and $c$ of $V$ have the same orientation if and only if there are maps
   $\gamma_1,\dots,\gamma_n\colon[0,1]\to V$, whose coordinates with respect to $b$ are continuous functions, such that $\gamma_i(0)=b_i$ and
   $\gamma_i(1)=c_i$ for all $i$, and such that $(\gamma_1(t),\dots,\gamma_n(t))$ is a basis of $V$ for every $t\in[0,1]$.
1. Let $n\geq1$, and let $\operatorname{GL}_n(\mathbb{R})$ have the topology of a subspace of the product space $\mathbb{R}^{n^2}$ of all
   real $n\times n$ matrices. Then $\operatorname{GL}_n(\mathbb{R})$ has exactly two path components: the set of the matrices with positive
   determinant and the set of the matrices with negative determinant.
:::

:::{prf:proof}
(1) Let $b'$ arise from the basis $b$ by an elementary change of $b_j$ with the coefficient $r$ of $b_j$. By
{prf:ref}`prop-alternating-maps`(1) and linearity in the $j$-th variable $\det_b(b'_1,\dots,b'_n)=r$, which is a unit. So $b'$ is a
basis by {prf:ref}`prop-bases-of-free-modules`(2), and it has the orientation of $b$ by {prf:ref}`thm-two-orientations`(3). This
proves the first statement and one direction of the second one.

Conversely, let $b$ and $c$ be bases with the same orientation. If $n=0$, they are equal. Let $n\geq1$, let $A$ be the matrix whose $j$-th
column consists of the coordinates of $c_j$ with respect to $b$, and let $d=\det A$. Then $d>0$ by {prf:ref}`thm-two-orientations`(3). By
{prf:ref}`thm-special-linear-group-transvections` there are transvections $E_1,\dots,E_k$ with $k\geq0$ such that $A=E_1\cdots E_kD$,
where $D$ is the diagonal matrix with the entries $1,\dots,1,d$; here we use that the inverse of a transvection is a transvection
({prf:ref}`prop-elementary-row-operations`(2)). The columns of each of the invertible matrices

$$
1_n,\quad E_1,\quad E_1E_2,\quad\dots,\quad E_1\cdots E_k,\quad E_1\cdots E_kD
$$

are the coordinates of a basis of $V$ with respect to $b$. The first of these bases is $b$ and the last one is $c$. By
{prf:ref}`prop-elementary-row-operations`(1) the multiplication of a matrix by a transvection from the right adds a multiple of one
column to another column, and the multiplication by $D$ from the right multiplies the last column by $d>0$. So each basis in the sequence
arises from the one before it by an elementary change.

(2) Let $\gamma_1,\dots,\gamma_n$ be maps with the given properties, and let $\delta(t)=\det_b(\gamma_1(t),\dots,\gamma_n(t))$. By the
Leibniz formula $\delta$ is a polynomial in the coordinates of the vectors $\gamma_i(t)$, so it is a continuous function on $[0,1]$. It has
no zero by {prf:ref}`prop-bases-of-free-modules`(2), and $\delta(0)=1$. The interval $[0,1]$ is connected
({prf:ref}`thm-connected-subsets-line`), so $\delta(1)=\det_b(c_1,\dots,c_n)$ is positive by the intermediate value theorem
({prf:ref}`thm-intermediate-value-order`). So $b$ and $c$ have the same orientation by {prf:ref}`thm-two-orientations`(3).

Conversely, let $b$ and $c$ have the same orientation. By (1) there is a finite sequence of bases from $b$ to $c$ in which each one arises
from the one before it by an elementary change. If an elementary change replaces $v_j$ in a basis $(v_1,\dots,v_n)$ by
$v'_j=rv_j+\sum_{i\neq j}a_iv_i$, then for $t\in[0,1]$ the vector

$$
(1-t)v_j+tv'_j=(1-t+tr)v_j+\sum_{i\neq j}ta_iv_i
$$

arises from $v_j$ by an elementary change as well, because $1-t+tr>0$. So if $v_j$ moves in this way and the other vectors stay fixed, the
vectors form a basis at every time $t$. We run through these finitely many motions one after the other, each on one of the intervals of a
subdivision of $[0,1]$. The coordinates of the vectors are then continuous functions, and this gives the maps $\gamma_1,\dots,\gamma_n$. If
$b=c$, we take constant maps.

(3) Let $e$ be the standard basis of $\mathbb{R}^n$, let $A,B\in\operatorname{GL}_n(\mathbb{R})$, and let $a$ and $b$ be the sequences of
the columns of $A$ and $B$. By {prf:ref}`prop-bases-of-free-modules`(2) a square matrix is in $\operatorname{GL}_n(\mathbb{R})$ if
and only if its columns form a basis of $\mathbb{R}^n$. We have $\det_e(a_1,\dots,a_n)=\det A$ and $\det_e(b_1,\dots,b_n)=\det B$. So by
{prf:ref}`thm-two-orientations`(1) and (3) the bases $a$ and $b$ have the same orientation if and only if $\det A$ and $\det B$ have the
same sign. By (2) this is the case if and only if there are maps $\gamma_1,\dots,\gamma_n$ from $[0,1]$ to $\mathbb{R}^n$ with the
properties in (2) for $a$ and $b$. The coordinates of a vector with respect to $e$ are linear combinations of those with respect to $a$,
with constant coefficients, and conversely; and by {prf:ref}`prop-initial-topologies`(2) a map from $[0,1]$ to
$\operatorname{GL}_n(\mathbb{R})$ is continuous if and only if the entries of the matrices are continuous functions. So such maps are the
same as the columns of a path from $A$ to $B$ in $\operatorname{GL}_n(\mathbb{R})$. Hence the path component of $A$ is the set of all
$B\in\operatorname{GL}_n(\mathbb{R})$ such that $\det B$ has the sign of $\det A$. Both signs occur, for the diagonal matrices with the
entries $1,1,\dots,1$ and $-1,1,\dots,1$.
:::

For $n=0$ the group $\operatorname{GL}_n(\mathbb{R})$ has one element. For $n\geq1$ the matrices with positive determinant form a normal
subgroup of index $2$ in $\operatorname{GL}_n(\mathbb{R})$, by {prf:ref}`prop-orientations-and-isomorphisms`(2), and by (3) this
subgroup is the path component of the unit matrix.

% history

Möbius gave signs to areas and volumes in his book of 1827. The expression $ABC$ for a triangle has a positive or a negative value
according to the sense in which its perimeter is traversed if the vertices follow each other in this order, and a pyramid has a sign that
depends in a similar way on the order of its four vertices (Sections 17–19 of {cite}`Moebius1827`). In a note he explains why two congruent
systems of points in space that differ like left and right cannot be brought to coincide: this would need half a turn in a space of four
dimensions (note to Section 140 of {cite}`Moebius1827`). Grassmann, in 1844, calls two parallelograms of a plane equally signed if one has to
turn to the same side to pass from the direction of the first side to that of the second one. He relates this rule to the equation
$a.b=-b.a$ for his outer product. He proves it by two changes of a parallelogram that keep its sign: one stretches a side, or moves the end
of one side parallel to the other side. By such changes one can pass between any two pairs of sides for which one turns to the same side. He
also states a similar rule for parallelepipeds (Sections 28 and 37, pp. 48 and 61–63 of {cite}`Grassmann1844`).

Gauss explains the difference of right and left in a letter of 23 June 1846. Three lines $AB$, $AC$, $AD$ that start at a point and do not
lie in a plane, and three other such lines $ab$, $ac$, $ad$, taken in this order, have equal or inverted position. In the first case the
pyramid $ABCD$ can pass to the pyramid $abcd$ by gradual changes, and in the second case it has to vanish once in between. A cyclic
permutation of the three lines keeps the position, and an exchange of two of them inverts it. He adds that this difference cannot be brought
to concepts, and can only be shown by things that exist in space (p. 248 of {cite}`Gauss1900`). Von Staudt, in 1856, defines the sense of a
closed figure that is a continuous succession of points, of lines, or of planes by three of its elements $A$, $B$, $C$: the sense does not
change if the elements move without coinciding, $BCA$ and $CAB$ have the sense of $ABC$, and $CBA$ has the opposite one (Section 3, no. 47, pp. 29–30 of {cite}`Staudt1856`). Müller's article of 1910 on systems of coordinates says that there are two kinds of rectangular axes in
space: two systems of the same kind can be brought to coincide by a motion, and two systems of different kinds only with the help of a
reflection. He refers to Möbius and to the letter of Gauss (no. 3, p. 618 of {cite}`Mueller1910`).

Hilbert defines the half-rays of a line from a point $O$ by the relation of betweenness: two points are on the same side of $O$ if $O$ is
not between them, and so every point of a line divides it into two half-rays (Section 4, p. 8 of {cite}`Hilbert1899`). Rays and opposite rays are
in the second volume of the Projective Geometry of Veblen and Young (Section 23, p. 48 of {cite}`VeblenYoung1918`); according to its preface,
Young left the work at an early stage, and the title page names Veblen as the author of this volume. He divides the systems of $n+1$
independent points of a space of dimension $n$ into sense-classes: two systems belong to the same class if the affine transformation from
one to the other has a positive determinant. These transformations form a normal subgroup, there are exactly two sense-classes, and an even
permutation of the points preserves the class, while an odd one changes it (Section 31 and Theorem 29, pp. 63–64 of {cite}`VeblenYoung1918`).
For the points of a line he remarks that this agrees with the definition of sense as "the sign of a certain determinant", for which he
names no author. His list of works on the notion of sense consists of the note of Möbius, the letter of Gauss, two sections of von Staudt,
a paper of Study of 1913, and the article of Müller (Section 19, p. 40 of {cite}`VeblenYoung1918`).

On the line, in the plane, and in space of three dimensions Veblen shows that two systems are in the same class if and only if one arises
from the other by finitely many steps, in each of which one point moves without crossing the point, the line, or the plane through the
others (Section 159 and Theorems 17 to 19, pp. 409–413 of {cite}`VeblenYoung1918`). {prf:ref}`thm-deformation-of-oriented-bases`(1) is a
version of this for bases in any finite dimension. He concludes that in each of these cases a sense-class is connected, that is, any two of
its members belong to a continuous family of members with one parameter (Section 156, p. 405 of {cite}`VeblenYoung1918`), and that on the line a
sense-class consists of the pairs that arise from one pair by deformations in which the two points never coincide (Section 159, p. 410 of {cite}`VeblenYoung1918`). For the line, the plane, and space he notes that the affine transformations with positive determinant form a
continuous group, in which any two members belong to such a family, and that the group of all affine transformations is not continuous
(Sections 157 and 158, pp. 406–409 of {cite}`VeblenYoung1918`). These are forms of items (2) and (3) of
{prf:ref}`thm-deformation-of-oriented-bases` for points and for affine transformations.

Hatcher's book on algebraic topology describes an orientation in the sense of linear algebra as a class of ordered bases, where two bases
are equivalent if they differ by a linear map of positive determinant; it says how to deform an ordered basis to an orthonormal one, and
that two orthonormal bases differ by a rotation or by a rotation and a reflection (Section 3.B, p. 269 of {cite}`Hatcher2002`). The special
orthogonal group is path-connected, and the orthogonal group is a deformation retract of the general linear group over $\mathbb{R}$
(Section 3.D, p. 293 of {cite}`Hatcher2002`). An exercise in the same book connects the orientations of this page with those of manifolds: an
invertible linear map of $\mathbb{R}^n$ acts on the group $H_n(\mathbb{R}^n,\mathbb{R}^n\setminus\{0\})\cong\mathbb{Z}$ as $1$ or $-1$,
according to the sign of its determinant (Section 2.2, Exercise 7, p. 155 of {cite}`Hatcher2002`). In his text on vector bundles Hatcher proves
that $\operatorname{GL}_n(\mathbb{R})$ has exactly two path components, and he recalls the definition of an orientation by classes of
ordered bases (Section 1.2, p. 24 of {cite}`Hatcher2017`). Gallier and Quaintance define an orientation of a real vector space by the choice of a
basis. That bases with a change of positive determinant form two classes is an exercise there (Problem 12.8, p. 498 of {cite}`GallierQuaintance2026`), and they say that a permutation of a positive basis gives a positive basis if and only if it is even
(Definition 34.6, p. 1250 of {cite}`GallierQuaintance2026`). In the book of Loomis and Sternberg a nondegenerate symmetric bilinear form on a
real vector space $V$ of dimension $n$ gives two alternating forms of degree $n$ of square $\pm1$, and the choice of one of them amounts to
an orientation of $V$ (Chapter 7, Section 9, p. 320 of {cite}`LoomisSternberg1990`). Freed defines an orientation of a real vector space of
positive dimension as a component of the space of its bases, leaves the relation with the highest exterior power as an exercise, and treats
the zero space, which has two orientations as on this page (Definition 2.2, Exercise 2.6, and (2.8), pp. 15–16 of {cite}`Freed2012`).

Izhakian and Knebusch study the rays of a module over a supertropical semiring. There two vectors $x$ and $y$ are ray-equivalent if $rx=sy$
with nonzero scalars $r$ and $s$, so all nonzero scalars play the role of the positive ones (Section 2, p. 5 of {cite}`IzhakianKnebusch2022`).
Three of the works used here have not been refereed: the text of Freed consists of lecture notes, and the texts of Hatcher on vector bundles
and of Gallier and Quaintance are unpublished books.

% formalisation-note

The formalisation links to Mathlib on this page point to the files `Ray.lean` and `Orientation.lean` of the directory
`Mathlib/LinearAlgebra` (both by Joseph Myers), to `Mathlib/LinearAlgebra/ExteriorPower/Orientation.lean` (by Kirill
Kondrashov and Oliver Nash), and, for the determinant as an alternating form, to `Mathlib/LinearAlgebra/Determinant.lean` (by
Johannes Hölzl, Patrick Massot, Casper Putz, and Anne Baanen). The definition of rays over ordered rings on this page is that of Mathlib,
where it is given for modules over commutative semirings with a strict partial order. An orientation is there a ray of alternating forms in
variables that are indexed by a set $\iota$, for any module and any $\iota$; on this page $\iota$ is $\{1,\dots,n\}$, and the module has a
basis with $n$ elements. A change of the index set, which is a permutation of the variables if the set stays the same, is a separate
operation (`Orientation.reindex`). An oriented module is a module with an instance of the class `Module.Oriented`, whose field
`positiveOrientation` is the chosen orientation, and modules with an empty index set are oriented by the constant form $1$. For an
isomorphism $\nu$ from the highest exterior power to the ring, the orientation $[\omega_\nu]$ of
{prf:ref}`prop-orientations-and-the-highest-exterior-power`(3) is `exteriorPower.volOrientation`; the rays of the exterior
power itself, as in items (1) and (2) there, are not considered. Some results that were not found in Mathlib are in Tau Ceti (by the Tau
Ceti contributors, if no other author is named). The composition of isomorphisms in {prf:ref}`prop-orientations-and-isomorphisms`(1)
and the sign of a permutation of the variables, as in item (3) there, are in `TauCeti/LinearAlgebra/Orientation/Basic.lean`. That
the sign of the value of a form at a basis depends only on the ray of the form, which is a step to {prf:ref}`thm-two-orientations`(2), is
in `TauCeti/LinearAlgebra/Alternating/Conormal.lean` (by Claude Code and Codex), for ordered fields. The file
`TauCeti/LinearAlgebra/Orientation/Basis.lean` shows, over ordered rings, that a form which is positive on a basis is positive on
every basis with the same orientation, and that two bases have opposite orientations if and only if the determinant of the change is
negative, as in item (3) of that theorem. For {prf:ref}`thm-deformation-of-oriented-bases`(3), the file
`TauCeti/Analysis/Matrix/GeneralLinearGroup/Components.lean` shows that $\operatorname{GL}_n(\mathbb{R})$ has exactly two
connected components if $n\geq1$, and that the matrices with positive determinant form a path-connected set. A smooth path of matrices with
positive determinants from the identity matrix to a given one, as in item (2) there, is in
`TauCeti/Analysis/Matrix/PositiveDeterminant.lean`. No declarations were found in either library for the modules with exactly two
rays in {prf:ref}`prop-opposite-rays`(4), for {prf:ref}`ex-rays-torsion-and-partial-orders`, for the rays of the exterior power,
for the subgroup of the automorphisms with positive determinant and its index, and for the elementary changes in
{prf:ref}`thm-deformation-of-oriented-bases`(1).
