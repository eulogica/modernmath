(sec-adjunctions-in-bicategories)=
# Adjunctions in bicategories

An adjunction in a bicategory is a pair of $1$-morphisms in opposite directions with a unit and a counit that satisfy the triangle identities. For example, the adjunctions in the $2$-category of categories are the usual adjunctions between functors, and in the category of vector spaces, regarded as a bicategory with one object, they describe a finite-dimensional vector space and its dual.

The definition uses only equations between $2$-morphisms, so adjunctions are preserved by all pseudofunctors, and theorems about them can be proved once for all bicategories. The most useful of these is the correspondence of mates. It translates $2$-morphisms between composites with left adjoints into $2$-morphisms between composites with the right adjoints, and it is compatible with all ways to paste squares.

This page contains the following statements.

* {prf:ref}`def-adjunction-in-a-bicategory` introduces adjunctions, and {prf:ref}`prop-adjunctions-in-bicategories-basic` contains their composition and their behaviour under pseudofunctors.
* {prf:ref}`prop-adjunction-transposes` describes adjunctions by bijections between sets of $2$-morphisms.
* {prf:ref}`thm-adjoint-equivalences-in-bicategories` shows that every equivalence belongs to an adjoint equivalence, and that retracts of equivalences are equivalences.
* {prf:ref}`def-mates` introduces mates. {prf:ref}`thm-mates-correspondence` is the correspondence of mates, and {prf:ref}`thm-mates-pasting` its compatibility with pasting.
* {prf:ref}`cor-conjugate-2-morphisms` treats conjugate $2$-morphisms and the uniqueness of adjoints.
* {prf:ref}`prop-bicategory-of-adjunctions` constructs a bicategory whose $1$-morphisms are adjunctions.
* {prf:ref}`ex-adjunctions-in-bicategories` contains dual vector spaces and homomorphisms of rings.

In what follows, $\mathcal B$ is a bicategory. In the proofs and in formulas for composites of $2$-morphisms we write composites of several $1$-morphisms without brackets and omit the associators and the unitors. This is justified by {prf:ref}`cor-omission-of-associators`.

## Adjunctions and equivalences

:::{prf:definition} Adjunction in a bicategory
:label: def-adjunction-in-a-bicategory

An *adjunction* $f\dashv g$ in $\mathcal B$ consists of $1$-morphisms $f\colon x\to y$ and $g\colon y\to x$ and of $2$-morphisms $\eta\colon1_x\Rightarrow gf$ and $\varepsilon\colon fg\Rightarrow1_y$, the *unit* and the *counit*, such that

$$
l_f\,(\varepsilon f)\,a_{f,g,f}^{-1}\,(f\eta)=r_f,\qquad r_g\,(g\varepsilon)\,a_{g,f,g}\,(\eta g)=l_g.
$$

Then $f$ is a *left adjoint* of $g$, and $g$ is a *right adjoint* of $f$. If $\eta$ and $\varepsilon$ are isomorphisms, then the adjunction is an *adjoint equivalence*. A $1$-morphism $f\colon x\to y$ is an *equivalence* if there is a $1$-morphism $g\colon y\to x$ with $gf\cong1_x$ and $fg\cong1_y$.
:::

Without the associators and unitors the two equations are $(\varepsilon f)(f\eta)=1_f$ and $(g\varepsilon)(\eta g)=1_g$. They are called the *triangle identities*.

:::{prf:proposition} Basic properties of adjunctions
:label: prop-adjunctions-in-bicategories-basic

1. In the $2$-category $\mathbf{Cat}$ the adjunctions, their units, and their counits are the adjunctions between functors with their units and counits.
1. We have $1_x\dashv1_x$. If $f\dashv g$ and $f'\dashv g'$ are adjunctions with $f\colon x\to y$ and $f'\colon y\to z$, then $f'f\dashv gg'$ with the unit $(g\eta'f)\,\eta$ and the counit $\varepsilon'\,(f'\varepsilon g')$.
1. An adjunction $f\dashv g$ in $\mathcal B$ is the same thing as an adjunction $g\dashv f$ in $\mathcal B^{\mathrm{op}}$, and as an adjunction $g\dashv f$ in $\mathcal B^{\mathrm{co}}$.
1. Let $F\colon\mathcal B\to\mathcal C$ be a pseudofunctor. If $f\dashv g$, then $F(f)\dashv F(g)$ with the unit $\mu_{g,f}^{-1}\,F(\eta)\,\varepsilon_x$ and the counit $\varepsilon_y^{-1}\,F(\varepsilon)\,\mu_{f,g}$, where $\varepsilon_x$, $\varepsilon_y$, and $\mu$ belong to $F$. A pseudofunctor preserves equivalences.
1. If $f\dashv g$, then $gf$ is a monad on $x$ with the multiplication $g\varepsilon f$ and the unit $\eta$, and $fg$ is a comonad on $y$ with the comultiplication $f\eta g$ and the counit $\varepsilon$.

:::

:::{prf:proof}
(1) This is the description of adjunctions by the unit and the counit in {prf:ref}`thm-adjunction-unit-counit`.

(2) For identities the unit and the counit are given by unitors. For composites the first triangle identity is

$$
\begin{aligned}
(\varepsilon'f'f)(f'\varepsilon g'f'f)(f'fg\eta'f)(f'f\eta)&=(\varepsilon'f'f)(f'\eta'f)(f'\varepsilon f)(f'f\eta)\\
&=\bigl((\varepsilon'f')(f'\eta')f\bigr)\bigl(f'(\varepsilon f)(f\eta)\bigr)=1.
\end{aligned}
$$

The second one is proved in the same way.

(3) In $\mathcal B^{\mathrm{op}}$ the composite of $g$ and $f$ is $gf$, and the unit and the counit are those of $\mathcal B$. The two triangle identities are interchanged. In $\mathcal B^{\mathrm{co}}$ the $2$-morphism $\varepsilon\colon1_y\to fg$ is the unit and $\eta\colon gf\to1_x$ is the counit.

(4) We omit the associators and unitors of $\mathcal C$. The naturality of $\mu$ and the axioms of a pseudofunctor give

$$
\begin{aligned}
&(\varepsilon_y^{-1}F(f))\,(F(\varepsilon)F(f))\,(\mu_{f,g}F(f))\,(F(f)\mu_{g,f}^{-1})\,(F(f)F(\eta))\,(F(f)\varepsilon_x)\\
&\quad=(\varepsilon_y^{-1}F(f))\,(F(\varepsilon)F(f))\,\mu_{fg,f}^{-1}\,F(a_{f,g,f}^{-1})\,\mu_{f,gf}\,(F(f)F(\eta))\,(F(f)\varepsilon_x)\\
&\quad=(\varepsilon_y^{-1}F(f))\,\mu_{1_y,f}^{-1}\,F\bigl((\varepsilon f)\,a_{f,g,f}^{-1}\,(f\eta)\bigr)\,\mu_{f,1_x}\,(F(f)\varepsilon_x)\\
&\quad=F\bigl(l_f\,(\varepsilon f)\,a_{f,g,f}^{-1}\,(f\eta)\,r_f^{-1}\bigr)=1.
\end{aligned}
$$

The other triangle identity is similar. If $gf\cong1_x$ and $fg\cong1_y$, then $F(g)F(f)\cong F(gf)\cong F(1_x)\cong1_{Fx}$ and $F(f)F(g)\cong1_{Fy}$.

(5) Let $\mu=g\varepsilon f$ and $t=gf$. Then

$$
\begin{aligned}
\mu\,(\mu t)&=(g\varepsilon f)(g\varepsilon fgf)=(g\varepsilon f)(gfg\varepsilon f)=\mu\,(t\mu),\\
\mu\,(\eta t)&=\bigl((g\varepsilon)(\eta g)\bigr)f=1,\qquad\mu\,(t\eta)=g\bigl((\varepsilon f)(f\eta)\bigr)=1.
\end{aligned}
$$

The statement for $fg$ follows by (3).
:::

:::{prf:proposition} Transposition
:label: prop-adjunction-transposes

Let $f\dashv g$ be an adjunction in $\mathcal B$ with $f\colon x\to y$, and let $w$ be an object.

1. For $1$-morphisms $u\colon w\to x$ and $v\colon w\to y$ the map

   $$
   \mathcal B(w,y)(fu,v)\to\mathcal B(w,x)(u,gv),\qquad\theta\mapsto(g\theta)(\eta u),
   $$

   is bijective with the inverse $\vartheta\mapsto(\varepsilon v)(f\vartheta)$. So the functor $f_*\colon\mathcal B(w,x)\to\mathcal B(w,y)$ is a left adjoint of $g_*$.
1. For $1$-morphisms $u\colon x\to w$ and $v\colon y\to w$ the map

   $$
   \mathcal B(y,w)(ug,v)\to\mathcal B(x,w)(u,vf),\qquad\theta\mapsto(\theta f)(u\eta),
   $$

   is bijective with the inverse $\vartheta\mapsto(v\varepsilon)(\vartheta g)$. So the functor $g^*\colon\mathcal B(x,w)\to\mathcal B(y,w)$ is a left adjoint of $f^*$.

:::

:::{prf:proof}
(1) We have $(\varepsilon v)(fg\theta)(f\eta u)=\theta\,(\varepsilon fu)(f\eta u)=\theta$ and $(g\varepsilon v)(gf\vartheta)(\eta u)=(g\varepsilon v)(\eta gv)\,\vartheta=\vartheta$. The bijections are clearly natural in $u$ and $v$.

(2) This is (1) for the adjunction $g\dashv f$ in $\mathcal B^{\mathrm{op}}$.
:::

:::{prf:theorem} Adjoint equivalences
:label: thm-adjoint-equivalences-in-bicategories

Let $f\colon x\to y$ be a $1$-morphism of $\mathcal B$.

1. Let $f$ be an equivalence, let $g\colon y\to x$ be a $1$-morphism with $fg\cong1_y$, and let $\eta\colon1_x\Rightarrow gf$ be an isomorphism. Then there is a unique $\varepsilon\colon fg\Rightarrow1_y$ such that $\eta$ and $\varepsilon$ are the unit and the counit of an adjunction $f\dashv g$, and $\varepsilon$ is an isomorphism. So a $1$-morphism is an equivalence if and only if it is part of an adjoint equivalence.
1. Let $f$ be an equivalence and let $f'\colon x'\to y'$ be a $1$-morphism for which there are $1$-morphisms

   $$
   x'\xrightarrow{\,i\,}x\xrightarrow{\,p\,}x',\qquad y'\xrightarrow{\,j\,}y\xrightarrow{\,q\,}y'
   $$

   with $pi\cong1_{x'}$, $qj\cong1_{y'}$, $fi\cong jf'$, and $f'p\cong qf$. Then $f'$ is an equivalence.

:::

:::{prf:proof}
(1) Choose an isomorphism $\omega\colon fg\Rightarrow1_y$ and define

$$
\varepsilon=\omega\,(f\eta^{-1}g)\,(\omega^{-1}fg)\colon fg\Rightarrow fgfg\Rightarrow fg\Rightarrow1_y.
$$

It is an isomorphism. We have $(\eta gf)\,\eta=(gf\eta)\,\eta$ by {prf:ref}`prop-bicategory-composition-functors`(1), and hence $\eta gf=gf\eta$, since $\eta$ is an isomorphism. We obtain

$$
\begin{aligned}
(\varepsilon f)(f\eta)&=(\omega f)\,(f\eta^{-1}gf)\,(\omega^{-1}fgf)\,(f\eta)\\
&=(\omega f)\,(f\eta^{-1}gf)\,(fgf\eta)\,(\omega^{-1}f)=(\omega f)(\omega^{-1}f)=1_f,
\end{aligned}
$$

because $(f\eta^{-1}gf)(fgf\eta)=f\bigl((\eta^{-1}gf)(\eta gf)\bigr)=1$. Let $e=(g\varepsilon)(\eta g)$. This is an isomorphism $g\Rightarrow g$, and it is idempotent, since

$$
\begin{aligned}
e\,e&=(g\varepsilon)(\eta g)(g\varepsilon)(\eta g)=(g\varepsilon)(gfg\varepsilon)(\eta gfg)(\eta g)\\
&=(g\varepsilon)(g\varepsilon fg)(gf\eta g)(\eta g)=(g\varepsilon)(\eta g)=e.
\end{aligned}
$$

So $e=1_g$. If $\varepsilon'$ is another counit for $\eta$, then $(\varepsilon'f)(f\eta)=(\varepsilon f)(f\eta)$, so $\varepsilon'f=\varepsilon f$. We compose with $g$ and use the isomorphism $fg\cong1_y$ to obtain $\varepsilon'=\varepsilon$. The last statement is clear.

(2) Let $g$ be a $1$-morphism with $gf\cong1_x$ and $fg\cong1_y$, and let $g'=pgj$. Then

$$
g'f'=pgjf'\cong pgfi\cong pi\cong1_{x'},\qquad f'g'=f'pgj\cong qfgj\cong qj\cong1_{y'}.
$$

:::

In $\mathbf{Cat}$ the equivalences in this sense are the equivalences of categories, and {prf:ref}`thm-2-category-equivalences` contains further characterisations for $2$-categories.

## Mates

:::{prf:definition} Mates and conjugates
:label: def-mates

Let $f_0\dashv g_0$ and $f_1\dashv g_1$ be adjunctions with $f_0\colon x_0\to y_0$ and $f_1\colon x_1\to y_1$, and let $a\colon x_0\to x_1$ and $b\colon y_0\to y_1$ be $1$-morphisms. The *mate* of a $2$-morphism $\omega\colon f_1a\Rightarrow bf_0$ is the composite

$$
\omega^\flat=(g_1b\varepsilon_0)\,(g_1\omega g_0)\,(\eta_1ag_0)\colon ag_0\Rightarrow g_1f_1ag_0\Rightarrow g_1bf_0g_0\Rightarrow g_1b.
$$

If $x_0=x_1$, $y_0=y_1$, $a=1$, and $b=1$, then $\omega$ is a $2$-morphism $f_1\Rightarrow f_0$, and $\omega^\flat\colon g_0\Rightarrow g_1$ is called its *conjugate*.
:::

:::{prf:theorem} Correspondence of mates
:label: thm-mates-correspondence

In the situation of {prf:ref}`def-mates` the map

$$
\mathcal B(x_0,y_1)(f_1a,bf_0)\to\mathcal B(y_0,x_1)(ag_0,g_1b),\qquad\omega\mapsto\omega^\flat,
$$

is bijective. The inverse sends $\nu$ to $(\varepsilon_1bf_0)\,(f_1\nu f_0)\,(f_1a\eta_0)$. The mate $\omega^\flat$ is the only $2$-morphism $ag_0\Rightarrow g_1b$ that satisfies the first of the equations

$$
(\varepsilon_1b)\,(f_1\omega^\flat)=(b\varepsilon_0)\,(\omega g_0),\qquad(\omega^\flat f_0)\,(a\eta_0)=(g_1\omega)\,(\eta_1a),
$$

and the only one that satisfies the second.
:::

:::{prf:proof}
{prf:ref}`prop-adjunction-transposes` gives bijections

$$
\mathcal B(x_0,y_1)(f_1a,bf_0)\cong\mathcal B(y_0,y_1)(f_1ag_0,b)\cong\mathcal B(y_0,x_1)(ag_0,g_1b).
$$

The first one sends $\omega$ to $(b\varepsilon_0)(\omega g_0)$, and the second one sends $\theta$ to $(g_1\theta)(\eta_1ag_0)$. The composite is $\omega\mapsto\omega^\flat$. The inverse of the second bijection sends $\nu$ to $(\varepsilon_1b)(f_1\nu)$, and the inverse of the first one sends $\theta$ to $(\theta f_0)(f_1a\eta_0)$. This gives the formula for the inverse map and the first equation, together with the uniqueness. For the second equation we compute

$$
\begin{aligned}
(\omega^\flat f_0)(a\eta_0)&=(g_1b\varepsilon_0f_0)(g_1\omega g_0f_0)(\eta_1ag_0f_0)(a\eta_0)\\
&=(g_1b\varepsilon_0f_0)(g_1bf_0\eta_0)(g_1\omega)(\eta_1a)=(g_1\omega)(\eta_1a).
\end{aligned}
$$

The map $\nu\mapsto(\nu f_0)(a\eta_0)$ on $\mathcal B(y_0,x_1)(ag_0,g_1b)$ is injective by {prf:ref}`prop-adjunction-transposes`(2).
:::

:::{prf:theorem} Mates and pasting
:label: thm-mates-pasting

Let $f_i\dashv g_i$ be adjunctions with $f_i\colon x_i\to y_i$ for $i=0,1,2$.

1. Let $\omega\colon f_1a\Rightarrow bf_0$ and $\omega'\colon f_2a'\Rightarrow b'f_1$ be $2$-morphisms, where $a\colon x_0\to x_1$, $a'\colon x_1\to x_2$, $b\colon y_0\to y_1$, and $b'\colon y_1\to y_2$. Then the mate of $(b'\omega)(\omega'a)\colon f_2a'a\Rightarrow b'bf_0$ is $(\omega'^\flat b)\,(a'\omega^\flat)\colon a'ag_0\Rightarrow g_2b'b$.
1. Let $h_i\dashv k_i$ be adjunctions with $h_i\colon y_i\to z_i$ for $i=0,1$, let $c\colon z_0\to z_1$, and let $\omega\colon f_1a\Rightarrow bf_0$ and $\chi\colon h_1b\Rightarrow ch_0$ be $2$-morphisms. Then the mate of $(\chi f_0)(h_1\omega)\colon h_1f_1a\Rightarrow ch_0f_0$ for the composite adjunctions $h_if_i\dashv g_ik_i$ is $(g_1\chi^\flat)(\omega^\flat k_0)\colon ag_0k_0\Rightarrow g_1k_1c$.
1. Let $\omega\colon f_1a\Rightarrow bf_0$ be a $2$-morphism, and let $a\dashv a^\star$ and $b\dashv b^\star$ be adjunctions. Then the mate of $\omega^\flat\colon ag_0\Rightarrow g_1b$ for the adjunctions $b\dashv b^\star$ and $a\dashv a^\star$ is the conjugate $g_0b^\star\Rightarrow a^\star g_1$ of $\omega$ for the adjunctions $f_1a\dashv a^\star g_1$ and $bf_0\dashv g_0b^\star$.

:::

:::{prf:proof}
In each case we verify the first equation in {prf:ref}`thm-mates-correspondence`, which characterises the mate.

(1) The equations for $\omega'$ and $\omega$ give

$$
\begin{aligned}
(\varepsilon_2b'b)(f_2\omega'^\flat b)(f_2a'\omega^\flat)&=(b'\varepsilon_1b)(\omega'g_1b)(f_2a'\omega^\flat)=(b'\varepsilon_1b)(b'f_1\omega^\flat)(\omega'ag_0)\\
&=(b'b\varepsilon_0)(b'\omega g_0)(\omega'ag_0).
\end{aligned}
$$

(2) Let $\delta_i$ be the counit of $h_i\dashv k_i$. The counit of $h_if_i\dashv g_ik_i$ is $\delta_i(h_i\varepsilon_ik_i)$, and

$$
\begin{aligned}
(\delta_1c)(h_1\varepsilon_1k_1c)(h_1f_1g_1\chi^\flat)(h_1f_1\omega^\flat k_0)&=(\delta_1c)(h_1\chi^\flat)(h_1\varepsilon_1bk_0)(h_1f_1\omega^\flat k_0)\\
&=(c\delta_0)(\chi k_0)(h_1b\varepsilon_0k_0)(h_1\omega g_0k_0)\\
&=(c\delta_0)(ch_0\varepsilon_0k_0)(\chi f_0g_0k_0)(h_1\omega g_0k_0).
\end{aligned}
$$

(3) Let $\varepsilon_a$ and $\varepsilon_b$ be the counits of $a\dashv a^\star$ and $b\dashv b^\star$, and let $\tau\colon g_0b^\star\Rightarrow a^\star g_1$ be the mate of $\omega^\flat$. So $(\varepsilon_ag_1)(a\tau)=(g_1\varepsilon_b)(\omega^\flat b^\star)$. The counit of $f_1a\dashv a^\star g_1$ is $\varepsilon_1(f_1\varepsilon_ag_1)$, and

$$
\begin{aligned}
\varepsilon_1\,(f_1\varepsilon_ag_1)(f_1a\tau)&=\varepsilon_1\,(f_1g_1\varepsilon_b)(f_1\omega^\flat b^\star)=\varepsilon_b\,(\varepsilon_1bb^\star)(f_1\omega^\flat b^\star)\\
&=\varepsilon_b\,(b\varepsilon_0b^\star)(\omega g_0b^\star).
\end{aligned}
$$

The composite $\varepsilon_b(b\varepsilon_0b^\star)$ is the counit of $bf_0\dashv g_0b^\star$.
:::

:::{prf:corollary} Conjugate 2-morphisms
:label: cor-conjugate-2-morphisms

Let $f_i\dashv g_i$ be adjunctions with $f_i\colon x\to y$ for $i=0,1,2$.

1. The conjugate of $1_{f_0}$ is $1_{g_0}$. For $\beta\colon f_2\Rightarrow f_1$ and $\alpha\colon f_1\Rightarrow f_0$ we have $(\alpha\beta)^\flat=\beta^\flat\alpha^\flat$.
1. A $2$-morphism $\alpha\colon f_1\Rightarrow f_0$ is an isomorphism if and only if $\alpha^\flat\colon g_0\Rightarrow g_1$ is one.
1. Let $f\dashv g$ and $f\dashv g'$ be adjunctions with the units $\eta$ and $\eta'$. Then there is a unique $2$-morphism $\tau\colon g\Rightarrow g'$ with $(\tau f)\eta=\eta'$, and $\tau$ is an isomorphism.

:::

:::{prf:proof}
(1) The first statement is a triangle identity. The second one is {prf:ref}`thm-mates-pasting`(1) for $a=a'=1$ and $b=b'=1$.

(2) If $\alpha$ is an isomorphism, then $\alpha^\flat$ is an isomorphism by (1). Conversely, let $\alpha^\flat$ be an isomorphism. By {prf:ref}`thm-mates-correspondence` its inverse is $\gamma^\flat$ for some $\gamma\colon f_0\Rightarrow f_1$. By (1) we have $(\alpha\gamma)^\flat=\gamma^\flat\alpha^\flat=1$ and $(\gamma\alpha)^\flat=\alpha^\flat\gamma^\flat=1$. So $\alpha\gamma=1$ and $\gamma\alpha=1$.

(3) By the second equation in {prf:ref}`thm-mates-correspondence` the condition says that $\tau$ is the conjugate of $1_f$ for the adjunctions $f\dashv g$ and $f\dashv g'$. By (2) it is an isomorphism.
:::

:::{prf:proposition} The bicategory of adjunctions
:label: prop-bicategory-of-adjunctions

There is a bicategory $\mathrm{Adj}(\mathcal B)$ with the objects of $\mathcal B$. The $1$-morphisms $x\to y$ are the adjunctions $f\dashv g$ with $f\colon x\to y$, and the $2$-morphisms from $f\dashv g$ to $f'\dashv g'$ are the pairs of a $2$-morphism $\alpha\colon f\Rightarrow f'$ and of its conjugate $\alpha^\flat\colon g'\Rightarrow g$. The composition of $1$-morphisms is the composition of adjunctions. The rules

$$
(f\dashv g)\mapsto f,\quad(\alpha,\alpha^\flat)\mapsto\alpha\qquad\text{and}\qquad(f\dashv g)\mapsto g,\quad(\alpha,\alpha^\flat)\mapsto\alpha^\flat
$$

are strict pseudofunctors $\mathrm{Adj}(\mathcal B)\to\mathcal B$ and $\mathrm{Adj}(\mathcal B)\to(\mathcal B^{\mathrm{op}})^{\mathrm{co}}$. The first one is fully faithful on $2$-morphisms, and so is the second.
:::

:::{prf:proof}
By {prf:ref}`cor-conjugate-2-morphisms`(1) the composition $(\beta,\beta^\flat)(\alpha,\alpha^\flat)=(\beta\alpha,\alpha^\flat\beta^\flat)$ of $2$-morphisms is defined, and it satisfies the category axioms. We define $(\beta,\beta^\flat)*(\alpha,\alpha^\flat)$ as the pair of $\beta*\alpha$ and $\alpha^\flat*\beta^\flat$. This is a conjugate pair by {prf:ref}`thm-mates-pasting`(2) for $a=b=c=1$. The associators and unitors are those of $\mathcal B$ for the left adjoints. Their conjugates are the canonical isomorphisms for the right adjoints, since the units of the two bracketings of a
composite of three adjunctions differ only by canonical isomorphisms, and similarly for composites with identities. All axioms are equations between $2$-morphisms of $\mathcal B$ between the left adjoints, so they hold. The statements on the two pseudofunctors follow from the construction and from {prf:ref}`thm-mates-correspondence`.
:::

:::{prf:example} Vector spaces and rings
:label: ex-adjunctions-in-bicategories

1. Let $V$ be a finite-dimensional vector space over a field $k$ with the dual space $V^*$ and dual bases $(e_i)$ and $(e_i^*)$. In the bicategory with one object that belongs to the monoidal category of vector spaces, $V\dashv V^*$ is an adjunction. Its unit $k\to V^*\otimes V$ sends $1$ to $\sum_ie_i^*\otimes e_i$, and its counit $V\otimes V^*\to k$ sends $v\otimes\xi$ to $\xi(v)$. The triangle identities are the equations $\sum_ie_i^*(v)e_i=v$ and $\sum_i\xi(e_i)e_i^*=\xi$.
1. Let $f\colon R\to S$ be a homomorphism of rings. In the bicategory of bimodules in {prf:ref}`ex-bicategories` let $S_f$ be the ring $S$ as an $(S,R)$-bimodule and let ${}_fS$ be $S$ as an $(R,S)$-bimodule. Then $S_f\dashv{}_fS$, where the unit is $f$, as a map from $R$ to $S\cong{}_fS\otimes_SS_f$, and the counit $S_f\otimes_R{}_fS\to S$ sends $s\otimes s'$ to $ss'$. By {prf:ref}`prop-adjunction-transposes`(1) for $w=\mathbb Z$ we obtain the adjunction between the extension of scalars $M\mapsto S\otimes_RM$ and the restriction of scalars along $f$.

:::

% history

Lack's survey defines adjunctions, equivalences, and mates in a $2$-category (Section 2.1 of {cite}`Lack2010`), and it refers for the calculus of mates to a paper of Kelly and Street of 1974 {cite:p}`KellyStreet1974` (Section 2.4 of {cite}`Lack2010`). In that paper the compatibility with pasting is stated as an isomorphism of double categories, as Cheng, Gurski, and Riehl report (Theorem 1.2 of {cite}`ChengGurskiRiehl2014`). They generalise mates to adjunctions of several variables. The definitions of adjunctions and mates in a
bicategory on this page are those of Johnson and Yau (Sections 6.1 and 6.2 of {cite}`JohnsonYau2020`).

% formalisation-note

In Mathlib, adjunctions and adjoint equivalences in bicategories are by Yuma Mizuno and Fernando Chu in `Mathlib/CategoryTheory/Bicategory/Adjunction/Basic.lean`. Mates are by Mizuno and Joël Riou in `Mathlib/CategoryTheory/Bicategory/Adjunction/Mate.lean`, with a separate version for categories by Bhavik Mehta, Emily Riehl, and Riou in `Mathlib/CategoryTheory/Adjunction/Mates.lean`. Riou also constructs the bicategory of adjunctions, the comparison with adjunctions between functors, and
retracts of $1$-morphisms. Mathlib states the pseudofunctor for the left adjoints only. The dual of a vector space is in `Mathlib/Algebra/Category/FGModuleCat/Basic.lean`. The links do not cover {prf:ref}`prop-adjunctions-in-bicategories-basic`(3) and (5).
