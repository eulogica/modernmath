(sec-henselian-rings)=
# Hensel's lemma and Henselian rings

Hensel's lemma says that, in a field that is complete for a non-Archimedean absolute value, a
polynomial has a zero near every approximate zero that is good enough. In this way many questions
about the field $\mathbb{Q}_p$ of $p$-adic numbers become questions about congruences modulo $p$
or modulo a small power of $p$. More precisely, let $f$ be a polynomial with coefficients in the
valuation ring, and let $a$ be an element of this ring with $|f(a)|<|f'(a)|^2$. Then $f$ has
exactly one zero $b$ in the ring with $|b-a|<|f'(a)|$. For example, $3^2\equiv2$ modulo $7$ and
the derivative $2\cdot3$ of $X^2-2$ at $3$ is invertible modulo $7$, so there is exactly one
$7$-adic integer $x=3+1\cdot7+2\cdot7^2+\cdots$ with $x^2=2$ and $x\equiv3$ modulo $7$. A local
ring is called Henselian if, for every monic polynomial over it, every simple zero modulo the
maximal ideal is the class of a zero in the ring.

This page contains

* Hensel's lemma for complete fields and for rings that are complete for the powers of an ideal ({prf:ref}`thm-hensel-lemma` and {prf:ref}`thm-adically-complete-hensel`);
* Henselian local rings and their elementary properties ({prf:ref}`def-henselian-local-ring` and {prf:ref}`prop-henselian-local-rings`);
* the characterisations of Henselian valuation rings by the uniqueness of extensions, by the lifting of factorisations, and by the general form of Hensel's lemma ({prf:ref}`thm-henselian-valued-fields`, with {prf:ref}`lem-unique-extension-conjugates`);
* extensions of Henselian valuations and of complete absolute values to algebraic extensions ({prf:ref}`prop-extensions-of-henselian-fields` and {prf:ref}`thm-extension-of-complete-absolute-values`), and a Henselian field that is not complete ({prf:ref}`ex-algebraic-p-adic-numbers`);
* Krasner's lemma ({prf:ref}`thm-krasner-lemma`);
* the squares, the roots of unity, and the automorphisms of $\mathbb{Q}_p$ ({prf:ref}`thm-squares-p-adic`, {prf:ref}`thm-roots-of-unity-p-adic`, and {prf:ref}`thm-automorphisms-of-p-adic-numbers`).

**Conventions.** Rings are commutative and have an identity element. For a polynomial $f$ we write $f'$ for its formal derivative. If $A$ is a local ring with maximal ideal $M$ and residue field $k=A/M$, then $\overline a\in k$ is the class of $a\in A$, and $\overline f\in k[X]$ is the polynomial whose coefficients are the classes of the coefficients of $f\in A[X]$.
Valuations are written additively, with $\mathcal{O}_v$, $\mathcal{M}_v$, $k_v$, and $\Gamma_v$ as on [](#sec-valuation-rings). We use the following formula. If $f\in A[X]$ and $a\in A$, then there are $c_2,\dots,c_n\in A$ with

$$
f(a+Z)=f(a)+f'(a)Z+c_2Z^2+\cdots+c_nZ^n.
$$

:::{prf:theorem} Hensel's lemma
:label: thm-hensel-lemma

Let $K$ be a field that is complete for a non-Archimedean absolute value $|\cdot|$, and let $\mathcal{O}$ be its valuation ring. Let $f\in\mathcal{O}[X]$ and $a\in\mathcal{O}$ with

$$
|f(a)|<|f'(a)|^2.
$$

Then there is exactly one $b\in\mathcal{O}$ with $f(b)=0$ and $|b-a|<|f'(a)|$. Moreover $|b-a|=|f(a)|/|f'(a)|$ and $|f'(b)|=|f'(a)|$.
:::

:::{prf:proof}
Let $d=f'(a)$ and $c=f(a)/d^2$, so that $d\neq0$ and $|c|<1$. By the formula in the conventions there is $r\in\mathcal{O}[Y]$ with

$$
f(a+dY)=d^2\bigl(c+Y+Y^2r(Y)\bigr).
$$

So $b=a+dy$ is as required if and only if $|y|<1$ and $\varphi(y)=y$, where $\varphi(y)=-c-y^2r(y)$. Let $y,z\in K$ with $|y|<1$ and $|z|<1$. For $i\geq2$ we have $y^i-z^i=(y-z)\sum_{j=0}^{i-1}y^jz^{i-1-j}$, and so

$$
|\varphi(y)-\varphi(z)|\leq\max\{|y|,|z|\}\,|y-z|.
$$

In particular $\varphi$ has at most one fixed point $y$ with $|y|<1$. Let $D=\{y\in K:|y|\leq|c|\}$. If $y\in D$, then $|\varphi(y)|\leq\max\{|c|,|y|^2\}\leq|c|$. So $\varphi$ maps $D$ to $D$, and it is a contraction of $D$ with constant $|c|<1$. As a closed subset of $K$ the set $D$ is complete, so $\varphi$ has a fixed point $y\in D$ by {prf:ref}`thm-banach-fixed-point`.
If $y\neq0$, then $|y^2r(y)|\leq|y|^2<|y|$, so $|c|=|y+y^2r(y)|=|y|$. If $y=0$, then $c=0$. So $|b-a|=|d||y|=|d||c|=|f(a)|/|f'(a)|$. Finally $f'(b)-f'(a)$ is a multiple of $b-a$ in $\mathcal{O}$, so $|f'(b)-f'(a)|\leq|b-a|<|f'(a)|$, and $|f'(b)|=|f'(a)|$.
:::

If $f'(a)$ is invertible in $\mathcal{O}$, then the hypothesis is $|f(a)|<1$. So every simple zero of $\overline f$ in the residue field is the class of exactly one zero of $f$ in $\mathcal{O}$. If $f'(a)$ is not invertible, a better approximation is needed. For example, $f=X^2-5$ has the zero $1$ modulo $4$, but it has no zero in $\mathbb{Z}_2$ ({prf:ref}`thm-squares-p-adic`).

:::{prf:theorem} Hensel's lemma for adically complete rings
:label: thm-adically-complete-hensel

Let $I$ be an ideal of a ring $A$ such that $A$ is complete for the powers of $I$, that is, the canonical map from $A$ to the inverse limit of the rings $A/I^n$ with $n\geq1$ is bijective. Let $f\in A[X]$ and $a\in A$ be such that $f(a)\in I$ and the class of $f'(a)$ in $A/I$ is invertible. Then there is exactly one $b\in A$ with $f(b)=0$ and $b-a\in I$.
:::

:::{prf:proof}
First let $u\in A$ be an element whose class in $A/I$ is invertible. Then $uw=1-i$ with $w\in A$ and $i\in I$. Since $A$ is complete, there is $s\in A$ with $s\equiv1+i+\cdots+i^{n-1}$ modulo $I^n$ for all $n\geq1$. So $(1-i)s\equiv1$ modulo $I^n$ for all $n$, and $(1-i)s=1$, because the intersection of the ideals $I^n$ is $0$. So $u$ is invertible in $A$.

If $x\equiv a$ modulo $I$, then $f'(x)\equiv f'(a)$ modulo $I$, so $f'(x)$ is invertible. Let $x_1=a$ and $x_{n+1}=x_n-f(x_n)/f'(x_n)$. We show by induction that $x_n\equiv a$ modulo $I$ and $f(x_n)\in I^n$. This holds for $n=1$. If it holds for $n$, then $h=x_{n+1}-x_n\in I^n$ and
$f(x_{n+1})=f(x_n)+f'(x_n)h+h^2t=h^2t$ with some $t\in A$, so $f(x_{n+1})\in I^{2n}\subseteq I^{n+1}$. Since $x_{n+1}\equiv x_n$ modulo $I^n$ for all $n$, there is $b\in A$ with $b\equiv x_n$ modulo $I^n$ for all $n$. Then $b\equiv a$ modulo $I$, and $f(b)\equiv f(x_n)\equiv0$ modulo $I^n$ for all $n$, so $f(b)=0$.

Let also $f(b+h)=0$ with $h\in I$. Then $0=f(b+h)-f(b)=h(f'(b)+ht)$ with some $t\in A$. The second factor is congruent to $f'(a)$ modulo $I$, so it is invertible, and $h=0$.
:::

The sequence in the proof is Newton's iteration. It converges faster than the proof says: $x_{n+1}\equiv b$ modulo $I^{2^n}$ ({prf:ref}`thm-newton-iteration-in-complete-rings`).

:::{prf:definition} Henselian local ring
:label: def-henselian-local-ring

A local ring $A$ with maximal ideal $M$ is *Henselian* if for every monic polynomial $f\in A[X]$ and every $a\in A$ with $f(a)\in M$ and $f'(a)\notin M$ there is $b\in A$ with $f(b)=0$ and $b-a\in M$. A valuation $v$ of a field $K$ is *Henselian* if $\mathcal{O}_v$ is Henselian, and then $(K,v)$ is called a *Henselian valued field*.
:::

So $A$ is Henselian if and only if for every monic polynomial $f\in A[X]$ every simple zero of $\overline f$ in $k$ is the class of a zero of $f$ in $A$.

:::{prf:proposition} Elementary properties
:label: prop-henselian-local-rings

Let $A$ be a local ring with maximal ideal $M$.

1. Let $f\in A[X]$ and $a\in A$ with $f(a)\in M$ and $f'(a)\notin M$. Then there is at most one $b\in A$ with $f(b)=0$ and $b-a\in M$. If $A$ is Henselian, then there is such an element $b$, also if $f$ is not monic.
1. If $A$ is Henselian and $J\neq A$ is an ideal of $A$, then $A/J$ is Henselian.
1. Fields are Henselian, and so are the local rings $A$ that are complete for the powers of $M$.

:::

:::{prf:proof}
(1) If $f(b)=f(b+h)=0$ with $b\equiv a$ modulo $M$ and $h\in M$, then $0=h(f'(b)+ht)$ for some $t\in A$. The second factor is not in $M$, so it is invertible, and $h=0$.

Let $A$ be Henselian. We write $f(a+Z)=\sum_{i=0}^nc_iZ^i$ with $n\geq1$, $c_0=f(a)\in M$, and $c_1=f'(a)\notin M$. Let

$$
g=X^n+c_1X^{n-1}+\sum_{i=2}^nc_0^{i-1}c_iX^{n-i}.
$$

Then $\overline g=X^{n-1}(X+\overline{c_1})$, and $-\overline{c_1}\neq0$ is a simple zero of $\overline g$. So there is $z\in A$ with $g(z)=0$ and $z\equiv-c_1$ modulo $M$. In particular $z$ is invertible. Let $b=a+c_0z^{-1}$. Then $b-a\in M$ and

$$
f(b)=c_0+\sum_{i=1}^nc_ic_0^iz^{-i}=c_0z^{-n}g(z)=0.
$$

(2) The ring $A/J$ is local with maximal ideal $M/J$. Let $f$ be a monic polynomial over $A/J$ and $a\in A/J$ with $f(a)\in M/J$ and $f'(a)\notin M/J$. We choose a monic polynomial $f_1\in A[X]$ and $a_1\in A$ that have the classes $f$ and $a$. Then $f_1(a_1)\in M$ and $f_1'(a_1)\notin M$. So there is a zero $b_1$ of $f_1$ with $b_1-a_1\in M$, and its class in $A/J$ is as required.

(3) If $A$ is a field, then $M=0$, and one can take $b=a$. The second statement is a case of {prf:ref}`thm-adically-complete-hensel`.
:::

:::{prf:lemma} Values of conjugate elements
:label: lem-unique-extension-conjugates

Let $L/K$ be an algebraic extension of fields, let $v$ be a valuation of $K$, and let $w$ be a valuation of $L$ that extends $v$. Suppose that $\mathcal{O}_w$ is the only valuation ring $B$ of $L$ with $B\cap K=\mathcal{O}_v$.

1. $w(\sigma(x))=w(x)$ for all $\sigma\in\operatorname{Aut}_K(L)$ and $x\in L$.
1. Let $L/K$ be normal, and let $x\in L$ have the minimal polynomial $X^n+a_{n-1}X^{n-1}+\cdots+a_0$ over $K$. Then all zeros of this polynomial in $L$ have the value $w(x)$. Moreover $n\,w(x)=v(a_0)$, and $v(a_i)\geq(n-i)\,w(x)$ for $0\leq i<n$.

:::

:::{prf:proof}
(1) Let $\sigma\in\operatorname{Aut}_K(L)$. Then $\sigma(\mathcal{O}_w)$ is a valuation ring of $L$ whose intersection with $K$ is $\mathcal{O}_v$. So $\sigma(\mathcal{O}_w)=\mathcal{O}_w$, and $\sigma(\mathcal{M}_w)=\mathcal{M}_w$. Let $x\in L^\times$ and $y=\sigma(x)/x$. Since $\sigma$ permutes the finitely many zeros of the minimal polynomial of $x$ in $L$, there is $m\geq1$ with $\sigma^m(x)=x$. So

$$
y\,\sigma(y)\cdots\sigma^{m-1}(y)=\sigma^m(x)/x=1.
$$

If $w(y)>0$, then $y$ and all $\sigma^i(y)$ are in $\mathcal{M}_w$, and $1\in\mathcal{M}_w$, which is a contradiction. If $w(y)<0$, we apply the same argument to $y^{-1}$. So $w(y)=0$.

(2) The minimal polynomial is the product of the polynomials $X-x_i$ with elements $x_1,\dots,x_n$ of $L$. They are the images of $x$ under automorphisms in $\operatorname{Aut}_K(L)$, by {prf:ref}`cor-conjugate-elements`, so $w(x_i)=w(x)$ by (1). Since $a_0=\pm x_1\cdots x_n$, we have $v(a_0)=n\,w(x)$. The coefficient $a_i$ is up to the sign the sum of all products of $n-i$ of the elements $x_1,\dots,x_n$ with
different indices, so $v(a_i)\geq(n-i)\,w(x)$.
:::

:::{prf:theorem} Henselian valued fields
:label: thm-henselian-valued-fields

Let $v$ be a valuation of a field $K$ with ring $A=\mathcal{O}_v$ and residue field $k$. The following are equivalent:

- (a) $v$ is Henselian;
- (b) for every algebraic extension $L$ of $K$ there is exactly one valuation ring $B$ of $L$ with $B\cap K=A$;
- (c) if $f\in A[X]$ and $\overline f=g_0h_0\neq0$ with coprime polynomials $g_0,h_0\in k[X]$, then there are $g,h\in A[X]$ with $f=gh$, $\overline g=g_0$, $\overline h=h_0$, and $\deg g=\deg g_0$;
- (d) if $f\in A[X]$ and $a\in A$ with $v(f(a))>2v(f'(a))$, then there is exactly one $b\in A$ with $f(b)=0$ and $v(b-a)>v(f'(a))$.

If these conditions hold, then the element $b$ in (d) satisfies $v(b-a)=v(f(a))-v(f'(a))$.
:::

:::{prf:proof}
(a) implies (d): Let $d=f'(a)$. Then $d\neq0$, and $c=f(a)/d^2\in\mathcal{M}_v$. By the formula in the conventions there is $r\in A[Y]$ with $f(a+dY)=d^2g$, where $g=c+Y+Y^2r$. Since $g(0)=c\in\mathcal{M}_v$ and $g'(0)=1$, there is exactly one $y\in\mathcal{M}_v$ with $g(y)=0$, by {prf:ref}`prop-henselian-local-rings`(1). So $b=a+dy$ is the only element as in (d). Since
$c=-y(1+yr(y))$, we have $v(y)=v(c)$ and $v(b-a)=v(d)+v(c)=v(f(a))-v(d)$.

(d) implies (a): If $f(a)\in\mathcal{M}_v$ and $f'(a)\notin\mathcal{M}_v$, then $v(f(a))>0=2v(f'(a))$, and (d) gives a zero $b$ with $v(b-a)>0$.

(c) implies (a): Let $f$ be monic, and let $\overline a$ be a simple zero of $\overline f$. Then $\overline f=(X-\overline a)h_0$ with $h_0(\overline a)=\overline f'(\overline a)\neq0$. So $X-\overline a$ and $h_0$ are coprime. By (c) the polynomial $f$ has a factor $g=uX-w$ with $u,w\in A$, $\overline u=1$, and $\overline w=\overline a$. So $u$ is invertible in $A$, and $b=w/u$ is a zero of $f$ with $\overline b=\overline a$.

(a) implies (b): By {prf:ref}`thm-extension-of-valuations` there is at least one such ring $B$. Suppose that an algebraic extension $L$ of $K$ has two of them. An element $x$ that is in one of them and not in the other is in the finite extension $K(x)$, so the intersections of the two rings with $K(x)$ are different. So we may assume that $L/K$ is finite, and by {prf:ref}`thm-normal-closure` and
{prf:ref}`thm-extension-of-valuations` that it is normal. Let $G=\operatorname{Aut}_K(L)$, let $B$ be one of the rings, and let $H=\{\sigma\in G:\sigma(B)=B\}$. By {prf:ref}`thm-conjugate-extensions`(1) all rings in question are of the form $\sigma(B)$ with $\sigma\in G$, so $H\neq G$.

Let $E$ be the fixed field of $H$ in $L$. By {prf:ref}`thm-artin-fixed-field` the extension $L/E$ is a Galois extension with the group $H$. If $\sigma\in G$ and $\sigma(B)\cap E=B\cap E$, then by {prf:ref}`thm-conjugate-extensions`(1), applied to $L/E$, there is $\tau\in H$ with $\sigma(B)=\tau(B)=B$, and so $\sigma\in H$. Let $C$ be the integral closure of $A$ in $E$. By
{prf:ref}`thm-valuation-rings-in-algebraic-extensions` there are only finitely many valuation rings $D$ of $E$ with $D\cap K=A$, and the ideals $M_D\cap C$ are different maximal ideals of $C$. By {prf:ref}`thm-chinese-remainder` there is $c\in C$ with $c-1\in M_{B\cap E}$ and $c\in M_D$ for all these $D\neq B\cap E$. For every $q\geq1$ the power $c^q$ has the same properties. So we may assume that $c$ is separable
over $K$, by {prf:ref}`thm-separable-closure` and {prf:ref}`thm-purely-inseparable`. If $\sigma\in H$, then $\sigma(c)=c$. If $\sigma\in G\setminus H$, then $D=\sigma^{-1}(B)\cap E$ is different from $B\cap E$. So $c\in M_D\subseteq\sigma^{-1}(M_B)$, and $\sigma(c)\in M_B$. In particular $\sigma(c)\neq c$, because $c\notin M_B$. Since $H\neq G$, it follows that $c\notin K$.

Let $f$ be the minimal polynomial of $c$ over $K$, and let $m\geq2$ be its degree. By {prf:ref}`prop-integral-minimal-polynomial` we have $f\in A[X]$. The polynomial $f$ is the product of the polynomials $X-c_i$ with different elements $c_1=c,c_2,\dots,c_m$ of $L$. By {prf:ref}`cor-conjugate-elements` the elements $c_2,\dots,c_m$ are of the form $\sigma(c)$ with $\sigma\in G$, and
$\sigma\notin H$ because $c_i\neq c$. So they are in $M_B$. It follows that $\overline f=(X-1)X^{m-1}$ over the residue field of $B$, and so over $k$. By (a) the simple zero $1$ of $\overline f$ is the class of a zero of $f$ in $A$. This contradicts the irreducibility of $f$ over $K$.

(b) implies (c): Let $L$ be an algebraic closure of $K$, let $w$ be a valuation of $L$ that extends $v$, and let $B=\mathcal{O}_w$. By (b) the hypothesis of {prf:ref}`lem-unique-extension-conjugates` holds. First let $q=\sum_{i=0}^na_iX^i\in A[X]$ be irreducible in $K[X]$, of degree $n$, with $\overline q\neq0$. We show that $\overline q$ is constant, or $\deg\overline q=n$ and $\overline q$ is a constant multiple of a
power of an irreducible polynomial of $k[X]$. Let $x_1,\dots,x_n$ be the zeros of $q$ in $L$, with their multiplicities. By the lemma they have the same value $\gamma$, and $v(a_i/a_n)\geq(n-i)\gamma$ for all $i$, with equality for $i=0$.

If $v(a_n)>0$, then $\gamma<0$, because otherwise $v(a_i)>0$ for all $i$. So $v(a_0)<v(a_i)$ for $1\leq i\leq n$. Since $\overline q\neq0$, it follows that $v(a_0)=0$ and $v(a_i)>0$ for $i\geq1$, and $\overline q$ is constant. If $v(a_n)=0$, then $n\gamma=v(a_0)\geq0$. So $\gamma\geq0$, all $x_i$ are in $B$, and $\overline q=\overline{a_n}\prod_{i=1}^n(X-\overline{x_i})$ over the residue field of $B$. Let $r\in A[X]$ be a polynomial
such that $\overline r$ is an irreducible factor of $\overline q$ in $k[X]$ with $\overline r(\overline{x_1})=0$. Then $r(x_1)\in M_B$. For every $i$ there is $\sigma\in\operatorname{Aut}_K(L)$ with $\sigma(x_1)=x_i$, and $w(r(x_i))=w(\sigma(r(x_1)))=w(r(x_1))>0$. So all $\overline{x_i}$ are zeros of $\overline r$. Every irreducible factor of $\overline q$ in $k[X]$ has a zero $\overline{x_i}$, so it is a constant multiple of
$\overline r$. This proves the statement on $q$.

Now let $f$, $g_0$, and $h_0$ be as in (c). If $f$ is constant, let $g\in A$ have the class $g_0$. Then $g$ is invertible in $A$, and we can take $h=f/g$. Let $f$ be not constant. By {prf:ref}`thm-gauss-extension`(3) we have $f=q_1\cdots q_s$ with polynomials $q_j\in A[X]$ that are irreducible in $K[X]$. Then $\overline{q_j}\neq0$ for all $j$. Let $g_1$ be the product of those $q_j$ for which $\overline{q_j}$ is not constant and has a
common irreducible factor with $g_0$, and let $h_1$ be the product of the others. Then $\overline{g_1}\,\overline{h_1}=g_0h_0$. By the statement on the polynomials $q_j$ all irreducible factors of $\overline{g_1}$ divide $g_0$, and no irreducible factor of $\overline{h_1}$ divides $g_0$. Since $g_0$ and $h_0$ are coprime, it follows that $g_0=e\overline{g_1}$ and $h_0=e^{-1}\overline{h_1}$ for some $e\in k^\times$. Let $u\in A$ have the class $e$. Then
$u$ is invertible, and $g=ug_1$ and $h=u^{-1}h_1$ are as required, because $\deg g_1=\deg\overline{g_1}$.
:::

For a valuation $v$ of a field $K$ the sets $\{x\in K:v(x)>\gamma\}$ with $\gamma\in\Gamma_v$ form a basis of neighbourhoods of $0$ for a topology on $K$. If $v$ does not have rank one, then $K$ can be complete for this topology although $v$ is not Henselian. For example, let $K$ be the field $\mathbb{Q}((t))$ of formal Laurent series, let $p$ be a prime number, and let
$A=\{f\in\mathbb{Q}[[t]]:f(0)\in\mathbb{Z}_{(p)}\}$. By {prf:ref}`thm-composition-of-valuations` this is a valuation ring of $K$. Let $M$ be its maximal ideal, and let $v$ be a valuation with the ring $A$. For $x\in K^\times$ the set $\{y\in K:v(y)>v(x)\}$ is $xM$, and if $x$ is the product of $t^n$ and an invertible element of $\mathbb{Q}[[t]]$, then $t^{n+1}\mathbb{Q}[[t]]\subseteq xM\subseteq t^n\mathbb{Q}[[t]]$. So $v$ defines the topology of the $t$-adic
absolute value, and $K$ is complete for it, by {prf:ref}`ex-laurent-series-fields`. The polynomial $X^2+X+p$ has the simple zeros $0$ and $-1$
modulo $M$. But it has no zero $b\in A$, because then $b(0)$ would be a rational zero, and the discriminant $1-4p$ is negative.

:::{prf:proposition} Extensions of Henselian valuations
:label: prop-extensions-of-henselian-fields

Let $v$ be a Henselian valuation of a field $K$, let $L/K$ be an algebraic extension, and let $w$ be a valuation of $L$ that extends $v$.

1. The valuation $w$ is Henselian, $\mathcal{O}_w$ is the integral closure of $\mathcal{O}_v$ in $L$, and $w(\sigma(x))=w(x)$ for all $\sigma\in\operatorname{Aut}_K(L)$ and $x\in L$.
1. If $x\in L$ has the minimal polynomial $X^n+a_{n-1}X^{n-1}+\cdots+a_0$ over $K$, then $n\,w(x)=v(a_0)$. In particular $x\in\mathcal{O}_w$ if and only if $a_0\in\mathcal{O}_v$.
1. If $f=\sum_{i=0}^na_iX^i\in K[X]$ is irreducible of degree $n$, then $v(a_i)\geq\min\{v(a_0),v(a_n)\}$ for $0\leq i\leq n$.

:::

:::{prf:proof}
(1) Let $L'/L$ be an algebraic extension. A valuation ring $B$ of $L'$ with $B\cap L=\mathcal{O}_w$ satisfies $B\cap K=\mathcal{O}_v$, and by {prf:ref}`thm-henselian-valued-fields` there is only one such ring. So $w$ is Henselian by the same theorem. The second statement is {prf:ref}`thm-extension-of-valuations`(2), and the third is {prf:ref}`lem-unique-extension-conjugates`(1).

(2) Let $L'$ be an algebraic closure of $L$. By {prf:ref}`thm-extension-of-valuations` there is a valuation $w'$ of $L'$ that extends $w$. The statement follows from {prf:ref}`lem-unique-extension-conjugates`(2) for $L'/K$ and $w'$.

(3) If $a_0=0$, then $n=1$, and there is nothing to prove. Otherwise let $L$ now be an algebraic closure of $K$, with a valuation $w$ that extends $v$, let $x\in L$ be a zero of $f$, and let $\gamma=w(x)$. By {prf:ref}`lem-unique-extension-conjugates`(2) we have $v(a_i)\geq v(a_n)+(n-i)\gamma$ for all $i$, with equality for $i=0$. If $\gamma\geq0$, then $v(a_i)\geq v(a_n)$. If $\gamma<0$, then $v(a_i)\geq v(a_n)+n\gamma=v(a_0)$.
:::

:::{prf:theorem} Extension of complete absolute values
:label: thm-extension-of-complete-absolute-values

Let $K$ be a field that is complete for a non-Archimedean absolute value $|\cdot|$, and let $L/K$ be an algebraic extension.

1. The valuation ring of $K$ is Henselian.
1. There is exactly one absolute value on $L$ that extends $|\cdot|$. It is non-Archimedean. If $x\in L$ has the minimal polynomial $X^n+a_{n-1}X^{n-1}+\cdots+a_0$ over $K$, then $|x|=|a_0|^{1/n}$. If $L/K$ is finite of degree $m$, then $|x|=|N(x)|^{1/m}$, where $N(x)$ is the determinant of the $K$-linear map $y\mapsto xy$ on $L$.
1. Let $L/K$ be finite, and let $e_1,\dots,e_m$ be a basis of $L$ over $K$. Then $(x_1,\dots,x_m)\mapsto x_1e_1+\cdots+x_me_m$ is a homeomorphism from $K^m$ to $L$, and $L$ is complete.

:::

:::{prf:proof}
(1) By {prf:ref}`thm-hensel-lemma` the valuation $v=-\log|\cdot|$ satisfies condition (d) of {prf:ref}`thm-henselian-valued-fields`.

(2) Let $w$ be a valuation of $L$ that extends $v$. By {prf:ref}`prop-extensions-of-henselian-fields`(2) for every $\gamma\in\Gamma_w$ there is $n\geq1$ with $n\gamma\in\Gamma_v\subseteq\mathbb{R}$. The number $\psi(\gamma)=(n\gamma)/n$ does not depend on $n$, and $\psi\colon\Gamma_w\to\mathbb{R}$ is a homomorphism that is the identity on $\Gamma_v$. It is strictly increasing, because $\gamma>0$ implies
$n\gamma>0$. So $x\mapsto e^{-\psi(w(x))}$ is a non-Archimedean absolute value on $L$ that extends $|\cdot|$.

Let $|\cdot|$ be any absolute value on $L$ that extends the one of $K$. It is non-Archimedean by {prf:ref}`prop-absolute-value-basics`(1), so $-\log|\cdot|$ is a valuation of $L$ that extends $v$. By {prf:ref}`prop-extensions-of-henselian-fields`(2) we have $-n\log|x|=v(a_0)$, that is, $|x|^n=|a_0|$. This shows that the absolute value is unique. If $L/K$ is finite of degree $m$, then $L$ is a vector space over $K(x)$ of
dimension $m/n$. So the matrix of $y\mapsto xy$ in a suitable basis consists of $m/n$ equal diagonal blocks. Each block is the matrix of the multiplication by $x$ on $K(x)$ in the basis $1,x,\dots,x^{n-1}$, which has the determinant $(-1)^na_0$. So $|N(x)|=|a_0|^{m/n}=|x|^m$.

(3) We show by induction on $m$ that for linearly independent elements $e_1,\dots,e_m$ of $L$ there is a number $C>0$ with

$$
\max_{1\leq i\leq m}|x_i|\leq C\,|x_1e_1+\cdots+x_me_m|\qquad\text{for all }x_1,\dots,x_m\in K.
$$

For $m=1$ this is clear. Let $m\geq2$, and let $E_i$ be the subspace of $L$ that is generated by the $e_j$ with $j\neq i$. By the induction hypothesis a Cauchy sequence in $E_i$ has coordinates that are Cauchy sequences in $K$, so $E_i$ is complete, and it is closed in $L$. Since $e_i\notin E_i$, there is $\delta_i>0$ with $|e_i+y|\geq\delta_i$ for all $y\in E_i$. If $x_i\neq0$, then
$|x_1e_1+\cdots+x_me_m|=|x_i||e_i+y|\geq\delta_i|x_i|$ with some $y\in E_i$. So we can take $C=\max_i\delta_i^{-1}$.

For a basis the inequality shows that the map in (3) has a continuous inverse, and that $L$ is complete. The map itself is continuous, because addition and multiplication are.
:::

So the absolute value of $\mathbb{Q}_p$ has exactly one extension to an algebraic closure of $\mathbb{Q}_p$, and every finite extension of $\mathbb{Q}_p$ is complete and locally compact.

:::{prf:example} Algebraic $p$-adic numbers
:label: ex-algebraic-p-adic-numbers

Let $p$ be a prime number, and let $F$ be the set of the elements of $\mathbb{Q}_p$ that are algebraic over $\mathbb{Q}$. This is a field. Its valuation ring $F\cap\mathbb{Z}_p$ is Henselian. Indeed, if $f$ is a monic polynomial over $F\cap\mathbb{Z}_p$ and $a\in F\cap\mathbb{Z}_p$ is a simple zero modulo the maximal ideal, then $f$ has a zero $b\in\mathbb{Z}_p$ with $|b-a|_p<1$, and $b$ is algebraic over $F$, so it is in $F$. There are only countably many
polynomials with rational coefficients, so $F$ is countable, and $F\neq\mathbb{Q}_p$ by {prf:ref}`thm-topology-of-p-adic-numbers`(4). Since $F$ is dense in $\mathbb{Q}_p$, it is not complete.

The local ring $\mathbb{Z}_{(p)}$ is not Henselian. The polynomial $X^2+X+p$ is congruent to $X(X+1)$ modulo $p$ and has the simple zeros $0$ and $-1$ there. But it has no rational zero, because its discriminant $1-4p$ is negative.
:::

:::{prf:theorem} Krasner's lemma
:label: thm-krasner-lemma

Let $v$ be a Henselian valuation of a field $K$, let $L$ be an algebraic closure of $K$, and let $w$ be a valuation of $L$ that extends $v$. Let $a\in L$ be separable over $K$, and let $b\in L$ satisfy

$$
w(b-a)>w(a'-a)
$$

for all zeros $a'\neq a$ of the minimal polynomial of $a$ over $K$. Then $K(a)\subseteq K(b)$.
:::

:::{prf:proof}
Let $\sigma$ be an automorphism of $L$ over $K(b)$. By {prf:ref}`prop-extensions-of-henselian-fields`(1) we have $w(\sigma(a)-b)=w(\sigma(a-b))=w(a-b)$. So

$$
w(\sigma(a)-a)\geq\min\{w(\sigma(a)-b),w(b-a)\}=w(b-a).
$$

Since $\sigma(a)$ is a zero of the minimal polynomial of $a$ over $K$, the hypothesis gives $\sigma(a)=a$. The extension $L/K(b)$ is normal. So by {prf:ref}`cor-conjugate-elements` the element $a$ is the only zero in $L$ of its minimal polynomial over $K(b)$. This polynomial divides the minimal polynomial of $a$ over $K$, so it has no multiple zeros, and it is $X-a$. So $a\in K(b)$.
:::

:::{prf:theorem} Squares in $\mathbb{Q}_p$
:label: thm-squares-p-adic

Let $p$ be a prime number, and let $x=p^nu$ with $n\in\mathbb{Z}$ and $u\in\mathbb{Z}_p^\times$.

1. Let $p$ be odd. Then $x$ is a square in $\mathbb{Q}_p$ if and only if $n$ is even and the class of $u$ in $\mathbb{Z}_p/p\mathbb{Z}_p$ is a square. If $u$ is an integer, the second condition is $\left(\frac{u}{p}\right)=1$. The quotient of $\mathbb{Q}_p^\times$ by the subgroup of the squares has order $4$. If $e$ is an integer with $\left(\frac{e}{p}\right)=-1$, then $1,e,p,ep$ represent its elements.
1. Let $p=2$. Then $x$ is a square in $\mathbb{Q}_2$ if and only if $n$ is even and $u\in1+8\mathbb{Z}_2$. The quotient of $\mathbb{Q}_2^\times$ by the subgroup of the squares has order $8$, and $\pm1,\pm2,\pm5,\pm10$ represent its elements.

:::

:::{prf:proof}
If $x=y^2$, then $n=2v_p(y)$ is even, and $u$ is the square of $p^{-n/2}y\in\mathbb{Z}_p^\times$. So $x$ is a square if and only if $n$ is even and $u$ is a square in $\mathbb{Z}_p^\times$. Let $f=X^2-u$.

(1) If the class of $u$ is the square of the class of $a\in\mathbb{Z}_p$, then $a$ is invertible, $|f(a)|_p<1$, and $|f'(a)|_p=|2a|_p=1$. So $f$ has a zero in $\mathbb{Z}_p$ by {prf:ref}`thm-hensel-lemma`. The converse is clear. The group $(\mathbb{Z}/p)^\times$ is cyclic of the even order $p-1$, so its squares form a subgroup of index $2$. So the class of $x$ modulo the squares is determined by the parity of $n$ and by the class of $u$ modulo this subgroup, and
all four cases occur.

(2) If $u\in1+8\mathbb{Z}_2$, then $|f(1)|_2=|1-u|_2\leq1/8<1/4=|f'(1)|_2^2$, and $f$ has a zero in $\mathbb{Z}_2$ by {prf:ref}`thm-hensel-lemma`. Conversely, an element of $\mathbb{Z}_2^\times$ is of the form $1+2c$ with $c\in\mathbb{Z}_2$, and $(1+2c)^2=1+4c(c+1)\in1+8\mathbb{Z}_2$, because $c$ or $c+1$ is in $2\mathbb{Z}_2$. By {prf:ref}`prop-p-adic-unit-groups` the quotient of $\mathbb{Z}_2^\times$ by $1+8\mathbb{Z}_2$ is isomorphic to
$(\mathbb{Z}/8)^\times$, which has order $4$, and its elements are the classes of $1$, $-1$, $5$, and $-5$. Together with the parity of $n$ this gives the statement.
:::

:::{prf:theorem} Roots of unity in $\mathbb{Q}_p$
:label: thm-roots-of-unity-p-adic

Let $p$ be a prime number.

1. The polynomial $X^{p-1}-1$ has $p-1$ zeros in $\mathbb{Z}_p$. They form a cyclic group $\mu_{p-1}$, and the reduction modulo $p$ is an isomorphism from $\mu_{p-1}$ to $(\mathbb{Z}/p)^\times$.
1. If $p$ is odd, then every root of unity in $\mathbb{Q}_p$ is in $\mu_{p-1}$. The roots of unity in $\mathbb{Q}_2$ are $1$ and $-1$.
1. For every $a\in\mathbb{Z}_p$ the sequence $(a^{p^n})_{n\geq0}$ converges in $\mathbb{Z}_p$. Its limit is the only element of $\mu_{p-1}\cup\{0\}$ that is congruent to $a$ modulo $p\mathbb{Z}_p$.

:::

:::{prf:proof}
(1) Let $f=X^{p-1}-1$. For $a\in\mathbb{Z}_p^\times$ we have $f(a)\in p\mathbb{Z}_p$ by {prf:ref}`thm-euler-theorem`, and $f'(a)=(p-1)a^{p-2}$ is invertible. By {prf:ref}`thm-hensel-lemma` every class of $(\mathbb{Z}/p)^\times$ contains exactly one zero of $f$. The zeros of $f$ in $\mathbb{Z}_p$ are invertible and form a group, and it is cyclic by {prf:ref}`thm-finite-multiplicative-subgroups`.

(2) A root of unity in $\mathbb{Q}_p$ has the absolute value $1$, so it is in $\mathbb{Z}_p^\times$. By (1) it is the product of an element of $\mu_{p-1}$ and a root of unity in $1+p\mathbb{Z}_p$. Let $x=1+y\neq1$ with $y\in p\mathbb{Z}_p$, and let $l$ be a prime number. We have

$$
x^l-1=ly+\binom l2y^2+\cdots+ly^{l-1}+y^l.
$$

If $l\neq p$, then $|ly|_p=|y|_p$, and all other terms have an absolute value of at most $|y|_p^2<|y|_p$. If $l=p$ is odd, then $|ly|_p=|p|_p|y|_p$, the terms $\binom piy^i$ with $1<i<p$ have an absolute value of at most $|p|_p|y|_p^2$, and $|y^p|_p\leq|p|_p^{p-1}|y|_p\leq|p|_p^2|y|_p$. In both cases $|x^l-1|_p=|ly|_p\neq0$. So for odd $p$ the group $1+p\mathbb{Z}_p$ has no element of prime order, and its only root of unity is $1$. For $p=2$ it has no element of
odd prime order, and it has no element of order $4$, because its square would be $-1$, which is not a square in $\mathbb{Q}_2$ by {prf:ref}`thm-squares-p-adic`. So a root of unity $x\in1+2\mathbb{Z}_2$ satisfies $x^2=1$, and $x=\pm1$.

(3) If $x,y\in\mathbb{Z}_p$ and $x-y\in p^k\mathbb{Z}_p$ with $k\geq1$, then $x^p-y^p\in p^{k+1}\mathbb{Z}_p$, because $x^p=(y+(x-y))^p$ and the binomial coefficients $\binom pi$ with $0<i<p$ are divisible by $p$. By (1) there is exactly one $\omega\in\mu_{p-1}\cup\{0\}$ with $a-\omega\in p\mathbb{Z}_p$. Since $\omega^p=\omega$, we get $a^{p^n}-\omega\in p^{n+1}\mathbb{Z}_p$ for all $n\geq0$ by induction.
:::

:::{prf:theorem} Homomorphisms of $p$-adic fields
:label: thm-automorphisms-of-p-adic-numbers

Let $p$ be a prime number.

1. The only homomorphism of fields from $\mathbb{Q}_p$ to $\mathbb{Q}_p$ is the identity.
1. If $q\neq p$ is a prime number, there is no homomorphism of fields from $\mathbb{Q}_p$ to $\mathbb{Q}_q$.
1. The field $\mathbb{Q}_p$ has no ordering. There is no homomorphism of fields from $\mathbb{Q}_p$ to $\mathbb{R}$ or from $\mathbb{R}$ to $\mathbb{Q}_p$.

:::

:::{prf:proof}
(1) and (2): Let $q$ be any prime number, and let $\varphi\colon\mathbb{Q}_p\to\mathbb{Q}_q$ be a homomorphism of fields. Let $u\in\mathbb{Z}_p^\times$. Then $u^{p-1}\in1+p\mathbb{Z}_p$ by {prf:ref}`thm-euler-theorem`. If $n\geq1$ is not divisible by $p$, then the polynomial $X^n-u^{p-1}$ has a zero in $\mathbb{Z}_p$ by {prf:ref}`thm-hensel-lemma` with $a=1$. So $\varphi(u)^{p-1}$ is an $n$-th power in $\mathbb{Q}_q$, and
$(p-1)v_q(\varphi(u))$ is divisible by $n$, for all these $n$. So $v_q(\varphi(u))=0$.

If $q\neq p$, then $q\in\mathbb{Z}_p^\times$, but $v_q(\varphi(q))=v_q(q)=1$. This contradiction proves (2). Let $q=p$. Since $\varphi(p)=p$, we get $v_p(\varphi(p^nu))=n$ for all $n\in\mathbb{Z}$ and $u\in\mathbb{Z}_p^\times$. So $|\varphi(x)|_p=|x|_p$ for all $x\in\mathbb{Q}_p$, and $\varphi$ is continuous. Since it is the identity on the dense subfield $\mathbb{Q}$, it is the identity.

(3) By {prf:ref}`thm-squares-p-adic` there is $y\in\mathbb{Q}_p$ with $y^2=1-8p$. In an ordered field squares and positive integers are not negative, so $y^2+(8p-1)=0$ is impossible in such a field, because $8p-1>0$. So $\mathbb{Q}_p$ has no ordering, and it is not isomorphic to a subfield of $\mathbb{R}$. There is no homomorphism from $\mathbb{R}$ to $\mathbb{Q}_p$, because $p$ is a square in $\mathbb{R}$ and not in $\mathbb{Q}_p$.
:::

% history

Roquette describes how the lemma became a theorem on valued fields. According to him Rychlík
proved Hensel's lemma for complete non-Archimedean fields in a paper of 1919 and, in German, in
one of 1923, and the form with the square of the derivative is mentioned explicitly only in the
Czech version (Section 2.3 of {cite}`Roquette2002`). For a complete field the extension of the
absolute value by the formula $|x|=|N(x)|^{1/m}$ is already in the paper of Kürschák that appeared
in 1913 (Sections 2.1 and 2.2 of {cite}`Roquette2002`). Ostrowski gives it in the form
$|x|=|a_0|^{1/n}$, with a reference to Kürschák, and proves in a paper of 1917 that there is no
other extension (pp. 196–197 of {cite}`Ostrowski1917`). For valuations of higher rank Hensel's
lemma can fail in the completion of a field. Engler and Prestel give an example (Remark 2.4.6, p.
53, and p. 85 of {cite}`EnglerPrestel2005`).

Fields for which Hensel's lemma holds without completeness were studied by Ostrowski in a paper of
1934, under the name “relativ perfekt”. Azumaya introduced the notion of a Henselian ring for
local rings in 1951 (Section 5.1 of {cite}`Roquette2002`; p. 125, footnote of {cite}`EGAIV4`). The
definitions in the literature differ, but they are equivalent for valuation rings. Engler and
Prestel define Henselian fields by the uniqueness of extensions (Section 4.1, p. 86 of
{cite}`EnglerPrestel2005`), and Neukirch by the lifting of factorisations (Chapter II, Section 6
of {cite}`Neukirch1999`). Grothendieck defines Henselian local rings by the decomposition of the
finite algebras over them (18.5.8 and 18.5.9(ii), p. 130 of {cite}`EGAIV4`). The definition by
simple zeros on this page is the one of Alonso, Lombardi, and Perdry (Definition 5.1 of
{cite}`AlonsoLombardiPerdry2008`) and of the Stacks Project (Tag 04GF of {cite}`StacksProject`),
and Alonso, Lombardi, and Perdry also prove that simple zeros of all polynomials can then be
lifted (Proposition 5.4 and Corollary 5.5 of {cite}`AlonsoLombardiPerdry2008`). Matsumura states
Hensel's lemma for complete local rings (Theorem 8.3 of {cite}`Matsumura1986`), and Eisenbud for
all rings that are complete for the powers of an ideal (Theorem 7.3, p. 183 of
{cite}`Eisenbud1995`). The form for complete fields is also in an appendix of the article of
Cassels on global fields (Appendix C of {cite}`Cassels1967`).

For complete fields Krasner's lemma is already in the paper of Ostrowski of 1917, with half of the
least distance between two conjugates in the hypothesis (Hilfssatz, p. 197 of
{cite}`Ostrowski1917`). Roquette remarks that the proof of Ostrowski gives the lemma with the
least distance itself (Section 2.2 of {cite}`Roquette2002`). The proofs of
{prf:ref}`thm-squares-p-adic` and {prf:ref}`thm-automorphisms-of-p-adic-numbers` follow the book
of Robert (Chapter 1, Section 6 of {cite}`Robert2000`).

% formalisation-note

Hensel's lemma for the $p$-adic integers is in Mathlib in `Mathlib/NumberTheory/Padics/Hensel.lean` by
Robert Y. Lewis. Henselian local rings, and rings that are Henselian at an ideal, are in
`Mathlib/RingTheory/Henselian.lean` by Johan Commelin. The extension of a complete absolute value to
algebraic extensions is constructed by means of the spectral norm in
`Mathlib/Analysis/Normed/Unbundled/SpectralNorm.lean` by María Inés de Frutos-Fernández, and Krasner's
lemma for complete fields is in `Mathlib/Analysis/Normed/Field/Krasner.lean` by Jiedong Jiang. The limits in
{prf:ref}`thm-roots-of-unity-p-adic`(3) are special cases of the Teichmüller representatives in
`Mathlib/RingTheory/Teichmuller.lean` by Kenny Lau.

More is in Tau Ceti, in files by the Tau Ceti contributors: the form of the lemma with $|f(a)|<|f'(a)|^2$ for
Henselian discrete valuation rings in `TauCeti/RingTheory/DiscreteValuationRing/Hensel.lean`, a similar form
for adically complete rings in `TauCeti/RingTheory/AdicCompletion/Newton.lean`, the lifting of
factorisations in `TauCeti/RingTheory/Henselian/Factorization.lean`, the uniqueness of the extension of a
Henselian valuation in `TauCeti/RingTheory/Valuation/Henselian.lean`, the roots of unity in
`TauCeti/RingTheory/Henselian/Teichmuller/Basic.lean` and
`TauCeti/NumberTheory/Padics/UnitsDecomposition/Quotient.lean`, and the classes modulo squares in
`TauCeti/NumberTheory/LocalField/PowerSubgroup/Basic.lean` and
`TauCeti/NumberTheory/LocalField/QuadraticForm/PadicTwo.lean`. The first two parts of
{prf:ref}`thm-automorphisms-of-p-adic-numbers` follow from `TauCeti/NumberTheory/Padics/RingHoms.lean`
and `TauCeti/RingTheory/Valuation/ValuativeRel/Henselian.lean`. That a valuation with only one extension to
every algebraic extension is Henselian, the general case of Krasner's lemma, and the third part of that theorem were
not found in Mathlib or Tau Ceti.
