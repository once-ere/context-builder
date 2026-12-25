# Quantum correlations and nonlinear gravity

## 01  Which correlations does gravity need?

### For Advanced Placement students

**Deduction / Checks 221, 222, 223, 233**  **Keep the outcomes together.** At one point, space can stretch in two directions together, or stretch in one and contract in the other. Each direction separately can have identical statistics in both cases. Gravity distinguishes them. My rule keeps the entire joint outcome until after computing the gravitational field. It recovers the missing effect of opposite velocities, even when their average is zero.

**Deduction / Checks 224, 225, 226, 227, 228, 229, 230**  I let waves travel anywhere in space. A specially chosen stress makes small disturbances die away. It keeps the total mass fixed and permits any direction or shape of disturbance within a stated size limit. For each mass I choose a corresponding size for the star.

**Deduction / Checks 231, 232, 234**  A second test sets a limit. Under a time-independent unitary evolution with a finite energy band, a fixed bounded observable in a fixed state cannot give a nonzero signal that decays exponentially forever.

### For first-year graduate students

### Results and hypotheses

**Assumption**  Use four spacetime dimensions, signature $(-+++)$, $c_{\rm light}=\hbar=1$, Newton constant $G>0$, $\kappa=8\pi G$, zero cosmological constant and $G_{\mu\nu}=\kappa T_{\mu\nu}$. Keep physical mass $m>0$ and length $M=Gm$ constant. Put $L=8M$. The source is neutral. Choose a preferred slicing and the spatial stress law below.

**Deduction / Checks 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 233**  The model has an exact joint readout of all nonlinear functions, global evolution for smooth finite weighted data and nonlinear asymptotic stability near a smooth star. All six spatial metric entries and their velocities can vary. The four constraints define density and flux separately for each outcome. No closed weakly future trapped surface occurs for sufficiently small data.

**Assumption**  The quantum input feeds a classical history. Independent matter evolution, stability of general Einstein matter systems and quantum gravity at all energies are **NOT COMPUTED**. The energy obstruction below applies to specified hypotheses.

## 02  Changing the creation and measurement rules

### For Advanced Placement students

**Deduction / Checks 220, 221**  Imagine a string of letters. Adding a quantum puts a letter in front. There are two ways to examine the first letter. One distinguishes the letters. The other distinguishes the symmetric and antisymmetric superpositions of the letters. A single instrument reports two signs, each with reduced precision. Its four possible results have nonnegative probabilities that sum to one.

### For first-year graduate students

**Assumption**  For each of finitely many input modes take a copy of unsymmetrized Fock space with orthonormal basis all finite words on $1,2$, including the empty word. Use their tensor product. The bounded left creation operation $C_i|w\rangle=|iw\rangle$ replaces the bosonic ladder. Its adjoint deletes a matching first letter and returns zero otherwise. There is no limit on word length.

**Definition**  Put $Z=C_1C_1^*-C_2C_2^*$ and $X=C_1C_2^*+C_2C_1^*$. On a fixed suffix the two nonempty basis states are $|1w\rangle,|2w\rangle$. Use $I$ for the identity on the indicated space. For $u,v\in\{-1,1\}$, $\lambda,\mu\ge0$, $\lambda^2+\mu^2=1$, set

$$
E_{uv}=\tfrac14(I+\lambda uZ+\mu vX).
$$

**Checks 220, 221**  On that pair $Z=\mathrm{diag}(1,-1)$ and $X$ swaps the two vectors. They anticommute, with $[Z,X]_{12}=2$. The signed combination in $4E_{uv}-I$ squares to $I$. Hence the eigenvalues of the effect are $0,1/2$. On the vacuum each effect is $1/4$. Summing the four effects gives $I$. Their moments with weights $u,v,uv$ are $\lambda Z,\mu X,0$, respectively.

**Deduction / Checks 220, 221**  These positive operators define a joint measurement of two unsharp observables when both coefficients are positive. Their marginal operators need not commute. Distinct tensor factors commute. This algebra alone establishes no relativistic locality for the resulting gravitational histories.

## 03  A single joint outcome for an entire history

### For Advanced Placement students

**Deduction / Checks 220, 221, 225, 227**  Draw the signs once. Use the same draw for the initial shape, motion, density and later measurements. Averaging each ingredient separately would lose the connection between them. Drawing new signs at every time would also break this connection.

### For first-year graduate students

**Assumption**  Write $\omega$ for the list of sign pairs and $E_\omega$ for the corresponding product effect over modes. Assign each $\omega$ a full smooth initial data pair for the wave equation below. Allow arbitrary assignments satisfying its bounds. The initial state is a positive trace-one operator $\varrho$, possibly entangled. The outcome weight is $p_\omega=\mathrm{Tr}(\varrho E_\omega)$.

**Definition**  Evolve each data set deterministically. For a scalar function $F_\omega$ of the outcome label, including history components at several spacetime points, use

$$
{\cal J}(F)=\sum_\omega E_\omega F_\omega,\qquad
 V\psi=\sum_\omega|\omega\rangle\otimes E_\omega^{1/2}\psi .
$$

Here $|\omega\rangle$ are orthonormal labels and $\psi$ is an input vector.

**Deduction / Checks 220, 221**  The sum of product effects is the identity, so $V$ is an isometry. Compression of $\mathrm{diag}(F_\omega)\otimes I$ by $V$ gives ${\cal J}(F)$. This is a unital completely positive map because the same compression with an extra identity preserves positivity at every matrix size. Its expectation is the ordinary weighted sum, affine in $\varrho$.

**Checks 220, 221**  On the nonempty block ${\cal J}(u^2)-{\cal J}(u)^2=(1-\lambda^2)I$. The map is generally nonmultiplicative. Use ${\cal J}(F H)$ to keep the joint outcome in a product, where $H$ is any second history function.

**Assumption**  This prescription is a quantum measurement followed by classical evolution. Interference between different output histories and feedback into the input state are **NOT COMPUTED**.

## 04  Restoring the missing term in the constraint

### For Advanced Placement students

**Deduction / Checks 221, 222**  Two equally likely opposite velocities average to zero. Their squares are both positive. The missing term is the average of a square in the isotropic example. For general distortions the correction can have either sign.

### For first-year graduate students

**Definition**  At one slice with common intrinsic spatial metric $h$, lapse $N>0$, zero shift and unit future normal $n=N^{-1}\partial_t$, use $K=\partial_t h/(2N)$. Put $A=h^{-1}K$, $D(A)=[(\mathrm{tr}\,A)^2-\mathrm{tr}(A^2)]/2$. Write $\mathbb E$ for the joint expectation, $\bar A=\mathbb E A$ and $B=A-\bar A$.

**Assumption**  Use the Gauss relation in an orthonormal frame with time axis $n$. For spatial indices the spacetime sections are $R^{(4)}_{ijij}=R^{(3)}_{ijij}+K_{ii}K_{jj}-K_{ij}^2$.

**Check 222**  In $2G(n,n)=2\mathrm{Ric}(n,n)+R^{(4)}$ the time sections cancel by the timelike sign. Summing the spatial sections gives the Hamiltonian constraint $\kappa T(n,n)=G(n,n)=R^{(3)}(h)/2+D(A)$, with spatial scalar curvature $R^{(3)}$.

**Checks 221, 222**  Expanding the quadratic polynomial cancels both cross terms since $\mathbb E B=0$. Thus

$$
\boxed{\ \mathbb E G(n,n)=R^{(3)}(h)/2+D(\bar A)+\mathbb E D(B).\ }
$$

For two values $A_1,A_2$ with probabilities $p,1-p$, the correction is $p(1-p)D(A_1-A_2)$. This calculation retains all covariance terms that enter $D$.

**Check 222**  For equal probabilities, take $A_\pm=\pm aI/(2NL)$ with dimensionless $a>0$. Both endpoints and the correlated mixture have the same kinetic term

$$
\mathbb E D(A)=\mathbb E D(B)=\frac{3a^2}{4N^2L^2},\qquad D(\bar A)=0 .
$$

The right side of the constraint uses the same outcome weights. This recovers the entire term lost by averaging velocities first.

**Deduction / Checks 221, 222, 227**  The identity is for the expectation of the constraint evaluated in each history. It does not identify this result with the classical constraint of a single mean spacetime.

## 05  Two states that look the same one mode at a time

### For Advanced Placement students

**Deduction / Checks 222, 223**  Consider two switches, one for each direction at a point, with positive sensitivity $\lambda$. Each is equally likely to point up or down. Switches that usually agree give a positive contribution to the density. Switches that usually disagree give a negative contribution. Testing just one switch cannot reveal the sign.

### For first-year graduate students

**Definition**  Choose two active first letters with fixed suffixes suppressed. Here $|ij\rangle=|i\rangle\otimes|j\rangle$ labels distinct modes. Use Bell vectors $\Phi=(|11\rangle+|22\rangle)/\sqrt2$ and $\Psi=(|12\rangle+|21\rangle)/\sqrt2$. Denote the two signs from each mode by $u_i,v_i$, $i=1,2$. Let $\eta=1$ for $\Phi$ and $-1$ for $\Psi$.

**Checks 220, 223**  Both Bell vectors have one-mode reduced states equal to $I/2$. The $Z\otimes Z$ correlation is $\eta$, and the $X\otimes X$ correlation is one. Direct multiplication gives

$$
p_\omega=\frac{1+\eta\lambda^2u_1u_2+\mu^2v_1v_2}{16}.
$$

For $A=a\,\mathrm{diag}(u_1,u_2,0)/(2NL)$ at the same initial metric, $\mathbb E A=0$ and $4N^2L^2\mathbb E D(A)/a^2=\eta\lambda^2$. The signs differ for $\lambda>0$. Smooth initial velocities can realize these values on a plateau in an orthonormal frame.

![correlation bell](../figures/correlation-bell.png)

**Opposite signs.** The vertical coordinate is the kinetic term in units of $a^2/(4N^2L^2)$. The horizontal coordinate is the sensitivity to the first letter. The difference detects a correlation. Checks 220, 222 and 223.

## 06  Why a covariance alone is insufficient

### For Advanced Placement students

**Deduction / Checks 222, 233**  Two dice can have the same average and spread for a fluctuation $\chi$. One can give a value of $1+\chi$ much closer to zero. Dividing by the square of $1+\chi$ magnifies that difference. A fluctuating geometry introduces precisely such divisions.

### For first-year graduate students

**Definition**  Use a scalar fluctuation at a point. Let $h=(1+\chi)h_*$ and $\partial_t h=a h_*/L$ with fixed positive definite $h_*$ and common lapse $N$. Compare two laws for $\chi$, with $0<d<1/2$. Law A gives $\pm d$ equally. Law B gives $0,2d,-2d$ with weights $6/8,1/8,1/8$. Compare only the kinetic part of the constraint.

**Checks 220, 221, 222, 233**  Group three independent vacuum signs into sets of six, one and one outcomes to realize law B. Both laws have the same first three moments $0,d^2,0$. Divide the kinetic term by $3a^2/(4N^2L^2)$, with $a>0$. The result is $f(\chi)=(1+\chi)^{-2}$. Direct subtraction gives

$$
\mathbb E_{\rm B} f-\mathbb E_{\rm A} f
 =\frac{3d^4(5-15d^2+4d^4)}{(1-d^2)^2(1-4d^2)^2}>0 .
$$

The numerator factor in parentheses exceeds $5-15/4>0$. A rule given just these metric moments and the common velocity cannot reproduce both results.

![correlation moments](../figures/correlation-moments.png)

**Mean normalized kinetic term.** Both laws start at one in the zero-spread limit. Law B assigns weight closer to the singular factor at $\chi=-1$. Checks 222 and 233.

## 07  A smooth neutral background with constant mass

### For Advanced Placement students

**Deduction / Check 224**  The density is highest in the center and falls toward zero in a diffuse atmosphere. There is no sharp edge. The star has a single gravitational mass measured from far away. The atmosphere supplies a small positive density even where a traveling disturbance reaches large distances.

### For first-year graduate students

**Definition**  Let $x\in\mathbb R^3$ be Cartesian spatial coordinates, $y=x/L$, $s=t/L$, $r=|y|$, $w=\sqrt{1+r^2}$, $u_0=1/(16w)$, $b=1+u_0$, $N=(1-u_0)/b$. Write $I$ for the Euclidean spatial metric and take $g_0=-N^2dt^2+b^4 dx\cdot dx$. Here $r$ is dimensionless and isotropic. It is not an areal radius.

**Checks 224, 228**  The static orthonormal density and three equal pressures are

$$
\kappa L^2\rho_0=\frac{12}{16 w^5 b^5},\qquad
 \frac{p_0}{\rho_0}=\frac{u_0}{3(1-u_0)}\le\frac1{45}.
$$

To derive them let $h_0=b^4 I$. The density is $-4b^{-5}\Delta_y b/(\kappa L^2)$. For the spatial stress insert $h_0$ into

$$
G_{ij}=\mathrm{Ric}_{ij}(h_0)-\tfrac12(h_0)_{ij}R^{(3)}
 +N^{-1}[(h_0)_{ij}\Delta_{h_0}N-(\nabla^2_{h_0}N)_{ij}].
$$

For any radial function its Euclidean Hessian entries along radial and transverse axes are $f''$ and $f'/r$ in the $y$ variables. Substitution gives the same pressure in all three directions and $p_0'=-(\rho_0+p_0)N'/N$. The functions extend smoothly through zero.

**Deduction / Checks 224, 226, 227**  The mass length at spatial infinity is the Arnowitt–Deser–Misner surface integral. For this conformal metric its integrand $\partial_j h_{ij}-\partial_i h_{jj}$ is $-2\partial_i b^4$. Integrating against the outward unit normal with factor $1/(16\pi)$ gives $-L\lim_{r\to\infty} r^2(b^4)'/2=L/8=M$. A metric correction whose first spatial derivatives are $O(w^{-5})$ contributes zero. Thus $m$ stays constant.

## 08  Nonlinear coordinates for all six metric entries

### For Advanced Placement students

**Deduction / Check 227**  Lengths must stay positive, although a wave can swing through any real value. For one length factor $z>0$, use the wave coordinate $z-1/z$. This increases from minus infinity to plus infinity. The matrix version also handles distortions that change direction as they move.

### For first-year graduate students

**Definition**  Keep $N$ fixed and shift zero. For a positive spatial metric $h$, set $H=b^{-4}h$, $S=\sqrt H$, $R=S^{-1}$, $Q=S-R$, $P=\partial_s Q$. Matrix entries use the fixed Cartesian frame. Derivatives with subscript $s$ hold $y$ fixed. The square roots are positive matrix roots.

**Check 227**  For any real symmetric $Q$ the inverse is

$$
S=(Q+\sqrt{Q^2+4I})/2,\qquad H=S^2 .
$$

On each eigenvalue this is the positive root of $z^2-qz-1=0$. Conversely $S$ commutes with $Q=S-S^{-1}$. The formulas therefore work also for repeated eigenvalues. Smoothness of the square root at positive matrices follows by inverting $B\mapsto SB+BS$, whose factors in an eigenbasis are $z_i+z_j>0$.

**Check 227**  Write $B=S_s$, $C=S_{ss}$ and ${\cal D}(V)=V+RVR$. Differentiating $RS=I$ gives $R_s=-RBR$, hence

$$
H_s=SB+BS,\qquad P={\cal D}(B),\qquad
 P_s={\cal D}(C)-2RBRBR,\qquad H_{ss}=SC+CS+2B^2 .
$$

The factors of ${\cal D}$ are $1+1/(z_i z_j)>0$. No interchange of $B$ and $S$ was used.

**Deduction / Check 227**  Both the metric and its first derivative can be specified freely within positivity and the stated regularity. The inverse transformation is unique at every finite amplitude. At $Q=0$, $S=I$ and $H_s=P$.

## 09  Wave evolution and all ten field equations

### For Advanced Placement students

**Deduction / Checks 225, 227**  A ripple now travels between neighboring points. I design the six stresses to make that wave equation hold. The four remaining equations then determine how much energy and momentum the material must have. This construction leaves no independent choice of material density.

### For first-year graduate students

**Assumption**  Use wave speed $c=1/4$ in the chosen coordinates. Define $F=c^2\Delta_y Q-2P-Q$. Compute $B={\cal D}^{-1}P$, $C_*={\cal D}^{-1}(F+2RBRBR)$, and the desired acceleration

$$
{\cal A}=\frac{b^4}{L^2}(SC_*+C_*S+2B^2).
$$

Define $T_{ij}$ by evaluating $G_{ij}/\kappa$ with just $\partial_t^2h$ replaced by ${\cal A}$. Keep spatial and mixed derivatives unchanged. This is a prescribed derivative-dependent stress, with no unknown second time derivative.

**Check 227**  Change the acceleration by a tensor $Y$ while fixing all other derivatives. The second-derivative terms in Ricci change by $-\mathrm{tr}_hY/2,0,Y_{ij}/(2N^2)$ in the $00,0i,ij$ slots. Thus

$$
\delta G_{0\mu}=0,\qquad
 2N^2\delta G_{ij}=Y_{ij}-h_{ij}\mathrm{tr}_hY .
$$

Here $\mathrm{tr}_hY=h^{ij}Y_{ij}$. The spatial map has inverse $W\mapsto W-h\,\mathrm{tr}_h W/2$.

**Deduction / Checks 225, 227**  Subtracting the prescribed spatial stresses forces $\partial_t^2 h={\cal A}$, equivalently $Q_s=P,\ P_s=F$. On every slice impose $\kappa T_{0\mu}=G_{0\mu}$. These four constraints use no second time derivatives. All ten field equations hold and the contracted Bianchi identity gives covariant conservation in each history.

**Deduction / Checks 221, 222, 227**  In particular ${\cal J}(G_{\mu\nu}-\kappa T_{\mu\nu})=0$. When the normal, inverse metric or connection enters a calculation, evaluate that entire expression in one history before applying ${\cal J}$. The constraints are identities for a reconstructed source.

## 10  Evolution of the full correlation hierarchy

### For Advanced Placement students

**Deduction / Checks 221, 225, 226**  After removing a common decay factor, each wave behaves like a vibrating string in three dimensions. One formula transports every initial pattern. To find a correlation at two later events, apply the formula to each event using the very same initial pattern.

### For first-year graduate students

**Check 225**  Set $U=e^s Q$. Then $U_{ss}=c^2\Delta_y U$, $U(0)=Q(0)$, $U_s(0)=P(0)+Q(0)$. At Fourier vector $\xi$ the column $(\widehat U,\widehat U_s)$ advances by

$$
{\cal U}(s,k)=
 \begin{pmatrix}\cos ks&\sin(ks)/k\\-k\sin ks&\cos ks\end{pmatrix},
 \qquad k=c|\xi| .
$$

The upper right entry at zero frequency is $s$. These matrices compose by adding times and preserve the oscillator energy $k^2|\widehat U|^2+|\widehat U_s|^2$.

**Deduction / Checks 225, 226**  For initial fields $f=U(0)$, $g=U_s(0)$ the solution is also $\partial_s[s\,{\cal M}_{cs} f]+s\,{\cal M}_{cs} g$, where ${\cal M}_a$ averages on a sphere of radius $a$ about $y$. Angular integration of a plane wave gives $\sin(a|\xi|)/(a|\xi|)$, reproducing both Fourier entries. This proves finite propagation and existence. The oscillator solution gives uniqueness in the stated energy space.

**Deduction / Checks 221, 225**  Let $D_s$ denote the resulting linear evolution of $Y=(Q,P)$, including the exponential factor. With $\widetilde Y=Y-\mathbb E Y$, the joint centered moments obey

$$
\mathbb E\bigotimes_{j=1}^q\widetilde Y(s_j)
 =\left(\bigotimes_{j=1}^q D_{s_j}\right)\mathbb E[\widetilde Y(0)^{\otimes q}] .
$$

For two real components this reads $D_s\,\mathrm{Cov}(Y(0))D_v^{\mathsf T}$ at times $s,v$. It follows by multilinearity of the finite sum. For nonlinear geometry use the exact outcome formula, with no moment expansion or convergence assumption.

## 11  A global weighted stability estimate

### For Advanced Placement students

**Deduction / Checks 225, 226**  Disturbances must fade in the distant atmosphere. The weight gives more importance to errors farther away. Outward travel can increase the weighted wave energy, but damping wins at the chosen speed. No assumption about the angular pattern enters the estimate.

### For first-year graduate students

**Definition**  Write $W=w^5$, $\|f\|_{j,W}^2=\sum_{|\alpha|\le j}\int_{\mathbb R^3} W^2|\partial_y^\alpha f|^2\,d^3y$, using Euclidean component norms and spatial multi-indices $\alpha$. Take smooth initial data with $\delta_0=\|Q(0)\|_{4,W}+\|P(0)\|_{3,W}<\infty$. For $U=e^sQ$ put

$$
E=\tfrac12(\|U_s\|_{3,W}^2+c^2\|\nabla U\|_{3,W}^2).
$$

**Deduction / Checks 225, 226**  For $V=\partial^\alpha U$ differentiate its energy and integrate by parts. The interior wave terms cancel. Its derivative is

$$
-2c^2\int W^2 V_s\,\nabla\log W\cdot\nabla V\,d^3y
$$

with component contractions understood. Since $|\nabla\log W|=5r/(1+r^2)\le5/2$, the inequality $2|ab|\le a^2+b^2$ gives $E'\le5cE$. First use compactly supported smooth data. Smooth radial cutoffs tending to one approximate finite data in both weighted norms, and the estimate on differences passes to the limit.

**Deduction / Checks 225, 226**  Thus $\sqrt{E(s)}\le e^{5s/8}\sqrt{E(0)}$. The missing zero-order term obeys $\|U(s)\|_{0,W}\le\|U(0)\|_{0,W}+\int_0^s\sqrt{2E(v)}\,dv$. Integrating this exponential and returning to $Q,P$ gives a universal constant $C_0$ with

$$
\boxed{\ \|Q(s)\|_{4,W}+\|P(s)\|_{3,W}\le C_0 e^{-3s/8}\delta_0 .\ }
$$

The powers are independent of mass in scaled coordinates. This is a bound on all future times, with no frequency cutoff.

## 12  Nonlinear stability on the entire spatial slice

### For Advanced Placement students

**Deduction / Checks 224, 225, 226, 227, 228**  A bound on the wave must control the actual lengths, velocities and curvatures. The conversion is smooth even when two principal lengths coincide. Small data stay small, and arbitrarily large finite data eventually enter the small neighborhood. A large initial wave need not be physically acceptable along the way.

### For first-year graduate students

**Deduction / Checks 225, 226, 227**  For any component $f$, the supremum of $W f$ is bounded by a constant times $\|f\|_{2,W}$. Indeed derivatives of $W$ through order two are bounded by constants times $W$. Apply Fourier inversion to $W f$ and Cauchy–Schwarz with $(1+|\xi|^2)^{-1}$, square integrable in three dimensions. Apply the bound to two spatial derivatives of $Q$, one of $P$, and use $P_s=c^2\Delta Q-2P-Q$. All spacetime derivatives of $Q$ through order two obey the same weighted decay.

**Deduction / Checks 226, 227**  The inverse metric map is smooth on each bounded set of $Q$ with eigenvalues of $H$ uniformly separated from zero. The chain rule bounds first derivatives by a constant times first derivatives of $Q$, and second derivatives by a constant times $|\partial^2Q|+|\partial Q|^2$. Consequently

$$
\max_{j\le2}\sup_y W\,|\partial_{s,y}^{\,j}(h-h_0)|
 \le C(\delta_0)e^{-3s/8}\delta_0 .
$$

The constant is bounded on bounded intervals of $\delta_0$. For $j=0$ use the mean value theorem. Products involving derivatives of $b$ have bounded coefficients.

**Deduction / Checks 225, 226, 227**  Near $H=I$ the initial norm is equivalent to $\|h-h_0\|_{4,W}+\|h_s\|_{3,W}$. Differentiate the smooth maps in both directions. In each product put a highest derivative in weighted $L^2$ and the others in supremum norms. Through order four the latter use at most two derivatives of the metric, and through order three at most one of its velocity. This gives Lyapunov stability and convergence for the nonlinear metric equations in a fixed slicing.

**Assumption**  Independent changes of the lapse, dynamics of material fields and radiative vacuum Einstein evolution are **NOT COMPUTED**.

## 13  Energy density and signal speed

### For Advanced Placement students

**Deduction / Checks 224, 226, 228**  The background density gets small far from the center. An error bound that is uniform in space would eventually be too large. The weight in the wave estimate makes the error decrease at least as fast as the density itself.

### For first-year graduate students

**Deduction / Checks 224, 226, 227, 228**  Choose $\delta_0$ sufficiently small that $I/2\le h\le2I$ everywhere, possible since $1\le b^4\le(17/16)^4<2$. In the Euclidean norm on scaled spacetime components, the smooth dependence of $L^2 G_{\mu\nu}$ on the metric and its scaled derivatives through order two gives

$$
\kappa L^2\|T-T_0\|\le C_1 e^{-3s/8} \delta_0/W,\qquad
 \kappa L^2\rho_0=3/(4b^5 W).
$$

Here $T_0$ is the static stress. Use the background spacetime orthonormal frame with the Euclidean norm on four vector components and its induced bilinear operator norm on stresses. The change of frame and its inverse are uniformly bounded. Reduce $\delta_0$ to ensure $\|T-T_0\|\le\rho_0/10$.

**Deduction / Checks 224, 228**  For nonzero future causal vectors $v_1,v_2$ normalize the background orthonormal time components to one. The spatial components in that frame have norm at most $\sqrt{2b^4}<2$. Hence

$$
T(v_1,v_2)\ge\rho_0(1-4/45-5/10)=37\rho_0/90 .
$$

This is the dominant energy condition. A coordinate ray with speed $1/4$ has squared interval per unit $dt^2$ at most $-(15/17)^2+2/16<0$. The wave domain is inside the metric light cone for these small data.

![correlation wave](../figures/correlation-wave.png)

**Competing rates.** The curves give dimensionless decay factors, each starting at one. The weighted estimate allows for outward propagation. It gives a bound with a separate constant, not a measured waveform. Checks 225, 226 and 228.

## 14  A clock for surfaces of arbitrary shape

### For Advanced Placement students

**Deduction / Checks 229, 230**  A smooth clock runs forward in time and reads earlier farther from the center. Every closed surface has a point with the earliest clock reading. At this point one tangent direction must run across a sphere around the center. Its curvature supplies a strict sign even if the other direction points outward.

### For first-year graduate students

**Deduction / Checks 224, 229, 230**  Set $\tau=t-Lw/2$. Its level planes in the tangent space are graphs of $a=y\cdot v/(2w)$, where the spacetime tangent is $(a,v)$ in $(t,x)$ coordinates. They are spacelike in $g_0$ since their induced form is $b^4|v|^2-N^2a^2$. Thus $\nabla\tau$ is past timelike. Write ${\cal B}_0=\nabla^2_{g_0}\tau$.

**Checks 224, 229**  For $|v|=1$ the ordinary second derivative times $Lw$ is $-[1-(y\cdot v/w)^2]/2$. Also

$$
Lw|\nabla_x\log b|\le1/16,\qquad Lw|\nabla_x\log N|\le32/255.
$$

With Euclidean gradients $l=\nabla_x\log N$, $d_b=\nabla_x\log b$, the time and spatial connection terms $\Gamma((a,v),(a,v))$ are

$$
2a\,l\cdot v,\qquad a^2N^2 b^{-4}l+2(2v(d_b\cdot v)-d_b).
$$

The reflected vector in parentheses has length $|d_b|$. Contracting with $d\tau$ gives absolute scaled error at most $(9/8)(32/255)+1/16<5/24$.

**Deduction / Checks 224, 229, 230**  In any two-plane on the graph take Euclidean orthonormal spatial projections, one perpendicular to $y$. Their lifts are orthogonal for $g_0$. For the first $a=0$, so the scaled Hessian is at most $-7/16$. For the other it is at most $5/24$, with squared length at least $3b^4/4$. The induced trace obeys

$$
Lw\,\mathrm{tr}_{\rm plane} {\cal B}_0\le
 b^{-4}[-7/16+(4/3)(5/24)]=-23/(144b^4)\le-23/288 .
$$

At $y=0$ either direction can be first.

## 15  The minimum argument survives the waves

### For Advanced Placement students

**Deduction / Checks 226, 229, 230**  The clock test has a margin of safety. The waves change the metric and its first derivatives by a sufficiently small amount everywhere, even at great distance. At the earliest point on a trapped surface the clock would have to bend downward. At a minimum it cannot.

### For first-year graduate students

**Deduction / Checks 226, 227, 229, 230**  The projected unit vectors on the clock graph have bounded spacetime components. Their induced Gram matrix at equilibrium has eigenvalues at least $3/4$. The metric perturbation is $O(\delta_0 w^{-5})$, so this matrix stays positive with uniformly bounded inverse. The same holds on the full graph and $\nabla_g\tau$ stays past timelike. The connection difference is bounded by $C \delta_0 w^{-5}/L$ by the inverse metric identity and the first derivative bound. The scaled background Hessian is uniformly bounded on the graph by the preceding estimates and polarization.

**Deduction / Checks 226, 229, 230**  The change of the scaled trace is thus at most $C' \delta_0 w^{-4}$, including the change of the inverse Gram matrix. Reduce $\delta_0$ so this is at most $1/24$. Every induced two-plane trace then satisfies

$$
Lw\,\mathrm{tr}_{\rm plane}\nabla_g^2\tau\le-11/288<0 .
$$

**Definition**  Let $\Sigma$ be a smooth compact spacelike two-surface without boundary. Its mean curvature vector ${\cal H}$ is the trace of the normal component of $\nabla_XY$ for tangent vectors. The expansion for future null normal $k$ is $\theta_k=-g(k,{\cal H})$. A weakly future trapped surface has both expansions nonpositive.

**Deduction / Checks 229, 230**  For future null normals $k_\pm$ normalized by $g(k_+,k_-)=-1$, ${\cal H}=\theta_- k_++\theta_+ k_-$ is then past causal or zero. At a minimum of $\tau|_\Sigma$, the tangent plane lies on the graph. Taking the intrinsic Laplacian gives

$$
0\le\Delta_\Sigma\tau=\mathrm{tr}_{T\Sigma}\nabla_g^2\tau+
 g(\nabla_g\tau,{\cal H})<0 .
$$

This contradiction excludes all such surfaces in every sufficiently small history.

## 16  Occupation, frequency and a fixed energy budget

### For Advanced Placement students

**Deduction / Checks 220, 225, 231, 232, 234**  Adding letters, making ripples finer and increasing physical energy are different operations. A page can carry arbitrarily many letters in this model. If each letter has the same positive cost and the remaining energy has a lower bound, the number that can be paid for is finite.

### For first-year graduate students

**Checks 225, 226, 231**  The propagator exists for every finite frequency. For spatial wavenumber $\ell$, $\partial_{y_1}^4\sin(\ell y_1)=\ell^4\sin(\ell y_1)$. Multiplying by a fixed smooth cutoff equal to one on a cube gives a fourth derivative with local $L^2$ norm growing as $\ell^4$ at fixed amplitude. The smallness assumption is not uniform in that amplitude at high frequency.

**Deduction / Checks 220, 232**  For the energy budget suppose each letter adds $\nu>0$ to the energy, and the remaining contribution is bounded below by $E_{\min}$. Then $m=E_{\rm rest}+\nu j$ forces the length $j\le(m-E_{\min})/\nu$. A fixed mass and unlimited occupation can coexist kinematically because the readout is insensitive to the suffix. This does not furnish an energy law for that suffix.

### A closed system and an internal clock

**Deduction / Checks 221, 226, 231, 234**  Unitary conjugation preserves operator norm. The finite-outcome map for any fixed family of profiles sends each decaying bounded wave component to an operator tending to zero in norm. Pick a nonzero initial velocity readout on one diagonal entry. Thus that entire operator trajectory cannot be a unitary conjugation on that input space. In a sector where the Hamiltonian itself is $mI$, ordinary external time evolution contributes only a common phase.

**Assumption**  For a different test let a system and clock have additive nonnegative energies totaling $m$, with no interaction contribution. For a finite sum of paired eigenstates use a clock bra whose amplitude at clock energy $m-E$ is proportional to $e^{i(m-E)t}$ with constant modulus.

**Checks 232, 234**  Removing the common phase gives $e^{-iEt}$ at system energy $E$. This allows relative motion while $0\le E\le m$. The next test treats any unitary subsystem evolution with that spectral bound.

## 17  An obstruction even for a single preparation

### For Advanced Placement students

**Deduction / Checks 231, 234**  Suppose a measuring device responds at first and its signal then falls at least exponentially forever. For a fixed bounded observable and time-independent unitary evolution with energies in a finite band, this cannot be exact. The argument still applies when we demand agreement for just one prepared state.

### For first-year graduate students

**Definition**  Let the self-adjoint generator $H_c$ have spectrum in $[0,m]$. For a fixed bounded observable $A_c$ and normalized state vector $\psi$ define $F(z)=\langle\psi,e^{iH_c z} A_c e^{-iH_c z}\psi\rangle$ using an inner product linear in its second argument. A fixed offset can be absorbed into $A_c$.

**Deduction / Checks 231, 234**  The bounded spectrum of the generator makes $F$ entire by the exponential series. In the upper half-plane $f(z)=e^{imz}F(z)$ is bounded by $\|A_c\|$, since $e^{iH_c z}$ and $e^{i(mI-H_c)z}$ are contractions. For a nonzero signal choose $\eta>0$ with $f(i\eta)\ne0$, and $C>\|A_c\|$. Set

$$
h_c(\zeta)= f\big(i\eta(1+\zeta)/(1-\zeta)\big)/C .
$$

On the disk $|h_c|\le1$. For radii $r_c<1$ avoiding zeros on the circle, the angular mean of $\log |h_c|$ is at least $\log |h_c(0)|$. Indeed remove the finitely many interior zeros by factors $r_c(\zeta-a)/(r_c^2-\bar a\zeta)$ of boundary modulus one and center modulus $|a|/r_c$. The remaining log modulus is harmonic and has its center value as its average.

**Deduction / Check 234**  Apply Fatou's inequality to the nonnegative negative logarithm along such radii tending to one. The boundary substitution $t=-\eta\cot(\theta/2)$ gives

$$
\int_{\mathbb R}\log\frac C{|F(t)|}\frac{\eta\,dt}{\pi(t^2+\eta^2)}
 \le-\log |h_c(0)|<\infty .
$$

If $|F(t)|\le C'e^{-\alpha t}$ at all sufficiently late positive times with $\alpha>0$, the integrand dominates a positive multiple of $1/t$. Contradiction.

**Deduction / Checks 226, 231, 232, 234**  **Verdict.** The wave bound has $\alpha=3/(8L)$. Exact nonzero damping contradicts this closed finite-band realization. Neither the energy split nor the bounded generator follows from fixed gravitational mass alone. Other quantum dynamics remain possible.

**Assumption**  General nonlinear stability and all-energy quantum gravity are **NOT COMPUTED**.
