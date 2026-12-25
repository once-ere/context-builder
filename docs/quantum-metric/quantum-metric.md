# A quantum metric at fixed mass

## 01  Can the gravitational field itself be quantum?

### For Advanced Placement students

**Deduction / Checks 235, 238, 239, 240, 241, 248**  **Yes, in a restricted model.** One gravitational wave changes the length of a closed spatial direction. I represent that length by a positive operator. The wave and its rate of change do not commute. They act directly on quantum states. No initial measurement chooses a classical spacetime.

**Deduction / Checks 237, 238, 243, 244, 246**  A wave quantum costs energy. A boundary clock gives up exactly that amount when the quantum is created. Keeping the total fixed has a cost of its own. Two field operators can fail to commute even at points too far apart for light to travel between them.

### For first-year graduate students

### Results and scope

**Assumption**  Use four dimensions, signature $(-+++)$, light speed and reduced Planck constant one, Newton constant $G>0$, zero cosmological constant and no electric charge. Impose two commuting spacelike symmetries and a single polarization. Compactify the axial direction with period $\ell$, set $g=G/\ell$, and fix the conical mass $m>0$ with $4gm<1$. The mass length $M=Gm$ satisfies $4M<\ell$. Allow an axial defect. Its auxiliary energy supplies a clock.

**Deduction / Checks 235, 236, 237, 238, 239, 240, 241, 242, 247**  I first reduce the Einstein and scalar equations. I quantize the remaining gravitational amplitude and matter together, using a projected creation rule and an explicit order for products. The reduced equations hold as operator identities. The diagonal metric components and their inverses are bounded at each positive radius. I prove uniform nonlinear stability estimates within that model.

**Deduction / Checks 237, 244, 246**  The mass is constant. It is the boundary charge of a conical end with a compact direction. This changes the boundary conditions from an isolated star with three noncompact spatial directions. The restricted generator is bounded, and a direct spacelike commutator rules out exact locality for these observables.

**Assumption**  Stability for arbitrary four-dimensional perturbations, an unrestricted quantum constraint algebra and unification at all energies are **NOT COMPUTED**. No claim of historical priority is made.

## 02  An exact reduction of the Einstein equations

### For Advanced Placement students

**Deduction / Checks 235, 236**  Imagine a circular tube with its ends identified. The tube has two closed directions. One can stretch as the other shrinks. Their product fixes the area. The changing ratio is a gravitational wave. Additional scalar waves have their own initial data and contribute to the geometry.

### For first-year graduate students

**Definition**  Let $T$ be auxiliary time, $R>0$ the area coordinate, $\theta$ an angle of period $2\pi$ and $z$ a coordinate of period $\ell$. For real functions of $T,R$ take

$$
ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2 .
$$

The orbit area is $2\pi\ell R$. Let $q=(\psi,\chi,\sigma,\rho)$. Only the last three entries are matter. Each is a massless scalar multiplied by $\sqrt{4\pi G}$.

**Assumption**  Use the trace-reversed Einstein equation $\mathrm{Ric}_{ab}=2\sum_{u=\chi,\sigma,\rho}\partial_a u\,\partial_b u$ and the scalar wave equations. The defect at $R=0$ is a boundary condition. We impose the bulk equations at $R>0$.

**Checks 235, 236**  The equations for every component follow from the system

$$
q_{TT}=q_{RR}+R^{-1}q_R,\qquad
 \gamma_R=R(|q_T|^2+|q_R|^2),\qquad \gamma_T=2R\,q_T\cdot q_R .
$$

Indeed the scalar divergence uses $\sqrt{|\det{\bf g}|}\,{\bf g}^{RR}=R$ and its negative in time, where ${\bf g}$ denotes the spacetime metric. The wave equation gives $\gamma_{RR}-\gamma_{TT}=|q_T|^2-|q_R|^2$. Substitution in Ricci cancels the gravitational terms and leaves precisely the three matter dyads. Each wave contributes additively.

**Deduction / Checks 235, 236**  Differentiating $\gamma_R$ in time and $\gamma_T$ in radius gives the same result. Two normal projections of the field equations determine the radial and time derivatives of $\gamma$. The other two momentum projections vanish by symmetry.

## 03  Where the constant mass resides

### For Advanced Placement students

**Deduction / Checks 235, 237, 240**  A very large circle has less circumference than a flat circle at the same proper distance. The missing angle determines one mass for the whole space. The energy used to generate waves adds in a different way. The two quantities are related by an exponential.

### For first-year graduate students

**Assumption**  Take $\psi\to0$, $\gamma\to\gamma_\infty$ at large radius. Use the angle deficit divided by $8\pi g$ as the mass convention. Introduce a boundary degree of freedom with nonnegative auxiliary energy $p$ and impose $\gamma(0)=4gp$. This is a proposed clock and defect model, with no derivation of a material string core.

**Checks 235, 237, 240**  The circumference divided by the large proper radius tends to $2\pi e^{-\gamma_\infty}$. With auxiliary wave energy $H=\int_0^\infty R(|q_T|^2+|q_R|^2)\,dR/(4g)$, integration yields

$$
E=p+H,\qquad \gamma_\infty=4gE,\qquad
 m=\frac{1-e^{-4gE}}{4g},\qquad E=\frac{-\log(1-4gm)}{4g}.
$$

All histories in a sector have the same $E$. Increasing the allowed mass without bound requires changing $\ell$ across the family, for example $\ell=8Gm$. At fixed $\ell$ the mass is bounded.

![metric mass](../figures/metric-mass.png)

**Two energy scales.** The horizontal axis gives total auxiliary energy in units of $1/(4g)$. The vertical coordinate $4gm$ approaches one from below. Each point is a different sector. Checks 237 and 240.

## 04  Which waves are quantized?

### For Advanced Placement students

**Deduction / Checks 235, 236, 240**  Pair the gravitational wave with one scalar wave. Two more scalar waves make a second pair. The members of each pair are the real and imaginary parts of a single complex wave. Keeping one sign of frequency ties the members together. Each mode then contributes its frequency times the squared magnitude of its amplitude to the wave energy.

### For first-year graduate students

**Assumption**  Restrict to positive-frequency complex pairs $F_0=\psi+i\chi$ and $F_1=\sigma+i\rho$. This selects a subspace of classical data. Independent opposite-frequency modes are omitted. Normalize the amplitudes $a_j(k)$, $j=0,1$, by

$$
F_j(T,R)=\sqrt{2g}\int_0^\infty J_0(kR)e^{-ikT}a_j(k)\,dk .
$$

Here $k>0$ is radial wavenumber and $J_\nu$ denotes the Bessel function of the first kind of order $\nu$. Initially use smooth amplitudes supported away from both zero and infinity.

**Checks 236, 240**  The Bessel equation gives the radial wave equation. A time derivative multiplies the kernel by $-ik$. A radial derivative replaces $J_0$ by $-kJ_1$. The finite normalization identity for either $\nu=0,1$ is

$$
\int_0^R rJ_\nu(kr)^2\,dr
 =\frac{R^2}{2}[J_\nu(kR)^2-J_{\nu-1}(kR)J_{\nu+1}(kR)] .
$$

**Assumption**  Use Fourier Plancherel on the plane with the unitary normalization $1/(2\pi)$.

**Deduction / Checks 236, 240**  Angular harmonics of orders zero and one reduce this identity to the isometries $f\mapsto\int k J_\nu(kR) f(k)\,dk$ from $L^2(k\,dk)$ to $L^2(R\,dR)$. Indeed integration over the momentum angle gives $2\pi i^\nu J_\nu(kR)$ times the spatial angular harmonic. Each derivative contributes $2g\int k|a_j|^2dk$. Thus $H=\sum_j\int k|a_j|^2dk$. No single plane wave was assigned a finite norm.

## 05  Second quantization with a boundary clock

### For Advanced Placement students

**Deduction / Checks 237, 238, 239, 248**  A creation operation adds a wave quantum and subtracts its energy from the clock. If a proposed operation exceeds either the available energy or a separate allowance for long waves, it gives zero. Reversing an allowed operation restores the clock energy.

### For first-year graduate students

**Assumption**  Start with symmetric Fock space over $L^2((0,\infty),dk;\mathbb C^2)$ and a clock with measure $dp$ on $p>0$. On an occupation configuration $(k_i,j_i)$ let $H=\sum_i k_i$. Change variable from $p$ to $E=p+H$ with Jacobian one. Select the direct integral fibre at the prescribed $E$. The fibre norm is conditional. A delta function in total energy has no finite norm in the ambient space.

**Definition**  Fix $B\ge1$ and use the diagonal projection $P$ on wave Fock space defined by

$$
H<E,\qquad C=\sum_i\sqrt{k_i/E}\le B .
$$

On ${\cal K}=P{\cal F}$ put $p=EI-H$. Here ${\cal F}$ is wave Fock space and $I$ denotes the appropriate identity. The second restriction is a new postulate to control soft quanta of small $k$.

**Checks 238, 239, 248**  For ordinary bosonic annihilation $a(f)$ smeared by a two-component test function $f$, define $b(f)=P a(f)P$, $b^\dagger(f)=P a^\dagger(f)P$. The admissible set is closed under removal. On finite-particle vectors in ${\cal K}$

$$
[b(f),b^\dagger(h)]=\langle f,h\rangle I-P a(f)(I-P)a^\dagger(h)P .
$$

The inner product is linear in $h$. In the energy representation adding wavenumber $k$ increases $H$ by $k$ and decreases $p$ by $k$. Thus it preserves $p+H$ on the fibre.

**Deduction / Checks 237, 238, 241**  Choose relative clock phase $e^{ipT}$. Removing $e^{iET}$ leaves the unitary $e^{-iHT}$. Ordinary evolution by $mI$ alone gives just a common phase. The clock prescription defines the time used here.

## 06  Why introduce a soft allowance?

### For Advanced Placement students

**Deduction / Checks 238, 239, 243**  Energy alone limits the cost of the waves, but a large number of very inexpensive quanta can build up a large change in the logarithm of length. The extra rule charges more for a low frequency relative to its energy. The number of quanta can still grow without bound.

### For first-year graduate students

**Deduction / Checks 239, 243**  Temporarily remove the soft restriction on $C$. Fix $R>0$, $T=0$, and $0<\epsilon<E$ with $\epsilon R\le1$. On each disjoint band $I_j=[\epsilon4^{-j}/2,\epsilon4^{-j}]$, $j\ge1$, use the normalized constant packet in channel zero. Prepare $(|N_j\rangle+|N_j-1\rangle)/\sqrt2$ per packet, where

$$
N_j=\left\lfloor\frac{4^j}{4j^2}\right\rfloor .
$$

Take finite products through $j=J$. Every component has energy at most $\epsilon\sum_{j\ge1}1/(4j^2)=\epsilon\pi^2/24<E$. The inequality $4^j\ge4j^2$ follows by induction. The floor therefore leaves at least half the unrounded value.

**Deduction / Checks 239, 241, 243, 244**  The mean lowering amplitude is $\sqrt{N_j}/2$. Since $J_0(kR)\ge3/4$, each band contributes at least $3\sqrt{2g}\sqrt{N_j|I_j|}/8$ to the real field with the normalization above. But $\sqrt{N_j|I_j|}\ge\sqrt\epsilon/(4j)$. The means grow without limit as $J$ increases. This refutes a uniform absolute field bound under the energy cut alone.

**Deduction / Checks 238, 239**  With the new restriction one may still place $n\ge2$ particles in a packet supported below $E/n^2$. Then $H<E/n$ and $C\le1$. No fixed maximum particle number was introduced.

![metric budget](../figures/metric-budget.png)

**Cost per quantum.** For fraction $x=k/E$, energy uses $x$ and the additional sum uses $\sqrt{x}$. Checks 238, 239 and 243.

## 07  A gravitational operator and its momentum

### For Advanced Placement students

**Deduction / Checks 239, 241**  The quantum operator $\psi$ measures the logarithm of the axial length relative to its reference value. A second operator gives the rate of change of that logarithm times a known factor. Even in the empty state, interchanging their order changes the result. A random choice of two classical numbers could never do that.

### For first-year graduate students

**Definition**  Use the same wave integral with $a_j(k)$ replaced by the projected annihilation distribution $b_j(k)$. All kernels now have $0<k<E$. Set $\psi=(F_0+F_0^\dagger)/2$, $\chi=(F_0-F_0^\dagger)/(2i)$ and define $\sigma,\rho$ from $F_1$ in the same way. Use the reduced momentum convention $\Pi_\psi=R\psi_T/(2g)$. This is the velocity momentum of the real wave before imposing the pairing restriction. We do not assume an unprojected canonical commutator.

**Deduction / Checks 236, 238, 239**  For a unit vector $\xi$, the occupation formula gives $\sum_j\int\sqrt{k/E}\,\|b_j(k)\xi\|^2dk=\langle C\rangle_\xi\le B$. Angular averaging gives $|J_0|\le1$. Weighted Cauchy–Schwarz and $\int_0^E\sqrt{E/k}\,dk=2E$ yield

$$
\|\psi\|\le\|F_0\|\le 2\sqrt{gEB}=:D .
$$

The same bound times $E^n$ controls a derivative of total order $n$, using the angular integral for spatial derivatives. This defines bounded fields on the whole fibre.

**Checks 238, 239, 241, 244**  Every single quantum below $E$ fits. In the vacuum $\Omega$, only lowering after raising contributes to a two-point function. Hence

$$
\langle\Omega,[\psi(T,R),\Pi_\psi(T,R)]\Omega\rangle
 =\frac{iR}{2}\int_0^E kJ_0(kR)^2\,dk\ne0 .
$$

The integral is positive near zero frequency for every $R>0$. The actual axial length is $\ell e^\psi$. Commutation of that bounded positive length with the momentum would also imply commutation of its logarithm by functional calculus.

## 08  Solving the quantum radial and time constraints

### For Advanced Placement students

**Deduction / Checks 236, 238, 240**  The wave contributes energy at each radius and carries it between radii. I use an operator square for the local energy. Its integral plus the clock contribution has exactly the same value far away for every quantum state in the sector.

### For first-year graduate students

**Assumption**  Choose the following operator order after reduction. Put $A_j=\partial_T F_j$, $D_j=\partial_R F_j$, and define

$$
{\cal U}=R\sum_j(A_j^\dagger A_j+D_j^\dagger D_j),\qquad
 {\cal V}=R\sum_j(A_j^\dagger D_j+D_j^\dagger A_j).
$$

This is a choice of normal order for the paired fields. It agrees with the complex norm and flux for commuting classical amplitudes.

**Checks 236, 238, 240**  The wave equation implies $A_{j,T}=D_{j,R}+D_j/R$, $D_{j,T}=A_{j,R}$. The product rule in the displayed order gives $\partial_T{\cal U}=\partial_R{\cal V}$. In particular ${\cal U}\pm{\cal V}=R\sum_j(A_j\pm D_j)^\dagger(A_j\pm D_j)\ge0$. Define

$$
\Gamma(T,R)=4g(EI-H)+\int_0^R{\cal U}(T,r)\,dr .
$$

As the flux starts at zero and $H$ is constant in relative time, $\Gamma_R={\cal U}$ and $\Gamma_T={\cal V}$.

**Deduction / Checks 236, 237, 238, 239, 240**  For each $\xi$ apply the two radial isometries to the vector-valued functions $b_j(k)\xi$. Removal stays inside the fibre. Thus

$$
\int_0^\infty\langle\xi,{\cal U}\xi\rangle\,dR
 =4g\sum_j\int k\|b_j(k)\xi\|^2dk=4g\langle\xi,H\xi\rangle .
$$

Polarization and positivity give $0\le\Gamma\le4gE I$. The increasing integral tends strongly to $4gH$, since the bounded positive tail squared is at most $4gE$ times the tail. Thus $\Gamma_\infty=4gE I$ and the mass operator is $mI$.

## 09  Positive lengths and operator ordering

### For Advanced Placement students

**Deduction / Checks 239, 240, 241, 247**  The model assigns a positive length to every spatial direction. Products of the operators need care. Differentiating a product means inserting the derivative in each position. Putting it only at the two ends can change the answer.

### For first-year graduate students

**Definition**  Reconstruct the diagonal metric using the indicated exponentials of self-adjoint operators,

$$
{\bf g}_{TT}=-e^{2(\Gamma-\psi)},\quad
 {\bf g}_{RR}=e^{2(\Gamma-\psi)},\quad
 {\bf g}_{\theta\theta}=R^2 e^{-2\psi},\quad {\bf g}_{zz}=e^{2\psi}.
$$

Each exponential of a difference is evaluated as a single function of that difference.

**Deduction / Checks 237, 239, 240, 241**  After removing the angular coordinate factor $R^2$, the positive magnitudes and their inverses have norm at most $e^{8gE+2D}$. The product of the angular and axial components is exactly $R^2 I$. At large $R$ the bound on $F_0$ can retain $|J_0(kR)|^2$ in the integrable weight $\sqrt{E/k}$. For fixed $k>0$ this Bessel function tends to zero by its angular integral, after changing variable to the cosine and using Fourier decay for integrable functions. Dominated convergence therefore gives $\psi\to0$ in norm. The conical limit is consistent with the boundary charge.

**Check 247**  For a differentiable operator $X$ with derivative $Y$, the identity

$$
\tfrac32(X^2Y+YX^2)-(X^3)'=\tfrac12[X,[X,Y]]
$$

has a nonzero right side for $X=\mathrm{diag}(1,-1)$ and $Y$ the two-state swap. This example tests a proposed order of factors in the chain rule. A specific quantum Einstein anomaly is outside this calculation.

**Assumption**  The operator equations are the ordered, symmetry-reduced equations. Equality to a separately quantized four-dimensional Einstein tensor, and closure of an unreduced algebra of four local gauge constraints, are **NOT COMPUTED**.

## 10  Nonlinear stability for arbitrary states on the fibre

### For Advanced Placement students

**Deduction / Checks 239, 240, 242**  I compare two full sets of wave amplitudes and follow them for any length of time. The distance between the waves is unchanged. The nonlinear change in the reconstructed geometry stays bounded by a constant times the initial difference. The waves need not die away.

### For first-year graduate students

**Definition**  Write ${\cal A}\xi=(b_j(k)\xi)_j$, an operator into vector-valued functions of $k$. For any such map $Z$, let $\|Z\|_h$ and $\|Z\|_c$ be its operator norms into $L^2$ with weights $k$ and $\sqrt{k/E}$, respectively. Compare maps ${\cal A},\widetilde{\cal A}$ on a common space with output supported in $0<k<E$. Use energies $H={\cal A}^* k{\cal A}$ in quadratic form notation and $\widetilde H$. Both maps obey the same bounds $\sqrt E,\sqrt B$. Denote the two norms of their difference by $d_h,d_c$.

**Deduction / Checks 236, 238, 239, 240, 241, 242**  Evolve both maps by multiplication by $e^{-ikT}$, preserving both difference norms. For the projected annihilators this is Heisenberg evolution because removal lowers $H$ by $k$. For general maps we only estimate the reconstruction under this phase law. The field estimate gives $\|\delta\psi\|\le2\sqrt{gE}\,d_c$. Let $Z_R$ map a vector to both derivative fields on radii above $R$, with measure $r\,dr$ and both species included. The radial isometries give

$$
\|Z_R\|\le2\sqrt{gE},\quad \|\delta Z_R\|\le2\sqrt g\,d_h,\qquad
 \Gamma=4gE I-Z_R^*Z_R.
$$

Subtract the two squares, changing one factor at a time. Then $\|\delta\Gamma\|\le8g\sqrt E\,d_h$. The weaker constant $16g\sqrt E$ also follows by estimating the clock and interior terms separately.

**Deduction / Checks 239, 240, 242**  For bounded self-adjoint $X,Y$, integrate the derivative of $e^{(1-v)X}e^{vY}$ from zero to one. The exponential difference is at most $e^{\max(\|X\|,\|Y\|)}\|X-Y\|$. Each normalized metric magnitude and its inverse therefore differs by at most

$$
e^{8gE+2D}\big(16g\sqrt E\,d_h+4\sqrt{gE}\,d_c\big)
$$

for all $T,R$. These are conditional estimates on admissible input maps, with fixed $g,E,B$.

## 11  What is stable and what can still change?

### For Advanced Placement students

**Deduction / Checks 239, 240, 242, 248**  The gravitational and matter modes both draw from the clock. Suppose each of two quanta costs more than half the available energy but less than the whole amount. Either fits alone. They cannot fit together. The order of removing one and adding the other matters.

### For first-year graduate students

**Deduction / Checks 238, 239, 240, 242**  Within the given dynamics, any two density operators $\varrho_1,\varrho_2$ on the fibre retain their trace distance under unitary evolution. Indeed conjugation leaves singular values unchanged. For every normalized metric magnitude $O$ just bounded, if $\|A\|_1=\mathrm{Tr}\sqrt{A^\dagger A}$, trace duality gives

$$
|\mathrm{Tr}[(\varrho_1-\varrho_2)O(T,R)]|
 \le e^{8gE+2D}\|\varrho_1-\varrho_2\|_1 .
$$

Together with the previous estimate this controls changes in preparations and wave amplitudes. The constants need not be uniform as the mass approaches its upper limit or $B$ grows.

### A matter and gravity commutator

**Checks 238, 248**  Take normalized packets $f,h$ in channels zero and one, each supported in $E/2<k<E$. Write $|f\rangle=b^\dagger(f)\Omega$ and likewise for $h$. The two-particle state is forbidden. Orthogonality and the vacuum rule give

$$
[b(f),b^\dagger(h)]|f\rangle=-|h\rangle .
$$

The first order of operations attempts a forbidden creation. The other removes $f$ first and frees the required amount. This is the effect of projection onto a common energy sector.

**Assumption**  No matter scattering amplitude is inferred from that commutator. Formation of the defect, evolution out of cylindrical symmetry, a second gravitational polarization and general nonlinear stability for independent four-dimensional initial data are **NOT COMPUTED**.

## 12  A spacelike commutator that survives

### For Advanced Placement students

**Deduction / Checks 235, 241, 244**  The vacuum gives a direct test of locality. Choose different cylindrical orbits and leave too little time for light to travel between them. The two orders of the field operators give different vacuum averages. This is a failure of exact spacelike commutativity for the proposed field.

### For first-year graduate students

**Checks 235, 238, 241, 244**  Use radii $0<R<S$, a positive delay $t<S-R$, and $ES\le1$. The two orbits are spacelike separated in the classical cylindrical ansatz since causal curves satisfy $|dR|\le|dT|$. The one-particle contribution gives

$$
\langle\Omega,[\psi(0,R),\psi(t,S)]\Omega\rangle
 =ig\int_0^E J_0(kR)J_0(kS)\sin(kt)\,dk .
$$

**Deduction / Checks 236, 241, 244**  The angular mean of $\cos(x\cos\theta)$ equals $J_0(x)$. Expand the cosine and keep the constant Fourier term $\binom{2j}{j}/4^j$ of $\cos^{2j}\theta$. The resulting coefficient of $x^{2j}$ is $(-1)^j/[4^j(j!)^2]$. For $0\le x\le1$, $\cos v\ge1-v^2/2$ gives $J_0(x)\ge1-x^2/4\ge3/4$. Integrating the cosine bound gives $\sin x\ge x-x^3/6\ge x/2$. Therefore

$$
\boxed{\ |\langle\Omega,[\psi(0,R),\psi(t,S)]\Omega\rangle|
 \ge 9gE^2t/64>0 .\ }
$$

Commuting positive axial metric components would have commuting logarithms. This test therefore also rules out commutativity of those components.

![metric locality](../figures/metric-locality.png)

**A strict lower bound.** Divide the commutator magnitude by $gE$. The plotted bound holds for $ER=1/4,\ ES=1$ and $0<Et<3/4$. The dashed line marks null separation. Checks 241 and 244.

## 13  Why changing the weights cannot restore locality

### For Advanced Placement students

**Deduction / Checks 239, 241, 244, 246**  A finite energy band forces strong smoothness in time. If the commutator vanished for an open time interval for every pair of distinct radii, it would vanish for all times for each pair. Bringing the radii together would then erase the quantum effect we calculated.

### For first-year graduate students

**Assumption**  Consider a time-independent bounded self-adjoint generator $H$, bounded observables $A_R$ depending continuously on $R>0$ in operator norm, and $A_R(t)=e^{iHt}A_R e^{-iHt}$. Require $[A_R,A_S(t)]=0$ whenever $|t|<|R-S|$.

**Deduction / Checks 241, 244, 246**  For fixed distinct radii, each matrix element of

$$
[A_R,e^{iHz}A_S e^{-iHz}]
$$

is analytic on the entire complex plane. Indeed the power series for the two exponentials converge in norm, or one can bound the $n$th iterated commutator with $H$ by $(2\|H\|)^n\|A_S\|$. Vanishing on the stated open real interval forces every coefficient of the Taylor series at zero to vanish. Thus the commutator is zero at every time.

**Deduction / Checks 239, 241, 246**  Send $S$ to $R$ at fixed real time. Norm continuity gives $[A_R,A_R(t)]=0$. Differentiating at zero yields

$$
[A_R,i[H,A_R]]=0 .
$$

For $A_R=\psi(0,R)$ the derivative bound supplies continuity and the vacuum momentum calculation contradicts this identity. Changing the weights cannot restore locality while preserving these hypotheses and the nonzero commutator with the time derivative.

### Limits of the obstruction

**Deduction / Checks 237, 238, 244, 246**  The hypothesis $0\le H\le E I$ here comes from the nonnegative clock energy and the additive auxiliary energy split. Constant physical mass by itself need not imply it. The argument concerns continuous families of bounded orbit observables. It proves no impossibility theorem for unbounded fields, different clocks or other notions of localization.

## 14  A geometric test and the remaining limits

### For Advanced Placement students

**Deduction / Checks 235, 245**  Classically an outgoing radial flash increases the product of the two orbit lengths. There is a stronger test for a surface that bends around the cylinder. At its earliest outgoing clock reading, the surface cannot have both future light fronts shrinking. The proof needs a smooth spacetime outside the axis.

### For first-year graduate students

**Definition**  In any classical metric of the stated form, put $u=T-R$ and $c_*=\gamma-\psi$. For a smooth compact spacelike two-surface without boundary let ${\cal H}$ denote the trace of the normal part of $\nabla_XY$ on tangents. A weakly future trapped surface has $-{\bf g}(k,{\cal H})\le0$ for both future null normals $k$.

**Deduction / Checks 235, 245**  The gradient $\nabla u=-e^{-2c_*}(\partial_T+\partial_R)$ is past null. Its Hessian annihilates this gradient by differentiation of the null norm. Any spacelike two-plane in $\ker du$ projects invertibly onto the two orbit directions since the discarded direction is null. Adding multiples of that null direction changes neither the induced metric nor the restricted Hessian. Their trace is therefore

$$
\mathrm{tr}_{\rm plane}\nabla^2u
 =-e^{-2c_*}(\partial_T+\partial_R)\log R=-e^{-2c_*}/R .
$$

Here $R$ is the orbit area factor. At the minimum of $u$ on the surface the tangent plane lies in the kernel. If both expansions were nonpositive, ${\cal H}$ would be past causal or zero by decomposition in the two future null normals. The intrinsic Laplacian would then be at most this negative trace, contradicting a minimum. This excludes such weakly trapped classical surfaces entirely in $R>0$.

**Assumption**  A quantum definition and exclusion of trapped surfaces, removal of the axial defect, and consequences for spherical collapse are **NOT COMPUTED**.

### Verdict

**Deduction / Checks 235, 237, 238, 239, 240, 241, 242, 244, 246, 247**  The gravitational degree of freedom is quantum. The mass stays fixed and the reduced evolution is stable in explicit norms. Exact spacelike commutativity fails. The construction supplies neither general nonlinear stability nor a relativistic quantum theory of gravity at every energy.
