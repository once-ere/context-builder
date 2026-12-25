# Preserving the Einstein constraints

## 01  Preserving the Einstein constraints

### For Advanced Placement students

**Definition**  Einstein's equations include four tests on a snapshot of the universe. One checks how spatial curvature, expansion and energy fit together. Three check the flow of momentum. A movie can start with a valid frame and still fail at the next one. The question is whether the evolution can pass all four tests at every energy.

**Deduction / Checks 123, 125, 126, 127, 128, 129, 130, 132**  **The repair.** Remove the force that acts on the coordinate grid itself. Classically I use the Einstein evolution on admissible data. For the quantum model I change which quantities are independent. I build a complete snapshot by solving the four tests for almost every input list. The exceptional lists have probability zero. The same reconstruction works at arbitrarily high generator energies.

### For first-year graduate students

**Deduction / Checks 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133**  **Result.** For smooth classical initial data I obtain constraint propagation for as long as a smooth Einstein development exists. For a modified quantum theory I construct a family of inhomogeneous states with positive reconstructed expansion, a separate static flat sector, and unitary evolution. On the specified physical space the full nonlinear constraint residuals are zero operators at every clock time. The instantaneous generator of this positive-trace sector is positive and unbounded above. No restriction on its spectral energy is used.

**Assumption**  **Price of the repair.** The quantum model assigns simultaneous values to the reconstructed metric, matter and their Einstein momenta at a given time. These quantities commute at equal time. Quantum creation and annihilation operators act on the independent input modes. This changes the canonical quantum algebra. Here expansion labels the assigned trace of the curvature of a slice in spacetime. Its relation to measured growth is an open issue. The construction uses a preferred constant-mean-curvature clock, specified coordinate charts and a positive spatial smoothing length for the inputs.

**Deduction / Checks 129, 133, 134**  The result concerns the actual four initial-data expressions in that algebra. It gives no representation of unrestricted quantum changes of time slicing. A separate homogeneous calculation preserves the usual canonical commutators. The general quantum relation between the reconstructed momenta and spacetime velocities, the full Einstein evolution equations and a complete physical unification are **NOT COMPUTED**.

### Reading guide

**Definition**  Count sections locally from this page. Sections 2–4 cover the classical repair and flat regression test. Sections 5–8 solve the nonlinear equations and give an exact wave. Sections 9–13 construct the quantum model. Section 14 tests ordinary canonical quantization. The remaining sections describe scope, evidence and reproduction.

## 02  The four equations we must keep

### For Advanced Placement students

**Definition**  A spatial metric is a symmetric matrix that turns a displacement into a squared distance. Its momentum encodes the rate and direction of deformation in classical gravity. A scalar field assigns a single real number to each point. The same four equations will test both the classical snapshots and the quantum data.

### For first-year graduate students

**Definition**  Use a compact three-dimensional space without boundary, a three-torus for explicit constructions. Set the speed of light, the reduced Planck constant and $16\pi G_N$ equal to one, with $G_N$ Newton's constant. Use the spatial line element $q_{ij}dx^i dx^j$, positive definite, and $q=\det(q_{ij})$. Raise and lower indices $1,2,3$ with $q^{ij},q_{ij}$. Repeated spatial indices are summed. Write $\Pi^{ij}$ for a symmetric momentum density of weight one and $\Pi=q_{ij}\Pi^{ij}$. Write $\phi$ for the real massless scalar and $p$ for its momentum density.

**Assumption**  Keep the Einstein constraints in Arnowitt–Deser–Misner (ADM) form with zero cosmological constant,

$$
\begin{aligned}
 C&=\frac{\Pi^{ij}\Pi_{ij}-\Pi^2/2+p^2/2}{\sqrt q}
       +\sqrt q\left(-R+\tfrac12 q^{ij}\partial_i\phi\,\partial_j\phi\right)=0,\\
 D_i&=-2q_{ij}\nabla_k\Pi^{jk}+p\,\partial_i\phi=0 .
\end{aligned}
$$

Here $\partial_i=\partial/\partial x^i$, and $\nabla_k\Pi^{jk}=\partial_k\Pi^{jk}+\Gamma^j_{ka}\Pi^{ak}$. Use the torsion-free metric derivative and curvature convention

$$
\begin{aligned}
 \Gamma^a_{ij}&=\tfrac12 q^{ab}(\partial_i q_{bj}+\partial_j q_{bi}-\partial_b q_{ij}),\\
 R&=q^{ij}(\partial_a\Gamma^a_{ij}-\partial_j\Gamma^a_{ia}
          +\Gamma^a_{ab}\Gamma^b_{ij}-\Gamma^a_{jb}\Gamma^b_{ia}).
\end{aligned}
$$

**Definition**  For a smooth lapse $N$ and shift vector $X$, put $H[N]=\int NC\,d^3x$ and $D[X]=\int X^iD_i\,d^3x$. The lapse sets the local normal rate of advance. The shift slides spatial coordinates. Classically let the generator be $H[N]+D[X]$. Use the canonical Poisson bracket, pairing $q_{ij}$ with $\Pi^{ij}$ symmetrically and $\phi$ with $p$. For functions $F,G$ each pair $Q,P$ contributes $\int(F_QG_P-F_PG_Q)d^3x$, with subscripts denoting functional derivatives.

## 03  Classical propagation without an energy expansion

### For Advanced Placement students

**Deduction / Check 123**  The key is to express the time derivative of each test using the tests themselves. If the tests are initially zero, the resulting smooth propagation system keeps them zero. A correction whose value alone vanishes could still exert a force. Its first variation has to be checked.

### For first-year graduate students

**Deduction / Check 123**  Integrating $D[X]$ by parts gives $\int(\Pi^{ij}\mathcal L_Xq_{ij}+p\mathcal L_X\phi)d^3x$, where $\mathcal L_X$ is the tensor derivative along the flow of $X$. Its canonical action is spatial transport. Commuting the two transports and integrating a transported density yield

$$
\{D[X],D[Y]\}=D[[X,Y]],\qquad
 \{D[X],H[N]\}=H[X^i\partial_i N].
$$

Here $[X,Y]^i=X^j\partial_jY^i-Y^j\partial_jX^i$.

**Deduction / Check 123**  For $\{H[N],H[M]\}$ terms proportional to $NM$ cancel. The lapse-derivative part of the curvature variation is $\sqrt q(q^{ij}\Delta N-\nabla^i\nabla^jN)$, with $\Delta=\nabla^i\nabla_i$. Contract it with $2M(\Pi_{ij}-q_{ij}\Pi/2)/\sqrt q$. In three dimensions the trace cancels, leaving $-2M\Pi^{ij}\nabla_i\nabla_j N$. Antisymmetrize and integrate once. The two first derivatives contracted against a symmetric tensor cancel. The scalar contributes $p\nabla^i\phi(N\partial_iM-M\partial_iN)$. Thus

$$
\{H[N],H[M]\}=D[q^{ij}(N\partial_j M-M\partial_j N)] .
$$

**Deduction / Check 123**  For prescribed $N,X$ independent of the canonical variables, dualizing the brackets gives

$$
\dot C=\mathcal L_X C+\partial_i(Nq^{ij}D_j)+q^{ij}D_j\partial_iN,\qquad
 \dot D_i=\mathcal L_X D_i+C\partial_iN .
$$

For the density $C$, $\mathcal L_X C=\partial_j(X^j C)$. For $D_i$ add $D_j\partial_i X^j$ to $\partial_j(X^jD_i)$. This is triangular in spatial derivatives. In the special gauge $N=1,X=0$, $\dot D_i=0$ and $\dot C=\partial_i(q^{ij}D_j)$.

**Deduction / Check 123**  For general slicing prescribe $\nu$ of density weight minus one. Vary $N=\nu\sqrt q$ with the metric and evaluate it along the trajectory. This specifies the repaired continuation off the surface. It changes the vector field there by a term proportional to $C$, leaving constrained motion unchanged. The extra terms are $N\Pi C/(2\sqrt q)$ in $\dot C$ and $\sqrt q\,\partial_i(\nu C)$ in $\dot D_i$. They follow from $\delta N=Nq^{ij}\delta q_{ij}/2$ and integration by parts. Apart from shift transport, the principal matrix for a covector $\xi$ is

$$
N\begin{pmatrix}0&(q^{-1}\xi)^T\\ \xi&0\end{pmatrix},
 \qquad S=\operatorname{diag}(1,q^{-1}),
$$

where $q^{-1}$ here denotes the inverse matrix. Multiplying by the positive $S$ makes it symmetric. The integral of $(C^2+q^{ij}D_iD_j)/\sigma$ for a fixed positive volume density $\sigma$ has derivative bounded in absolute value by a bounded coefficient times itself, by integration by parts on each compact smooth time interval. Zero initial error stays zero. No continuation beyond a singularity is assumed.

**Deduction / Check 123**  An optional smooth quadratic form in the exact residuals has zero first variation at $C=D_i=0$. I set its coefficient to zero. No blurred version of the constraint generator is retained.

## 04  Retesting a stretched coordinate on flat space

### For Advanced Placement students

**Deduction / Check 132**  Put uneven marks on a ruler. The gaps vary, but the total length and the intrinsic geometry do not. The failed law assigned a restoring force to the marks. With the replacement law the evenly and unevenly marked versions both stay still.

### For first-year graduate students

**Definition**  On a torus with period $2\pi$ take positive $f(z)$, metric $dx^2+dy^2+f(z)^2dz^2$, zero momenta and constant scalar. Its invariant longitudinal circumference is $L_f=\int_0^{2\pi} f(z)\,dz$. Use $Z=\int_0^z f(u)\,du$ modulo $L_f$. This handles the earlier exponential example $f=e^{v/\sqrt2}$ as well as $f=1+a\cos(kz)$, $|a|<1$, $k$ a positive integer.

**Deduction / Checks 123, 132**  In $Z$ the metric is constant. In $z$ the only possible connection is $\Gamma^3_{33}=f'/f$, whose derivative and square terms cancel separately in the Ricci tensor. Thus $C=D_i=0$. For unit lapse and zero shift, the first derivatives of the momentum-quadratic terms vanish. The integrated curvature variation contains the zero Einstein tensor and a boundary divergence. The scalar is constant. All canonical velocities are zero for any such $f$.

**Check 132**  For comparison, in logarithmic coordinate $v=\sqrt2\log f$, the old mismatch in one longitudinal mode of amplitude $v_k$ had quadratic energy $\tfrac12 k^2(1-d)v_k^2$, where $d=e^{-\ell^2 k^2}$ and $\ell>0$. Its force was $-k^2(1-d)v_k$. That term is absent from the new generator. Varying coefficients of penalties with zero first variation could never cancel it.

![constraint flat](figures/constraint-flat.png)

**Coordinate test. Checks 123 and 132.** Left, $f=1+\cos(z)/2$ and its mean. Right, the magnitude of the old linear force divided by $k^2|v_k|$, and the replacement force in the same units. The curves show the formulas at continuous arguments.

## 05  Solve first, then quantize

### For Advanced Placement students

**Definition**  Separate how space changes shape from how its volume changes. On each snapshot require the same fractional expansion rate at every point. Different points can still have different shapes, wave amplitudes and matter densities. A single number describing the expansion now labels the frame.

### For first-year graduate students

**Definition**  Use $K^{ij}=(\Pi^{ij}-q^{ij}\Pi/2)/\sqrt q$, $\tau=q_{ij}K^{ij}$, $A^{ij}=K^{ij}-\tau q^{ij}/3$. Use the classical sign convention $\dot q_{ij}-\mathcal L_Xq_{ij}=2NK_{ij}$. Fix $\tau>0$ constant in space. This is constant mean curvature (CMC). Set $T=-4\tau/3<0$, $T(t)=-T_0 e^{-t}$ with $T_0>0$, and $c_T=2\tau^2/3=3T^2/8$. The real parameter $t$ is a logarithmic clock.

**Check 124**  Then $\Pi^{ij}=\sqrt q(A^{ij}-2\tau q^{ij}/3)$ and $\Pi=-2\tau\sqrt q$. The gravitational kinetic part of $C/\sqrt q$ is $(\Pi^{ij}\Pi_{ij}-\Pi^2/2)/q=|A|_q^2-2\tau^2/3$. With $V=\int\sqrt q\,d^3x$ the trace part of $\int\Pi^{ij}\delta q_{ij}\,d^3x$ is

$$
-\tfrac43\tau\,\delta V=\delta(TV)-V\,\delta T .
$$

Dropping the total variation motivates volume as the generator for York time $T$, and $h_t=(-T)V$ for $t$, since $dT/dt=-T$.

**Definition**  Write $q_{ij}=\psi^4 g_{ij}$ with $\psi>0$, $g=\det g_{ij}$, and $A^{ij}=\psi^{-10}a^{ij}$ with $g_{ij}a^{ij}=0$. In constraint formulas a bar denotes geometry of $g_{ij}$. Hold the matter density $p$ fixed in this transformation and define $P=p/\sqrt g$.

**Deduction / Checks 124, 126**  The trace-free part of the canonical one-form becomes $\int \sqrt g\,a^{ij}\delta g_{ij}\,d^3x$. The $\delta\psi$ term vanishes by tracelessness. The scalar contribution is $\int p\,\delta\phi\,d^3x$. These identities guide the choice of independent inputs. The quantum ordering and the smoothing of those inputs below are extra postulates.

## 06  Three momentum equations and their zero modes

### For Advanced Placement students

**Deduction / Checks 125, 126**  Start with two shapes of a gravitational wave and independent matter data. The momentum equations tell us how to supply the other components. We must also decide what happens to the spatially uniform part. Trying to divide that part by a wave number would divide by zero.

### For first-year graduate students

**Check 126**  The connection change for $u_i=\partial_i\log\psi$ is $2(\delta^i_j u_k+\delta^i_k u_j-g_{jk}g^{il}u_l)$ in $\Gamma^i_{jk}$. In the divergence of $\psi^{-10}a^{ij}$, the derivative weight and the two connection terms give $-10+6+4=0$ times $a^{ij}u_j$. Since $\tau$ is constant, $D_i=0$ becomes

$$
\bar\nabla_j a^{ij}=\tfrac12 P\,g^{ij}\partial_j\phi .
$$

**Assumption**  For a concrete chart use $2\pi$-periodic coordinates. Require invariance under $x\mapsto-x$. Scalar and rank-two components are even, vector components odd. Use the flat reference metric $I$. Let $\mathcal P$ be orthogonal projection on flat transverse traceless (TT) tensors, those with zero flat trace and divergence. Choose $g_{ij}=I_{ij}+h_{ij}$, $h$ TT and small, and prescribe the TT momentum $b=\mathcal P W$, $W^{ij}=\sqrt g\,a^{ij}$. No smallness is imposed on $b,p,\phi$.

**Deduction / Checks 125, 126**  Solve the linear equations for $W$ with its TT part fixed. The other rows are $g_{ij}W^{ij}=0$ and $\partial_j W^{ij}+\bar\Gamma^i_{jk}W^{kj}=p\,g^{ij}\partial_j\phi/2$. At $g=I$ rotate each nonzero Fourier vector to axis 3. After dividing its divergence by $i k$, set the specified third row to $(x_1,x_2,x_3)$. For trace $r$ and TT difference $d=W^{11}-W^{22}$, take

$$
W^{11}=(r-x_3+d)/2,\quad W^{22}=(r-x_3-d)/2 .
$$

The TT part also fixes $W^{12}$. At zero wave number there is no odd constant source. Five trace-free constants and the trace fix all six entries.

**Deduction / Check 125**  Let $H^m$ have squared Fourier norm weighted by $(1+k^2)^m$. For integer $m\ge4$ the displayed inverse is bounded from trace and TT data in $H^m$ and divergence in $H^{m-1}$ to $H^m$. Perturbing the coefficients by small $\|h\|_{H^{m+1}}$ changes the map by a bounded amount tending to zero by the Sobolev product estimates. Choose the radius so the perturbation times the flat inverse has norm below one half and $g$ stays positive. The geometric series proves invertibility with a uniform bound.

## 07  The remaining scalar equation

### For Advanced Placement students

**Deduction / Checks 126, 127**  There is one unknown scale factor at each point. Its equation is nonlinear. A positive lower barrier keeps the solution away from a collapsed metric. An upper barrier keeps it finite. Comparing two proposed solutions shows that they must agree.

### For first-year graduate students

**Checks 124, 126**  The connection change yields $R=\psi^{-5}(-8\bar\Delta\psi+\bar R\psi)$, where $\bar\Delta=\bar\nabla_i\bar\nabla^i$. The two kinetic squares $|A|_q^2$ and $p^2/q$ acquire weight $\psi^{-12}$, and the gradient square weight $\psi^{-4}$. Define

$$
A_0=|a|_g^2+P^2/2,\qquad B_0=\bar R-\tfrac12|\bar\nabla\phi|_g^2.
$$

With $E_T(\psi)=-\psi^5 C/\sqrt q$, the remaining equation is exactly

$$
E_T(\psi)=-8\bar\Delta\psi+B_0\psi+c_T\psi^5-A_0\psi^{-7}=0 .
$$

**Assumption**  Take sufficiently regular inputs, for example smooth inputs, with $A_0\ge0$ and $A_0$ not identically zero. Use the maximum principle, existence for coercive linear elliptic equations on a compact connected manifold, and elliptic regularity. The even chart construction also works at the indicated Sobolev regularity, with identities interpreted weakly when needed.

**Deduction / Check 127**  Choose $\lambda>0$ with $B_0+\lambda\ge1$. Solve $(-8\bar\Delta+B_0+\lambda)w=A_0$. Then $w>0$. At $\epsilon w$ the residual is

$$
A_0[\epsilon-(\epsilon w)^{-7}]+\epsilon w[c_T(\epsilon w)^4-\lambda]\le0
$$

for small positive $\epsilon$. A sufficiently large constant has positive residual. Between these barriers add a constant $M$ big enough that $Mu-B_0u-c_Tu^5+A_0u^{-7}$ is increasing in $u$. Iterating the positive inverse of $-8\bar\Delta+M$ on this right side from below increases to a bounded solution by elliptic compactness.

**Deduction / Check 127**  For a solution $\psi$ and $r>1$,

$$
E_T(r\psi)-r E_T(\psi)=c_T(r^5-r)\psi^5+A_0(r-r^{-7})\psi^{-7}>0 .
$$

At the maximum ratio of a lower solution to a positive upper solution, a ratio above one contradicts the Laplacian sign at contact. This proves comparison and uniqueness. At the maximum of $\psi$, $y=\psi^4$ satisfies $c_T y^3\le\max A_0+\max(0,-\min B_0)y^2$. The resulting polynomial growth bound will control the quantum integrals.

## 08  An exact wave and two ways to break it

### For Advanced Placement students

**Deduction / Check 128**  The example has both a matter wave and a gravitational wave. The positive gradient and tensor contributions vary in opposite ways. Together with the uniform matter momentum they balance the negative expansion term at every point. Deliberately changing one coefficient leaves an error at the crests. Changing another produces a momentum error a quarter cycle away. These are tests of the equations themselves.

### For first-year graduate students

**Definition**  Take $g=I,\ c_T=4,\ \psi=s>0$. Choose any integer $k\ge2s^2$, $k>0$. Write $\theta=kz$, $R_s=s^6$, $p=2R_s$, $\phi=2s^2\cos\theta/k$, $b_3=p\phi/2$, and $\alpha=R_s\sqrt{1-3s^4/k^2}$. Set

$$
a=\operatorname{diag}(\alpha\cos\theta-b_3/2,
                   -\alpha\cos\theta-b_3/2,b_3).
$$

**Checks 126, 128**  Its trace is zero and $2\partial_z b_3=p\,\partial_z\phi$. The other two divergences vanish. The squared tensor norm is $2R_s^2\cos^2\theta$. Thus $A_0=2s^{12}(1+\cos^2\theta)$, $B_0=-2s^4\sin^2\theta$, and

$$
s^7 E_T(s)=s^{12}(4-2\sin^2\theta-2-2\cos^2\theta)=0 .
$$

Direct substitution in the original ADM equations also gives zero. The volume is $(2\pi)^3s^6$. At fixed $s$ the wave number can grow without bound. Increasing $s$ with $k\ge2s^2$ gives unbounded volume at the same clock reading.

**Check 128**  With everything else fixed, increase $\alpha^2$ by $s^{12}$. The ADM density becomes $C=2s^6\cos^2\theta$. In a separate trial replace $b_3$ throughout the tensor by $b_3+s^6\cos\theta$. Then $D_3=2s^6 k\sin\theta$. These deliberate errors have different shapes.

![constraint wave](figures/constraint-wave.png)

**Nonlinear tests. Check 128.** The exact family gives the central line. Each colored curve reports a different deliberate change. The vertical scale divides $C$ by $2s^6$ and $D_3$ by $2s^6 k$.

## 09  Where the quantum rules change

### For Advanced Placement students

**Assumption**  Each wave has two input numbers. The model assigns probabilities to whole lists of those numbers. For almost every list, solve the momentum and scale equations before reading out the geometry. The excluded lists have probability zero. Only independent inputs are blurred. The final constraints use the actual output fields.

### For first-year graduate students

**Definition**  Index a real orthonormal even Fourier basis for the flat TT tensor and scalar inputs by $j$. Include the constant modes. Use one complex coordinate $z_j$ per mode and product Gaussian probability $d\gamma=\prod_j\pi^{-1}e^{-|z_j|^2}d^2z_j$, where $\pi$ here is the circle constant. The Hilbert space $\mathcal F$ is the closure of holomorphic polynomials of finitely many coordinates in $L^2(\gamma)$. Monomials divided by square roots of factorials form the occupation basis. On polynomials, creation is multiplication by $z_j$ and annihilation is $\partial_{z_j}$.

**Assumption**  Choose fixed dimensionless reference units, $\ell>0$, $m=4$, and $\omega_j=\sqrt{1+k_j^2}$ for wave number $k_j$. This weight is a choice of units for each quadrature. With $\rho_j=\exp(-\ell^2 k_j^2/2)$ use

$$
X_j=\rho_j\sqrt{2/\omega_j}\operatorname{Re}z_j,\qquad
 Y_j=-\rho_j\sqrt{2\omega_j}\operatorname{Im}z_j .
$$

Separate tensor and scalar lists by subscripts $g,\phi$. Synthesize fields in the given basis, then use

$$
h=\frac{\epsilon_g X_g}{\sqrt{1+\|X_g\|_{H^{m+1}}^2}},\quad
 b=Y_g,\qquad \phi=X_\phi,\qquad p=Y_\phi .
$$

Choose $\epsilon_g$ inside the uniform inverse radius of section 6. This bounds the conformal metric displacement. It leaves all mode labels and arbitrarily large momenta available.

**Deduction / Checks 125, 127, 129, 130**  Each Sobolev norm of the unsaturated lists has finite moments of every finite order. The sums of polynomial frequency weights times $\rho_j^2$ converge, and the Gaussian moment bounds extend from finite sums by monotone convergence. Thus almost every list defines sufficiently regular fields. The scalar momentum constant has continuous nondegenerate distribution, so $p\equiv0$ is a null event. In particular $A_0\not\equiv0$ almost surely. The same full-measure set works for every finite $t$. The elliptic iteration gives measurable fields. Values on the null set can be assigned using any one valid snapshot.

## 10  Two oscillator families and one joint readout

### For Advanced Placement students

**Deduction / Check 129**  Usually a quantum position and its momentum cannot both be read as ordinary numbers. Here a second oscillator supplies an opposite commutator. The two numbers read out together then commute. The original creation and annihilation rules still hold for each oscillator. This changes which quantities represent the Einstein data.

### For first-year graduate students

**Assumption**  Take the enlarged physical space $\mathcal K=L^2(\gamma)$, equivalently two oscillator families $\mathcal F_+\otimes\mathcal F_-$. At fixed time use multiplication by the reconstructed quantities as the actual ADM observables. Products use their joint spectral calculus, that is, multiplication by the complete pointwise products. No projection is inserted between factors. The second family provides the extra quantum variables needed for these commuting measurements.

**Deduction / Check 129**  For one mode, let $a_+=\partial_z,\ a_-=\partial_{\bar z}$ on polynomials in $z,\bar z$. By Gaussian integration by parts their adjoints are $a_+^\dagger=z-\partial_{\bar z}$ and $a_-^\dagger=\bar z-\partial_z$. Each pair has commutator one, and operators from different pairs commute. The constant is a joint vacuum. Repeated creation gives orthogonal polynomials with leading terms $z^n\bar z^m$ and squared norms $n!m!$. Their triangular span is dense. Finite products give the stated identification for countably many modes.

**Check 129**  Writing $M_f$ for multiplication by $f$, the measured coordinates satisfy

$$
M_z=a_+^\dagger+a_-,\qquad M_{\bar z}=a_++a_-^\dagger,\qquad
 [M_z,M_{\bar z}]=-1+1=0 .
$$

The derivatives here treat $z,\bar z$ as independent polynomial variables. The finite matrix comparisons use only columns away from the truncation boundary.

**Deduction / Check 129**  Let $P_+$ project onto the minus vacuum and $\mathcal Q(f)=P_+ M_f P_+$ on that copy of $\mathcal F_+$, interpreted by forms for unbounded positive symbols. For the occupation state $|n\rangle$,

$$
\mathcal Q(|z|^2)|n\rangle=(n+1)|n\rangle,\qquad
 \mathcal Q(z)\mathcal Q(\bar z)|n\rangle=n|n\rangle .
$$

Consequently solving the classical equations and then multiplying separately compressed quantum observables would be unjustified. The enlarged space and the product rule are essential parts of the repair.

## 11  An interacting generator with no upper bound

### For Advanced Placement students

**Deduction / Checks 124, 128, 130**  The expansion rate acts as a clock. The generator uses the reconstructed volume to set energy costs. Its mean energy and the volume readout are different quantities. Changing a matter wave changes the cost of a gravitational wave. We can raise the mean energy as far as desired while keeping all four tests satisfied.

### For first-year graduate students

**Assumption**  Use the positive symbol $h_t(z)=(-T(t))\int\psi_t^6\sqrt g\,d^3x$. On the plus space define the Hamiltonian $H_t^+$ by the quadratic form

$$
\mathfrak h_t[u]=\int h_t(z)|u(z)|^2\,d\gamma(z),\qquad
 \mathcal D_t=\{u\in\mathcal F_+:\mathfrak h_t[u]<\infty\}.
$$

On the two-family space use $H_t^+\otimes I_-$. The extra family stays idle in this dynamics. The Hamiltonian uses a compression of the whole volume. The metric and constraints use the joint readout. These are separate postulates.

**Deduction / Checks 125, 127, 130**  Put $A_{\max}=\max A_0$ and $B_-=\max(0,-\min B_0)$. The maximum estimate implies

$$
\max\psi^4\le\max\{(2A_{\max}/c_T)^{1/3},\,2B_-/c_T\}.
$$

The uniform momentum inverse bounds $W$ by a constant times $\|b\|_{H^m}+\|p\,g^{-1}d\phi\|_{H^{m-1}}$. Here $d\phi$ is the spatial gradient covector. Metric coefficients and curvature are bounded in the chosen chart. Thus $h_t$ has finite moments of all finite orders. All holomorphic cylinder polynomials belong to the form domain. The graph norm of multiplication by $\sqrt{h_t}$ is complete on the closed holomorphic subspace intersected with its domain. The positive closed form therefore determines a self-adjoint operator.

**Deduction / Checks 127, 130**  Translate the constant scalar momentum by a real amount $R$. A normalized coherent function $u_\zeta(z)=\exp(\bar\zeta z_0-|\zeta|^2/2)$ tilts the Gaussian into a translation by $\zeta$ in that coordinate. Choose imaginary $\zeta$ to produce $R$, leaving $\phi$ unchanged. For each fixed initial list and $|R|\ge 2\max |p|$, the shifted $\min A_0$ is at least $R^2/(8\max g)$ from the scalar term alone. At the minimum of $\psi$, $c_T y^3+\max|B_0|y^2\ge\min A_0$ for $y=\min\psi^4$. Hence the volume tends to infinity. Fatou's lemma makes the coherent means unbounded. This proves spectral unboundedness at every fixed clock reading.

## 12  Why time evolution stays unitary

### For Advanced Placement students

**Deduction / Checks 127, 131**  The energy function can depend on the clock reading. To justify continuous motion, first hold the generator fixed during each short interval. Each step preserves probability. The comparison below ensures that refining the steps gives one reversible evolution. The construction does not assume an energy ceiling.

### For first-year graduate students

**Deduction / Checks 127, 131**  For $\delta\ge0$, advancing from $t$ to $t+\delta$ multiplies $c_T$ by $e^{-2\delta}$. The old $\psi_t$ is a lower solution. Set $r=e^{\delta/2}$. At $r\psi_t$ the positive fifth-power term scales by $r$ and the inverse-power term by $r^{-7}$, making it an upper solution. Therefore

$$
\psi_t\le\psi_{t+\delta}\le e^{\delta/2}\psi_t,\qquad
 e^{-\delta}h_t\le h_{t+\delta}\le e^{2\delta}h_t .
$$

All $\mathcal D_t$ coincide. On compact time intervals the form norms are equivalent. Differences of the polarized forms are bounded by a constant times the time difference times the two common form norms, by the pointwise estimate and Cauchy–Schwarz.

**Deduction / Check 131**  On a partition freeze the Hamiltonian at each left endpoint and use its spectral unitary group. It preserves its own form norm. Changes of frozen time cost at most $e^{2|\delta|}$ in squared form norm. Multiplying these factors gives a uniform bound on every compact interval, also backward. For the same initial form vector $u$, let $v,w$ be two step solutions with maximal step $\eta$. On common subintervals the derivative of $\langle v,w\rangle$ is, up to $i$ and sign, the difference of the two forms on $v,w$. This weak derivative follows by spectral truncation for each frozen operator in its form norm. Its absolute value is at most $C\eta\|u\|_{\rm form}^2$, for an interval-dependent $C$.

**Deduction / Check 131**  Integrating the overlap and using the identical initial data bounds $\|v-w\|^2$ by a constant times $\eta$. Thus refinements converge strongly, uniformly on compact intervals, first on the form domain and then on the full space by density. Reverse products converge by the same estimate. Their limits are inverses. Partition refinement through any intermediate time gives the composition law. This defines a unitary propagator $U_+(t,s)$ for every finite pair of clock readings. Tensor with the identity for the full evolution.

**Deduction / Check 131**  For initial data in the common form domain, uniform form bounds and strong Hilbert convergence imply weak convergence in the form domain at each time. In the integrated evolution equation test against a fixed form vector $f$. Replacing frozen forms by the actual forms costs $O(\eta)$ on compact intervals. Dominated convergence then gives $i\,d\langle f,u(t)\rangle/dt=\mathfrak h_t[f,u(t)]$ weakly, with inner product linear in the second slot.

**Definition**  The time argument $s$ here is an initial clock reading, independent of the amplitude $s$ used in the exact wave. Instantaneous energy means the spectrum of $H_t^+$, with no claim that it is a conserved energy in proper time.

## 13  The quantum preservation theorem

### For Advanced Placement students

**Deduction / Checks 126, 127, 129, 133**  The probability of observing a failed constraint is exactly zero in this model. Opposite errors cannot hide by averaging to zero. Each allowed outcome separately passes the tests. The tests hold for every state at every finite clock time, including after quantum evolution.

### For first-year graduate students

**Deduction / Checks 125, 126, 127, 129, 131, 133**  Let $r_t(z)=(q_{ij},\Pi^{ij},\phi,p)$ denote the reconstruction at clock time $t$. Derivatives in the constraint expressions differentiate the spatial profiles, never the quantum probability amplitudes. By the momentum inverse, the scalar equation and the common full-measure property, the original nonlinear expressions obey

$$
C(r_t(z))(x)=0,\qquad D_i(r_t(z))(x)=0
$$

for all spatial points and all finite times on one set of full measure. Define each residual using the joint multiplication calculus. For any smooth lapse $N$ and shift $X$,

$$
\widehat C_t[N]=M_{\int N C(r_t)\,d^3x}=0,\qquad
 \widehat D_t[X]=M_{\int X^i D_i(r_t)\,d^3x}=0 .
$$

These are zero operators on the whole physical space, including states outside the energy form domain. For a fixed smearing, separate the finitely many summands first on sets where their absolute values are bounded. These sets exhaust the measure space up to a null set. Their sum has the unique bounded zero extension.

**Deduction / Checks 129, 131, 133**  With $U=U_+(t,s)\otimes I_-$, conjugation by the same $U$ transports the joint spectral measure and hence transports products. Both Heisenberg residuals $U^\dagger\widehat C_t[N]U$ and $U^\dagger\widehat D_t[X]U$ vanish. In particular their squared norms on every state are zero. This argument permits an explicitly time-dependent reconstruction. It requires no commutator between a time-independent constraint and a time-dependent Hamiltonian.

**Assumption**  For the old zero-expansion counterexample add a static direct summand $L^2((0,\infty),dL_f)$, with zero generator, constant matter, zero momenta and flat representatives $q=\operatorname{diag}(1,1,(L_f/2\pi)^2)$. All admissible stretched representatives are identified by their circumference. This summand is stipulated separately. No transition between it and the expanding sector is included.

**Deduction / Checks 132, 133**  Both constraints vanish identically on the static summand. Thus the coordinate artifact does not return in this quantum implementation. The theorem is a statement about a reconstructed physical space. There is no assertion of a quantum constraint algebra acting on arbitrary unconstrained geometries.

## 14  A test with ordinary canonical quantization

### For Advanced Placement students

**Deduction / Check 134**  As a separate check, require space to look the same at every point but allow different lengths in its three directions. Use the logarithm of the overall scale as the clock. In this smaller problem the usual quantum rules work, and the energy associated with this clock can be arbitrarily large.

### For first-year graduate students

**Definition**  Take a homogeneous flat torus with diagonal metric, diagonal gravitational momentum and spatially constant scalar and matter momentum. Put $q_{ii}=\exp(2\alpha+2\beta_1 e_{1i}+2\beta_2 e_{2i})$ without summing $i$, with $e_1=(1,-1,0)/\sqrt2$, $e_2=(1,1,-2)/\sqrt6$. Let $m_i=\int q_{ii}\Pi^{ii}d^3x$ without summing, $p_\alpha=2\sum_i m_i$, $p_a=2e_a\cdot m$ for $a=1,2$, and $p_\phi=\int p\,d^3x$. These are the coefficients of $\delta\alpha,\delta\beta_a,\delta\phi$ in the canonical one-form.

**Check 134**  Spatial derivatives vanish, so all momentum constraints hold. Multiplying the uniform scalar constraint integral by $24V$ gives

$$
24V\int C\,d^3x
 =24\left[\sum_i m_i^2-\tfrac12(\sum_i m_i)^2+\tfrac12p_\phi^2\right]
 =-p_\alpha^2+6(p_1^2+p_2^2)+12p_\phi^2 .
$$

Choose the branch $p_\alpha=-\Omega$ with $\Omega=\sqrt{6(p_1^2+p_2^2)+12p_\phi^2}$.

**Assumption**  Quantize this densitized expression with momenta $-i\partial$ on the corresponding coordinates. Use square-integrable physical wave packets in $(\beta_1,\beta_2,\phi)$ at fixed $\alpha$. Fourier transformation uses plane waves with spatial phase $p_1\beta_1+p_2\beta_2+p_\phi\phi$.

**Deduction / Check 134**  In momentum space multiply incoming packets by $e^{-i(\alpha-\alpha_0)\Omega}$. Its modulus is one. On smooth packets of compact momentum support, $i\partial_\alpha\Psi=\Omega\Psi$ gives

$$
(\partial_\alpha^2-6\partial_{\beta_1}^2-6\partial_{\beta_2}^2
                      -12\partial_\phi^2)\Psi=0 .
$$

The multiplier gives unitary evolution on all packets by density. The constraint holds distributionally for general packets. The spectrum of $\Omega$ is $[0,\infty)$ by its essential range. This independent example has no inhomogeneous modes. Its clock and momentum convention are distinct from the doubled construction.

## 15  Interaction and an observable distinction

### For Advanced Placement students

**Deduction / Checks 129, 130**  If gravity and matter were independent, changing the matter momentum would cost the same amount of energy for every gravitational momentum. Here the cost changes. A second test distinguishes the joint measurement from a prescription that discards the extra oscillator after each factor.

### For first-year graduate students

**Checks 124, 130**  Use constant $g=I$, $a=\operatorname{diag}(a_*,-a_*,0)$, constant $\phi$, and $p=P_*$. For $(a_*,P_*)\ne(0,0)$ the constant solution satisfies $c_T\psi^{12}=2a_*^2+P_*^2/2$. The log-clock energy per reference volume $\mathcal V=(2\pi)^3$ and its mixed derivative are

$$
\frac{h_t}{\mathcal V}=\frac{2}{\sqrt3}\sqrt{4a_*^2+P_*^2},\quad
 \partial_{a_*}\partial_{P_*}\frac{h_t}{\mathcal V}
 =-\frac{8a_*P_*}{\sqrt3(4a_*^2+P_*^2)^{3/2}} .
$$

**Deduction / Checks 125, 127, 129, 130**  This difference survives compression in the generator. Near these constant data the constraint inverse is continuous. For the scalar equation its linearization is $-8\bar\Delta+5c_T\psi^4+7A_0\psi^{-8}$ there, with strictly positive constant potential. Local continuity follows by elliptic inversion. A mixed finite difference under two constant-mode translations is therefore nonzero on an open neighborhood. Such a neighborhood has positive Gaussian probability by finite-dimensional support and control of the smoothed tail in Sobolev norm.

**Deduction / Checks 129, 130**  If the generator split into separate tensor and matter forms, this mixed finite difference of every translated coherent expectation would vanish. Such expectations integrate the symbol translated by any finite list of complex shifts. The resulting mixed difference is square integrable by the polynomial bound. Orthogonality to all finite Gaussian shift densities would make it zero almost everywhere. Indeed derivatives in the shifts generate every finite Hermite polynomial, whose span is dense. This contradicts the neighborhood above.

![constraint clock](figures/constraint-clock.png)

**Two operator tests. Checks 129 and 130.** Left, the energy symbol divided by $2\mathcal V/\sqrt3$ for three tensor inputs. The origin is a continuous limit. Right, the means of $M_{|z|^2}$ in $|n\rangle_+|0\rangle_-$ and of the separately compressed product in $|n\rangle_+$. Each plotted value is an expectation.

## 16  Scope, assumptions and provenance

### For Advanced Placement students

**Deduction / Checks 123, 128, 129, 130, 131, 132, 133, 134**  The repair prevents the four errors without banning high energies. It does so by changing the rules for constructing a snapshot. There is still a separate question about the motion connecting snapshots. Passing these four tests alone cannot establish every law of gravity.

### For first-year graduate students

### What is exact

**Deduction / Checks 123, 125, 126, 127, 128, 129, 130, 131, 132, 133**  The classical result applies on smooth developments without a CMC restriction. The quantum construction is local in the space of conformal metrics and uses inversion symmetry on the torus. It includes infinitely many inhomogeneous modes and has no maximum generator energy. The conformal metric bound and the input smoothing are real restrictions. The theorem gives no estimate uniform in the limit $\ell\to0$. High energy here means unbounded spectral support at each clock time. It does not mean that every Einstein initial geometry is represented.

### What remains open

**Assumption**  Use the doubled law as a replacement quantum theory. Its measured Einstein momenta are input-dependent operators. Whether they agree with the extrinsic curvature obtained from the evolving metric and a spacetime lapse and shift is **NOT COMPUTED**. Correspondence of this quantum generator with all classical Einstein histories, changes between arbitrary time slicings, a stable Lorentz-invariant vacuum and observed phenomenology are **NOT COMPUTED**. No measured data are used.

**Deduction / Checks 129, 133, 134**  There is a precise distinction between this result and canonical quantization of unrestricted gravity. The extra oscillator supplies the opposite commutator. Keeping the original canonical pair while multiplying compressed components would lose the joint-product identity. Only the separate homogeneous example in this study retains the ordinary canonical momentum rule for the reduced gravitational coordinates.

### Derivation record

**Source**  I used no external search or literature retrieval for this attempt. The ADM starting equations, linear elliptic facts, Gaussian representation and elementary operator theory are inputs. I derived the scaling, reconstructed wave, comparison estimates and countertests directly. No priority claim is made. An initial calculation checked the unit-lapse case. The final checks include a densitized lapse for general propagation and a quantitative bound for large uniform scalar momentum. Review clarified the null exceptions, the signs in the wave example, which momenta are diagonal, and the distinction between means and individual outcomes.

**Definition**  Notation is local to this study. In scalar factors $q,g$ denote determinants. In matrix equalities, inverses and norm subscripts they denote the respective metrics. A tensor norm contracts all indices with the indicated metric or its inverse. $p$ is matter momentum density. $K^{ij}$ is the expansion tensor. $T$ is York time. $C$ and $D_i$ always denote the original constraints. $z$ labels a spatial coordinate in the wave example and a complex oscillator coordinate in the Gaussian construction. $M_f$ denotes a multiplication operator. $H[N]$ is a smeared classical constraint, distinct from the physical generator $H_t^+$.

## 17  Reproducing the checks

### For Advanced Placement students

**Source**  Each comparison checks one integer equality. The programs share a list of arithmetic instructions. A separate symbolic calculation starts from the equations. The printed arguments justify statements about all energies and infinitely many modes. Sample counts measure arithmetic work.

| Check | Subject | Comparisons per run |
|---|---|---|
| 123 | Lapse, shift and constraint propagation | 16416 |
| 124 | Trace split and clock coefficient | 315 |
| 125 | Momentum inversion and the TT data | 10935 |
| 126 | Conformal divergence and curvature | 216 |
| 127 | Barriers, comparison and maximum bound | 360 |
| 128 | Exact wave and both negative controls | 672 |
| 129 | Doubled oscillators and compressed products | 1110 |
| 130 | Volume and mixed derivative | 372 |
| 131 | Clock and form comparisons | 144 |
| 132 | Flat coordinate regression | 240 |
| 133 | Products under common unitary conjugation | 336 |
| 134 | Homogeneous canonical quantization | 7203 |

### For first-year graduate students

**Source**  Rust, C, C++, Python, Ruby and Wolfram Language each completed **38,319** new comparisons, **263,276** overall per implementation. The function $\mathrm{verify}(\mathrm{path})$ reads triples for constants, addition, multiplication and equality. The independent symbolic tests are extra. The local calculation commit is

`2a7e2c053ffea659e58e527f996abf3b7bc9061e`.

**Source**  Run from the project root. The first two commands verify all implementations, building the C program with CMake and Rust with Cargo. The rest repeat Rust separately.

**Run**  `source my-venv/bin/activate`

**Run**  `DIRECT_WOLFRAM_KERNEL=1 make verify`

**Run**  `python checks/program.py /tmp/context-instructions`

**Run**  `cd checks/rust`

**Run**  `/Users/nsh/.cargo/bin/cargo build --offline`

**Run**  `/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions`

**Run**  `cd ../..`

**Source**  In the activity record match each assignment with its reply. The terminology reviewer is /root/constraint_terms. The two document reviewers are /root/constraint_audit and /root/constraint_master.
