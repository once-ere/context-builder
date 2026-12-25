# Locality and gravitational collapse

## 01  Can collapse avoid trapping?

### For Advanced Placement students

**Deduction / Checks 158, 159**  **The exact dust solution cannot.** Send two flashes from the same sphere, one inward and one outward. In the late stages of Oppenheimer–Snyder collapse even the outgoing flash moves to spheres of smaller area. This happens while the matter density is finite. Keeping that spacetime keeps both shrinking areas.

**Deduction / Checks 155, 156, 158, 160, 161, 162, 163, 164, 165**  **Changing the source can prevent it.** I give a second star with the same Einstein equations. A negative contribution to the gravitational source grows faster than the dust density, and an exterior stress supplies the pressure needed at the surface. The star reverses its fall. A separate argument excludes every smooth closed future trapped surface, including distorted ones, in this model.

### For first-year graduate students

### The quantum proposal and the boundary of the result

**Deduction / Checks 153, 154, 155, 156, 157**  Replace ordered insertion by a local algebra of even field observables. Use two positive quantum states and let the difference of their stress expectations gravitate. A smooth finite-rank difference of two-point functions closes the source equations on finitely many signed classical waves. This gives self-consistent classical metric evolution with a state-dependent source on general smooth Cauchy developments. The proposed equations impose no frequency or occupation cutoff. The locality argument uses causal propagation on each resulting metric.

**Assumption**  **Unsolved.** The metric is classical. A quantum metric coupled to a local operator stress tensor for arbitrary spacetimes at all energies is **NOT COMPUTED**. The collapse example requires additional boundary and exterior assumptions. Neither the opposite gravitational sign nor the exterior response follows from locality. No physical detection of this effect is claimed.

### Reading order

**Definition**  Count sections from this page. Sections 2–6 construct the local quantum observables, source and metric evolution. Sections 7–9 derive the dust obstruction and the threshold for a modified star. Sections 10–14 check the geometry, matching and absence of trapping. Sections 15–17 give the limits, tests and derivation record. Use light speed and reduced Planck constant one, signature $(-+++)$, Newton constant $G>0$ and zero cosmological constant.

## 02  Local field pairs instead of ordered lists

### For Advanced Placement students

**Definition**  Imagine two laboratories too far apart for light to travel from either experiment to the other. Spacelike commutativity means the order in which we multiply their observable operators makes no difference. To test this property we must specify where the experiments occur. A frequency label by itself gives no such location.

### For first-year graduate students

**Assumption**  Work on a smooth, oriented and time-oriented globally hyperbolic spacetime $(\mathcal M,g)$. Take the existence and causal support of the advanced and retarded Green operators of the massless scalar wave operator $\Box_g=\nabla^\mu\nabla_\mu$ as inputs. Globally hyperbolic means here that the spacetime admits a Cauchy surface crossed exactly once by every inextendible causal curve. Use the real antisymmetric pairing $\sigma_g(f,h)=\int f E_g h\,dV_g$ for real smooth compactly supported test functions. Here $dV_g$ is the metric volume and $E_g$ the difference of retarded and advanced operators, with sign fixed by the convention below.

**Assumption**  Take two independent copies of the scalar Weyl algebra, labeled $+$ and $-$. Within each copy use unitaries $W(f)=\exp(i\Phi(f))$, with

$$
W(f)W(h)=e^{-i\sigma_g(f,h)/2}W(f+h),\qquad W(f)^*=W(-f).
$$

Impose the wave equation in the test-function quotient. Take the subalgebra invariant under $\Phi\mapsto-\Phi$ in each copy as physical. The local subalgebra uses test functions supported within the laboratory. For example $(W(f)+W(-f))/2$ is physical. The sign restriction is imposed on each field as a whole.

**Deduction / Check 153**  For spacelike separated supports causal support gives $\sigma_g(f,h)=0$. Reversing the Weyl factors then gives the same product, also for either sign of each test function. Products, sums and norm limits preserve this commutativity. Independence gives it across copies. Thus the local even algebras commute exactly. This is a statement at fixed self-consistent $g$.

**Check 153**  On a common polynomial domain put $X=\Phi(f),Y=\Phi(h)$ and $[X,Y]=i\sigma_g(f,h)I$, where $[X,Y]=XY-YX$ and $I$ is the identity. Twice using the product rule gives

$$
[X^2,Y^2]=2i\sigma_g(f,h)(XY+YX).
$$

The observable commutator can be noncentral where the pairing is nonzero. Its spacelike zero does not require a frequency cutoff.

## 03  What changes in second quantization?

### For Advanced Placement students

**Deduction / Checks 153, 154**  A preparation can create two quanta of one mode in a single step. Odd changes of the total number in one copy are excluded for the polynomial observables in the particle representation. If the mode already contains pairs, the next step grows stronger at a different rate from that of an elementary bosonic oscillator.

### For first-year graduate students

**Assumption**  In a particle representation take one normalized mode of frequency $\omega>0$ in a stationary example. Let $a,a^\dagger$ obey $[a,a^\dagger]=I$, with number $N_0=a^\dagger a$. In the even oscillator subspace use the pair operators

$$
b^\dagger=(a^\dagger)^2/\sqrt2,\qquad b=a^2/\sqrt2,\qquad H_0=\omega N_0 .
$$

These are mode operators. A single positive-frequency mode need not be localized. Section 2 establishes locality for the physical observables built in spacetime.

**Check 154**  On finite particle vectors, with $j$ a nonnegative integer,

$$
[b,b^\dagger]=2N_0+I,\qquad [H_0,b^\dagger]=2\omega b^\dagger,\qquad
 \|b^\dagger|2j\rangle\|^2=(j+1)(2j+1).
$$

The upward squared norm exceeds that for an elementary creator on $|j\rangle$ by $2j(j+1)$. There is no highest pair level.

**Deduction / Checks 153, 154, 155**  This is an even subalgebra of a conventional field representation. Ordinary two-particle operators already exhibit this enhancement. The proposed physical changes are restriction to even observables and the signed gravitational coupling in section 4. Both copies retain positive Hilbert norms. The gravitational sign is independent of the pair commutator.

![collapse pairs](figures/collapse-pairs.png)

**One-mode transition strengths. Check 154.** The bars give squared norms before normalization. These matrix elements are not probabilities. The horizontal labels count existing pairs or existing elementary excitations respectively.

## 04  A finite source from two quantum states

### For Advanced Placement students

**Deduction / Checks 155, 156**  Start both sectors in the same background. A wave with an independent random sign in the plus sector adds its stress to the gravitational source. Adding it instead to the minus sector subtracts that stress. Adding it to both cancels the two changes. The opposite gravitational signs are a hypothesis.

### For first-year graduate students

**Assumption**  Use identical free massless, minimally coupled fields. In each sector let $W_\pm(x,y)$ now denote the two-point function of a state, distinguished by its two point arguments from a Weyl operator. Choose states with the same short-distance singularity and the same local stress subtraction. Postulate

$$
\mathcal G_{\mu\nu}=8\pi G(T^{\rm other}_{\mu\nu}+\mathcal S_{\mu\nu}),\qquad
 \mathcal S_{\mu\nu}=\langle T_{\mu\nu}\rangle_+-\langle T_{\mu\nu}\rangle_- .
$$

Here $\mathcal G_{\mu\nu}={}^{4}R_{\mu\nu}-g_{\mu\nu}{}^{4}R/2$ is the Einstein tensor. Other matter is conserved within each smooth region. At an interface require continuity of the total normal stress-energy flux. Restrict the difference to a finite sum of $n_{\rm s}$ terms

$$
D(x,y)=W_+(x,y)-W_-(x,y)
       =\sum_{\alpha=1}^{n_{\rm s}}\epsilon_\alpha u_\alpha(x)u_\alpha(y),\quad
 \epsilon_\alpha=\pm1,\qquad \Box_g u_\alpha=0
$$

for smooth real solutions $u_\alpha$.

**Deduction / Checks 155, 156**  Such differences are realizable. Begin with the same centered, sign-invariant free state with the usual short-distance form in both copies. Shift the field by a real solution $u$ or $-u$ with equal probability. These shifts preserve the wave equation and multiply Weyl operators by phases. Convex averaging preserves positivity and cancels the terms linear in $u$. The added two-point kernel is $u(x)u(y)$. Use independent signs for all the modes assigned to each sector.

**Deduction / Checks 155, 156**  Subtract before coincidence. Differentiating $D$ once in each argument, taking $y=x$ and subtracting half the metric trace gives

$$
\mathcal S_{\mu\nu}=\sum_\alpha\epsilon_\alpha T_{\mu\nu}[u_\alpha],\qquad
 T_{\mu\nu}[u]=\nabla_\mu u\nabla_\nu u-\tfrac12g_{\mu\nu}\nabla^\lambda u\nabla_\lambda u .
$$

The same purely geometric subtractions cancel. Smoothness is required of the difference. The individual unsmeared quantum fields need not be defined at points.

## 05  Closing the evolution on initial data

### For Advanced Placement students

**Deduction / Checks 155, 156, 157**  Begin with the shape of space, how it is changing and the initial values and velocities of the waves. The waves determine a source and the metric determines the wave equation. They evolve together. We do not need a precomputed movie of the star.

### For first-year graduate students

**Deduction / Checks 155, 156**  A number state also illustrates the reduction. For an occupied mode $f$ with number $n=2j$ relative to its vacuum, the extra kernel is $n(f(x)\overline{f(y)}+\overline{f(x)}f(y))$. It equals $2n$ times the sum of the real and imaginary mode products. Both are real wave solutions, and the positive coefficient is absorbed into their amplitudes. This follows by expanding $\Phi=fa+\bar f a^\dagger$ for that mode. The gravitational law cannot distinguish states with the same $D$.

**Check 156**  By the product rule and symmetry of the scalar Hessian,

$$
\nabla^\mu T_{\mu\nu}[u]=(\Box_g u)\nabla_\nu u .
$$

Thus the signed sum is conserved. In an orthonormal frame with unit future normal $n^\mu$, write $v=n^\mu\nabla_\mu u$ and $D_i u$ for spatial derivatives. One unsigned wave contributes

$$
\rho_u=(v^2+|Du|^2)/2,\quad T_{ni}=vD_i u,\quad
 S_{ij}=D_i uD_j u+\tfrac12 q_{ij}(v^2-|Du|^2).
$$

Here $D_i$ is the derivative for the positive spatial metric $q_{ij}$, distinct from the two-point kernel $D(x,y)$.

**Assumption**  Take the usual local existence and uniqueness in a hyperbolic gauge for smooth Einstein–wave data as a mathematical input. Choose the common background quantum state on the resulting globally hyperbolic development. In the reduced equations the relative signs multiply lower-derivative sources. The principal metric and scalar wave operators are unchanged. Any additional matter must have its own consistent evolution.

**Deduction / Checks 155, 156, 157**  The reduced initial data consist of $(q_{ij},K_{ij},u_\alpha,v_\alpha)$ and the other matter data, subject to the four constraints. No symmetry of the slice or upper frequency is imposed. This closes a finite-rank class of relative sources. It gives no evolution for arbitrary quantum correlations coupled to quantum geometry.

## 06  The metric and all four constraints

### For Advanced Placement students

**Deduction / Checks 156, 157**  One equation checks the energy and three check the momentum. The other six Einstein equations determine how the bending of the spatial slice changes. Keeping all six is essential even when the initial four tests pass.

### For first-year graduate students

**Assumption**  Use the Einstein equations in spatial form. Set $\kappa=8\pi G$, let $N>0$ be lapse, $X$ shift, and $\partial_0=\partial_t-\mathcal L_X$ with spatial Lie derivative $\mathcal L_X$. Define $K_{ij}=\partial_0q_{ij}/(2N)$, $K=q^{ij}K_{ij}$, and $q=\det q_{ij}$. For the total source set $\rho=T_{nn},\,J_i=T_{ni},\,S_{ij}=T_{ij},\,S=q^{ij}S_{ij}$. Use $R_{ij},R$ for spatial curvature and raise spatial indices with $q^{ij}$. Require

$$
R+K^2-K_{ij}K^{ij}=2\kappa\rho,\qquad D_jK^j{}_i-D_iK=\kappa J_i.
$$

The full evolution, including each wave, is

$$
\begin{aligned}
 \partial_0 q_{ij}&=2NK_{ij},\\
 \partial_0 K_{ij}&=D_iD_jN+N\big[-R_{ij}+2K_{ik}K^k{}_j-KK_{ij}\\
                  &\hspace{42mm}+\kappa(S_{ij}+q_{ij}(\rho-S)/2)\big],\\
 \partial_0 u&=Nv,\qquad \partial_0 v=D_i(ND^iu)-NKv .
\end{aligned}
$$

**Deduction / Check 157**  For $\Pi^{ij}=\sqrt q(K^{ij}-q^{ij}K)/(2\kappa)$, put $F_{ij}=\partial_0K_{ij}$. Differentiating the volume and both inverse metrics gives every momentum rate,

$$
\begin{aligned}
 \frac{2\kappa}{\sqrt q}\partial_0\Pi^{ij}
 &=NK(K^{ij}-q^{ij}K)+F^{ij}-4NK^i{}_kK^{kj}+2NKK^{ij}\\
 &\quad-q^{ij}(q^{kl}F_{kl}-2NK_{kl}K^{kl}).
\end{aligned}
$$

The Lie derivative here acts on a density of weight one.

**Deduction / Checks 156, 157**  For $E=\mathcal G-\kappa T$, the spatial trace-reversed evolution implies $E_{ij}=q_{ij}E_{nn}$. The Bianchi identity and conservation give $\nabla^\mu E_{\mu\nu}=0$. In an orthonormal normal frame its principal equations are $\partial_n E_{nn}=\partial_i E_{ni}$, $\partial_n E_{ni}=\partial_i E_{nn}$. The coefficient matrices are symmetric. The remaining terms are linear homogeneous in the errors. By uniqueness for smooth symmetric hyperbolic systems with zero incoming error, the four initially zero errors remain zero.

## 07  The dust solution forces trapping

### For Advanced Placement students

**Deduction / Checks 158, 159**  Consider a sphere made of freely falling dust. The radial light that tries to escape eventually encounters a shrinking area even in the outward direction. This is a geometric test. Waiting for a distant observer to see the surface cross a particular coordinate radius gives a different question.

### For first-year graduate students

**Assumption**  Use the bound Oppenheimer–Snyder model, a homogeneous ball of pressureless dust matched to Schwarzschild vacuum. Write $d\Omega^2$ for the unit sphere metric and $\tau$ for dust proper time. For $0\le\chi\le\chi_b<\pi/2$, take

$$
ds^2=-d\tau^2+a^2(d\chi^2+\sin^2\chi\,d\Omega^2),\quad
 R=a\sin\chi,\qquad \kappa\rho_{\rm d}=3A/a^3,\quad A>0 .
$$

Here $R$ is areal radius from this section onward, a dot is $d/d\tau$, and $a$ has units of length.

**Checks 158, 159**  Starting from rest at $a=A$, the collapsing branch obeys

$$
\dot a^2=A/a-1,\qquad
 a=\tfrac A2(1+\cos\eta),\qquad \tau=\tfrac A2(\eta+\sin\eta),\quad 0\le\eta<\pi .
$$

Indeed $d\tau/d\eta=a$ and $\dot a=-\tan(\eta/2)$. The future radial null vectors $k_\pm=\partial_\tau\pm a^{-1}\partial_\chi$ have inner product $-2$. Their fractional area rates are

$$
\theta_\pm=\frac{2k_\pm R}{R}
   =\frac2R(\dot a\sin\chi\pm\cos\chi),\qquad
 \frac{R^2}{4}\theta_+\theta_-=\frac{A\sin^2\chi}{a}-1 .
$$

**Deduction / Checks 159, 161**  Define the enclosed mass $m_{\rm enc}$ by $1-2Gm_{\rm enc}/R=\nabla R\cdot\nabla R$. Thus $2Gm_{\rm enc}=A\sin^3\chi$. For $0<\chi\le\chi_b$ and $\dot a<0$ the ingoing expansion is negative. Both are strictly negative, making a future trapped sphere, exactly when $R<2Gm_{\rm enc}$. Any positive rescaling of a null normal preserves this sign.

**Check 159**  For $\chi_b=\pi/6$ the outgoing expansion reaches zero at $a=A/4$, $\eta=2\pi/3$, $\tau=A(\pi/3+\sqrt3/4)<\pi A/2$. At $a=A/8$ the two values $R\theta_\pm=-\sqrt7\pm\sqrt3$ are negative. Nearby interior spheres also pass this strict test. Exact reproduction of this dust spacetime and removal of its trapped surfaces are incompatible.

## 08  Changing the source before the crossing

### For Advanced Placement students

**Deduction / Checks 155, 156, 158**  As the radius halves, dust density grows eightfold. The magnitude of a spatially uniform scalar velocity grows eightfold as well, so its squared contribution grows by a factor of 64. Giving this contribution the opposite gravitational sign lets it become important late in contraction.

### For first-year graduate students

**Assumption**  Retain the interior form of the metric and separately conserved dust. In the minus sector introduce one homogeneous smooth displacement $h(\tau)$ with zero spatial gradient. Use the relative-state prescription of section 4 and a constant $B>0$ of dimension length to the fourth power. Prescribe

$$
a^3\dot h=\sqrt{6B/\kappa},\qquad
 \kappa\rho=3A/a^3-3B/a^6,\qquad \kappa p=-3B/a^6 .
$$

Here $p$ denotes isotropic pressure. The first equation is the homogeneous wave equation integrated once. The interior scalar contribution is used as an effective confined source. Boundary physics is discussed in sections 11 and 15.

**Checks 156, 158**  For the closed homogeneous metric the Einstein tensor has normal entry $3(1+\dot a^2)/a^2$, zero time–space entries and spatial entries $-q_{ij}(1+\dot a^2+2a\ddot a)/a^2$. The equations are

$$
\boxed{\dot a^2=\frac A a-\frac B{a^4}-1,\qquad
        \ddot a=-\frac A{2a^2}+\frac{2B}{a^5}.}
$$

The second equation follows from the spatial components even at a turn, where division by $\dot a$ would fail. Conservation gives $\dot\rho+3(\dot a/a)(\rho+p)=0$.

**Deduction / Checks 157, 158**  In the comoving slicing $N=1,X=0$ put $H=\dot a/a$. Then $K_{ij}=Hq_{ij}$, $R_{ij}=2q_{ij}/a^2$ and $J_i=0$. The scalar constraint becomes $6(a^{-2}+H^2)=2\kappa\rho$. All three momentum constraints reduce to $-2D_i H=0$. The six spatial evolution entries equal the derivative of $a\dot a$ times the unit three-sphere metric, since

$$
\dot a^2+a\ddot a=-2-\dot a^2+\kappa a^2(\rho-p)/2 .
$$

This checks the motion as well as the energy balance.

## 09  A bounce can come too late

### For Advanced Placement students

**Deduction / Checks 159, 160, 164**  Stopping the star at a nonzero radius prevents a zero-radius endpoint in this model. The outgoing light could still start shrinking earlier. To keep the outgoing light strictly expanding, the largest compactness reached anywhere along the way must remain below one.

### For first-year graduate students

**Definition**  Set $s=\sin\chi_b$, $y=a/A$, $\lambda=B/A^4$ and $h_*(y)=1/y-\lambda/y^4$. The symbol $h_*$ denotes a dimensionless function, distinct from the wave $h$. Write $\mathcal C=2Gm_{\rm enc}/R$ for compactness.

**Deduction / Checks 158, 159, 164**  For $\lambda>0$, $\dot a^2=h_*-1$ and

$$
\mathcal C(\chi)=\sin^2\chi\,h_*(y),\qquad
 \frac{dh_*}{dy}=\frac{4\lambda-y^3}{y^5}.
$$

There is one maximum at $y_*=(4\lambda)^{1/3}$, with $h_*(y_*)=3/(4y_*)$. Since $h_*$ goes to minus infinity at zero and tends to zero at infinity, two distinct positive turns exist precisely for $0<\lambda<27/256$. Full contraction between them passes through $y_*$. The boundary is the most compact shell.

**Checks 159, 164**  Cubing its peak value gives

$$
\mathcal C_{\rm max}^3=\frac{27s^6}{256\lambda}.
$$

Hence the band for two turns with strictly positive outgoing expansion throughout contraction is

$$
\boxed{\displaystyle \frac{27s^6}{256}<\lambda<\frac{27}{256}.}
$$

At the lower equality there is a marginal sphere. Below it, with $0<\lambda<27s^6/256$, a strictly trapped sphere occurs during contraction despite a later bounce. At the upper equality the two turns merge.

### Why a high density correction may fail

**Deduction / Checks 159, 164, 166**  For fixed $s$, keeping $B$ fixed while increasing $A$ drives $\lambda$ to zero. Even $B$ proportional to $A^2$, as would occur for a fixed coefficient multiplying dust density squared, eventually fails this test. At the dust crossing $a=As^2$, $\kappa\rho_{\rm d}=3/(A^2s^6)$. The density of a newly marginal boundary sphere can be arbitrarily small. Suppressing only very high density collapse cannot ensure this particular bound for every mass.

## 10  An explicit family at any length scale

### For Advanced Placement students

**Deduction / Checks 159, 160, 161, 164, 166**  Choose the largest radius to be four times the smallest. The surface always remains below the compactness threshold, even though its smallest radius is slightly less than the Schwarzschild radius associated with the mass measured far away. The difference is mass stored outside the surface.

### For first-year graduate students

**Definition**  Take $L>0,\ s=1/2,\ A=85L/21,\ B=64L^4/21$ and $x=a/L$. Write $M=As^3/2$ for the exterior mass in length units. Its physical mass is $M/G$.

**Check 160**  The scale equation factorizes as

$$
\dot a^2=\frac{85}{21x}-\frac{64}{21x^4}-1
    =\frac{(x-1)(4-x)(21x^2+20x+16)}{21x^4}.
$$

The acceleration $L\ddot a$ at $x=1,4$ is $57/14,-27/224$, respectively. The travel time $L\int_1^4 dx/\sqrt{\dot a^2(x)}$ is finite because each endpoint is a simple root of the squared speed. The smooth acceleration equation continues the motion through each turn. Time reversal and uniqueness yield repeated cycles.

**Deduction / Checks 160, 161, 164**  The peak is at $x_*=(256/85)^{1/3}>1$, with $\mathcal C_{\rm max}=255/(336x_*)<1$. The minimum radius $L/2$ is below $2M=85L/168$. The relevant mass at a sphere is the enclosed mass $m_{\rm enc}$, which changes when pressure does work.

![collapse bound](figures/collapse-bound.png)

**Peak compactness. Checks 159–161 and 164.** Contraction proceeds from right to left. The dust comparison uses the same $A,s$ with $B=0$. Each curve starts at its own outer turning point. Only part of the late dust history is shown. The threshold is one.

## 11  Joining the star to its exterior

### For Advanced Placement students

**Deduction / Checks 158, 161, 162**  The dust ball can have empty space immediately outside it because it has no pressure. The modified star has a nonzero surface pressure. Simply pasting the same empty exterior onto the new interior would leave a force imbalance. The next construction lets the exterior carry the needed stress.

### For first-year graduate students

**Assumption**  Assume a spherical, static exterior throughout the cycles with

$$
ds^2=-f(r)dT^2+f(r)^{-1}dr^2+r^2d\Omega^2,\quad
 f(r)=1-\frac{2M}{r}+\frac{Q}{r^4},\quad
 2M=As^3,\quad Q=Bs^6.
$$

Here $T$ is exterior time, $r$ exterior areal radius and $Q$ a length to the fourth power. Use this profile on the full region $r\ge R_b=a s$. Continuing it outside the radii swept by the star is an extra assumption.

**Deduction / Checks 161, 164**  At $r=R_b$ the identity $f=1-s^2h_*(a/A)$ follows from the required boundary mass. The same expression with $a=r/s$ applies at any positive $r$. Section 9 bounds $s^2h_*$ at its global maximum. Therefore $f>0$ everywhere used. Define $c_b=\cos\chi_b>0$, $w=\dot R_b$. The scale equation gives

$$
f(R_b)+w^2=c_b^2,\qquad \dot T=c_b/f(R_b),\qquad
 \ddot R_b=-f'(R_b)/2 ,
$$

where $f'=df/dr$. The last equation follows from the acceleration law, also at either turn.

**Check 161**  The exterior boundary tangent and outward normal in the $T,r$ plane are $V=(c_b/f,w)$ and $n_b=(w/f,c_b)$. Their norms squared are $-1,+1$ and their inner product is zero. The induced metric is $-d\tau^2+R_b^2d\Omega^2$ on each side.

**Deduction / Checks 158, 161**  The exterior radial geodesic equation is $\ddot R_b+f'/2=0$ with conserved $f\dot T=c_b$. The interior comoving line is also geodesic. Thus the proper-time entry of the boundary extrinsic curvature is zero on both sides. Its angular part is $R_b\,n_b(R_b)$ times the unit sphere metric. The outward unit normal derivative of areal radius is $c_b$ outside and $a^{-1}\partial_\chi(a\sin\chi)=c_b$ inside. Both fundamental forms agree, so the joined Einstein equations require no thin shell of stress.

## 12  The cost of the exterior stress

### For Advanced Placement students

**Deduction / Checks 161, 162**  During contraction some of the mass enclosed by the star moves out of the accounting for its interior. The total mass seen far away stays constant. One can check the balance using the work done by the radial pressure. This is a moving boundary through a static exterior profile.

### For first-year graduate students

**Check 162**  In the order $T,r,\theta,\varphi$, where the last two entries are angles on the unit sphere, the mixed Einstein tensor satisfies

$$
\mathcal G^T{}_T=\mathcal G^r{}_r=\frac{rf'+f-1}{r^2},\qquad
 \mathcal G^\theta{}_\theta=\mathcal G^\varphi{}_\varphi=\frac{f''}{2}+\frac{f'}r .
$$

All off-diagonal entries vanish. Substitution of the exterior metric yields

$$
\kappa T^\mu{}_\nu=\frac{3Q}{r^6}\operatorname{diag}(-1,-1,2,2).
$$

The density $\rho_e=3Q/(\kappa r^6)$ gives radial pressure $p_r=-\rho_e$ and angular pressure $p_t=2\rho_e$. Radial conservation reduces to $p_r'+2(p_r-p_t)/r=0$, since $\rho_e+p_r=0$.

**Deduction / Checks 158, 161, 162**  The time-radial block is proportional to the metric, so its flux $T(V,n_b)$ vanishes. Its normal stress is $-3Q/(\kappa R_b^6)=-3B/(\kappa a^6)=p$, exactly the interior pressure. For the enclosed mass $m_{{\rm enc},b}$ at the moving edge and fixed total mass length $M$,

$$
Gm_{{\rm enc},b}=M-\frac{Q}{2R_b^3},\qquad
 \frac{d m_{{\rm enc},b}}{d\tau}=-4\pi R_b^2p\,\dot R_b .
$$

The normal stress mismatch with vacuum would be nonzero for $B>0$. The boundary match is part of the solution.

### A local interpretation and its limit

**Deduction / Checks 162, 166**  For a purely magnetic nonlinear field take $X=F_{\mu\nu}F^{\mu\nu}/4=P^2/(2r^4)$ and Lagrangian $-\rho(X)=-\alpha X^{3/2}$, with magnetic flux parameter $P$. Its algebraic pressures are $-\rho$ and $2X\rho_X-\rho=2\rho$. Choosing $\alpha(P^2/2)^{3/2}=3Q/\kappa$ gives this exterior stress. Here $X$ is a field invariant, unrelated to the shift.

**Assumption**  A microscopic magnetic source, its boundary current and a quantum derivation of the exterior from the two scalar sectors are **NOT COMPUTED**. The solution above uses the effective stress itself.

## 13  Testing a surface of any shape

### For Advanced Placement students

**Deduction / Checks 159, 163, 165**  A distorted trapped surface might evade a test made only on round spheres. Label every outgoing light front by a time that increases from one front to the next. A closed surface must touch a front with the earliest label on that surface. At this point the outgoing front is expanding. The signs required for a trapped surface would make the label bend down, contradicting a minimum.

### For first-year graduate students

**Definition**  An optical function $U$ has null gradient. Choose it so that $\nabla U=-\alpha k$, with $k$ future outgoing radial null and $\alpha>0$. For a smooth compact spacelike two-surface $\mathcal S_2$ without boundary, use an orthonormal tangent basis $e_1,e_2$. Its mean curvature vector is $\mathcal H=\sum_i(\nabla_{e_i} e_i)^\perp$. The expansion along a future null normal $\ell$ is $-g(\ell,\mathcal H)$ by differentiating orthogonality.

**Deduction / Checks 163, 165**  In the normal plane expand $\mathcal H$ in the two independent future null normals. Their inner product is strictly negative. If both expansions are negative, the inner products with $\mathcal H$ are positive, so both coefficients are negative. Thus $\mathcal H$ is past timelike. Assume first that a minimum of $U|_{\mathcal S_2}$ occurs at a regular point with $R>0$. The tangent vectors lie in the null level. Each is an angular vector plus a multiple of $k$. Their angular parts form an orthonormal basis. Since $g(\nabla U,\nabla U)=0$, the Hessian annihilates $k$. For a metric with angular block $R^2d\Omega^2$, differentiating that block gives the angular Hessian $g(\nabla U,\nabla R)/R$ times the angular metric. Thus

$$
\Delta_{\mathcal S_2} U
  =\operatorname{tr}_{\mathcal S_2}\nabla^2U+g(\nabla U,\mathcal H)
  =-\frac{2\alpha k(R)}R+g(\nabla U,\mathcal H) .
$$

Here $\Delta_{\mathcal S_2}$ is the trace of the intrinsic Hessian. Its value at a minimum is nonnegative.

**Deduction / Checks 159, 163, 164**  Where $k(R)>0$, the first term is negative. For a future trapped surface the second is also negative, since the gradient is past null and $\mathcal H$ past timelike. This contradiction excludes the minimum. The argument needs a single outgoing label valid across the entire surface. The next section constructs it and treats the two places where differentiability needs care.

## 14  A global outgoing light label

### For Advanced Placement students

**Deduction / Checks 161, 163, 164, 165**  A light front crossing the star's edge needs the same label inside and outside. We calibrate the two clocks along the edge. No outgoing light ray stalls there. The center requires a separate test because a radius has a sharp point at zero.

### For first-year graduate students

**Deduction / Checks 158, 161, 164, 165**  Outside use the retarded time $U=T-r_*(r)$, where $dr_*/dr=1/f$. Then $\nabla U=-(f^{-1},1)$ in $T,r$ coordinates and the future outgoing generator increases $r$. Inside define $d\eta=d\tau/a$ and $U=F(\eta-\chi)$. This $\eta$ is the conformal time of the new star. Choose $F$ by

$$
F(\eta(\tau)-\chi_b)=T(\tau)-r_*(R_b(\tau)).
$$

The periodic continuation keeps $L\le a\le4L$, hence $\eta$ spans the real line. On the boundary

$$
V(U)=\frac{c_b-w}{f}=\frac1{c_b+w},\quad
 n_b(U)=\frac{w-c_b}{f}=-\frac1{c_b+w},\quad
 F'=\frac a{c_b+w}>0.
$$

The inequality uses $f=c_b^2-w^2>0$. Values and first derivatives match. Inside, $k=\partial_\tau+a^{-1}\partial_\chi$ satisfies $k(R)=\dot a\sin\chi+\cos\chi>0$ by the compactness bound.

**Deduction / Checks 161, 163, 165**  **At the join.** Use coordinates normal to the timelike boundary. Equality of the two fundamental forms makes the metric continuously differentiable there. The optical label is continuously differentiable and piecewise smooth. Its two limiting Hessians agree on the tangent space to a null level. Both annihilate the common null generator and have the same angular part because $R,\nabla R,\nabla U$ agree. At a surface minimum every tangent lies in that level. The second-order Taylor expansions on the two sides therefore give the same restricted trace, and the negative trace contradiction still applies.

**Deduction / Checks 163, 165**  **At the center.** Use regular spatial coordinates with radial distance $\chi$ in the unit three-sphere metric. Along a surface curve leaving the center with nonzero spacelike tangent, write the conformal time component as $v$ and spatial speed as $d$. Then $|v|<d$. The forward derivative of $\eta-\chi$ is $v-d<0$. Since $F'>0$, the label decreases. A minimum cannot occur here either. This excludes every smooth compact future trapped two-surface in the stated joined model.

## 15  What is established and what is assumed

### For Advanced Placement students

**Deduction / Checks 158, 159, 160, 164**  In the original dust model the outgoing expansion changes sign. In the modified example the source changes before this happens. The distinction matters. A different quantum description of the very same distances and light fronts could never reverse the signs in this graph.

![collapse rays](figures/collapse-rays.png)

**The unmodified Oppenheimer–Snyder boundary. Checks 158 and 159.** For $\chi_b=\pi/6$, the two scaled expansions are $-v\pm\sqrt3$, with $v=\tan(\eta/2)$. The shaded interval shown after $v=\sqrt3$ has two negative expansions. The graph stops at $v=3$ while the collapse continues.

### For first-year graduate students

**Deduction / Checks 153, 155, 156, 157, 158, 162, 166**  There are three distinct claims. Causal commutativity is exact for the local even observables on each smooth globally hyperbolic metric. A self-consistent signed mean source evolves the classical metric for the specified class of smooth data. The joined star is an effective Einstein solution with a confined interior contribution and an assumed exterior material. Its homogeneous scalar has zero outward normal derivative. The joined stress is conserved across the interface. These statements do not construct a global quantum state with that interface.

**Assumption**  The negative source violates the ordinary positive-energy interpretation. Stability, a microscopic boundary law, nonlinear measurement consistency and causal response of the coupled quantum state to interventions are **NOT COMPUTED**. No universal particle basis or conserved Hamiltonian is assumed on a general spacetime. The result does not eliminate trapping from the original dust solution or from arbitrary spacetimes.

## 16  Verification record

### For Advanced Placement students

**Source**  The programs compare exact integers after clearing denominators. A second symbolic route differentiates the two metrics. The counts describe the amount of arithmetic. The arguments using arbitrary functions, causal support and minima are mathematical deductions or explicit inputs.

| Check | Subject | Comparisons per run |
|---|---|---|
| 153 | Quadratic observables and commuting inputs | 1600 |
| 154 | Pair ladder and energy spacing | 340 |
| 155 | Common subtraction and relative kernels | 12500 |
| 156 | Local conservation and projections | 288 |
| 157 | Metric momentum and Bianchi system | 720 |
| 158 | Closed interior and source balance | 2048 |
| 159 | Dust contraction and the two expansions | 74 |
| 160 | Two turning points and accelerations | 38 |
| 161 | Boundary motion, normals and pressure work | 405 |
| 162 | Exterior tensor and normal stress | 384 |
| 163 | Optical Hessian and tangent planes | 5000 |
| 164 | Peak compactness and parameter interval | 62 |
| 165 | Matching the optical label | 324 |
| 166 | Magnetic stresses and scale dependence | 147 |

### For first-year graduate students

**Source**  Each of Rust, C, C++, Python, Ruby and Wolfram Language completed **23,930** new component comparisons and **319,692** in total. These six runs evaluate the same arithmetic instructions. Independent Wolfram calculations include polynomial operators, the Einstein tensors, the exact dust history and the joined optical slopes. The local calculation snapshot is

`befed231ed438c2431bc1499866d33d3e55d126f`.

**Source**  Check 153 tests algebraic cancellation at zero pairing. Finite propagation is an input. Check 157 tests the pointwise derivative and principal matrix. Smooth Cauchy existence and uniqueness are inputs. Checks 163 and 165 test angular contractions and optical slopes. Compactness of a candidate surface and the differential test at a minimum enter the proof separately. No numerical time integrator was used.

## 17  Provenance and reproduction

### For Advanced Placement students

**Source**  The question supplied J. Robert Oppenheimer and Hartland Snyder, *On Continued Gravitational Contraction*, [DOI 10.1103/PhysRev.56.455](https://link.aps.org/doi/10.1103/PhysRev.56.455), and a [model overview](https://en.wikipedia.org/wiki/Oppenheimer%E2%80%93Snyder_model). I did not open either link or search for sources. I used the closed homogeneous dust model as the starting assumption and derived the signs and matching conditions directly. The alternative source and exterior are proposals. Historical originality is unverified.

### For first-year graduate students

### Conventions

**Definition**  The two signs on a quantum state label independent fields. The signs on $\theta_\pm$ label outward and inward light. $T_{\mu\nu}$ denotes stress and $T$ the exterior time coordinate. $R$ in the Cauchy equations is the spatial curvature scalar. From section 7 it is areal radius. $M$ is a length, $m_{\rm enc}$ a physical enclosed mass, and $Q$ an exterior metric coefficient. The dust parameter $\eta$ is fixed by the cycloid. In the new interior its counterpart is defined by integrating $d\tau/a$. $v$ denotes the normal derivative of the scalar in sections 5–6, a tangent component in section 14 and the plotted contraction speed only in section 15.

### Commands on the configured Mac

**Source**  Run the first two commands from the project root for the full calculation. Each implementation has a verification function taking a path to the arithmetic stream. The remaining commands reproduce the Rust run separately.

**Run**  `source my-venv/bin/activate`

**Run**  `DIRECT_WOLFRAM_KERNEL=1 make verify`

**Run**  `python checks/program.py /tmp/context-instructions`

**Run**  `cd checks/rust`

**Run**  `/Users/nsh/.cargo/bin/cargo build --offline`

**Run**  `/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions`

**Run**  `cd ../..`

### Corrections and review

**Source**  I split a large input literal for the C++ parser, fixed a factor of four in an auxiliary compactness test and isolated the three scalar symbol entries from earlier matrix variables. I reran the corrected checks. Review clarified the momentum sign, frame convention, turning-point test, total boundary flux and distinction between marginal and trapped spheres. In the activity record compare the assignments and replies for /root/causal_terms on terminology and /root/causal_audit and /root/causal_master on the two editions and their evidence.
