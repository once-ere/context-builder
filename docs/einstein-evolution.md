# Quantum creation and Einstein evolution

## 01  Can the order of creation affect gravity?

### For Advanced Placement students

**Assumption**  **Change the quantum rule.** Keep Einstein's field equations. Give a collection of quanta an ordered list of mode labels. When a new quantum arrives, allow two possibilities at once. It can enter at the beginning or at the end. Its energy and the energy already present set the amplitudes. The two possibilities have a relative phase of one quarter turn.

**Deduction / Checks 148, 149, 150**  **A way to tell.** Add one quantum of energy 1 and one of energy 2. Repeat in reverse order. Both preparations have energy 3. The two resulting states have squared overlap $9/25$. In a one-directional wave model the mean gravitational curvature component specified below differs by $21/650$ in the model's units. The numbers are predictions of postulated rules. No measurement is claimed.

### What had to be fixed

**Deduction / Checks 135, 144, 147**  A spatial snapshot can satisfy all four Einstein constraints while its proposed motion contradicts its momentum. In the expanding example, matching only the volume loses the change of shape. The corrected evolution gives a separate expansion rate for each principal direction.

### For first-year graduate students

**Deduction / Checks 137, 138, 139, 140, 146, 148, 151**  **Exact result in a restricted sector.** I construct operator-valued plane-fronted gravity and massless matter waves. One positive generator translates every field. The reconstructed momenta equal those obtained by differentiating the evolving metric and matter. Every component of the Einstein–scalar equations, all four constraints and the complete spatial momentum equation hold with a specified rule for products containing velocities. The identities use no expansion in energy, amplitude or wavelength.

**Deduction / Checks 123, 136, 145, 152**  **General data.** Starting with a smooth Einstein development, one can also transport full histories and compress their readouts to positive clock frequencies. That construction requires a classical solution as input and a separate composite rule. It does not provide independent quantum dynamics for arbitrary geometries.

**Assumption**  **Open target.** The wave solution includes only one direction of propagation and a fixed mode profile. A universal relativistic quantum gravity theory with arbitrary interacting wave packets, ordinary spacelike locality and unrestricted changes of slicing is **NOT COMPUTED**. The proposal was devised here without a literature search. I make no claim of historical priority.

**Definition**  Count sections locally from this page. Sections 2–4 give the new quantum law and a test. Sections 5–8 address the missing dynamical equation. Sections 9–18 give the wave solution and continuous energy test. The closing sections cover general histories, limitations and verification.

## 02  A different creation operator

### For Advanced Placement students

**Definition**  A mode label specifies a wave frequency in a fixed unit. The lists $12$ and $21$ now count as two perpendicular state vectors. A quantum state can be a complex superposition of lists. The empty list is the vacuum. The usual squared-norm probability rule is retained.

### For first-year graduate students

**Assumption**  Choose units with $\hbar=1$ and fundamental angular frequency one. For one species take

$$
\mathcal W=\bigoplus_{r=0}^{\infty}\ell^2(\mathbb N_{>0}^{\,r}),\qquad
 H|w\rangle=E_w|w\rangle,\qquad E_w=\sum_{j=1}^{r}w_j .
$$

The list $w=(w_1,\dots,w_r)$ has length $r$. Basis vectors are orthonormal. The empty list $\Omega$ has energy zero. For $n>0$, let $nw$ and $wn$ denote concatenation. Use

$$
\boxed{\displaystyle
 C_n^\dagger|w\rangle=
   \frac{n|nw\rangle+iE_w|wn\rangle}{\sqrt{n^2+E_w^2}} .}
$$

Here $i^2=-1$, and $C_n$ is the Hilbert adjoint of the displayed insertion. $C_n$ is distinct from the scalar constraint $C$.

### Why those coefficients?

**Assumption**  On the vacuum use only left insertion. For a nonempty list require that the ratio of the magnitudes of the two amplitudes equal the ratio of the incoming and resident energies. Demand that each basis input have unit output norm, including a list for which the two insertions coincide. The ratio is a hypothesis. The choice of the positive imaginary relative phase fixes an orientation.

**Deduction / Checks 148, 152**  For different outputs the two squared magnitudes sum to one. For coincident outputs the extra cross term must be zero. For nonzero magnitudes this requires the cosine of the phase difference to vanish. The quarter turn solves both conditions. Multiplying all mode energies by the same positive constant leaves the amplitudes unchanged.

**Deduction / Checks 148, 149, 150**  Each end insertion by itself is an isometry, composed here with a bounded diagonal weight. Thus $\|C_n^\dagger\|\le2$. On superpositions the paths can interfere. The creation operator need not preserve the norm of an arbitrary input. Preparations below use normalized outputs. For a probabilistic implementation $C_n^\dagger/2$ is a contraction and the stated state is conditional on success.

## 03  Removal, energy and the change in statistics

### For Advanced Placement students

**Deduction / Checks 142, 148, 149**  One can remove a quantum from either exposed end. A label deep inside the list cannot be removed in one step. Repeating a label still allows arbitrarily many quanta. The transition strength has changed even for a list containing just one kind of quantum.

### For first-year graduate students

**Definition**  For nonempty $w$, write $w_{\rm L}$ for the list after deleting its first entry and $w_{\rm R}$ for deletion of its last entry. The indicator $\mathbf{1}_A$ equals one when $A$ holds and zero otherwise.

**Check 148**  Taking the adjoint gives $C_n|\Omega\rangle=0$ and

$$
C_n|w\rangle=
 \frac{n\,\mathbf1_{w_1=n}|w_{\rm L}\rangle
       -i(E_w-n)\mathbf1_{w_r=n}|w_{\rm R}\rangle}
      {\sqrt{n^2+(E_w-n)^2}} .
$$

For an all-$n$ list of positive length both the upward and downward amplitudes have modulus one. With $[A,B]=AB-BA$, the commutator $[C_n,C_n^\dagger]$ is one on the vacuum and zero on those nonempty repeated lists.

**Deduction / Checks 142, 148, 149**  For comparison, on the conventional polynomial oscillator $a^\dagger f=x f,\ af=df/dx$, one has $[a,a^\dagger]=I$, with $I$ the identity. Independent bosonic creators commute. The ordered rule violates both properties. The two states on the next page cannot be identified by a change of basis that preserves the creators and the vacuum.

**Deduction / Check 148**  The real diagonal operator $H$ is self-adjoint on the sequences with $\sum_w E_w^2|\Psi_w|^2<\infty$. Its spectrum is the nonnegative integers with unbounded upper end. Every output of $C_n^\dagger$ has gained exactly $n$, so

$$
[H,C_n^\dagger]=nC_n^\dagger,\quad [H,C_n]=-nC_n,\qquad
 e^{itH}C_n^\dagger e^{-itH}=e^{int}C_n^\dagger .
$$

The commutators hold first on finite lists of basis states and the bounded time identity extends by continuity. The vacuum is stable. No upper occupation or frequency restriction was used.

**Definition**  For the gravitational example take three independent copies of $\mathcal W$, two for the gravitational polarizations and one for matter. The total generator is the sum of the three energies. Symbols in different copies commute.

### Can creation reach the entire ordered space?

**Deduction / Check 148**  Yes, in the sense of dense linear span for the discrete model. Assume all shorter lists are in the span. On a rotation orbit of length $d$ of a word with $m$ entries, make a column for each rotation by inserting its first letter $k_j$ into its tail. Suppress each nonzero normalization. The two entries go to that rotation and the next, with coefficients $k_j,i(E-k_j)$, where $E$ is the common energy. The determinant is

$$
\prod_{j=1}^d k_j-(-i)^d\prod_{j=1}^d(E-k_j).
$$

For $m>2$, each $E-k_j$ exceeds the next cyclic letter. The second product is strictly larger. For $m=2$ the phase gives a sum or a nonreal term. A single letter is immediate. Thus every such block is invertible, closing the induction from the vacuum.

## 04  A same-energy experiment with two orders

### For Advanced Placement students

**Deduction / Check 149**  Prepare mode 2 first, then mode 1. In a second run prepare mode 1 first, then mode 2. A filter that projects onto the one-dimensional span of the first state accepts the second with probability $9/25$. This thought experiment needs a phase-sensitive test. A measurement of total energy cannot distinguish the runs.

### For first-year graduate students

**Checks 148, 149**  For $l\ne r$, put $U=C_l^\dagger C_r^\dagger|\Omega\rangle$ and $V=C_r^\dagger C_l^\dagger|\Omega\rangle$. With the inner product linear in its second argument,

$$
U=\frac{l|lr\rangle+ir|rl\rangle}{\sqrt{l^2+r^2}},\qquad
 V=\frac{r|rl\rangle+il|lr\rangle}{\sqrt{l^2+r^2}},
\quad
 \langle U,V\rangle=i\frac{l^2-r^2}{l^2+r^2}.
$$

For $l=1,r=2$ the overlap is $-3i/5$. The normalized states span two dimensions because $1-|\langle U,V\rangle|^2=4l^2 r^2/(l^2+r^2)^2>0$. Equal labels are a separate case with identical preparations.

### A way to rule out the proposed law

**Deduction / Checks 142, 149, 150**  For ordinary independent boson modes the two prepared vectors coincide. In this proposal the predicted probability depends only on the energy ratio. The wave calculation below supplies a second distinction, a difference in the mean of a particular Ricci component. It uses the same two states and a specified matter-field normalization. Neither calculation establishes that physical particles obey the new rule.

![flow tide](figures/flow-tide.png)

**Two order tests. Checks 149, 150 and 152.** Left, the overlap probability for distinct labels as a function of $r/l$. The curve shows the formula between the allowed ratios. At equal labels the probability is one. Right, the excess of $\langle{}^{4}R_{uu}\rangle$ over its vacuum value in the wave model, with $l=1,r=2$. Both predictions are dimensionless in the chosen units.

## 05  The metric, momentum and four constraints

### For Advanced Placement students

**Definition**  Think of a stack of spatial maps labeled by time. The lapse $N$ tells how much proper time separates adjacent maps in the normal direction. The shift $X$ describes how the spatial labels slide between them. Subtracting the slide isolates the change in distances.

### For first-year graduate students

**Definition**  Use signature $(-+++)$, $16\pi G_N=1$, light speed and reduced Planck constant one. Spatial indices $i,j,k$ run from 1 through 3. Sum repeated upper and lower indices. With a positive metric $q_{ij}$, inverse $q^{ij}$, $q=\det(q_{ij})$, and $N>0$, write

$$
ds^2=-N^2dt^2+q_{ij}(dx^i+X^i dt)(dx^j+X^j dt).
$$

Dots denote coordinate time derivatives. Let $\nabla$ be the spatial metric connection. Write $R_{ij}$ for its Ricci tensor, $R=q^{ij}R_{ij}$ and $\Delta=\nabla^i\nabla_i$. For either metric use

$$
\Gamma^a_{bc}=\tfrac12 g^{ad}(\partial_b g_{dc}+\partial_c g_{db}-\partial_d g_{bc}),\qquad
 R_{ij}=\partial_k\Gamma^k_{ij}-\partial_j\Gamma^k_{ik}
       +\Gamma^k_{kl}\Gamma^l_{ij}-\Gamma^k_{jl}\Gamma^l_{ik}.
$$

Here $g$ in the connection formula denotes the metric being differentiated. Use a left superscript $4$ for spacetime curvature.

**Assumption**  Use a massless real scalar $\phi$. The classical definitions and the initial-data tests are

$$
\begin{aligned}
 K_{ij}&=(\dot q_{ij}-\mathcal L_X q_{ij})/(2N),&
 K&=q^{ij}K_{ij},\\
 \Pi^{ij}&=\sqrt q(K^{ij}-q^{ij}K),&
 p&=\sqrt q(\dot\phi-X^i\partial_i\phi)/N,\\
 \Pi&=q_{ij}\Pi^{ij},&
 B&=\Pi^{ij}\Pi_{ij}-\Pi^2/2,\\
 C&=(B+p^2/2)/\sqrt q+\sqrt q(-R+|\nabla\phi|^2/2),\\
 D_i&=-2q_{ij}\nabla_k\Pi^{jk}+p\,\partial_i\phi .
\end{aligned}
$$

Require $C=0$ and $D_i=0$ for all three indices. Here $\mathcal L_X$ is the Lie derivative, $|\nabla\phi|^2=q^{ij}\partial_i\phi\partial_j\phi$, and $\Pi^{ij},p$ are densities of weight one. Hence $\nabla_k\Pi^{jk}=\partial_k\Pi^{jk}+\Gamma^j_{ka}\Pi^{ak}$.

**Check 135**  Taking the trace gives $\Pi=-2\sqrt q K$. Thus $K_{ij}=(\Pi_{ij}-q_{ij}\Pi/2)/\sqrt q$. The factor of one half requires three spatial dimensions.

## 06  The complete evolution test

### For Advanced Placement students

**Definition**  We must test the rate of change of every independent entry of the metric and its momentum, and both scalar variables. An error can occur in the acceleration even when the initial velocity is right. The tests below keep those two questions separate.

### For first-year graduate students

**Assumption**  Use the Arnowitt–Deser–Misner (ADM) equations with generator $\int(NC+X^iD_i)d^3x$, varying with lapse and shift fixed. Use periodic data or local variations supported away from boundaries. With zero cosmological constant the spacetime form is ${}^{4}R_{\mu\nu}=\partial_\mu\phi\,\partial_\nu\phi/2$ and ${}^{4}\Box\phi=0$, where $\mu,\nu$ include time and $\Box$ is the metric wave operator.

**Assumption**  Take the general Hamilton equations as input in these conventions. Checks 135, 139 and 140 test the reconstruction and wave specialization.

$$
\begin{aligned}
 \dot q_{ij}&=\frac{2N}{\sqrt q}(\Pi_{ij}-\tfrac12 q_{ij}\Pi)+\mathcal L_Xq_{ij},\\
 \dot\phi&=N p/\sqrt q+X^i\partial_i\phi,\\
 \dot p&=\partial_i(N\sqrt q\,\nabla^i\phi+X^i p),\\
 \dot\Pi^{ij}&=\mathcal R^{ij}+\mathcal L^{ij}+\mathcal B^{ij}+
                  \mathcal M^{ij}+\mathcal L_X\Pi^{ij},\\
 \mathcal R^{ij}&=-N\sqrt q(R^{ij}-q^{ij}R/2),\\
 \mathcal L^{ij}&=\sqrt q(\nabla^i\nabla^j N-q^{ij}\Delta N),\\
 \mathcal B^{ij}&=\frac{N}{\sqrt q}
  \left(\tfrac12Bq^{ij}-2\Pi^{ik}q_{kl}\Pi^{lj}+\Pi\,\Pi^{ij}\right),\\
 \mathcal M^{ij}&=\frac{Np^2}{4\sqrt q}q^{ij}+
     \frac{N\sqrt q}{2}\left(\nabla^i\phi\nabla^j\phi-\tfrac12q^{ij}|\nabla\phi|^2\right).
\end{aligned}
$$

In the curvature variation use two integrations by parts on the derivatives of $\delta q$. For the other metric derivatives use $\delta\sqrt q=\sqrt q\,q^{ij}\delta q_{ij}/2$ and $\delta q^{-1}=-q^{-1}(\delta q)q^{-1}$ in matrix notation.

**Definition**  The two transport terms differ because the momentum is a density,

$$
\begin{aligned}
 (\mathcal L_X q)_{ij}&=X^k\partial_k q_{ij}+q_{kj}\partial_iX^k+q_{ik}\partial_jX^k,\\
 (\mathcal L_X\Pi)^{ij}&=\partial_k(X^k\Pi^{ij})-\Pi^{kj}\partial_kX^i-\Pi^{ik}\partial_kX^j .
\end{aligned}
$$

For a proposed motion, the momentum residual below means right side minus time derivative. The metric and its momentum each contribute six equations.

## 07  Why valid snapshots can give the wrong motion

### For Advanced Placement students

**Deduction / Checks 135, 144**  Imagine that an initially cubic cell has momentum asking it to stretch along one edge and shrink along another. Scaling all edges by the same factor cannot supply this motion. The missing information is shear, the change of shape at fixed volume.

### For first-year graduate students

**Definition**  On a flat torus take initial metric $q_{ij}=s^4\delta_{ij}$, constant $s>0$, spatially constant matter and constant density $p$. Write $K^i{}_j=\tau\delta^i_j/3+s^{-6}\operatorname{diag}(a_1,a_2,a_3)^i{}_j$, with $\tau>0,\ \sum_i a_i=0$. These are the diagonal, constant trace-free momentum inputs of a conformal reconstruction with flat reference metric. The momentum $\Pi^{ij}$ is defined by section 5.

**Deduction / Checks 124, 135, 144**  All momentum constraints hold. The scalar constraint is

$$
\sum_i a_i^2+\tfrac12p^2=\tfrac23 s^{12}\tau^2.
$$

At fixed $a_i,p$, varying only $\tau$ and solving this equation again changes the volume. The trace-free part of $\dot q_{ij}$ remains zero for that sequence of isotropic metrics. Einstein evolution instead requires, at the initial slice,

$$
\left[\frac{\dot q_{ii}}{q_{ii}}-\frac{\dot q_{jj}}{q_{jj}}\right]_{\rm average}
   =2s^{-6}(a_i-a_j)\langle N\rangle
$$

with no sum over $i,j$. The spatial mean of each periodic shift derivative is zero. For nonzero shear some difference is nonzero since $N>0$. This refutes fixed-label volume rescaling as a general evolution rule.

### A second obstruction

**Deduction / Check 136**  Suppose a self-adjoint generator $H$ is bounded below and a bounded real multiplication observable $B_0$ has purely multiplicative Heisenberg velocity $D=i[H,B_0]$. Assume the phase operators $e^{irB_0}$ preserve a common form core and the following differentiation is legitimate there. Then

$$
\frac{d}{dr}\langle e^{irB_0}v,H e^{irB_0}v\rangle
 =\langle v,Dv\rangle .
$$

Since $D$ commutes with $B_0$, the slope is constant. A lower bound for every real $r$ forces zero slope. Polarization gives $D=0$ as a form. This argument concerns commutator motion. Explicit time dependence of the readout is separate. It does not exclude noncommuting quantum fields.

## 08  An exact repair for the expanding cell

### For Advanced Placement students

**Deduction / Checks 144, 147**  Start all three edges at the same length. The repaired cell can expand at different rates in different directions. The old and new cells can have identical volumes throughout. Measuring only that volume misses the error.

### For first-year graduate students

**Definition**  Use proper time $T>0$, unit lapse and zero shift. Set

$$
T_0=1/\tau,\quad r_i=\tfrac13+T_0a_i/s^6,\quad b=T_0p/s^6,\qquad
 \lambda=T/T_0 .
$$

**Checks 135, 144**  Then $\sum_i r_i=1$ and $\sum_i r_i^2+b^2/2=1$. The scalar Kasner solution matching all initial data is

$$
\begin{aligned}
 q_{ii}&=s^4\lambda^{2r_i},& \sqrt q&=s^6\lambda,&
 \phi&=\phi_0+b\log\lambda,\\
 K^i{}_i&=r_i/T,& \Pi^{ii}&=\frac{\sqrt q}{T}q^{ii}(r_i-1),&
 p&=\frac{\sqrt q}{T}b .
\end{aligned}
$$

The metric and momentum are diagonal. Repeated $i$ in these individual entries does not indicate summation.

**Deduction / Check 144**  The time-time Ricci component is $(1-\sum_i r_i^2)/T^2=b^2/(2T^2)$. Each spatial diagonal component divided by $q_{ii}$ is $r_i(\sum_j r_j-1)/T^2=0$. All mixed components vanish by the diagonal homogeneous connection. Since $\sqrt q/T$ is constant, $\dot p=0$ and $\dot\Pi^{ii}=-2r_i\Pi^{ii}/T$, also obtained from the momentum equation. The four constraints hold for every $T>0$. This gives no evolution through $T=0$.

![flow kasner](figures/flow-kasner.png)

**Equal volumes, different shapes. Checks 144 and 147.** For $(r_1,r_2,r_3)=(2/3,1/3,0)$ and $b^2=8/9$, the normalized edge lengths are $x^2,x,1$ at $x=(T/T_0)^{1/3}$. Uniform rescaling gives $x$ on every axis. Both products equal $x^3$.

## 09  Three quantum fields on a wave front

### For Advanced Placement students

**Definition**  Let a wave move along the positive $z$ axis at the speed of light. Its pattern depends on $u=t-z$, so moving forward with the wave keeps the pattern fixed. Use two fields for the stretching of space and one for matter. Each frequency has its own creation and removal operations. High frequencies enter with small but nonzero weights.

### For first-year graduate students

**Assumption**  Use coordinates $u=t-z,\ v=(t+z)/2,\ x,y$, all real in fixed units. A prime denotes $d/du$. For each $Y=A,B_\times,\phi$ in its own copy of the ordered space, postulate

$$
Y(u)=\sum_{n=1}^\infty 2^{-n}
       \left(e^{-inu}C_n+e^{inu}C_n^\dagger\right),\qquad J=\phi'.
$$

The two polarizations are $A,B_\times$. The scalar current is $J$. Take ordinary Hilbert space products for the spacetime field equations, including $J^2$ with its vacuum term. Use no subtraction.

**Deduction / Checks 143, 148, 152**  Every derivative of order $k\ge0$ has a norm bound $4\sum_{n\ge1}n^k2^{-n}$, finite by the ratio test. In particular these are smooth bounded self-adjoint fields on the full Hilbert space. Translation in $t$ is conjugation by $e^{itH}$ using the total additive energy. Each factor is periodic in $u$. A translation in $z$ gives the opposite phase. The equal-$u$ triple $A,B_\times,J$ commutes because the factors are independent.

### A test of noncommutativity

**Deduction / Checks 142, 143, 148, 150**  Write $\langle O\rangle_\Omega$ for a vacuum expectation, with the product vacuum for several fields. Only the one-letter intermediate states contribute, since $C_m C_n^\dagger|\Omega\rangle=\delta_{mn}|\Omega\rangle$. Hence

$$
\begin{aligned}
 \langle[A(u),A(w)]\rangle_\Omega
    &=-2i\sum_{n\ge1}4^{-n}\sin(n(u-w)),\\
 \langle[A,A']\rangle_\Omega&=2i\sum_{n\ge1}n4^{-n}=8i/9,\qquad
 \langle J^2\rangle_\Omega=\sum_{n\ge1}n^24^{-n}=20/27 .
\end{aligned}
$$

The sums follow by applying $x\,d/dx$ to $x/(1-x)$ once and twice at $x=1/4$. These expectation identities do not require a scalar commutator on all states. In particular the ordered law cannot be replaced by commuting random wave amplitudes at different times.

## 10  An exact spacetime with a quantum source

### For Advanced Placement students

**Deduction / Checks 137, 138, 147**  The two stretching patterns change the shape of a small ring. Their contributions to the trace of its tidal acceleration cancel. The scalar wave changes the trace. This gives a separate test for how matter curves spacetime.

### For first-year graduate students

**Definition**  Put $\rho^2=x^2+y^2,\ P_+=x^2-y^2,\ P_\times=2xy,\ \Delta_\perp=\partial_x^2+\partial_y^2$. Choose

$$
\begin{aligned}
 F&=\tfrac14+A^2+B_\times^2+P_+ A+P_\times B_\times+(1-\rho^2)J^2/4,\quad G=1+F,\\
 ds^2&=-2du\,dv+dx^2+dy^2+Fdu^2 .
\end{aligned}
$$

Scalar constants multiply the identity. Subscripts on $G$ denote partial derivatives. Transverse indices $a,b$ range over $x,y$.

**Deduction / Checks 137, 138**  For $\rho\le1$, completing the two squares gives

$$
G=1+(A+P_+/2)^2+(B_\times+P_\times/2)^2
       +(1-\rho^4)/4+(1-\rho^2)J^2/4\ \ge 1 .
$$

This ensures spacelike $t$-slices in the interior of this cylinder. The spacetime calculation itself needs no division by $G$.

**Checks 137, 138**  Write $\eta$ for the flat metric and $l=du$ with indices raised by $\eta$. Then $l^2=0,\ l^\mu\partial_\mu F=0$. The metric inverse is $\eta^{\mu\nu}-F l^\mu l^\nu$ and the determinant is $-1$. Substitution gives

$$
{}^4\Gamma^\lambda_{\mu\nu}
 =\tfrac12\left[l^\lambda(l_\nu F_\mu+l_\mu F_\nu)-l_\mu l_\nu\partial^\lambda_\eta F\right].
$$

Here $F_\mu=\partial_\mu F$. Each quadratic Ricci term contracts two null factors or a null factor with a derivative along the invariant direction. This eliminates it in the displayed order. Thus

$$
{}^4R_{\mu\nu}=-\tfrac12\Delta_\perp G\,l_\mu l_\nu
   =\tfrac12J^2 l_\mu l_\nu,\qquad {}^4\Box\phi=\partial_\mu(l^\mu J)=0 .
$$

Indeed $\Delta_\perp P_+=\Delta_\perp P_\times=0$ and $\Delta_\perp\rho^2=4$.

**Deduction / Checks 138, 143, 147, 148**  The transverse tidal entries are ${}^4R_{uaub}=-G_{ab}/2$. Their off-diagonal entry is $-B_\times$. The difference $\mathcal T={}^4R_{uxux}-{}^4R_{uyuy}=-2A$ has $\langle[\mathcal T,\mathcal T']\rangle_\Omega=32i/9$. Thus a component of curvature exhibits the quantum commutator directly.

## 11  How to multiply a velocity by a field

### For Advanced Placement students

**Deduction / Checks 141, 151**  An operator may take a state from one value of a field to another. A derivative must then account for both values. For a cube the usual slope at one value is three times its square. Averaging the two endpoint slopes generally gives the wrong answer. Averaging over the whole interval gives the exact change per unit step.

### For first-year graduate students

**Checks 141, 151**  For a transition between values $x,y$ of a self-adjoint $Y$, the product rule for $(Y^3)'$ gives the coefficient $x^2+xy+y^2$ of $Y'$. The Jordan prescription, half the sum of the two orders of $3Y^2$ and $Y'$, gives $3(x^2+y^2)/2$. The first minus the second is $-(x-y)^2/2$.

**Assumption**  For the ADM decomposition fix $Z=(A,B_\times,J)$. Combine classical expressions in this chart first. Use joint functional calculus for functions of $Z$. For a term linear in velocities, a one-form $\omega=\sum_j f_j(z)\,dz_j$ on the space of values $z$ of $Z$, prescribe

$$
[\omega]_Z=\sum_j\int_0^1 f_j((1-r)L_Z+rR_Z)[Z'_j]\,dr .
$$

Here $L_Z,R_Z$ are left and right multiplication. This formula is shorthand for replacing each Fourier wave $e^{i\xi\cdot z}$ of $f_j$ in the integral by $e^{i(1-r)\xi\cdot Z}Z'_j e^{ir\xi\cdot Z}$. Preserve derivatives of entire fluxes. Cancel identical quadratic velocity terms before evaluation. No rule for arbitrary higher powers of velocity is assumed.

**Deduction / Checks 139, 140, 151**  Multiply the smooth coefficients by a smooth compact cutoff equal to one on a convex box containing the spectra. Their Fourier transforms decay faster than any power, so the integrals converge in norm. Joint spectral step approximations reduce the rule to integration along a segment between two spectral points. Norm convergence of the approximations and the integrable Fourier bound give independence of the extension. Reversing $r$ gives self-adjoint output for real coefficients.

**Deduction / Check 151**  Differentiating the exponential power series inserts one $i\xi\cdot Z'$ in each possible position. The integral of $(1-r)^a r^b/(a!b!)$ is $1/(a+b+1)!$ for nonnegative integers $a,b$. The coefficients therefore agree term by term and $[df]_Z=\partial_u f(Z)$ for $f$ without explicit $u$. Transverse differentiation acts only on coefficients. This linear rule preserves identities of one-forms. It is specific to these field coordinates.

## 12  Reconstruction from the moving metric

### For Advanced Placement students

**Deduction / Checks 135, 139, 151**  Use two ways to determine momentum. First differentiate the distances on each space slice and remove the slide of the coordinates. Then run the momentum formula backwards to predict how the distances change. Each entry agrees, including those that stay at zero.

### For first-year graduate students

**Deduction / Checks 137, 139**  Restrict to $\rho<1$. Use $\partial_z=-\partial_u$ on wave profiles. Write $\delta_{ab}$ for the identity matrix. Reading off the metric in $t,x,y,z$ gives

$$
q_{ij}=\operatorname{diag}(1,1,G),\qquad
 N=G^{-1/2},\qquad X^z=\beta=G^{-1}-1,\quad X^a=0.
$$

**Definition**  Set $P=\partial_u(\log G)/2,\ S_a=G_a/(2G)$. In subsequent component equations $P$ inside a product represents the one-form $dG/(2G)$ before applying section 11. In particular $fP$ denotes $[f\,dG/(2G)]_Z$. A prime outside a lifted quantity differentiates the whole operator.

**Checks 135, 139, 151**  Subtracting the shift and dividing by $2N$ as in the definition of $K_{ij}$ gives

$$
K_{ab}=0,\qquad K_{az}=\frac{G_a}{2\sqrt G},\qquad
 K_{zz}=-\frac{G'}{2\sqrt G},\qquad K=-\frac{G'}{2G^{3/2}} .
$$

For example $\dot q_{zz}-(\mathcal L_Xq)_{zz}=G'+\beta G'-2G\partial_z\beta=-G'/G$. Raising indices and subtracting the trace gives the densities

$$
\boxed{\Pi^{ab}=\delta^{ab}P,\quad\Pi^{az}=S_a,\quad
       \Pi^{zz}=0,\quad \Pi=2P,\quad p=J .}
$$

Here $p=G(1+\beta)J$.

**Deduction / Checks 135, 139, 151**  Conversely the metric right sides for $ab,az,zz$ reduce respectively to

$$
0,\qquad 2S_a+G\partial_a\beta=0,\qquad
 -2P-\beta G'+2G\partial_z\beta=G' .
$$

The last equality is an identity of one-forms, since $\partial_z\beta=G'/G^2$. For the matter equations the two right sides are $J/G-\beta J=J$ and $\partial_z(-J/G+\beta J)=J'$. These are exactly the derivatives under the quantum energy generator. There is no independently adjustable momentum.

## 13  All four constraints at every time

### For Advanced Placement students

**Deduction / Checks 138, 139**  The spreading of the wave across the two transverse directions has just the right size to balance the squared matter current. This same balance appears in two of the four constraints. The other two hold because differentiating the same smooth function in opposite orders gives the same result.

### For first-year graduate students

**Definition**  Let $S^2=S_x^2+S_y^2$ and let $\mathcal E=\Delta_\perp G+J^2$ measure the local mismatch of curvature and matter. Keep this mismatch arbitrary until the end of the test.

**Checks 139, 151**  The only possibly nonzero spatial connection components up to symmetry in the lower indices are

$$
\Gamma^a_{zz}=-G_a/2,\qquad \Gamma^z_{az}=S_a,\qquad \Gamma^z_{zz}=-P .
$$

The spatial Ricci entries and trace are

$$
R_{ab}=-G_{ab}/(2G)+S_a S_b,\qquad R_{az}=0,\qquad
 R_{zz}=GR/2,\qquad R=-\Delta_\perp G/G+2S^2 .
$$

In $R_{zz}$ the two derivatives of $\Gamma^z_{zz}$ cancel, as do its two squared terms. In $R_{az}$ the derivatives of $S_a$ cancel and the two products involving $P$ have opposite signs.

**Deduction / Checks 135, 139**  The transverse diagonal momenta contribute $2P^2$ and trace subtraction contributes $-2P^2$. The off-diagonal entries give $B=2GS^2$ after this cancellation. The two scalar contributions together give $J^2/\sqrt G$. Thus

$$
C=\frac{2GS^2+J^2-GR}{\sqrt G}=\frac{\mathcal E}{\sqrt G}.
$$

**Deduction / Checks 138, 139, 151**  For the longitudinal divergence use $\sum_a(\partial_a S_a+2S_a^2)=\Delta_\perp G/(2G)$. For the transverse divergence use $S_a=\partial_a(\log G)/2$. Hence

$$
D_z=-\Delta_\perp G-J^2=-\mathcal E,\qquad
 D_a=-2(\partial_a P-\partial_u S_a)=0 .
$$

Since the wave has $\mathcal E=0$ identically, all four constraints hold at every time as operator identities. No selection of initial quantum states or cancellation between expectation values is required.

## 14  The six momentum equations

### For Advanced Placement students

**Deduction / Checks 140, 146**  The hardest test is the entry along the direction of travel. Its momentum is zero. Every force that would change it must therefore be balanced. The full calculation gives exactly half the source mismatch divided by the square of the metric entry. A wrong source is detectable.

### For first-year graduate students

**Check 140**  For $ab$ the curvature, kinetic and transverse lapse terms from section 6, respectively, are

$$
\begin{aligned}
 &G_{ab}/(2G)-S_aS_b+\delta_{ab}(-\Delta_\perp G/(2G)+S^2),\\
 &\delta_{ab}S^2-2S_aS_b,\\
 &-G_{ab}/(2G)+3S_aS_b+\delta_{ab}(\Delta_\perp G/(2G)-2S^2).
\end{aligned}
$$

They sum to zero, and the two scalar terms cancel. Here $\partial_a N=-NS_a$, and the transverse part of $\sqrt G\Delta N$ is $\sum_a\partial_a(\sqrt G\partial_a N)$.

**Deduction / Checks 140, 151**  The longitudinal lapse contribution combines with shift transport as

$$
\delta_{ab}\partial_z(\beta P-N\partial_z N)
  =-\delta_{ab}\partial_z P=\delta_{ab}P' .
$$

Indeed $N\partial_z N=P/G$ in the one-form rule. Evaluate the flux first, then take the derivative. This avoids any factorization of its second derivative.

**Checks 140, 151**  For $az$ the curvature and matter entries vanish. The two kinetic products cancel. The lapse and shift give

$$
\frac{\partial_aP-2S_aP}{G}
  -\beta\partial_a P+\frac{2S_aP}{G}
   =\partial_aP=S_a' .
$$

Here $\partial_aP$ inside the rule is the transverse derivative of $dG/(2G)$.

**Deduction / Checks 139, 140, 151**  For $zz$ the curvature term vanishes since $R_{zz}=GR/2$. The longitudinal Hessian cancels against its own trace contribution. In order, the kinetic, lapse, shift and matter terms give

$$
-\frac{S^2}{G}
 +\underbrace{\frac{\Delta_\perp G}{2G^2}-\frac{3S^2}{G}}_{-N\Delta_\perp N}
 +\frac{4S^2}{G}+\frac{J^2}{2G^2}
 =\frac{\mathcal E}{2G^2}.
$$

For the wave this equals $0=\dot\Pi^{zz}$. The three transverse, two mixed and one longitudinal entries now all agree with differentiation of the reconstructed momentum.

## 15  A deliberate error in the gravitational source

### For Advanced Placement students

**Deduction / Checks 138, 139, 140, 146**  A test that always reported zero would tell us little. Change the curvature by a small known amount and leave the matter alone. Two constraints and one momentum equation now fail. Their errors grow in fixed proportions, with one going in the opposite direction.

### For first-year graduate students

**Definition**  Replace $G$ by $G_\epsilon=G+\epsilon\rho^2$ with $\epsilon\ge0$. Reconstruct the lapse, shift and momenta from this perturbed metric. Write $\mathcal P^{ij}$ for the momentum residual defined in section 6 at these new data.

**Checks 138, 139, 140, 146**  The extra term keeps $G_\epsilon\ge1$ in the cylinder. Since $\Delta_\perp(\epsilon\rho^2)=4\epsilon$, the defect becomes $4\epsilon$. The three scaled errors are

$$
\sqrt{G_\epsilon}\,C=4\epsilon,\qquad
 D_z=-4\epsilon,\qquad G_\epsilon^2\,\mathcal P^{zz}=2\epsilon .
$$

The two transverse constraints still hold. In spacetime the change in ${}^4R_{uu}$ is $-2\epsilon$. Thus the error also appears directly in the spacetime field equation.

![flow source](figures/flow-source.png)

**Response to an incorrect source. Checks 138–140 and 146.** All three curves pass through zero only at the correct source. Multiplication by the indicated powers of the metric removes spatial factors. The scales are those of the dimensionless wave coordinates.

## 16  A curvature measurement that distinguishes order

### For Advanced Placement students

**Deduction / Checks 149, 150**  Return to the two preparations of energy 3. A detector that couples to the squared matter current can see interference between insertions at opposite ends of a list. The curvature sourced by that current carries the same information. The following calculation compares the two means in the same coordinate frame.

### For first-year graduate students

**Definition**  Prepare $U,V$ of section 4 in the scalar factor with $l=1,r=2$. Leave the gravitational modes in their vacua. For either unit vector $\psi$, set $g_n=\|C_n^\dagger\psi\|^2-1,\ d_n=\|C_n\psi\|^2$. Compare ${}^4R_{uu}=J^2/2$ in this frame, with $u=t-z$ fixed by the mode convention.

**Deduction / Checks 143, 148, 150**  In $J\psi$ all terms of different final energy $3+n$ or $3-n$ are orthogonal. Consequently

$$
\langle{}^4R_{uu}\rangle_\psi-\langle{}^4R_{uu}\rangle_\Omega
   =\tfrac12\sum_{n\ge1}n^2 4^{-n}(g_n+d_n),\qquad
 \langle{}^4R_{uu}\rangle_\Omega=10/27.
$$

For $n>2$ neither end can be removed, and the four inserted words are distinct, so $d_n=g_n=0$. Both remaining weights $n^2 4^{-n}$ equal $1/4$.

**Checks 148, 149, 150**  For example the two amplitudes reaching $121$ in $C_1^\dagger U$ have numerators $2i,3i$ over $\sqrt{50}$. Their interference contributes $12/50$. For $C_2^\dagger U$ the common word is $212$ with numerators $2,-6$ over $\sqrt{65}$. The corresponding cross terms reverse sign in $V$. Removal reaches the two one-letter channels. In full,

$$
\begin{array}{crrrrc}
 &g_1&g_2&d_1&d_2&\text{excess curvature}\\
 U&6/25&-24/65&1&9/25&2/13\\
 V&-6/25&24/65&9/25&1&121/650
\end{array}
$$

Thus $\langle{}^4R_{uu}\rangle_V-\langle{}^4R_{uu}\rangle_U=21/650$.

**Deduction / Checks 138, 149, 150**  The number is a component difference for a fixed normalization of the null coordinate. A rescaling of that coordinate changes the component. The vacuum contribution is retained in Einstein's equation and cancels from the difference. The diagnostic depends on the chosen field weights and on the creation law.

## 17  A continuum of positive energies

### For Advanced Placement students

**Deduction / Checks 148, 152**  The integer labels were convenient for an experiment involving just two frequencies. A wave packet can also use a whole interval of frequencies. The order rule still compares the arriving energy with the sum already present. The interval may be centered at any positive energy.

### For first-year graduate students

**Assumption**  Replace the one-species space by $\bigoplus_{m\ge0}L^2((0,\infty)^m,d^mk)$, with a one-dimensional vacuum. On the $m$-particle sector let $H$ multiply by $E=\sum_i k_i$. Write $\mathbf k=(k_1,\ldots,k_{m+1})$, and let the subscript ${\rm L}$ or ${\rm R}$ delete the first or last coordinate as before. Put $E_{\rm L},E_{\rm R}$ equal to the energies of the shortened lists. For a square-integrable packet $f$, define

$$
\begin{aligned}
 (C^\dagger(f)\psi_m)(\mathbf k)
 &= \frac{k_1 f(k_1)\psi_m(\mathbf k_{\rm L})}{\sqrt{k_1^2+E_{\rm L}^2}}\\
 &\quad+\frac{iE_{\rm R} f(k_{m+1})\psi_m(\mathbf k_{\rm R})}
             {\sqrt{k_{m+1}^2+E_{\rm R}^2}} .
\end{aligned}
$$

Take $C(f)$ to be its adjoint. Use the same three independent copies.

**Deduction / Checks 148, 152**  Each summand has norm at most $\|f\|_2\|\psi_m\|_2$ by integrating the added coordinate. Thus the creator norm is at most $2\|f\|_2$. Conjugation by $e^{itH}$ replaces $f(k)$ by $e^{itk}f(k)$. On the one-particle sector alone the spectrum covers $[0,\infty)$. Any open interval of positive energy supports a nonzero packet.

**Deduction / Checks 137, 138, 139, 140, 148, 151, 152**  Take $f_u(k)=e^{iku}h(k)$ with $h(k)=e^{-k}$, or any everywhere nonzero profile with $k^j h\in L^2$ for all nonnegative integers $j$. Use $Y=C^\dagger(f_u)+C(f_u)$. The norm estimate gives all derivatives by differentiating $f_u$ in $L^2$. The three fields retain smoothness, translation and interspecies commutation, the only field properties used in sections 10–14. Hence the same spacetime and ADM identities hold on this continuum. Section 16 used integer modes. For continuous packets use the following comparison.

## 18  Reversing two continuous wave packets

### For Advanced Placement students

**Deduction / Checks 148, 149, 152**  Choose one packet in a low band of frequencies and one in a disjoint higher band. Swapping their order leaves every energy measurement with the same probabilities. A measurement sensitive to the relative phase of the two possible lists still distinguishes them. Scaling both bands up by the same factor keeps the distinction.

### For first-year graduate students

**Definition**  Let $f,g$ be normalized packets of disjoint support in $(0,\infty)$. Prepare $U_f=C^\dagger(f)C^\dagger(g)\Omega$ and $V_f=C^\dagger(g)C^\dagger(f)\Omega$. At $p$ in the first band and $q$ in the second, collect the amplitudes at $(p,q)$ and $(q,p)$, in that order.

**Deduction / Checks 148, 149, 152**  The two columns are

$$
\frac{f(p)g(q)}{\sqrt{p^2+q^2}}
       \begin{pmatrix}p&i p\\ i q&q\end{pmatrix}.
$$

Both columns have squared length $|f(p)g(q)|^2$. The energy on either output is $p+q$. Integration gives unit norms and identical distributions for every function of energy. Their inner product is

$$
\langle U_f,V_f\rangle
  = i\int_0^\infty\!\int_0^\infty
       |f(p)g(q)|^2\,\frac{p^2-q^2}{p^2+q^2}\,dp\,dq .
$$

Its modulus is strictly less than one. The integrand ratio has modulus less than one everywhere on the positive quadrant. On shrinking bands about $a,2a$, for any $a>0$, it converges uniformly to $-3/5$. Hence the squared overlap tends to $9/25$.

### Changing the energy scale

**Deduction / Checks 148, 152**  For $b>0$, let $D_b\psi_m(\mathbf k)=b^{-m/2}\psi_m(\mathbf k/b)$. The Jacobian $b^m$ gives unitarity, and $D_b^\dagger H D_b=bH$. Each insertion weight is homogeneous of degree zero. Thus $D_b C^\dagger(f)D_b^\dagger=C^\dagger(D_b f)$ and both overlaps and energy ratios are preserved.

**Deduction / Checks 148, 152**  This scaling of preparations need not preserve the field profile. A square-integrable $h$ fixed by the dilation $D_2$ would have equal squared norm on each $[2^j,2^{j+1})$ for all integers $j$. Finiteness then forces $h=0$. A nonzero fixed profile makes a scale choice. The insertion symmetry alone cannot establish boost invariance of the fields.

## 19  What carries over to general initial data?

### For Advanced Placement students

**Deduction / Checks 123, 135, 144**  As long as a smooth classical solution exists, keep both the geometry and its reconstructed momentum as the starting data. Advance all entries together. The four constraint errors then obey a system in which zero initial error remains zero. The calculation is independent of the size of the initial momentum.

### For first-year graduate students

**Assumption**  For this section take smooth classical Einstein–scalar data on a compact space without boundary, satisfying section 5. Assume a smooth development on a time interval, in a regular slicing with $N>0$. This is a conditional transport result. A proof of global existence for arbitrary initial data is **NOT COMPUTED**.

**Deduction / Checks 123, 135**  Use section 6 and extend off the constraint surface by prescribing $\nu=N/\sqrt q$ of density weight minus one and varying $N=\nu\sqrt q$. The only extra momentum term is $-Nq^{ij}C/2$ from variation of $N$. It disappears on the constraint surface. The classical constraint equations for the errors are

$$
\begin{aligned}
 \dot C&=\mathcal L_X C+\partial_i(Nq^{ij}D_j)+q^{ij}D_j\partial_iN
             +N\Pi C/(2\sqrt q),\\
 \dot D_i&=\mathcal L_X D_i+C\partial_iN+\sqrt q\,\partial_i(\nu C).
\end{aligned}
$$

Here $\mathcal L_X C=\partial_j(X^j C)$ and $\mathcal L_X D_i=\partial_j(X^jD_i)+D_j\partial_i X^j$. The last terms follow by contracting the extra momentum term with $\partial C/\partial\Pi^{ij}$ and applying the momentum divergence to it.

**Deduction / Check 123**  To obtain the fixed-lapse terms, smear $C,D_i$ with a test lapse and vector and use the classical ADM brackets. Two lapse smearings $f,N$ give the shift $q^{ij}(f\partial_jN-N\partial_j f)$. A shift acts by spatial Lie derivative. Integrate the test derivatives by parts. The principal matrix at a covector $\xi$, apart from scalar shift transport, is

$$
N\begin{pmatrix}0&(q^{-1}\xi)^T\\ \xi&0\end{pmatrix}.
$$

Left multiplication by $\operatorname{diag}(1,q^{-1})$ makes it symmetric. With fixed positive reference density $\sigma$, the integral $I=\int(C^2+q^{ij}D_iD_j)/\sigma$ satisfies $|\dot I|\le cI$ on each compact smooth time interval. Integration by parts moves the paired top derivatives onto bounded coefficients. Thus $I=0$ persists. This argument uses classical brackets only.

## 20  A positive clock for complete histories

### For Advanced Placement students

**Deduction / Checks 136, 145, 152**  A second construction can display an already known history at a quantum clock reading. One must evaluate a product of quantities at the same instant before restricting the clock to positive frequencies. Restricting each factor on its own can give a different answer. This method needs the history as input.

### For first-year graduate students

**Deduction / Checks 145, 152**  Use the nonvacuum continuum sectors of one species. For length $m\ge1$ set $k_i=E\xi_i,\ \sum_i\xi_i=1$. The volume factor is $E^{m-1}$ by extracting $E$ from each of the $m-1$ fraction columns and adding the rows into the last row. Absorb $E^{(m-1)/2}$ into the packet. In the total energy variable take the Fourier transform with kernel $e^{iEs}/\sqrt{2\pi}$. The resulting space is the positive-frequency subspace in clock coordinate $s$ with the fractions as spectator labels. There $H=-i\partial_s$.

**Assumption**  Choose any one smooth history from section 19 on an open interval of coordinate time $\tau$. Work with a finite list of symbols $f$ including the data, spatial derivatives and complete equation terms in that time. Use fixed units and norms on the compact slices. Take $ds/d\tau$ smooth and larger than one plus the sum of $\sup|\partial_\tau f|$ and the reciprocal distances to finite endpoints.

**Deduction / Checks 135, 145**  A smooth upper bound exists by a locally finite partition of unity on the interval. Then $s$ covers the real line and the listed symbols grow at most linearly in $s$. Multiply lapse and shift by $d\tau/ds$. Each term of the evolution equations scales by this common slice constant. In the velocity definitions the same factor cancels from numerator and denominator, preserving $K_{ij},p$. Evaluate these quotients before compression.

**Deduction / Checks 136, 145, 152**  With positive-frequency projection $P_+$ and multiplication $M_f$, set $T_f=P_+ M_f P_+$. Use smooth energy packets of compact support away from zero as test vectors. Their transforms decay rapidly. As forms, $i[H,T_f]=T_{\partial_s f}$ for the data by integration by parts. Full classical identities give equal compressed forms by linearity. However $S=T_{\exp(is)}$ shifts energy up by one, so $SS^\dagger$ projects onto $E\ge1$, whereas $T_1=I$. This prescription for complete expressions supplies no autonomous quantum source for a general spacetime.

## 21  What the proposal changes and what it costs

### For Advanced Placement students

**Deduction / Checks 138, 142, 148, 149, 150, 151**  The incoming quantum can join a list in two ways. Reversing the arrival order changes the relative phase between the two lists. It changes the mean value of the Ricci component even at fixed energy. This gives a way to distinguish the proposal from ordinary bosonic addition. Einstein's equation relates the squared matter current to curvature.

### For first-year graduate students

### What is preserved

**Deduction / Checks 135, 137, 138, 139, 140, 142, 148, 149, 151, 152**  The additive energy on the ordered tensor space is retained. The state space, exchange properties, creation and removal law and evaluation of products involving velocities change relative to standard bosonic quantization. The wave model evolves by a positive Hamiltonian and solves the Einstein–scalar field equations using ordinary operator composition in spacetime. Its ADM description uses the explicit prescription of section 11. The equality holds simultaneously for all generator energies in the continuum version and for all real times on the stated domain.

### Where relativity is restricted

**Deduction / Checks 138, 143, 147, 148**  Take the integer-mode model. It violates ordinary four-dimensional spacelike commutativity in the flat reference coordinates. Choose two points with identical $z$, a fixed nonzero transverse separation and a sufficiently small time difference. They are spacelike in the flat reference metric. The bounded $F$ in the cylinder also makes the transverse term dominate the straight displacement locally. The vacuum commutator of $A$ has nonzero derivative at zero time separation and is independent of transverse separation. The same test applies to the difference of transverse tidal entries. The model cannot represent an ordinary local four-dimensional field theory.

**Assumption**  The wave construction assumes a preferred null direction and a frequency profile that suppresses high momenta. It allows no independent counterpropagating modes. There is no derivation here of a Lorentz-invariant vacuum, a generator of arbitrary changes of slicing, or a Hamiltonian for scattering on generic geometries. These questions and recovery of observed particle statistics are **NOT COMPUTED**. Unbounded energy support alone does not settle them.

### Meaning of the result

**Deduction / Checks 123, 136, 138, 144, 145, 148, 149, 150, 152**  The expanding cell repairs a classical mismatch. The clock construction transports classical identities. Only the wave construction supplies an explicit modified matter and gravitational field algebra with the predicted curvature response. None of these results proves a universal unification.

## 22  Verification record

### For Advanced Placement students

**Source**  The numbers count exact integer comparisons in one run. Finite tests can reveal mistakes. The arguments for continuous energies and infinitely many particles are the derivations in the text.

| Check | Subject | Comparisons per run |
|---|---|---|
| 135 | Trace, shear and scalar momentum | 8748 |
| 136 | Double commutator and clock projection | 473 |
| 137 | Null metric and inverse | 440 |
| 138 | Transverse curvature and scalar wave | 5292 |
| 139 | Data, velocities and four constraints | 1836 |
| 140 | All spatial momentum components | 972 |
| 141 | Symmetric ordering in a polynomial model | 2688 |
| 142 | Ordinary oscillator controls | 2860 |
| 143 | Frequency sums and bosonic controls | 76 |
| 144 | Anisotropic scalar solution | 3459 |
| 145 | Clock translation and time rescaling | 2500 |
| 146 | Perturbed source | 840 |
| 147 | Expansion and tidal components | 78 |
| 148 | Insertion, adjoint and cyclic span | 1132 |
| 149 | Order reversal and overlap | 152 |
| 150 | Matter current and curvature | 27 |
| 151 | Transition derivatives and endpoint error | 329 |
| 152 | Packets, energy scaling and fractions | 584 |

### For first-year graduate students

**Source**  Rust, C, C++, Python, Ruby and Wolfram Language each completed **32,486** new comparisons and **295,762** in total. Each implementation evaluates the same integer instructions. Additional Wolfram calculations differentiate the metric and construct matrices on spaces of fixed energy. The local calculation snapshot is

`597a3a92d2d02d6682543d18ddd980cb097d0e31`.

**Source**  Checks 123 and 124 cover the earlier propagation and trace conventions used here. Checks 141–143 include ordinary bosonic comparisons. The frequency sums use only the vacuum and one-letter sector. The new insertion and interference calculations use checks 148–150. Check 151 tests finite powers and the Fourier factor. Check 152 uses equal fractions in integer tests and independent fractions in the symbolic determinant. Norm limits and propagation estimates are analytic deductions. No time-stepping integrator was used.

## 23  Provenance, notation and reproduction

### For Advanced Placement students

**Source**  I developed the two-ended insertion proposal and worked out the consequences here without web or literature searches. I took the classical equations, Hilbert space probability rule, spectral calculus and Fourier transform as inputs. The magnitude ratio, orientation, mode profiles and ordered treatment of velocities are choices. Historical novelty and experimental validity are unverified.

### For first-year graduate students

### Notation in this study

**Definition**  Section numbers refer to the local sequence beginning with the creation-order question. $G_N$ is Newton's constant, $G$ the longitudinal metric entry. $q$ in scalar factors is the spatial determinant. In matrix expressions $q^{-1}$ is the inverse metric. $B$ is the kinetic contraction and $B_\times$ the cross polarization. $C$ is the scalar constraint and $C_n$ removes a mode. $P_+$ is a transverse polynomial in the wave calculation and a spectral projection only in the clock calculation. The time $T$ and scale $s$ of the expanding cell are separate from the clock coordinate $s$. The word energy generates translations. No conserved total gravitational energy for the infinite plane wave is assumed.

### Reproduction on the configured Mac

**Source**  Run the first two lines from the project root for the six implementations. The remaining commands reproduce the Rust calculation separately. Its verification function takes the path of the arithmetic instruction stream.

**Run**  `source my-venv/bin/activate`

**Run**  `DIRECT_WOLFRAM_KERNEL=1 make verify`

**Run**  `python checks/program.py /tmp/context-instructions`

**Run**  `cd checks/rust`

**Run**  `/Users/nsh/.cargo/bin/cargo build --offline`

**Run**  `/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions`

**Run**  `cd ../..`

### Correction and review record

**Source**  I expanded the polynomial integrand before symbolic evaluation. Review distinguished endpoint averaging from midpoint sampling, clarified the scaled Jacobian column and separated symmetric ordering from self-adjointness. I reran the checks and added rotation and packet tests. Review also led me to specify a rank-one filter, diagonal shear data and which equations are assumed. Match assignments and replies in the activity record for /root/flow_terms on terminology and /root/flow_audit and /root/flow_master on text and evidence.
