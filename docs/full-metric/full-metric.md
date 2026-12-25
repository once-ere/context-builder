# A local quantum metric and its limits

## 01  Can all ten metric components commute at spacelike separation?

### For Advanced Placement students

**Deduction / Checks 263, 264, 265, 266, 267, 268, 269**  **Yes, as a model of quantum measurements.** I construct a four-dimensional metric that fluctuates in a ball outside a neutral mass. Inside the ball all ten independent entries can change. Outside it the metric has its usual Schwarzschild values. The mass measured at infinity stays exactly $m$.

**Deduction / Checks 264, 267, 268, 269**  A shared quantum oscillator is used twice, with a time delay. The delay is long enough for light to cross the ball. All metric entries and all inverse entries commute at spacelike separation. A later reading at the same place can fail to commute with an earlier one.

### For first-year graduate students

### What this construction decides

**Deduction / Checks 265, 266, 268, 269, 270, 273, 275, 276**  The model supplies a nonlinear operator metric with a uniform inverse bound and quantitative stability of its readings. It fails two physical tests. The time generator has no lower bound. A configuration in the support of its local field distribution violates the vacuum Hamiltonian constraint, with negative required energy density. Thus this construction fails as a quantization of Einstein gravity.

**Deduction / Checks 263, 268, 270, 271, 272**  I give two conditional obstructions. The first concerns a local observable evolved by a Hamiltonian obtained entirely from the metric at spatial infinity. The second concerns continuous point observables with finite vacuum excitation energy and a positive generator. They require different hypotheses.

**Assumption**  General nonlinear stability of the Einstein initial value problem, a quantum algebra implementing all four constraints, and complete unification at all energies are **NOT COMPUTED**. The construction uses a preferred time and a prescribed spatial region. No claim of historical priority is made.

## 02  A fixed mass in four dimensions

### For Advanced Placement students

**Deduction / Checks 263, 267**  Use a distant observer's clock and a spherical radius determined by area in the reference geometry. The quantum changes will be confined to a ball well outside the Schwarzschild radius. At very large distances the geometry is unchanged.

### For first-year graduate students

**Assumption**  Set the speed of light and reduced Planck constant to one. Use Newton constant $G>0$, constant mass $m>0$, mass length $M=Gm$, zero electric charge and zero cosmological constant. Work on the open exterior $r>2M$ with static time $t$, spatial coordinates $x=(x^1,x^2,x^3)$, radius $r=|x|$, and $n=x/r$. Set $F=1-2M/r$.

**Definition**  Use the coframe, a basis of one-forms,

$$
e^0=\sqrt F\,dt,\qquad e^i=dx^i+(F^{-1/2}-1)n^i\,dr,\quad
 \eta={\rm diag}(-1,1,1,1).
$$

The reference metric is $\bar g=\eta_{ab}e^a\otimes e^b$, summed over frame labels $0,\ldots,3$. Spatial labels run from one to three.

**Check 263**  Since $nn^{\mathsf T}$ is a projection, the spatial metric is $\bar h_{ij}=\delta_{ij}+A n_i n_j$, with $A=2M/(r-2M)$. This gives the vacuum Schwarzschild metric with radial coefficient $F^{-1}$. Its Ricci tensor is zero. Using $\partial_j n_i=(\delta_{ij}-n_i n_j)/r$ gives

$$
n^i(\partial_j\bar h_{ij}-\partial_i\bar h_{jj})=2A/r .
$$

**Deduction / Checks 263, 265**  The Arnowitt–Deser–Misner (ADM) mass is the limit of the integral of this expression over a coordinate sphere divided by $16\pi G$. It is $\lim_{r\to\infty}r A/(2G)=m$. Every metric below agrees identically on all sufficiently distant spheres, including spatial derivatives. Its asymptotic mass is $mI$, with $I$ the identity. No radial mass function or clock energy subtraction is used.

## 03  Where the quantum metric can fluctuate

### For Advanced Placement students

**Deduction / Checks 263, 267, 274**  The ball has radius $M$ and its center is $10M$ from the origin. To control signals I need an upper bound on how long it takes to connect any two points in the ball. One explicit route is enough.

### For first-year graduate students

**Definition**  Let $x_0=(10M,0,0)$, $B=\{x:|x-x_0|<M\}$, and

$$
w(x)=(1-|x-x_0|^2/M^2)_+^6,\qquad v_+=\max(v,0).
$$

Use a dimensionless amplitude $0<\epsilon\le1/4$.

**Deduction / Checks 263, 267, 274**  The cutoff $w$ is $C^5$ across the edge. Along the straight spatial segment between two points of the ball, $r\ge9M$ by convexity, so $F\ge7/9$. The reference optical length, the travel time of a null path following this segment, satisfies

$$
dt_{\rm null}^2=F^{-2}dr^2+F^{-1}(|dx|^2-dr^2)
 \le F^{-2}|dx|^2 .
$$

The segment has length at most $2M$. Its optical length is at most $18M/7$. Any longer time permits a timelike connection. No assertion about a shortest geodesic is needed.

![cell domain](../figures/cell-domain.png)

**Location in a spatial slice.** Coordinates are in units of $M$. The ball lies between radii $9M$ and $11M$. The shaded disk of radius $2M$ is excluded. Checks 263 and 267.

## 04  A delayed creation rule

### For Advanced Placement students

**Deduction / Checks 264, 268, 269**  An oscillator has two quantities that need not commute, like position and momentum. The rule uses one in a short time window and the other five time units later. Here one time unit is $M$. A window has width $M$.

### For first-year graduate students

**Assumption**  Use bosonic Fock space over ${\cal L}=L^2(\mathbb R,du;\mathbb C^{10})$ with inner product linear in the second slot. The coordinate $u$ labels oscillators. Let $a^\dagger(v),a(v)$ be standard creation and annihilation, with $[a(v),a^\dagger(z)]=\langle v,z\rangle I$. Use the self-adjoint fields $Q(v)=a^\dagger(v)+a(v)$ and their Weyl unitaries $e^{iQ(v)}$.

**Definition**  For a real profile $f$ supported in $[-M/2,M/2]$, let $f_t(u)=f(u-t)$. Put $D=5M$. Associate the following creation and field operators to the profile,

$$
b_t^\dagger(f)=a^\dagger(f_t+i f_{t-D}),\qquad
 X_f(t)=b_t^\dagger(f)+b_t(f)=Q(f_t+i f_{t-D}),
$$

where $b_t$ is the adjoint. The physical fields use ten profiles $f_A$, one for each unordered frame pair $A=(a,b)$, $a\le b$.

**Deduction / Checks 264, 268, 270**  This changes the assignment of profiles to creation operators. The underlying Fock representation is standard. In particular $[b_t(f),b_s^\dagger(h)]=\langle f_t+i f_{t-D},h_s+i h_{s-D}\rangle I$. The two imaginary cross terms have opposite signs. Thus

$$
[X_f(t),X_h(s)]=2i\big(\langle f_t,h_{s-D}\rangle-
                       \langle f_{t-D},h_s\rangle\big)I .
$$

Use finite particle vectors for the ladder identities and the Weyl relations for bounded functions. The choice of delay is a postulate, without an Einstein derivation.

## 05  All ten entries of the Lorentzian metric

### For Advanced Placement students

**Deduction / Checks 265, 266, 268**  A symmetric four-by-four array has four diagonal and six other independent entries. I let each fluctuate, including the time and space cross terms. The sine keeps every change within a known range. The inverse is formed from the entire matrix.

### For first-year graduate students

**Definition**  Let $S_{ab}(t)=\sin X_{f_{(a,b)}}(t)$ for $a\le b$ and set $S_{ba}=S_{ab}$. Write $I_4$ for the four-dimensional Euclidean identity, and suppress tensoring numerical coefficients with $I$. Set

$$
B_t=I_4+S(t)/8,\qquad L(t,x)=\eta-\epsilon w(x)B_t,\qquad
 \widehat g_{\mu\nu}=e^a{}_\mu e^b{}_\nu L_{ab}.
$$

Here $\mu,\nu$ name coordinate components. The inverse uses the dual frame and the ordinary matrix inverse of $L$ in the joint spectral representation at one event.

**Deduction / Checks 264, 265, 266, 268**  At equal time the real and imaginary windows are disjoint. All fields at that time have commuting spectral measures, so the following estimates apply to each real symmetric matrix in the joint representation. Since every entry has modulus at most one, $\|S\|\le\|S\|_{\rm F}\le4$, where the Frobenius norm is the square root of the summed squares of entries. Therefore

$$
\tfrac12 I_4\le B_t\le\tfrac32 I_4,\qquad
 \|L-\eta\|\le3/8,\quad \|L\|\le11/8,\quad \|L^{-1}\|\le8/5 .
$$

Indeed $\|Lv\|\ge(1-3/8)\|v\|$. The straight deformation from $\eta$ never becomes singular, so exactly one eigenvalue stays negative.

**Deduction / Checks 265, 266, 267**  For every frame vector $v$, $v^{\mathsf T}L v\le v^{\mathsf T}\eta v$. The perturbation can only widen the reference cones. Spatial slices stay spacelike because the spatial block is at least $5I_3/8$. The norm bounds are frame bounds. The static coordinate basis becomes singular at the horizon.

## 06  Spacelike commutativity of the full matrix

### For Advanced Placement students

**Deduction / Checks 264, 266, 267, 268**  A light signal can cross the active ball in less than three time units. The earliest possible failure of commutation needs more than four. Elsewhere the metric is fixed. This comparison applies to every component of the metric and its inverse.

### For first-year graduate students

**Assumption**  Use spacelike separation in the reference exterior. Also consider any continuous classical metric obtained by selecting an allowed matrix at each event, with future direction given by increasing $t$. This is a comparison of cones. It assumes no joint probability measure for the entire quantum history.

**Deduction / Checks 264, 267, 268**  Two profiles can have a nonzero inner product only if the centers of their windows differ by less than $M$. Consequently a nonzero field commutator requires

$$
\big|\,|s-t|-5M\,\big|<M .
$$

If both events lie in the ball and are spacelike in the reference exterior then $|s-t|\le18M/7<4M$. The commutator vanishes for every pair of profiles. The same separation bound is necessary for spacelike separation under any of the allowed classical cone choices since a reference timelike curve stays timelike.

**Deduction / Checks 265, 266, 268**  For every pair of events $P,P'$ so separated inside the ball, the Weyl unitaries of all ten fields at $P$ commute with all those at $P'$ at every real scaling. Hence their bounded spectral functions commute across the two events. Each entry of $L^{-1}$ is a bounded function of the ten readings at its own event. The coframe is numerical. If either event lies outside the ball, one matrix is numerical from the outset. Thus

$$
\boxed{[\,U(P),V(P')\,]=0,\qquad
  U,V\ \text{any entries of }\widehat g\ \text{or }\widehat g^{-1}.}
$$

This is a pointwise operator statement in the exterior. It covers the absolute radial entry, lapse and shift as functions of the local matrix. No subtraction between two radii is needed.

**Assumption**  A definition of spacelike separation intrinsic to an arbitrary quantum geometry with no reference causal structure is **NOT COMPUTED**.

## 07  A genuinely quantum timelike test

### For Advanced Placement students

**Deduction / Checks 264, 268, 269**  To check that the whole construction has not become a set of classical random numbers, take two readings at the center five time units apart. Their order changes a vacuum expectation.

### For first-year graduate students

**Definition**  Take independent channel vectors $v_A$, the ten real coordinate unit vectors, and $f_A(u)=c(1-4u^2/M^2)_+^6 v_A$, where $c>0$ gives unit norm. The wave vacuum is $\Omega$.

**Deduction / Checks 264, 265, 269, 274**  For any channel let $X=X_{f_A}(0), Y=X_{f_A}(D)$. Their field vectors have squared norm two and inner product $i$. Hence $[X,Y]=2iI$. At one time all ten fields $X_{f_A}$ have independent centered Gaussian vacuum distributions of variance two, by the characteristic function $\langle e^{iQ(z)}\rangle_\Omega=e^{-\|z\|^2/2}$. This gives all ten matrix directions wherever $w>0$.

**Checks 264, 265, 269**  For $\sigma,\tau=\pm1$ the Weyl product yields $\langle e^{i\sigma X}e^{i\tau Y}\rangle_\Omega=e^{-2-i\sigma\tau}$. Reversing order reverses the phase. Expanding both sines gives

$$
\langle[\sin X,\sin Y]\rangle_\Omega=2i e^{-2}\sin(1),\quad
 \langle[L_{ab}(0,x_0),L_{ab}(D,x_0)]\rangle_\Omega
     =\frac{i\epsilon^2}{32}e^{-2}\sin(1)\ne0 ,
$$

where the last formula uses any fixed frame pair without summation.

![cell delay](../figures/cell-delay.png)

**Positive delays in units of $M$.** The green segment contains every possible spacelike delay inside the ball. The orange interval indicates where a commutator can be nonzero. The dot is the vacuum test. Checks 264, 267–269.

## 08  What generates time evolution?

### For Advanced Placement students

**Deduction / Checks 263, 264, 270, 271**  The distant mass stays fixed while the inner metric changes. The model uses a separate operator to move the clock windows. This operator admits arbitrarily large negative energies, so it has no state of lowest energy.

### For first-year graduate students

**Deduction / Checks 264, 270**  Define $U_t f(u)=f(u-t)$ on the one-particle space. It is unitary with $U_t=e^{itK}$, $K=i\,d/du$ on the Sobolev domain of square integrable functions with square integrable weak derivative. On each particle sector let $H$ be the sum of the copies of $K$, zero on the vacuum. Then $e^{itH}Q(z)e^{-itH}=Q(U_tz)$ since creation inserts the translated vector. This produces the metric time law.

**Deduction / Checks 263, 270, 271**  On generalized plane waves $e^{-iku}$ the operator $K$ acts by $k$ over the entire real line. Normalized packets supported in arbitrarily far positive or negative frequency intervals prove both unboundedness statements. The vacuum is invariant but is not a ground state. The generator differs from the fixed ADM operator $mI$. The model has no upper frequency cutoff, but its evolution lacks a positive energy condition.

![cell energy](../figures/cell-energy.png)

**Three distinct quantities.** Horizontal position is the dimensionless spectral value. The clock generator $MK$ runs over the real line. A positive time generator would require a lower bound. The normalized ADM mass has one value. Checks 263, 270 and 271.

## 09  The boundary Hamiltonian obstruction

### For Advanced Placement students

**Deduction / Checks 263, 268, 270, 271**  Suppose the energy that advances time could be measured entirely by the metric on a very distant sphere. Locality would make that measurement commute with a simultaneous measurement deep inside. If energy generates the motion, the inner measurement would then stop changing.

### For first-year graduate students

**Assumption**  Consider a possibly different asymptotically flat theory. Assume a physical time automorphism $A(t)=e^{itH}A e^{-itH}$ on bounded physical metric observables with fixed compact spatial support at the time of measurement. Assume the Hamiltonian is a limit of boundary operators $B_R(t)$ built from local metric data on distant shells. Require that for vectors in a common dense test space,

$$
\frac{d}{dt}\langle\xi,A(t)\zeta\rangle
   =i\lim_{R\to\infty}\langle\xi,[B_R(t),A(t)]\zeta\rangle .
$$

A sufficient hypothesis is convergence of the two boundary forms with $A(t)\zeta$ and $A(t)^*\xi$ as test vectors, together with the ordinary Heisenberg form identity. Assume distant shells are spacelike to the compact support and the local algebras commute.

**Deduction / Checks 263, 268, 271**  At each time the commutator vanishes for all sufficiently large $R$. Hence the derivative is zero. Every test matrix element is constant by the mean value theorem applied to its real and imaginary parts. Density and boundedness give $A(t)=A(0)$. The argument uses no bound on the spectrum. Moreover, in an exact mass sector preserved by $A$, if $H=mI$ then the two phases in the time law cancel directly.

**Deduction / Checks 263, 269, 270, 271**  The explicit model avoids this conclusion because its clock generator is independent of the asymptotic metric. Keeping its timelike commutator while replacing its generator by the ADM mass is impossible. An observable that changes the mass sector, an operator tied to infinity by a nonlocal coordinate prescription, or an independent clock requires a fresh analysis. Fixing a classical mass parameter alone does not imply $H=mI$.

## 10  A separate test for positive energy

### For Advanced Placement students

**Deduction / Checks 268, 269, 270, 272**  There is a second difficulty even without a distant boundary. For two nearby points, locality forces the commutator to be zero for a short time. If the time derivative varies continuously as the points approach each other, positivity of energy severely restricts the possible quantum fluctuations.

### For first-year graduate students

**Assumption**  Take $H\ge0$ with $H\Omega=0$ and bounded self-adjoint observables $A_x$ at spatial points in an open set. For each $x\ne y$ require $[A_x,A_y(t)]=0$ on an open time interval containing zero. Suppose $A_x\Omega$ belongs to the form domain of $H$ and $x\mapsto H^{1/2}A_x\Omega$ is norm continuous. Here $A_y(t)=e^{itH}A_y e^{-itH}$.

**Deduction / Checks 268, 272**  Put $v_x=A_x\Omega$. The two expectations in the commutator are $\langle v_x,e^{itH}v_y\rangle$ and $\langle v_y,e^{-itH}v_x\rangle$. The spectral theorem permits differentiation at zero in these pairings. Indeed $|(e^{it\lambda}-1)/t|\le\lambda$ for $\lambda\ge0$, and the first absolute cross moment is bounded by the product of the two form norms by Cauchy–Schwarz. Thus at distinct points

$$
0=\left.\partial_t\langle[A_x,A_y(t)]\rangle_\Omega\right|_{t=0}
 =2i\,{\rm Re}\langle H^{1/2}v_x,H^{1/2}v_y\rangle .
$$

Send $y\to x$. Then $\|H^{1/2}v_x\|^2=0$, so $A_x\Omega\in\ker H$. In particular its same-point vacuum commutator vanishes at every time, even for a degenerate ground space.

**Deduction / Checks 269, 270, 272**  The delayed vacuum test is incompatible with these hypotheses. This argument does not show that all observables are scalar. Distributional fields without point values and extended measurements with overlapping supports need not satisfy these assumptions.

## 11  Testing the Einstein initial data

### For Advanced Placement students

**Deduction / Checks 264, 265, 268, 269, 273, 274**  The metric can be measured jointly over a short time interval because all its entries there commute. This lets us test the geometry of a spatial slice using ordinary real numbers. We must test more than its shape. Its time derivative also enters Einstein's constraints.

### For first-year graduate students

**Assumption**  Use the unit future normal $n^\mu_{\perp}$, induced spatial metric $h$, extrinsic curvature $K_{ij}$, trace $K_{\rm tr}$ and scalar curvature ${}^{(3)}R$. For zero cosmological constant the Hamiltonian constraint reads

$$
{\cal C}={}^{(3)}R+K_{\rm tr}^2-K_{ij}K^{ij}
   =16\pi G\,T_{\mu\nu}n^\mu_{\perp} n^\nu_{\perp} .
$$

Here $T$ is the stress tensor. Use this classical expression in the commuting short-time data. No stress tensor is chosen to enforce the answer.

**Deduction / Checks 264, 268, 269, 274**  Use the ten unit profiles. All fields in a time interval of length less than $4M$ commute spectrally. The derivative $\dot X$ is obtained by differentiating both translated profiles in $L^2$. In the joint vacuum distribution the derivative exists in mean square by the field covariance. The same derivative rule for $S=\sin X$ follows by the bounded second derivative of sine and Gaussian fourth moments of increments.

**Deduction / Checks 264, 269, 273, 274**  For each channel the two real Gaussian variables $X,\dot X$ have variances $2,2\|f_A'\|^2>0$ and covariance zero, because $\int f_A\cdot f_A'\,du=0$. Different channels are orthogonal. The twenty numbers have full joint support. In particular the point $X=\dot X=0$ in all channels lies in the support, with every neighborhood of positive probability. At this point $S=\dot S=0$.

**Deduction / Checks 265, 266, 273, 274**  On this slice the shift and its spatial derivatives vanish, $\partial_t h=0$, and the extrinsic curvature is zero. All three vacuum momentum expressions, spatial divergences of $K^j{}_i-\delta^j_i K_{\rm tr}$, are then zero. The spatial metric is $h=(1-\epsilon w)\bar h$. The remaining equation demands zero scalar curvature in vacuum.

## 12  An exact constraint violation

### For Advanced Placement students

**Deduction / Checks 263, 273, 274**  At the center the quantum deformation changes the curvature even when the instantaneous motion is zero. The change has the wrong sign for vacuum or for matter with nonnegative energy density measured by the normal observer.

### For first-year graduate students

**Deduction / Checks 263, 273, 274**  Write $\lambda=1-\epsilon w$. For $h=\lambda\bar h$ in three spatial dimensions, the conformal scalar curvature formula at a stationary point of $\lambda$ is

$$
{}^{(3)}R(h)=\lambda^{-1}{}^{(3)}R(\bar h)-2\lambda^{-2}\bar\Delta\lambda .
$$

Indeed the connection difference is $(\delta^k_i\partial_j\lambda+\delta^k_j\partial_i\lambda-\bar h_{ij}\bar h^{kl}\partial_l\lambda)/(2\lambda)$. At the center only its differentiated terms survive. The reference slice is time symmetric and vacuum, so its scalar curvature is zero.

**Checks 263, 273, 274**  There $\partial_i\partial_j w=-12\delta_{ij}/M^2$, $\bar h^{ij}\delta_{ij}=2+F=14/5$, and the first derivatives of $w$ vanish. Consequently

$$
\boxed{M^2{\cal C}=-\frac{336\epsilon}{5(1-\epsilon)^2},\qquad
  M^2{\cal C}\big|_{\epsilon=1/8}=-\frac{384}{35}.}
$$

A direct three-dimensional curvature calculation and the independently evaluated four-dimensional contraction $2G_{\mu\nu}n^\mu_{\perp}n^\nu_{\perp}$ give the same result. Here $G_{\mu\nu}$ is the Einstein tensor.

**Deduction / Checks 266, 273, 274**  The constraint depends continuously on the twenty numbers since all spatial coefficients are fixed functions and the lapse and spatial metric are nonsingular. Hence a neighborhood of positive vacuum probability has negative residual. A single failed constraint rules out the proposed vacuum dynamics.

![cell residual](../figures/cell-residual.png)

**Failure at the center.** The ordinate is $M^2{\cal C}$ on the zero field and zero velocity data. The dot marks $\epsilon=1/8$. Checks 273 and 274.

## 13  Nonlinear stability within the model

### For Advanced Placement students

**Deduction / Checks 265, 266, 275, 276**  Change the quantum preparation, the shapes of the clock windows or the spatial weights. The differences in the expected metric and inverse entries stay bounded at every time. This tests the model's nonlinear formulas. It does not evolve freely perturbed Einstein data.

### For first-year graduate students

**Definition**  Compare two models with the same $m$, ball and delay, using real profiles $f_A,\tilde f_A$ in the same windows. Allow different scalar spatial amplitudes $p=\epsilon w,\tilde p=\tilde\epsilon\tilde w$ in $[0,1/4]$ vanishing outside $B$. Use the uniform profile distance $d=\max_A\|f_A-\tilde f_A\|_2$. Let $\varrho,\tilde\varrho$ be density matrices and assume $n_*={\rm Tr}(\varrho(N+I))<\infty$ for particle number $N$ when varying profiles. Put $\delta=\|\varrho-\tilde\varrho\|_1$, the trace norm difference.

**Deduction / Checks 264, 265, 275, 276**  At a common time all fields in both models commute spectrally. For the change of a single sine the absolute difference is at most $|Q(z)|$, with $\|z\|\le\sqrt2 d$ by disjoint windows. The ladder estimates on each particle sector give $\|Q(z)\xi\|\le2\|z\|\|(N+I)^{1/2}\xi\|$. Therefore the expected absolute difference is at most $2\sqrt{2n_*}d$, by Cauchy–Schwarz and decomposition of the state. Bound the matrix norm by the sum over sixteen entries. With $\alpha=\sup_x\max(p,\tilde p)$, the expected norm of the change of $L$ is bounded by

$$
B_*=\tfrac32\|p-\tilde p\|_\infty+4\alpha\sqrt{2n_*}\,d .
$$

**Deduction / Checks 265, 266, 275, 276**  Use $L^{-1}-\tilde L^{-1}=L^{-1}(\tilde L-L)\tilde L^{-1}$, then trace duality for the change of state. Writing $\Delta\langle\cdot\rangle$ for the two-model expectation difference, each frame entry obeys

$$
\sup_{t,x}|\Delta\langle L_{ab}\rangle|\le B_*+11\delta/8,\qquad
 \sup_{t,x}|\Delta\langle (L^{-1})_{ab}\rangle|
 \le64B_*/25+8\delta/5 .
$$

For unchanged profiles the term containing $d$ is omitted and no number moment is needed. The constants are independent of the elapsed time.

## 14  What has and has not been proved

### For Advanced Placement students

**Deduction / Checks 263, 265, 266, 268, 269, 273, 275**  Every entry of a quantum metric can obey the light travel test even when measurements at different times depend on their order. That is only one requirement on gravity. In this example Einstein's equation for the curvature of a spatial slice gives a definite failure.

### For first-year graduate students

### Within the construction

**Deduction / Checks 263, 264, 265, 266, 267, 268, 269, 275, 276**  The prescribed map from clock profiles to a metric is local in the commutator sense. It acts on a four-dimensional exterior with the same ADM mass for all states. The uniform estimates concern expected entries and inverse entries in a fixed frame. They allow perturbations of the ten profiles, states and spatial weight within the stated class.

### What must change for Einstein dynamics

**Deduction / Checks 263, 268, 269, 270, 271, 272, 273, 274**  The time translation generator is independent of the boundary mass and unbounded below. With distinct-point spacelike commutativity and energy form continuity, a nonnegative generator with a vacuum ground state excludes the same nonzero vacuum test. Independently, exact local commutativity with the entire boundary generator would freeze the local observables under the stated limit hypothesis. The nonzero Hamiltonian residual supplies a direct check within the model.

**Assumption**  The construction gives a proposed operator assignment. There is no demonstrated equivalence between these ten fluctuating entries and the physical graviton degrees of freedom. General nonlinear stability, evolution through the horizon, exclusion of trapped surfaces and unification at all energies are **NOT COMPUTED**. The obstructions do not exclude every possible quantization.
