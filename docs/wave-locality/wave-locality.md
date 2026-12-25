# Spacelike commutativity at fixed mass

## 01  Which gravitational observables commute?

### For Advanced Placement students

**Deduction / Checks 249, 250, 253, 254, 261, 262**  A gravitational wave changes the length of a closed direction in space. I give that wave and each matter wave its own quantum oscillator at every frequency. Adding a quantum debits the clock by the same energy. At one fixed mass $m$, different states can have arbitrarily large wave energy. Each state evolves with conserved wave energy.

**Deduction / Checks 253, 256, 257, 262**  The wave operators commute when a light signal cannot travel between their regions. The logarithm of the absolute radial scale fails this test. Its value depends on all the energy farther out. Taking the difference of two radial potentials cancels the shared exterior contribution.

### For first-year graduate students

### Results and price

**Deduction / Checks 249, 250, 253, 254, 255, 256, 257, 261, 262**  In a polarized cylindrical reduction I construct a fixed-mass representation with an unbounded, positive generator of relative time. I prove exact spacelike commutativity for the independent waves, their Weyl operators and spectral functions of individual smeared waves. I give a separate obstruction for the absolute radial potential imposed by the constraint.

**Deduction / Checks 258, 259, 260**  A weighted trace estimate controls nonlinear orbit observables uniformly in time. A classical estimate controls the normalized metric under large or small changes of data within the reduction. Both estimates have explicit hypotheses.

**Assumption**  The clock can acquire arbitrarily negative auxiliary momentum. It enters an axial boundary condition. The mass is a conical charge in a space with a compact direction. General nonlinear stability, a local algebra for the full metric and a four-dimensional quantum gravity theory valid at all energies are **NOT COMPUTED**.

## 02  The geometry and the meaning of fixed mass

### For Advanced Placement students

**Deduction / Checks 254, 255, 261**  Imagine a cylinder with the ends joined. A wave can stretch the long direction and shorten the circumference. At great distance the circumference per unit proper radius determines the missing angle and therefore the total mass.

### For first-year graduate students

**Assumption**  Set the speed of light and reduced Planck constant to one. Use Newton constant $G>0$, vanishing cosmological constant and no electric charge. Let $T$ denote time, $R>0$ the area radius and $\theta,z$ coordinates of periods $2\pi,\ell$. Write $g=G/\ell$, $M=Gm$, $0<4gm<1$. Require a single gravitational polarization and symmetry in the two periodic directions.

**Definition**  Take the metric and four real waves

$$
ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2,\qquad
 q=(\psi,\chi,\sigma,\rho).
$$

Here $\psi$ is gravitational. The other entries are massless scalars scaled by $\sqrt{4\pi G}$. A subscript denotes a derivative.

**Checks 254, 255**  The radial wave equation and the two radial and time constraint equations are

$$
q_{TT}=q_{RR}+q_R/R,\qquad
 \gamma_R=R(|q_T|^2+|q_R|^2),\qquad \gamma_T=2R\,q_T\cdot q_R .
$$

The two derivatives of $\gamma$ are compatible by the wave equation. Substitution in the full classical Ricci tensor gives $2\sum_{u=\chi,\sigma,\rho}du\otimes du$. The scalar divergence reduces to the radial wave equation since the inverse radial coefficient times the volume density is $R$.

**Deduction / Checks 254, 261**  For $\psi\to0$ and $\gamma\to4gE$ at infinity, circumference over proper radius tends to $2\pi e^{-4gE}$. Define mass by dividing the angle deficit by $8\pi g$. Thus

$$
m=(1-e^{-4gE})/(4g),\qquad E=-\log(1-4gm)/(4g).
$$

Neither $m$ nor $E$ depends on position or time.

## 03  A clock that does not cut off wave energy

### For Advanced Placement students

**Deduction / Checks 249, 261**  With a nonnegative clock balance, the waves could never cost more than the total. Let the balance go below zero. Every time a quantum appears the clock pays exactly its energy. The total stays fixed. The clock now has no lowest balance.

### For first-year graduate students

**Assumption**  Use bosonic Fock space ${\cal F}$ over ${\cal L}=L^2((0,\infty),dk;\mathbb C^4)$. Each wavenumber $k>0$ contributes frequency $k$. The wave energy $H=d\Gamma(k)$ is multiplication by $\sum_i k_i$ on each particle sector. Here $d\Gamma$ denotes addition of a one-particle operator. Give the clock momentum $p$ Lebesgue measure on the entire real line. Postulate $\gamma(T,0)=4gp$ at the axis.

**Deduction / Checks 249, 261**  Changing variables to $E=p+H$ on each configuration has unit Jacobian. The enlarged space decomposes as $L^2(\mathbb R,dE;{\cal F})$. Choose the fibre ${\cal F}$ at the prescribed value of $E$, with $p=EI-H$ and identity $I$. No normalized delta function is required. Removing the common factor $e^{iET}$ from $e^{ipT}$ leaves $e^{-iHT}$. A single packet supported above any proposed upper bound disproves that bound on $H$.

**Deduction / Checks 249, 261**  For a smooth classical wave at the axis, circumference over proper radius tends to $2\pi e^{-4gp}$. A negative balance gives an angle excess. An acceptable material source for such a defect is **NOT COMPUTED**.

![wave clock](../figures/wave-clock.png)

**Fixed total.** The line $p/E=1-H/E$ continues below zero. Shading marks a negative clock balance. Checks 249 and 261.

## 04  Second quantization at fixed total charge

### For Advanced Placement students

**Deduction / Checks 249, 250, 253**  Each creation adds a wave and shifts the same clock. Different waves can still be created in either order. Annihilating a wave reverses the shift. Each of the four waves now has independent initial data.

### For first-year graduate students

**Definition**  On the enlarged space let $S_s|p\rangle=|p+s\rangle$ denote momentum translation in generalized eigenstate notation. For independent creation distributions $a_j^\dagger(k)$, $j=0,1,2,3$, use

$$
b_j^\dagger(k)=a_j^\dagger(k)S_{-k},\qquad
 b_j(k)=S_k a_j(k).
$$

Take $j=0$ for gravity. Interpret kernels after smearing, initially on finite particle vectors with smooth wave functions of compact wavenumber support.

**Checks 249, 250**  A creation changes $(H,p)$ by $(k,-k)$, so it preserves each fibre. There the operators are ordinary bosonic ladders. The translations multiply to $S_{k-l}$, the identity on the support of the delta function. Hence

$$
[b_i(k),b_j^\dagger(l)]=\delta_{ij}\delta(k-l)I,\qquad
 [b_i(k),b_j(l)]=0 .
$$

The first delta is Kronecker's, the second Dirac's. For one mode, differentiation of a polynomial after multiplication by its variable gives one extra copy of the polynomial. Independent variables commute.

**Deduction / Checks 249, 250, 261**  The modification is the simultaneous clock shift required of a physical creation operator. On a fixed fibre it recovers the usual canonical commutation relations with no occupation projection. Wave evolution uses relative time. The boundary mass operator $mI$ alone generates only a common phase.

## 05  Independent real fields and their domains

### For Advanced Placement students

**Deduction / Checks 250, 254, 259, 262**  A point value of a quantum field can be singular. I average the field over a smooth ring of nonzero thickness before forming a length. The light travel test uses the whole region occupied by each average.

### For first-year graduate students

**Definition**  Denote the order-zero Bessel function by $J_0$. Write the quantum waves as distributions

$$
q_j(T,R)=\sqrt g\int_0^\infty J_0(kR)
  \big(e^{-ikT}b_j(k)+e^{ikT}b_j^\dagger(k)\big)\,dk .
$$

For a smooth real $h$ compactly supported in $R>0$ put $q_j(T,h)=\int h(R)q_j(T,R)R\,dR$. In channel $j$ set

$$
f_T(k)=\sqrt g\,e^{ikT}\int_0^\infty R h(R)J_0(kR)\,dR .
$$

With the inner product linear in its second argument this is $Q(f_T)=b(f_T)+b^\dagger(f_T)$, where annihilation is antilinear.

**Deduction / Checks 250, 254, 259**  The Bessel equation gives the wave law. The kernel is bounded near $k=0$ by its angular integral. Integrating the radial operator $R^{-1}\partial_R R\partial_R$ twice by parts transfers it to $h$ and supplies a factor $-k^2$. Repetition gives rapid decay, so $f_T\in{\cal L}$ with constant norm. The same applies to time derivatives.

**Assumption**  Use the standard Fock representation in which real fields $Q(f)$ are self-adjoint after closure and their unitary exponentials obey the Weyl relations. Use the radial Fourier isometry $a\mapsto\int_0^\infty k J_\nu(kR)a(k)\,dk$ from $L^2(k\,dk)$ to $L^2(R\,dR)$ for orders $\nu=0,1$.

**Deduction / Checks 250, 254, 262**  With $\Pi_j=R q_{j,T}/(2g)$ the equal-time commutator is $i\delta_{ij}\delta(R-S)I$ for $q_i(T,R),\Pi_j(T,S)$. The two contractions give $2ig\int_0^\infty kJ_0(kR)J_0(kS)\,dk$ before the momentum factor for equal channels. The order-zero isometry gives the delta function.

## 06  A spacelike zero without a frequency cutoff

### For Advanced Placement students

**Deduction / Checks 251, 252, 253, 262**  Each ring contains many points. Even the closest two points on the rings are farther apart than light could travel during the delay. I show that every direction in an angular average gives zero in the part that determines the commutator.

### For first-year graduate students

**Definition**  For $0<R<S$, delay $t$ and regulator $\epsilon>0$, let

$$
K_\epsilon=\int_0^\infty e^{-(\epsilon-it)k}J_0(kR)J_0(kS)\,dk,\qquad
 d^2=(S-R)^2+2RS(1-\cos\phi).
$$

**Deduction / Checks 250, 251, 262**  The two ladder contractions give opposite phases $e^{ikt},e^{-ikt}$, whose difference is $2i\sin(kt)$. The equal-channel commutator in the order $(0,R),(t,S)$ is $2igI$ times the distributional limit of ${\rm Im}\,K_\epsilon$.

**Deduction / Checks 251, 252, 253**  Represent each $J_0$ as the angular average of a plane wave. Average first over a common rotation of the two radius vectors with relative angle $\phi$. Their difference has length $d$, giving $J_0(kd)$. For ${\rm Re}\,s>0$ its Laplace transform is $(s^2+d^2)^{-1/2}$, positive at real $s>0$. Indeed for real $s>d$ termwise integration of the Bessel series gives coefficients $(-1)^j\binom{2j}{j}/4^j$ in $d^2/s^2$ after extracting $1/s$. The binomial sum extends to the right half-plane by analyticity. Thus

$$
K_\epsilon=\frac1{2\pi}\int_0^{2\pi}
 \frac{d\phi}{\sqrt{d^2+(\epsilon-it)^2}} .
$$

**Deduction / Checks 252, 253, 262**  For $|t|<S-R$ put $\Delta=(S-R)^2-t^2>0$. The real part of the radicand is at least $\Delta$. Compare the inverse square root there with its value on the real axis. Along the vertical segment the derivative has magnitude at most $1/(2\Delta^{3/2})$. The segment length is $2\epsilon|t|$. This gives the bound

$$
|{\rm Im}\,K_\epsilon|\le\epsilon|t|\Delta^{-3/2}
 \quad\Longrightarrow\quad [q_i(0,R),q_j(t,S)]=0 .
$$

This is a distributional zero on the open spacelike region. Compactly supported tests inside it have a common positive gap. Independent channels commute by construction.

## 07  Why the matter partner must change too

### For Advanced Placement students

**Deduction / Checks 250, 251, 253, 262**  A single oscillator has two complementary quantities, like position and momentum. Assigning them to gravity and matter would link the fields even on separated rings. Giving each wave a complete oscillator removes this link.

### For first-year graduate students

**Definition**  For comparison use a paired complex field $F=\sqrt{2g}\int_0^\infty J_0(kR)e^{-ikT}b_0(k)\,dk$, with real and imaginary parts $X=(F+F^\dagger)/2$ and $Y=(F-F^\dagger)/(2i)$.

**Checks 250, 251, 253**  Now $[X(0,R),Y(0,S)]$ is $igI$ times the *real* part of the limiting kernel at zero delay. Both contractions enter with the same sign. For $0<R<S$,

$$
\frac1{2\pi}\int_0^{2\pi}\frac{d\phi}{d}
 \ \ge\ \frac1{R+S}>0 .
$$

The result persists for nonnegative, nonzero tests on separated rings. Simply lifting a cutoff on paired waves fails. Independent real oscillators remove this mixed term.

**Deduction / Checks 250, 253, 262**  The radial causal bound follows from the metric since $|dR|\le |dT|$ on causal curves. For real smeared waves with spacelike separated supports the symplectic form $2\,{\rm Im}\langle f,h\rangle$ is zero. The Weyl unitaries $e^{ixQ(f)},e^{iyQ(h)}$ therefore commute for all real $x,y$. Their spectral projections commute as well. This gives strong commutativity even for unbounded functions of the two individual fields.

![wave cone](../figures/wave-cone.png)

**Where the proof applies.** The axes show the second radius and delay in units of the first radius. The shaded open regions have spacelike separation. The dashed null lines are excluded. Checks 251, 253 and 262.

## 08  The two constraints as quantum forms

### For Advanced Placement students

**Deduction / Checks 254, 255, 261**  The waves change the radial scale through their energy and the flow of that energy. I subtract the vacuum contribution from a product of fields before bringing their points together. The rate of change of energy inside a ring is fixed by the flow across its edge.

### For first-year graduate students

**Assumption**  Use normal ordering relative to the empty wave state, indicated by colons in formulas. Work with matrix elements between finite sums of symmetrized products of smooth rapidly decreasing one-particle profiles on $[0,\infty)$. Define quadratic forms

$$
U=R\sum_j :\!(q_{j,T}^2+q_{j,R}^2)\!:,\qquad
 V=R\sum_j :\!(q_{j,T}q_{j,R}+q_{j,R}q_{j,T})\!: .
$$

All identities for $U,V$ and the potential below concern these forms. No product of two arbitrary forms is assumed.

**Deduction / Checks 254, 255**  Each matrix element is a finite sum of products of smooth ordinary wave solutions or their derivatives. Differentiating gives $U_T=V_R$ by the wave law, with $V(T,0)=0$. For each wave the two derivative transforms have kernels $-ikJ_0$ and $-kJ_1$ with time phase for annihilation. The two radial Fourier isometries make their squared integrals finite, and products are integrable by Cauchy–Schwarz.

**Deduction / Checks 250, 254, 255**  For two annihilations, radial integration identifies the two frequencies and gives weights $-k$ and $+k$ from time and radius. They cancel, as do two creations. The mixed terms give $+k$ twice for each of the two orders. Thus

$$
\int_0^\infty U(T,r)\,dr=4gH,\qquad
 \Gamma(T,R)=4g(EI-H)+\int_0^R U(T,r)\,dr
            =4gEI-\int_R^\infty U(T,r)\,dr .
$$

**Deduction / Checks 254, 255, 261**  Consequently $\Gamma_R=U,\ \Gamma_T=V$ and the limit at infinity is $4gEI$ in matrix elements. Use the prescribed asymptotic charge $mI$. This establishes the ordered reduced equations. Exponentiating an unsmeared distribution or proving the full quantum Einstein tensor equations is **NOT COMPUTED**.

## 09  An obstruction for the absolute radial scale

### For Advanced Placement students

**Deduction / Checks 249, 254, 256, 257**  At fixed total mass, the radial potential at a ring subtracts all the energy outside it. Changing a wave farther out changes the clock contribution. This gives a nonzero commutator even at equal times.

### For first-year graduate students

**Definition**  Take real smooth tests $a,h$ of compact support in $R>0$ with $\max{\rm supp}\,a<\min{\rm supp}\,h$. Write $A=\int a(R)\,dR$, $\Gamma_a=\int a(R)\Gamma(T,R)\,dR$ and $Q_h=\psi(T,h)$. Define a form commutator by evaluating the form with $Q_h$ on the right vector and subtracting its evaluation with $Q_h$ on the left vector.

**Deduction / Checks 250, 254, 255, 256, 262**  The rapid decay of the packet and the finite particle rule preserve the test domain under $Q_h$. The interior integral commutes with $Q_h$. The equal-time field commutators and their derivatives have support on the diagonal. The tests are disjoint and vacuum subtraction adds only numbers. The clock component then forces

$$
\boxed{\ [\Gamma_a,Q_h]=-4gA[H,Q_h]=4igA\,\partial_T Q_h .\ }
$$

Indeed $i[H,Q_h]=\partial_T Q_h$. For $A\ne0$ and $h\ne0$, the right side is nonzero. Acting on the vacuum the derivative creates the packet $ik f_T$ of positive norm by radial isometry. One can test against this one-particle vector.

**Deduction / Checks 255, 256, 257, 262**  This obstruction applies to any reconstruction with a central asymptotic value, the same local density, its integral $4gH$ and the same time law. The smeared term $\psi$ in the radial logarithm $2(\Gamma-\psi)$ commutes with the outer packet and cannot cancel the result. The argument needs no bound on $H$. It concerns this gravitational dressing, meaning this choice of boundary reference for the potential.

**Assumption**  No signal transmission protocol or claim about all possible quantum metrics is inferred from this commutator.

## 10  A local alternative for relative geometry

### For Advanced Placement students

**Deduction / Checks 255, 256, 257, 262**  Subtract two readings of the radial potential. Their common outer tail drops out, leaving just the energy in the interval between the rings. The entire interval belongs to the observation region.

### For first-year graduate students

**Deduction / Checks 254, 255, 256, 257**  For the test $a$ let $F_a(R)=\int_0^R a(r)\,dr$. If $A=0$, $F_a$ has compact support. Integration by parts gives

$$
\Gamma_a=-\int_0^\infty F_a(R)U(T,R)\,dR,\qquad
 \Gamma(T,S)-\Gamma(T,R)=\int_R^S U(T,r)\,dr .
$$

Conversely, if $A\ne0$ the exterior commutator is nonzero. Thus $A=0$ is necessary and sufficient for commutation with every equal-time exterior wave packet in this class.

**Deduction / Checks 250, 255, 257, 262**  More generally the commutator with a wave spacelike to the support of $F_a$ vanishes as a form. Each term from commuting the wave through the quadratic product contains a derivative of a commutator that is zero on an open region. The same reasoning works for the flux. This proves a relative-potential versus wave statement. Joint spectral commutativity of arbitrary quadratic forms is **NOT COMPUTED**.

![wave support](../figures/wave-support.png)

**Support of the energy integral.** In the first row a single potential subtracts the exterior tail. The second row shows the interval left in a difference. A packet at $h$ lies beyond both rings. Checks 256 and 257.

## 11  An exact bound for a quantum length

### For Advanced Placement students

**Deduction / Checks 258, 259, 262**  The wave is the logarithm of a relative length. Exponentiating an average of that logarithm gives a positive geometric mean. A bound on this quantity must account for rare states with many quanta.

### For first-year graduate students

**Definition**  For $h\ge0$ with $\int Rh\,dR=1$, use the length $\ell e^{Q(f_T)}$ and normalized orbit metric observables $e^{\pm2Q(f_T)}$. These are exponentials of smooth averages of the logarithm. Let $N$ count quanta and choose $0<r<1$. For $w\in{\cal L}$ define

$$
u=\frac{r w}{1-r^2},\qquad C_r(w)=\frac{1+r^2}{2(1-r^2)}\|w\|^2 .
$$

**Deduction / Checks 250, 258**  The following identity holds as a bounded form on Fock space,

$$
r^N e^{Q(w)} r^N=e^{C_r(w)}D(u)r^{2N}D(-u),
$$

where $D(u)=\exp(b^\dagger(u)-b(u))$ is unitary. To prove it, use exponential vectors ${\cal E}(z)=\bigoplus_{n\ge0}z^{\otimes n}/\sqrt{n!}$. Their span is dense, since successive derivatives at zero generate symmetric elementary tensors whose span is dense in each sector. The canonical commutator gives

$$
\begin{aligned}
 D(u){\cal E}(z)&=e^{-\|u\|^2/2-\langle u,z\rangle}{\cal E}(z+u),\\
 e^{Q(w)}{\cal E}(z)&=e^{\|w\|^2/2+\langle w,z\rangle}{\cal E}(z+w).
 \end{aligned}
$$

Indeed differentiate each expression with displacement scaled by a real parameter. Annihilation has eigenvalue $\langle w,z\rangle$ on ${\cal E}(z)$ and creation differentiates its argument.

**Deduction / Checks 258, 259**  Since $r^N{\cal E}(z)={\cal E}(rz)$, both sides produce the argument $r^2z+rw$ and scalar exponent $\|w\|^2/2+r\langle w,z\rangle$. The right side has norm exactly $e^{C_r(w)}$ by conjugation and the vacuum eigenvalue. The form extends to all vectors because $e^{Q(w)/2}r^N$ is closed and bounded on the dense span by the square root of this norm.

## 12  Stability for arbitrary allowed preparations

### For Advanced Placement students

**Deduction / Checks 249, 258, 259**  The generator allows arbitrarily energetic waves. To control exponential lengths, this estimate instead gives more weight to sectors containing many particles. No independence of the prepared waves is needed.

### For first-year graduate students

**Definition**  Let $\varrho_i$ be positive density matrices of trace one, with ${\rm Tr}(\varrho_i r^{-2N})<\infty$, understood by positive forms. Put

$$
d_r=\|r^{-N}(\varrho_1-\varrho_2)r^{-N}\|_1,
 \qquad \|B\|_1={\rm Tr}\sqrt{B^\dagger B}.
$$

**Deduction / Checks 249, 258, 259**  Each weighted density is trace class since $r^{-N}\varrho_i^{1/2}$ has finite Hilbert–Schmidt norm, the square root of the sum of squared matrix entries in an orthonormal basis.

**Deduction / Checks 249, 250, 258, 259**  The operators $H,N$ are simultaneous multipliers. Thus $d_r$ is conserved by unitary evolution. Pair the weighted density difference with the bounded sandwich using trace duality. Equivalently decompose each positive weighted density into rank-one terms and use the preceding form identity. For all real $\lambda$,

$$
\boxed{\ \sup_{T\in\mathbb R}
 |{\rm Tr}[(\varrho_1-\varrho_2)e^{\lambda Q(f_T)}]|
 \le \exp\!\left(\frac{1+r^2}{2(1-r^2)}\lambda^2\|f_0\|^2\right)d_r .\ }
$$

The trace denotes the difference of the finite expectations. The constant follows from $\|f_T\|=\|f_0\|$. This nonlinear observable stability result has no upper frequency or total wave energy cutoff.

**Deduction / Checks 258, 259**  Ordinary trace distance alone fails. For unit $f$, mix the vacuum with weight $1/n$ of the normalized coherent vector $e^{-n^2/2}{\cal E}(nf)$, retaining vacuum weight $1-1/n$. The trace norm change is at most $2/n$. The change in the mean of $e^{Q(f)}$ equals $e^{1/2}(e^{2n}-1)/n$, which diverges. This follows by taking the exponential-vector inner product, $\langle{\cal E}(v),{\cal E}(z)\rangle=e^{\langle v,z\rangle}$.

## 13  A large-data classical estimate

### For Advanced Placement students

**Deduction / Checks 254, 260, 261**  The classical radial geometry depends nonlinearly on the energy of four waves. We can follow two sets of waves forever in the chosen coordinates. The bound on their difference depends on how large the initial data are.

### For first-year graduate students

**Definition**  Take classical amplitudes smooth on $[0,\infty)$ and rapidly decreasing with all derivatives, $a,\tilde a$ in the wave integral, with complex conjugates in place of creation. Set

$$
L=\max_{b=a,\tilde a}\sum_j\int|b_j|\,dk,\quad
 K=\max_{b=a,\tilde a}\left(\sum_j\int k|b_j|^2dk\right)^{1/2}.
$$

Write $d_1,d_k$ for the corresponding norms of $a-\tilde a$. At the same $E$, adjust $p$ for each history.

**Deduction / Checks 254, 255, 260, 261**  Rescaling a nonzero packet allows arbitrarily large finite $K$. Time phases preserve both norms. Angular averaging gives $|\psi|\le2\sqrt g L$ and $|\delta\psi|\le2\sqrt g\,d_1$. The radial isometries put the norm of the pair $(q_T,q_R)$ on the exterior with measure $R\,dR$ at most $2\sqrt g K$, with difference at most $2\sqrt g\,d_k$. Subtract squared norms and apply Cauchy–Schwarz. Thus

$$
|\gamma|\le4g(E+K^2),\qquad |\delta\gamma|\le8gK d_k .
$$

For the absolute diagonal metric entries after removing the angular factor $R^2$, and their reciprocals, the resulting uniform difference bound is

$$
e^{8g(E+K^2)+4\sqrt g L}\big(16gK d_k+4\sqrt g\,d_1\big).
$$

Indeed the exponents have modulus bounded by the displayed exponent, and integration along the segment between them bounds the change of exponential.

**Deduction / Checks 254, 260**  The oscillatory integrals and their derivatives exist for all finite times for the data stated. The estimate concerns fixed coordinates on $R>0$. It provides no regularization at the axis and no control of perturbations that break the symmetry.

## 14  How much has been unified?

### For Advanced Placement students

**Deduction / Checks 249, 253, 256, 257, 258, 259, 262**  The waves can have any frequency. Their quantum operators obey the light travel test. Their energy also determines a radial potential. Comparing two radii removes a shared contribution from distant waves. The absolute radial potential still depends on those distant waves.

### For first-year graduate students

![wave stability](../figures/wave-stability.png)

**Cost of weakening the weight.** The vertical coordinate is $\log\|r^N e^{Q(w)}r^N\|/\|w\|^2$ for $w\ne0$. As $r$ increases toward one, the weight on many-particle states weakens and the bound diverges. Checks 258 and 259.

### Verdict

**Deduction / Checks 249, 254, 255, 256, 257, 259, 260, 261, 262**  The sector has constant conical mass, unbounded wave energy, local quantum waves and stable smeared orbit lengths in a weighted state norm. The absolute radial logarithm fails the exterior commutator test. The clock momentum is unbounded below. Positive wave energy does not establish a lower bound for the clock.

**Assumption**  Unrestricted nonlinear stability, an anomaly-free algebra of all four local gravitational constraints, a quantum exclusion of trapped surfaces, a positive-energy source replacing the clock defect and complete unification at all energies are **NOT COMPUTED**. The model gives no result for an isolated Schwarzschild object or spherical dust collapse.
