(sec-pseudofunctors)=
# Pseudofunctors

A pseudofunctor is a map between bicategories that preserves composition and identities up to coherent isomorphism. For example, the rule that sends a commutative ring to its category of modules, and a ring homomorphism to the extension of scalars, is a pseudofunctor.

The compatibility isomorphisms of a pseudofunctor are part of its data. If they are replaced by $2$-morphisms that need not be invertible, then we obtain lax functors and oplax functors, according to the direction of the $2$-morphisms. Lax monoidal functors and monads are special cases. Maps between such functors are called transformations, and maps between transformations are called modifications. With them the functors between two bicategories form a bicategory, and the Yoneda lemma holds in
the form of an equivalence of categories.

This page contains the following statements.

* {prf:ref}`def-lax-functor` and {prf:ref}`def-pseudofunctor` introduce lax functors, oplax functors, and pseudofunctors, and {prf:ref}`prop-lax-functor-special-cases` describes special cases.
* {prf:ref}`prop-composition-of-lax-functors` treats their composition, and {prf:ref}`def-pith` and {prf:ref}`prop-pith-of-a-bicategory` the bicategory of the invertible $2$-morphisms.
* {prf:ref}`def-lax-transformation` and {prf:ref}`def-modification` introduce transformations and modifications, and {prf:ref}`thm-functor-bicategory` shows that they form a bicategory.
* {prf:ref}`def-representable-pseudofunctor` introduces representable pseudofunctors, and {prf:ref}`thm-bicategorical-yoneda-lemma` is the Yoneda lemma for bicategories.
* {prf:ref}`def-monad-in-a-bicategory` introduces monads and comonads in a bicategory, and {prf:ref}`prop-monads-as-lax-functors` describes them as lax functors.
* {prf:ref}`ex-pseudofunctors` contains the pseudofunctor from rings to bimodules.

In what follows, $\mathcal B$, $\mathcal C$, and $\mathcal D$ are bicategories with the notation of {prf:ref}`def-bicategory`. A category is regarded as a bicategory in which all $2$-morphisms are identities. The $2$-category $\mathbf{Cat}$ of small categories is defined in {prf:ref}`prop-2-category-whiskering`(2). In the proofs we write composites of several $1$-morphisms without brackets and omit the associators and the unitors where {prf:ref}`cor-omission-of-associators` is quoted.

## Lax functors and pseudofunctors

:::{prf:definition} Lax and oplax functor
:label: def-lax-functor

A *lax functor* $F\colon\mathcal B\to\mathcal C$ consists of an object $Fx$ of $\mathcal C$ for every object $x$ of $\mathcal B$, of functors $F\colon\mathcal B(x,y)\to\mathcal C(Fx,Fy)$, and of $2$-morphisms

$$
\varepsilon_x\colon1_{Fx}\Rightarrow F(1_x),\qquad\mu_{g,f}\colon F(g)F(f)\Rightarrow F(gf)
$$

for all objects $x$ and all $1$-morphisms $f\colon x\to y$ and $g\colon y\to z$, where $\mu_{g,f}$ is natural in $f$ and $g$. It is required that

$$
\begin{aligned}
F(a_{h,g,f})\,\mu_{hg,f}\,(\mu_{h,g}\,F(f))&=\mu_{h,gf}\,(F(h)\,\mu_{g,f})\,a_{Fh,Fg,Ff},\\
F(l_f)\,\mu_{1_y,f}\,(\varepsilon_y\,F(f))&=l_{Ff},\\
F(r_f)\,\mu_{f,1_x}\,(F(f)\,\varepsilon_x)&=r_{Ff}
\end{aligned}
$$

for all $1$-morphisms $f\colon x\to y$, $g\colon y\to z$, and $h\colon z\to w$. An *oplax functor* $\mathcal B\to\mathcal C$ is a lax functor $\mathcal B^{\mathrm{co}}\to\mathcal C^{\mathrm{co}}$. So it has $2$-morphisms $F(1_x)\Rightarrow1_{Fx}$ and $F(gf)\Rightarrow F(g)F(f)$ in the opposite direction.
:::

:::{prf:definition} Pseudofunctor
:label: def-pseudofunctor

A *pseudofunctor* is a lax functor in which all $\varepsilon_x$ and $\mu_{g,f}$ are isomorphisms. It is *strictly unitary* if $F(1_x)=1_{Fx}$ and $\varepsilon_x=1$ for all objects $x$, and it is *strict* if also $F(gf)=F(g)F(f)$ and $\mu_{g,f}=1$ for all $f$ and $g$. A *pseudofunctor to categories* is a pseudofunctor to the $2$-category of categories.
:::

A pseudofunctor is also an oplax functor, with the inverses of $\varepsilon_x$ and $\mu_{g,f}$. If $\mathcal B$ and $\mathcal C$ are $2$-categories, then the axioms become

$$
\begin{aligned}
\mu_{hg,f}\,(\mu_{h,g}\,F(f))&=\mu_{h,gf}\,(F(h)\,\mu_{g,f}),\\
\mu_{1_y,f}\,(\varepsilon_y\,F(f))&=1=\mu_{f,1_x}\,(F(f)\,\varepsilon_x).
\end{aligned}
$$

:::{prf:proposition} Special cases of lax functors
:label: prop-lax-functor-special-cases

1. A strict pseudofunctor between $2$-categories is the same thing as a $2$-functor. A lax functor between categories, regarded as bicategories, is the same thing as a functor.
1. Let $\mathcal V$ and $\mathcal W$ be monoidal categories. The lax functors $\Sigma\mathcal V\to\Sigma\mathcal W$ between the bicategories with one object are the lax monoidal functors $\mathcal V\to\mathcal W$, and the pseudofunctors are the strong monoidal functors.
1. Let $F$ be a pseudofunctor from $\mathcal B$ to categories, and for every object $x$ let $P(x)$ be a full subcategory of $F(x)$, such that $F(f)$ sends $P(x)$ to $P(y)$ for every $f\colon x\to y$. Then the categories $P(x)$ with the restrictions of the functors $F(f)$ and of the natural transformations $F(\alpha)$, $\varepsilon_x$, and $\mu_{g,f}$ form a pseudofunctor.

:::

:::{prf:proof}
(1) If $\varepsilon$ and $\mu$ are identities, then the axioms hold trivially, and the naturality of $\mu$ says that $F(\beta*\alpha)=F(\beta)*F(\alpha)$. These are the conditions for a $2$-functor. For categories all $2$-morphisms are identities, so $F(1_x)=1_{Fx}$ and $F(gf)=F(g)F(f)$.

(2) The data and the axioms of a lax functor between bicategories with one object are the data and the axioms in {prf:ref}`def-lax-monoidal-functor`.

(3) The axioms are equations between natural transformations, and they hold for the restrictions.
:::

For a category $\mathcal S$ and a $2$-category $\mathcal C$, a pseudofunctor $\mathcal S\to\mathcal C$ consists of objects $Fx$, of $1$-morphisms $F(f)$, and of $2$-isomorphisms $\varepsilon_x$ and $\mu_{g,f}$ that satisfy the equations before {prf:ref}`prop-lax-functor-special-cases`. There is no condition of naturality. If $gf=kh$ in $\mathcal S$, then we obtain the isomorphism $\mu_{k,h}^{-1}\mu_{g,f}\colon F(g)F(f)\Rightarrow F(k)F(h)$.

:::{prf:proposition} Composition of lax functors
:label: prop-composition-of-lax-functors

Let $F\colon\mathcal B\to\mathcal C$ and $G\colon\mathcal C\to\mathcal D$ be lax functors. Then the objects $GFx$ and the functors $GF\colon\mathcal B(x,y)\to\mathcal D(GFx,GFy)$ with the $2$-morphisms

$$
\varepsilon^{GF}_x=G(\varepsilon^F_x)\,\varepsilon^G_{Fx},\qquad\mu^{GF}_{g,f}=G(\mu^F_{g,f})\,\mu^G_{Fg,Ff}
$$

form a lax functor $GF\colon\mathcal B\to\mathcal D$. The composition of lax functors is associative and has the identities as neutral elements. Composites of pseudofunctors, of strictly unitary pseudofunctors, and of strict pseudofunctors are of the same kind.
:::

:::{prf:proof}
The naturality of $\mu^{GF}$ is clear. The naturality of $\mu^G$ and the first axiom for $F$ and $G$ give

$$
\begin{aligned}
&GF(a)\,\mu^{GF}_{hg,f}\,(\mu^{GF}_{h,g}\,GF(f))\\
&\quad=GF(a)\,G(\mu^F_{hg,f})\,G(\mu^F_{h,g}F(f))\,\mu^G_{FhFg,Ff}\,(\mu^G_{Fh,Fg}\,GF(f))\\
&\quad=G(\mu^F_{h,gf})\,G(F(h)\mu^F_{g,f})\,G(a)\,\mu^G_{FhFg,Ff}\,(\mu^G_{Fh,Fg}\,GF(f))\\
&\quad=G(\mu^F_{h,gf})\,G(F(h)\mu^F_{g,f})\,\mu^G_{Fh,FgFf}\,(GF(h)\,\mu^G_{Fg,Ff})\,a\\
&\quad=G(\mu^F_{h,gf})\,\mu^G_{Fh,F(gf)}\,\bigl(GF(h)\,G(\mu^F_{g,f})\bigr)\,(GF(h)\,\mu^G_{Fg,Ff})\,a,
\end{aligned}
$$

which is the right-hand side of the first axiom for $GF$. For the second axiom we compute

$$
\begin{aligned}
&GF(l_f)\,G(\mu^F_{1,f})\,\mu^G_{F1,Ff}\,(G(\varepsilon^F)\,GF(f))\,(\varepsilon^G\,GF(f))\\
&\quad=G\bigl(F(l_f)\,\mu^F_{1,f}\,(\varepsilon^FF(f))\bigr)\,\mu^G_{1,Ff}\,(\varepsilon^G\,GF(f))\\
&\quad=G(l_{Ff})\,\mu^G_{1,Ff}\,(\varepsilon^G\,GF(f))=l_{GFf},
\end{aligned}
$$

and the third one is similar. The associativity follows from the functoriality on the categories $\mathcal B(x,y)$. The last statement is clear, since the functors $G$ preserve isomorphisms and identities.
:::

:::{prf:definition} Pith of a bicategory
:label: def-pith

The *pith* of $\mathcal B$ is the bicategory with the same objects and $1$-morphisms, whose $2$-morphisms are the invertible $2$-morphisms of $\mathcal B$. The composition, the associators, and the unitors are those of $\mathcal B$.
:::

:::{prf:proposition} Bicategories with invertible 2-morphisms
:label: prop-pith-of-a-bicategory

1. The pith of $\mathcal B$ is a bicategory, and the inclusion into $\mathcal B$ is a strict pseudofunctor.
1. If all $2$-morphisms of $\mathcal C$ are invertible, then every lax functor and every oplax functor to $\mathcal C$ is a pseudofunctor.
1. If all $2$-morphisms of $\mathcal B$ are invertible, then every pseudofunctor $\mathcal B\to\mathcal C$ is the composite of a unique pseudofunctor from $\mathcal B$ to the pith of $\mathcal C$ and the inclusion.

:::

:::{prf:proof}
(1) Composites of invertible $2$-morphisms, also in the sense of $\beta*\alpha$, are invertible by {prf:ref}`prop-bicategory-composition-functors`(1), and the associators and unitors are invertible. The axioms and the naturality hold in $\mathcal B$.

(2) This is clear from the definition.

(3) The functors $\mathcal B(x,y)\to\mathcal C(Fx,Fy)$ preserve isomorphisms, so they have values in the pith, and $\varepsilon_x$ and $\mu_{g,f}$ are in the pith by assumption.
:::

## Transformations and modifications

:::{prf:definition} Lax and strong transformations
:label: def-lax-transformation

Let $F,G\colon\mathcal B\to\mathcal C$ be lax functors. A *lax transformation* $\alpha\colon F\Rightarrow G$ consists of $1$-morphisms $\alpha_x\colon Fx\to Gx$ for all objects $x$ and of $2$-morphisms

$$
\alpha_f\colon G(f)\,\alpha_x\Rightarrow\alpha_y\,F(f)
$$

for all $f\colon x\to y$, natural in $f$, such that

$$
\begin{aligned}
\alpha_{1_x}\,(\varepsilon^G_x\,\alpha_x)&=(\alpha_x\,\varepsilon^F_x)\,r_{\alpha_x}^{-1}\,l_{\alpha_x},\\
\alpha_{gf}\,(\mu^G_{g,f}\,\alpha_x)&=(\alpha_z\,\mu^F_{g,f})\,a\,(\alpha_g\,F(f))\,a^{-1}\,(G(g)\,\alpha_f)\,a
\end{aligned}
$$

for all $f\colon x\to y$ and $g\colon y\to z$, where the indices of the associators are omitted. It is a *strong transformation* if all $\alpha_f$ are isomorphisms. An *oplax transformation* has $2$-morphisms $\alpha_yF(f)\Rightarrow G(f)\alpha_x$ in the opposite direction, with the corresponding axioms.
:::

A strong transformation between pseudofunctors is also an oplax transformation, with the inverses of the $\alpha_f$. If $\mathcal C$ is a $2$-category, then the axioms are $\alpha_{1_x}(\varepsilon^G_x\alpha_x)=\alpha_x\varepsilon^F_x$ and $\alpha_{gf}\,(\mu^G_{g,f}\,\alpha_x)=(\alpha_z\,\mu^F_{g,f})\,(\alpha_g\,F(f))\,(G(g)\,\alpha_f)$.

:::{prf:definition} Modification
:label: def-modification

Let $\alpha,\beta\colon F\Rightarrow G$ be lax transformations. A *modification* $\Gamma\colon\alpha\to\beta$ consists of $2$-morphisms $\Gamma_x\colon\alpha_x\Rightarrow\beta_x$ for all objects $x$ such that

$$
\beta_f\,(G(f)\,\Gamma_x)=(\Gamma_y\,F(f))\,\alpha_f
$$

for all $f\colon x\to y$.
:::

:::{prf:theorem} Bicategories of lax functors
:label: thm-functor-bicategory

1. The lax functors $\mathcal B\to\mathcal C$, the lax transformations, and the modifications form a bicategory with

   $$
   (\beta\alpha)_x=\beta_x\alpha_x,\qquad(\Delta\Gamma)_x=\Delta_x\Gamma_x,\qquad(\Delta*\Gamma)_x=\Delta_x*\Gamma_x.
   $$

   The $2$-morphism $(\beta\alpha)_f$ is the composite

   $$
   \begin{aligned}
   H(f)(\beta_x\alpha_x)&\Rightarrow(H(f)\beta_x)\alpha_x\Rightarrow(\beta_yG(f))\alpha_x\\
   &\Rightarrow\beta_y(G(f)\alpha_x)\Rightarrow\beta_y(\alpha_yF(f))\Rightarrow(\beta_y\alpha_y)F(f)
   \end{aligned}
   $$

   of associators and their inverses, of $\beta_f\alpha_x$, and of $\beta_y\alpha_f$, for $\alpha\colon F\Rightarrow G$ and $\beta\colon G\Rightarrow H$. The identity transformation of $F$ has the components $1_{Fx}$ and the $2$-morphisms $l^{-1}r\colon F(f)1_{Fx}\Rightarrow1_{Fy}F(f)$. The associators and unitors are the modifications with the components $a$, $l$, and $r$ in $\mathcal C$. If $\mathcal C$ is a $2$-category, then so is this bicategory.
1. The pseudofunctors, the strong transformations, and all modifications between them form a bicategory $[\mathcal B,\mathcal C]$ with the same compositions.
1. A modification is an isomorphism if and only if all its components are isomorphisms.

:::

If the objects of $\mathcal B$ do not form a set, then the modifications between two transformations need not form a set either.

:::{prf:proof}
(1) By {prf:ref}`cor-omission-of-associators` we may omit the associators and the unitors in the computations. We first show that $\beta\alpha$ is a lax transformation. We have $(\beta\alpha)_f=(\beta_y\alpha_f)(\beta_f\alpha_x)$, which is natural in $f$. The axioms for $\beta$ and $\alpha$ give

$$
(\beta\alpha)_{1_x}(\varepsilon^H_x\beta_x\alpha_x)=(\beta_x\alpha_{1_x})(\beta_x\varepsilon^G_x\alpha_x)=\beta_x\alpha_x\varepsilon^F_x,
$$

and, with the equation $(\beta_zG(g)\alpha_f)(\beta_gG(f)\alpha_x)=(\beta_g\alpha_yF(f))(H(g)\beta_y\alpha_f)$ from {prf:ref}`prop-bicategory-composition-functors`(1),

$$
\begin{aligned}
&(\beta\alpha)_{gf}\,(\mu^H_{g,f}\beta_x\alpha_x)=(\beta_z\alpha_{gf})\,(\beta_z\mu^G_{g,f}\alpha_x)\,(\beta_gG(f)\alpha_x)\,(H(g)\beta_f\alpha_x)\\
&\quad=(\beta_z\alpha_z\mu^F_{g,f})\,(\beta_z\alpha_gF(f))\,(\beta_zG(g)\alpha_f)\,(\beta_gG(f)\alpha_x)\,(H(g)\beta_f\alpha_x)\\
&\quad=(\beta_z\alpha_z\mu^F_{g,f})\,\bigl((\beta\alpha)_gF(f)\bigr)\,\bigl(H(g)(\beta\alpha)_f\bigr).
\end{aligned}
$$

Composites $\Delta\Gamma$ of modifications are clearly modifications. For modifications $\Gamma\colon\alpha\to\alpha'$ and $\Delta\colon\beta\to\beta'$ let $\Theta_x=\Delta_x*\Gamma_x=(\Delta_x\alpha'_x)(\beta_x\Gamma_x)$. The modification axioms for $\Delta$ and $\Gamma$ and the naturality in {prf:ref}`prop-bicategory-composition-functors`(1) give

$$
\begin{aligned}
(\beta'\alpha')_f\,(H(f)\Theta_x)&=(\beta'_y\alpha'_f)\,(\beta'_f\alpha'_x)\,(H(f)\Delta_x\alpha'_x)\,(H(f)\beta_x\Gamma_x)\\
&=(\beta'_y\alpha'_f)\,(\Delta_yG(f)\alpha'_x)\,(\beta_f\alpha'_x)\,(H(f)\beta_x\Gamma_x)\\
&=(\Delta_y\alpha'_yF(f))\,(\beta_y\alpha'_f)\,(\beta_yG(f)\Gamma_x)\,(\beta_f\alpha_x)\\
&=(\Delta_y\alpha'_yF(f))\,(\beta_y\Gamma_yF(f))\,(\beta_y\alpha_f)\,(\beta_f\alpha_x)\\
&=(\Theta_yF(f))\,(\beta\alpha)_f.
\end{aligned}
$$

So $\Delta*\Gamma$ is a modification. The identity transformation satisfies the axioms, because they contain only the $2$-morphisms of $F$ when the unitors are omitted. The families with the components $a$, $l$, and $r$ are modifications, because the axiom becomes an equation between identities when the associators and the unitors are omitted. The functoriality of the composition, the naturality of the associators and unitors, the pentagon identity, and the triangle identity are equations between the components, and they hold in $\mathcal C$. If $\mathcal C$ is a $2$-category, then the associators and the unitors are identities.

(2) If all $\alpha_f$ and $\beta_f$ are isomorphisms, then so are all $(\beta\alpha)_f$. The $2$-morphisms of the identity transformations are isomorphisms.

(3) If all $\Gamma_x$ are isomorphisms, then the inverses satisfy the axiom of a modification. The converse is clear.
:::

## The Yoneda lemma

:::{prf:definition} Representable pseudofunctor
:label: def-representable-pseudofunctor

Let $\mathcal B$ be a bicategory whose categories $\mathcal B(y,x)$ are small, and let $x$ be an object of $\mathcal B$. The *representable pseudofunctor* $h_x$ from $\mathcal B^{\mathrm{op}}$ to the $2$-category $\mathbf{Cat}$ of small categories consists of the categories $h_x(y)=\mathcal B(y,x)$, of the functors $h_x(f)=f^*\colon u\mapsto uf$ for $f\colon y'\to y$, of the natural transformations $u\alpha\colon uf\Rightarrow uf'$ for $\alpha\colon f\Rightarrow f'$, and of the $2$-isomorphisms $r_u^{-1}\colon u\Rightarrow u1_y$ and $a_{u,f,g}\colon(uf)g\Rightarrow u(fg)$.
:::

The following theorem contains the proof that $h_x$ is a pseudofunctor.

:::{prf:theorem} Yoneda lemma for bicategories
:label: thm-bicategorical-yoneda-lemma

Let $\mathcal B$ be a bicategory whose categories $\mathcal B(x,y)$ are small.

1. For every object $x$ the data in {prf:ref}`def-representable-pseudofunctor` form a pseudofunctor $h_x$. A $1$-morphism $k\colon x\to x'$ gives a strong transformation $h_k\colon h_x\Rightarrow h_{x'}$ with the functors $u\mapsto ku$ and the isomorphisms $a_{k,u,f}\colon(ku)f\Rightarrow k(uf)$. A $2$-morphism $\gamma\colon k\Rightarrow k'$ gives a modification with the components $\gamma u$. With the isomorphisms $a_{k',k,u}^{-1}\colon k'(ku)\Rightarrow(k'k)u$ and $l_u^{-1}\colon u\Rightarrow1_xu$ these data form a pseudofunctor $h\colon\mathcal B\to[\mathcal B^{\mathrm{op}},\mathbf{Cat}]$.
1. Let $F\colon\mathcal B^{\mathrm{op}}\to\mathbf{Cat}$ be a pseudofunctor and let $x$ be an object of $\mathcal B$. The functor

   $$
   [\mathcal B^{\mathrm{op}},\mathbf{Cat}](h_x,F)\to F(x),\qquad\alpha\mapsto\alpha_x(1_x),\quad\Gamma\mapsto(\Gamma_x)_{1_x}
   $$

   is an equivalence of categories.
1. The functors $\mathcal B(x,x')\to[\mathcal B^{\mathrm{op}},\mathbf{Cat}](h_x,h_{x'})$ given by $h$ are equivalences of categories.

:::

:::{prf:proof}
(1) The naturality conditions and the axioms are equations between $2$-morphisms of $\mathcal B$ that are built from associators and unitors. The associativity axioms for $h_x$, $h_k$, and $h$ are the pentagon identity, and the unit axioms are the triangle identity and the equations in {prf:ref}`thm-bicategory-unit-coherence`. The families $\gamma u$ form a modification by the naturality of $a$. The families $a_{k',k,u}^{-1}$ and $l_u^{-1}$ form modifications by the pentagon identity and by the first equation of {prf:ref}`thm-bicategory-unit-coherence`.

(2) We write $\mu$ and $\varepsilon$ for the isomorphisms of $F$. So $\mu_{g,f}$ is a natural isomorphism $F(g)F(f)\Rightarrow F(fg)$ for $f\colon y'\to y$ and $g\colon y''\to y'$. Let $\alpha\colon h_x\Rightarrow F$ be a strong transformation. For $f\colon y'\to y$ and $u\colon y\to x$ it contains isomorphisms $\alpha_{f,u}\colon F(f)\alpha_y(u)\to\alpha_{y'}(uf)$. We define

$$
\sigma^\alpha_u=\alpha_y(l_u)\,\alpha_{u,1_x}\colon F(u)\,\alpha_x(1_x)\to\alpha_y(u).
$$

It is an isomorphism, natural in $u$, and it satisfies

$$
\sigma^\alpha_{1_x}\,\varepsilon_x=1,\qquad\sigma^\alpha_{uf}\,\mu_{f,u}=\alpha_{f,u}\,F(f)(\sigma^\alpha_u).
$$

Indeed, the first axiom of $\alpha$ gives $\alpha_{1_x,1_x}\varepsilon_x=\alpha_x(r_{1_x}^{-1})$, and $l_{1_x}=r_{1_x}$. The second axiom gives $\alpha_{uf,1_x}\,\mu_{f,u}=\alpha_{y'}(a_{1_x,u,f})\,\alpha_{f,1_xu}\,F(f)(\alpha_{u,1_x})$. We compose with $\alpha_{y'}(l_{uf})$ and use $l_{uf}\,a_{1_x,u,f}=l_uf$ from {prf:ref}`thm-bicategory-unit-coherence` and the naturality $\alpha_{y'}(l_uf)\,\alpha_{f,1_xu}=\alpha_{f,u}\,F(f)(\alpha_y(l_u))$.

Let $\Gamma\colon\alpha\to\beta$ be a modification and let $m=(\Gamma_x)_{1_x}$. The axiom for $u\colon y\to x$ and the naturality of $\Gamma_y$ for $l_u$ give $(\Gamma_y)_u\,\sigma^\alpha_u=\sigma^\beta_u\,F(u)(m)$. So $\Gamma$ is determined by $m$, and the functor is faithful. Conversely, for a morphism $m\colon\alpha_x(1_x)\to\beta_x(1_x)$ we define $(\Gamma_y)_u=\sigma^\beta_u\,F(u)(m)\,(\sigma^\alpha_u)^{-1}$. This is natural in $u$, and

$$
\begin{aligned}
(\Gamma_{y'})_{uf}\,\alpha_{f,u}&=\sigma^\beta_{uf}\,F(uf)(m)\,\mu_{f,u}\,F(f)(\sigma^\alpha_u)^{-1}\\
&=\sigma^\beta_{uf}\,\mu_{f,u}\,F(f)\bigl(F(u)(m)\,(\sigma^\alpha_u)^{-1}\bigr)\\
&=\beta_{f,u}\,F(f)\bigl((\Gamma_y)_u\bigr).
\end{aligned}
$$

So $\Gamma$ is a modification. Its value is $\sigma^\beta_{1_x}F(1_x)(m)\,\varepsilon_x=\sigma^\beta_{1_x}\,\varepsilon_x\,m=m$. Hence the functor is full.

Let $c$ be an object of $F(x)$. We define $\alpha_y(u)=F(u)(c)$ and $\alpha_y(\gamma)=F(\gamma)_c$, and we take the isomorphisms $\alpha_{f,u}=\mu_{f,u,c}\colon F(f)F(u)(c)\to F(uf)(c)$. The axioms of a lax transformation are the axioms of $F$ at the object $c$. So $\alpha$ is a strong transformation, and $\alpha_x(1_x)=F(1_x)(c)$ is isomorphic to $c$ by $\varepsilon_x$. Hence the functor is an equivalence by {prf:ref}`thm-equivalence-criterion`.

(3) The composite of the functor $\mathcal B(x,x')\to[\mathcal B^{\mathrm{op}},\mathbf{Cat}](h_x,h_{x'})$ and of the equivalence in (2) for $F=h_{x'}$ is $k\mapsto k1_x$. It is isomorphic to the identity by $r$. So the functor is an equivalence.
:::

## Monads and comonads

:::{prf:definition} Monad and comonad in a bicategory
:label: def-monad-in-a-bicategory

A *monad* on an object $x$ of $\mathcal B$ is a $1$-morphism $t\colon x\to x$ with $2$-morphisms $\mu\colon tt\Rightarrow t$ and $\eta\colon1_x\Rightarrow t$ such that

$$
\mu\,(\mu t)=\mu\,(t\mu)\,a_{t,t,t},\qquad\mu\,(\eta t)=l_t,\qquad\mu\,(t\eta)=r_t.
$$

A *comonad* on $x$ is a monad on $x$ in $\mathcal B^{\mathrm{co}}$. So it is a $1$-morphism $s\colon x\to x$ with $2$-morphisms $\delta\colon s\Rightarrow ss$ and $\varepsilon\colon s\Rightarrow1_x$ such that $a_{s,s,s}(\delta s)\delta=(s\delta)\delta$, $(\varepsilon s)\delta=l_s^{-1}$, and $(s\varepsilon)\delta=r_s^{-1}$.
:::

A monad on a small category $\mathcal C$ in the $2$-category $\mathbf{Cat}$ is a monad on $\mathcal C$ in the sense of {prf:ref}`def-monad`.

:::{prf:proposition} Monads as lax functors
:label: prop-monads-as-lax-functors

Let $\mathbf1$ be the category with one object $*$ and one morphism.

1. The lax functors $T\colon\mathbf1\to\mathcal B$ correspond to the monads in $\mathcal B$. The monad of $T$ is $t=T(1_*)$ on the object $T(*)$ with $\mu=\mu_{1,1}$ and $\eta=\varepsilon_*$. The oplax functors $\mathbf1\to\mathcal B$ correspond in the same way to the comonads.
1. A lax functor $F\colon\mathcal B\to\mathcal C$ sends a monad $t$ on $x$ to a monad $F(t)$ on $Fx$ with the $2$-morphisms $F(\mu)\,\mu_{t,t}$ and $F(\eta)\,\varepsilon_x$.

:::

:::{prf:proof}
(1) The bicategory $\mathbf1$ has one $1$-morphism, and its only $2$-morphism is the identity. So a lax functor consists of an object, a $1$-morphism $t$, and the $2$-morphisms $\mu$ and $\eta$, and the naturality is trivial. The associativity axiom is the first equation of a monad, and the unit axioms are the two others. For oplax functors we apply this to $\mathcal B^{\mathrm{co}}$, since $\mathbf1^{\mathrm{co}}=\mathbf1$.

(2) This is the composite of $F$ and the lax functor of $t$ in {prf:ref}`prop-composition-of-lax-functors`.
:::

:::{prf:example} Rings and bimodules
:label: ex-pseudofunctors

1. Let $f\colon R\to S$ be a homomorphism of rings. It makes $S$ an $(S,R)$-bimodule, which we denote by $S_f$. For a homomorphism $g\colon S\to T$ the multiplication gives an isomorphism of $(T,R)$-bimodules from $T_g\otimes_SS_f$ to $T_{gf}$, and $S_1=S$ is the identity bimodule. So we obtain a strictly unitary pseudofunctor from the category of rings to the bicategory of bimodules in {prf:ref}`ex-bicategories`. It is not strict, because $T_g\otimes_SS_f$ and $T_{gf}$ are only isomorphic.
1. A monad on a ring $R$ in the bicategory of bimodules is an $(R,R)$-bimodule $A$ with an associative multiplication $A\otimes_RA\to A$ and a unit $R\to A$. This is the same thing as a ring $A$ with a ring homomorphism $R\to A$. A comonad on $R$ is an $(R,R)$-bimodule with a coassociative and counital comultiplication $A\to A\otimes_RA$.

:::

% history

Lax functors, their composition, and lax transformations go back to Bénabou's paper of 1967 {cite:p}`Benabou1967`, as Johnson and Yau report (Notes 4.7 of {cite}`JohnsonYau2020`). The name pseudofunctor is used in SGA 1 for functors from the opposite of a category to categories that are strictly compatible with identities and compatible with composition up to coherent natural transformations (Exposé VI, Section 8 of {cite}`SGA1`). These transformations need not be invertible there, and they are invertible if and only if the corresponding category is fibred (Exposé VI, Proposition 7.2 of {cite}`SGA1`). Leinster's notes call lax functors morphisms, and pseudofunctors homomorphisms (Section 1.1 of {cite}`Leinster1998`). The proof of the
Yoneda lemma here follows the approach of Johnson and Yau, who report that it develops shorter sketches in the literature (Sections 8.2, 8.3, and Notes 8.5 of {cite}`JohnsonYau2020`).

% formalisation-note

In Mathlib, lax functors, oplax functors, and pseudofunctors are in `Mathlib/CategoryTheory/Bicategory/Functor`, by Yuma Mizuno, Calle Sönne, Robin Carlier, Joël Riou, and Christian Merten. The transformations, modifications, and bicategories of functors are in the directories `NaturalTransformation`, `Modification`, and `FunctorBicategory` next to it, by Mizuno, Sönne, and Carlier. Sönne also constructs the pseudofunctor in {prf:ref}`thm-bicategorical-yoneda-lemma`(1),
Carlier the pith, and Mizuno the comonads. For pseudofunctors, Mathlib writes the isomorphisms in the direction of an oplax functor, from $F(gf)$ to the composite of $F(f)$ and $F(g)$. The links do not cover {prf:ref}`prop-lax-functor-special-cases`(2), {prf:ref}`thm-bicategorical-yoneda-lemma`(2) and (3) and {prf:ref}`ex-pseudofunctors`.
