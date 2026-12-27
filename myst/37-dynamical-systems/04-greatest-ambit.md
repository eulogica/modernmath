(sec-ambit)=
# The greatest ambit

Every topological group has a largest flow with a distinguished point of dense
orbit. It is the Samuel compactification of the group, and it is where the
universal minimal flow lives.

:::{prf:definition} Ambit
:label: def-ambit

A *$G$-ambit* is a pair $(X,x_0)$ consisting of a $G$-flow $X$ and a point
$x_0\in X$ whose orbit $Gx_0$ is dense in $X$. A *morphism of ambits*
$(X,x_0)\to(Y,y_0)$ is a $G$-map sending $x_0$ to $y_0$. There is at most one
such morphism, since $Gx_0$ is dense, and it is surjective.
:::

:::{prf:definition} Right uniformly continuous functions
:label: def-ruc

A bounded function $f\colon G\to\mathbb{C}$ is *right uniformly continuous* if
for every $\varepsilon>0$ there is a neighbourhood $V$ of the identity such
that $|f(vg)-f(g)|<\varepsilon$ for all $g\in G$ and $v\in V$. These functions
form a unital C*-subalgebra $\mathrm{RUC}_b(G)$ of $\ell^\infty(G)$.
:::

:::{prf:remark} Conventions
:label: rem-ruc-conventions

These are the functions that are uniformly continuous for the uniform structure
with basic entourages $\{(x,y) : xy^{-1}\in V\}$. This structure is called the
right uniformity here. Elsewhere it is also called the left uniformity, so the same algebra appears under
both names, and the convention has to be checked before statements are compared.
:::

:::{prf:definition} Samuel compactification
:label: def-samuel

The *Samuel compactification* $S(G)$ of $G$ is the Gelfand spectrum of
$\mathrm{RUC}_b(G)$ ({prf:ref}`def-ruc`): the space of characters of
$\mathrm{RUC}_b(G)$ with the weak* topology. For $f\in\mathrm{RUC}_b(G)$ and
$h\in G$ the function $f^h(g)=f(hg)$ is again right uniformly continuous, and
$(h\varphi)(f)=\varphi(f^h)$ defines a continuous action of $G$ on $S(G)$.
Evaluation at points embeds $G$ equivariantly as a dense subset of $S(G)$, so
$(S(G),1)$ is a $G$-ambit ({prf:ref}`def-ambit`).
:::

:::{prf:proposition} Universal property
:label: prop-greatest-ambit

For every $G$-ambit $(X,x_0)$ there is a unique morphism of ambits
$(S(G),1)\to(X,x_0)$. For this reason $S(G)$ is called the *greatest ambit*
of $G$.
:::

:::{prf:proof}
Continuity of the action and compactness of $X$ give, for every $f\in C(X)$
and $\varepsilon>0$, a neighbourhood $V$ of the identity with
$|f(vx)-f(x)|<\varepsilon$ for all $x\in X$ and $v\in V$. Hence
$g\mapsto f(gx_0)$ lies in $\mathrm{RUC}_b(G)$. This defines a unital
*-homomorphism $C(X)\to\mathrm{RUC}_b(G)=C(S(G))$, whose dual map
$S(G)\to X$ is the required morphism. Uniqueness holds because $G$ is dense in
$S(G)$.
:::

:::{figure} ../../figures/greatest-ambit.svg
:name: fig-greatest-ambit
:figclass: enc-figure
:alt: The greatest ambit S(G), with G dense in it, and its morphism onto an ambit (X, x0), sending 1 to x0 and g to gx0
:width: 100%

{prf:ref}`prop-greatest-ambit`: $G$ is dense in $S(G)$, and the morphism of ambits $(S(G),1)\to(X,x_0)$ sends each $g\in G$ to $gx_0$. It is unique because $G$ is dense in $S(G)$.
:::

% history

Samuel constructed in 1948, in a dissertation at Princeton, a compact space in which a given
uniform space is dense, by means of ultrafilters and without real-valued functions
{cite:p}`Samuel1948`. The description of the same space by characters, used in
{prf:ref}`def-samuel`, rests on Gelfand's theory of normed rings of 1941 {cite:p}`Gelfand1941`.
Teleman applied such compactifications to topological groups in 1957 {cite:p}`Teleman1957`:
every topological group embeds, by its action on the space $S(G)$, into the group of
homeomorphisms of a compact space, as Pestov records (Proposition 1.1 of {cite}`Pestov1998`).

For a discrete group the greatest ambit is the Stone–Čech compactification, and there Ellis
proved the universal property of {prf:ref}`prop-greatest-ambit` in 1960, on the way to the
universal minimal flow (Lemma 1 of {cite}`Ellis1960`). Ellis's lectures of 1969 are built on
this space {cite:p}`Ellis1969`. Brook gave a construction for topological groups in 1970
{cite:p}`Brook1970`, which became the usual reference. According to Pestov the essentials are
already in Teleman's paper, and it is hard to say who first had the notion (Remarks 2.1.12 of
{cite}`Pestov2006`). For the proof of {prf:ref}`prop-greatest-ambit` see the books of Auslander
{cite:p}`Auslander1988` and Pestov {cite:p}`Pestov2006`.

The uniform structure with entourages $\{(x,y):xy^{-1}\in V\}$ is the right one for Bourbaki and
Pestov, and the left one for Ellis and several other authors.
