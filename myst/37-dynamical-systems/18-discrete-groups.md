(sec-discrete)=
# Discrete groups

For locally compact groups that are not compact, and in particular for
infinite discrete groups, the universal minimal flow is a large,
non-metrizable space. For countable discrete groups its topology is
nevertheless determined up to one cardinal parameter.

:::{prf:remark} Size
:label: rem-umf-size

If $G$ is locally compact and not compact, then $M(G)$ is not metrizable; compare
{prf:ref}`rem-lc-metrizable`. By {prf:ref}`thm-veech`, $G$ acts freely
on it.
:::

:::{prf:example}
:label: ex-discrete-ambit

If $G$ is discrete, every bounded function on $G$ is right uniformly
continuous, so $\mathrm{RUC}_b(G)=\ell^\infty(G)$, and $S(G)$ is the
Stone–Čech compactification $\beta G$
({prf:ref}`def-stone-cech-compactification`).
:::

:::{prf:proposition}
:label: prop-extremely-disconnected

If $G$ is discrete, then $M(G)$ is extremely disconnected: the closure of
every open subset is open ({prf:ref}`def-extremally-disconnected`).
:::

:::{prf:proof}
The space $\beta G$ is extremely disconnected
({prf:ref}`cor-stone-cech-extremally-disconnected`), and by
{prf:ref}`prop-minimal-ideals` there is a retraction
$r\colon\beta G\to M$ onto a minimal subflow $M\cong M(G)$. Let $U\subseteq M$
be open and $V=r^{-1}(U)$, so that $U\subseteq V$ and $r(V)=U$. Then
$\overline{U}\subseteq\overline{V}\cap M\subseteq r(\overline{V})
\subseteq\overline{r(V)}=\overline{U}$, where the closure of $U$ is taken in
$M$. Hence $\overline{U}=\overline{V}\cap M$, which is open in $M$ because
$\overline{V}$ is open in $\beta G$.
:::

:::{prf:theorem} Minimal actions of countable groups on Boolean algebras
:label: thm-balcar-blaszczyk

Let $B$ be an infinite Boolean algebra and $H$ a countable group of
automorphisms of $B$ such that $(B,H)$ is *minimal*: for every nonzero
$u\in B$ there are $h_1,\dots,h_n\in H$ with $h_1(u)\vee\dots\vee h_n(u)=1$.
Then the completion of $B$ is isomorphic to the completion of the free Boolean
algebra on $\pi(B)$ generators, where $\pi(B)$ is the least cardinality of an
order-dense subset of $B\setminus\{0\}$.
:::

:::{prf:remark}
:label: rem-balcar-blaszczyk

Minimality of $(B,H)$ means that the dual action of $H$ on the Stone space of
$B$ is minimal. The countability of $H$ cannot be dropped: a homogeneous
Boolean algebra with all its automorphisms is a minimal system.
:::

:::{prf:corollary} Countable discrete groups
:label: cor-discrete-cohen

Let $G$ be a countably infinite discrete group. Then $M(G)$ is homeomorphic to
the Stone space of the completion of a free Boolean algebra; equivalently, to
the Gleason cover (absolute) of a Cantor cube $\{0,1\}^\kappa$.
:::

:::{prf:proof}
By {prf:ref}`prop-extremely-disconnected`, the clopen subsets of $M(G)$
form a complete Boolean algebra $B$, whose Stone space is $M(G)$. It is
infinite, because $G$ is infinite and acts freely on $M(G)$
({prf:ref}`thm-veech`). The group $G$ acts on $B$ by automorphisms, and
minimality of $M(G)$ says that for every nonzero $b\in B$ finitely many
translates of $b$ cover $M(G)$, which is minimality of $(B,G)$. Since $B$ is
complete, {prf:ref}`thm-balcar-blaszczyk` applies to $B$ itself. The
completion of the free Boolean algebra on $\kappa$ generators is the algebra
of regular open subsets of $\{0,1\}^\kappa$, whose Stone space is the Gleason
cover of $\{0,1\}^\kappa$.
:::

:::{prf:example} The integers
:label: ex-umf-integers

For $G=\mathbb{Z}$, the cardinal is the continuum: every minimal subflow of $\beta\mathbb{Z}$, with the action extending
the shift, is homeomorphic to the Gleason cover of $\{0,1\}^{\mathfrak{c}}$. By {prf:ref}`prop-minimal-ideals`, so is
$M(\mathbb{Z})$: it is the Stone space of the Boolean algebra of regular open
subsets of $\{0,1\}^{\mathfrak{c}}$.
:::

% history

Ellis studied the universal minimal flows of discrete groups from 1960, as minimal subsets of
the Stone–Čech compactification {cite:p}`Ellis1960, Ellis1969`. That they are not metrizable for
infinite groups is credited to Ellis by Glasner and Gutman, who attribute the extension to
locally compact groups that are not compact to Kechris, Pestov, and Todorcevic
{cite:p}`GlasnerGutman2012`; it is proved in the second appendix of the paper of the latter
{cite:p}`KPT2005`. The fact is also recalled in {cite}`GlasnerWeiss2003, GiordanoPestov2007`.

Balcar and Franek credit {prf:ref}`prop-extremely-disconnected` for groups to Ellis as well (p.
1698 of {cite}`BalcarFranek1997`), with a reference to van Douwen, who studied the flow for
abelian groups {cite:p}`VanDouwen1990`. They prove it for every discrete semigroup (Theorem 3.3
of {cite}`BalcarFranek1997`).

{prf:ref}`thm-balcar-blaszczyk` is due to Balcar and Błaszczyk, in 1990. They deduced from it
the description of the minimal subflows of $\beta\mathbb{Z}$ in {prf:ref}`ex-umf-integers`
{cite:p}`BalcarBlaszczyk1990`, which Bartošová and Kwiatkowska recall in the form given there
{cite:p}`BartosovaKwiatkowska2019`. {prf:ref}`cor-discrete-cohen`, for all countable groups, is
stated by Balcar and Franek, who treat countable semigroups in the same theorem (Theorem 6.6 of
{cite}`BalcarFranek1997`). That the cardinal $\kappa$ is the continuum was proved by Turek in
1991 for countable abelian groups {cite:p}`Turek1991`, and by Glasner, Tsankov, Weiss, and Zucker
in 2021 for all countable infinite groups (Corollary 1.3 of {cite}`GTWZ2021`).

In 1994 Turek gave a direct proof of a related theorem of Bandlow: a minimal flow of an
$\omega$-bounded group has the same Boolean algebra of regular open sets as a Cantor cube
{cite:p}`Turek1994`. In 1995 Turek described the universal minimal flow of the group of real
numbers {cite:p}`Turek1995`.
