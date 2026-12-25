# Nonspherical stability and creation operators

## 01  What survives a nonspherical disturbance?

### For Advanced Placement students

**Deduction / Checks 207, 208, 209, 210, 211, 214, 215, 216**  **A conditional stability theorem.** Keep the total mass fixed. Allow all six entries of the spatial geometry to change inside a neutral star, with bumps facing any direction. I prescribe stresses that make those changes die away. A modified rule for adding quanta supplies the initial changes and reproduces their evolution in the mean.

**Deduction / Checks 212, 213, 216**  The proof also tests tilted, bent surfaces. An auxiliary clock assigns a time to every event. At the earliest clock reading on a closed surface, the surface cannot bend the way a trapped surface must.

**Deduction / Checks 217, 218, 219**  A separate test fails. Preparing an equal mixture before computing gravity gives a different energy density from averaging the two separate answers. Increasing the number of quanta also cannot increase the energy without limit while keeping the same isolated total and leaving all other energies unchanged.

### For first-year graduate students

### Scope of the theorem

**Assumption**  Use four dimensions, signature $(-+++)$, $c=\hbar=1$, Newton constant $G>0$, $\kappa=8\pi G$, zero cosmological constant and the Einstein equation $G_{\mu\nu}=\kappa T_{\mu\nu}$. Choose any constant physical mass $m>0$. Write $M=Gm$ and $L=8M$. There is no electric field. Fix the lapse, zero shift, static exterior and spatial stress law given below.

**Deduction / Checks 208, 211, 212, 213, 214, 215, 216**  For smooth, sufficiently small initial changes of the spatial metric and its time derivative supported in a fixed interior annulus, the constrained solution in this model exists for all future coordinate times. The perturbation may depend on all three spatial coordinates. In a scaled spatial $C^2$ norm it converges to zero. With the prescribed stresses and constrained density and flux, all ten Einstein equations hold classically on each smooth side and distributionally across the join. It admits no smooth compact spacelike two-surface without boundary with both future expansions nonpositive.

**Assumption**  An independently derived relativistic material, stability for arbitrary exterior radiation and matter, and quantum gravity at all energies are **NOT COMPUTED**. The result concerns one engineered class of equations.

## 02  One fixed mass and a regular background

### For Advanced Placement students

**Deduction / Check 211**  All spheres centered on the star outside its surface enclose the same total mass. Inside the star, density is constant at equilibrium. Sideways pressure supports the layers. Changing the mass selects a different star with a proportionally different radius.

### For first-year graduate students

**Definition**  Use the areal radius $r$, so a round sphere has area $4\pi r^2$. Let $d\Omega^2$ denote the unit sphere metric. Define proper radius $\ell$ from the center and static time $t$ normalized at infinity. Write $N$ for the lapse and $h_0$ for the static spatial metric. Set

$$
g_0=-N^2dt^2+h_0,\qquad h_0=d\ell^2+r^2d\Omega^2,\qquad
 \frac{dr}{d\ell}=\sqrt F .
$$

For $0\le r\le L$ and $r\ge L$, respectively, take

$$
\begin{array}{lll}
 F=1-r^2/(4L^2), & N=(3/4)^{3/4}F^{-1/4} & \text{inside},\\
 F=1-2M/r, & N=\sqrt F & \text{outside}.
 \end{array}
$$

**Check 211**  The exterior Einstein tensor vanishes. There $r(1-F)/2=M=Gm$ independently of $r,t$. In an orthonormal rest frame the interior Einstein tensor divided by $\kappa$ is $\mathrm{diag}(\rho_0,0,p_0,p_0)$, with

$$
\kappa\rho_0=3/(4L^2),\qquad
 p_0/\rho_0=r^2/(16L^2F)\le1/12 .
$$

For example the density follows from $(1-F-r\,dF/dr)/r^2$, and the radial pressure from $(F-1)/r^2+2F(dN/dr)/(rN)=0$.

**Deduction / Check 211**  Both sides give $F=3/4$, $N=\sqrt{3/4}$ and equal $N_\ell=\sqrt F\,dN/dr$ at the edge. Thus $g_0$ is continuously differentiable in proper radius with smooth pieces and no singular surface stress. At the center $F=1+O(r^2)$ and $N$ is even. Throughout, $N_\ell\ge0$, $r_\ell\ge\sqrt{3}/2$. Perturbations below vanish near the center and the join.

## 03  A bounded replacement for bosonic creation

### For Advanced Placement students

**Deduction / Checks 207, 210, 218**  Record every excitation by adding one of two letters to the front of a word. The empty word is the vacuum. Longer words remain allowed indefinitely. Writing a letter always has the same strength. Two possible orders can produce different words.

### For first-year graduate students

**Assumption**  At each fixed material position and for each of six independent components use a copy of the Hilbert space with orthonormal basis $|w\rangle$ indexed by all finite words on $1,2$, including $\varnothing$. This is unsymmetrized Fock space. The two species within one copy encode a pair of real observables. Use tensor products for different copies. This replaces the symmetric bosonic ladder.

**Definition**  For letters $i=1,2$ define left creation $C_i|w\rangle=|iw\rangle$, annihilation $C_i^*$ by removing a matching first letter and giving zero otherwise, and $X_i=(C_i+C_i^*)/2$. Write $I$ for the identity and $\Pi_0=|\varnothing\rangle\langle\varnothing|$.

**Checks 207, 210**  Acting on the basis gives

$$
C_i^*C_j=\delta_{ij}I,\qquad
 \sum_i C_i C_i^*=I-\Pi_0,\qquad
 [C_i^*,C_j]=\delta_{ij}I-C_j C_i^* .
$$

Every $C_i$ is an isometry. For real $a=(a_1,a_2)$, the squared norm of $\sum a_i C_i$ is $|a|^2$. Taking the Hermitian part yields $\|\sum a_i X_i\|\le|a|$. With $\varepsilon=1/64$, each scaled reading $\varepsilon X_i$ has spectrum in $[-\varepsilon,\varepsilon]$ on the full word space, uniformly for inputs of any length. The pair has no assumed joint classical distribution. Indeed $4[X_1,X_2]|\varnothing\rangle=|12\rangle-|21\rangle$.

### What commutes

**Deduction / Checks 207, 209**  On the union of finite tensor products, observables with disjoint sets of copy labels commute by the tensor product rule. This persists under norm limits. Independent local channels preserve the support labels. A fixed spatial position traces a timelike worldline since the lapse is positive and shift zero. Distinct spatial sites therefore suffice for spacelike commutativity of these site observables.

**Assumption**  A covariant propagating field, exchange symmetry for observed particles, and spacelike commutation of quantized gravitational observables are **NOT COMPUTED**.

## 04  Damping without an unbounded position tail

### For Advanced Placement students

**Deduction / Checks 207, 208, 209, 210**  The first real reading plays the role of displacement. The second plays the role of velocity. Their averages follow a damped spring. Bounding the measuring operators themselves keeps each individual reading bounded too. This does not require a sharp value for both readings in one experiment.

### For first-year graduate students

**Definition**  In dimensionless time $s=t/L$, set

$$
A_{\rm d}=\begin{pmatrix}0&1\\-1&-2\end{pmatrix},\qquad
 S_s=e^{-s}\begin{pmatrix}1+s&s\\-s&1-s\end{pmatrix}.
$$

Use the Euclidean norm for pairs and its induced operator norm for matrices.

**Check 208**  The initial matrix is $I$, $S'_s=A_{\rm d}S_s$ and $S_s S_v=S_{s+v}$. For a solution $y'=A_{\rm d}y$, $d|y|^2/ds=-4y_2^2$. With $B_s=e^s S_s$, the trace and determinant of $B_s^{\mathsf T}B_s$ are $2+4s^2,1$. Its larger eigenvalue gives the sharp contraction bound

$$
\boxed{\ \|S_s\|=d(s)=e^{-s}(\sqrt{1+s^2}+s)\le1\ } .
$$

Indeed $d'(s)/d(s)=-1+1/\sqrt{1+s^2}\le0$ for $s\ge0$, and $d(s)\to0$.

![tensor decay](../figures/tensor-decay.png)

**Two distinct bounds.** The upper curve is the largest possible ratio of final to initial pair norm. The lower curve is the survival probability of a specific one-letter input, $e^{-2s}[(1+s)^2+s^2]$. Checks 208 and 218.

## 05  A positive channel on the entire word space

### For Advanced Placement students

**Deduction / Checks 207, 208, 209**  Damping two averages is easy to write down. A quantum rule must also preserve probabilities if a second, untouched system is entangled with the first. The construction below embeds a state in a larger space without changing its norm and then ignores the extra system.

### For first-year graduate students

**Definition**  At fixed $s\ge0$, let $T_i=\sum_j(S_s)_{ij} C_j$, $T_w=T_{i_1}\cdots T_{i_k}$ for word $w=i_1\ldots i_k$, and $T_\varnothing=I$. Write $C_w$ in the same order. Put $\Delta=(I-\sum T_iT_i^*)^{1/2}$.

**Deduction / Checks 207, 208, 209**  On nonempty words split off the first letter. Then $\sum T_i T_i^*$ acts by $S_s^{\mathsf T}S_s$ on this letter and by identity on the suffix. It annihilates the vacuum. Thus the square root exists. Define

$$
V_s \psi=\sum_w |w\rangle\otimes\Delta T_w^* \psi .
$$

The sum of the squared summand norms up to length $k$ is

$$
\langle \psi,(I-\sum_{|w|=k+1}T_wT_w^*)\psi\rangle .
$$

This follows by expanding $\Delta^2$, which cancels successive lengths. The remainder is zero for $\psi$ supported through length $k$. Finite words span a dense subspace, so the isometry extends to the entire Hilbert space.

**Deduction / Checks 207, 208, 209**  Removing the first letter gives $(C_i^*\otimes I)V_s=V_s T_i^*$. The map on bounded observables

$$
\Phi_s(B)=V_s^*(B\otimes I)V_s,\qquad
 \Phi_s(C_u C_w^*)=T_u T_w^*
$$

is unital and completely positive. Positivity at every matrix size follows by tensoring the isometry with a finite identity. It is normal by the displayed dilation. In particular $\Phi_s(X_i)=\sum_j(S_s)_{ij}X_j$.

**Deduction / Checks 207, 208, 209**  Composition on the displayed monomials substitutes the product of the two real matrices, hence gives $\Phi_{s+v}$. Their span contains the matrix units $C_u\Pi_0 C_w^*$. Finite matrix compressions converge strongly with a uniform norm bound, so normality gives the same identity on all bounded observables. At zero the map is the identity. Independent finite products are consistent under adding identity factors.

## 06  How the quantum state supplies six modes

### For Advanced Placement students

**Deduction / Checks 207, 208, 209, 210, 214**  A symmetric three by three matrix has three diagonal entries and three independent off-diagonal entries. Give each of these six directions its own copy of the two readings. Their initial averages may be chosen independently in a small disk. They may vary smoothly across the star.

### For first-year graduate students

**Definition**  Use the open annulus $L/4<r<3L/4$. Fix a smooth $h_0$-orthonormal spatial frame there, for example by orthonormalizing a Cartesian frame. Use the induced time-independent Frobenius-orthonormal basis $E_\alpha$, $\alpha=1,\dots,6$, of symmetric endomorphisms. For a state $\omega$, define

$$
(Q_\alpha,P_\alpha)=\varepsilon\,\omega\big(\Phi_s(X_1),\Phi_s(X_2)\big)_\alpha,\qquad
 \varepsilon=1/64,\qquad Q=\sum_\alpha Q_\alpha E_\alpha,\quad
 P=\sum_\alpha P_\alpha E_\alpha .
$$

Here the expectation is taken component by component in the indicated site and copy. $Q,P$ are classical symmetric endomorphisms. A field of states is required to have smooth initial means supported in a compact subset of the annulus. Extend the means by zero elsewhere.

**Checks 207, 208, 209, 210**  Each pair solves $Q_{\alpha,s}=P_\alpha,\ P_{\alpha,s}=-Q_\alpha-2P_\alpha$. To prepare a pair of means $\varepsilon y$, $|y|\le1/2$, put

$$
u=\frac{2y}{1+\sqrt{1-4|y|^2}},\qquad
 |\zeta\rangle=\frac{|\varnothing\rangle+u_1|1\rangle+u_2|2\rangle}{\sqrt{1+|u|^2}}.
$$

Direct evaluation gives $\langle X_i\rangle=u_i/(1+|u|^2)=y_i$. Independent product states exist by specifying compatible states on all finite sets of copies. This prepares every sufficiently small smooth pair of tensor fields.

**Deduction / Checks 207, 208, 209, 210, 216**  Arbitrarily high occupation adds no tail to the spectrum of these readings. The norm estimate controls the mean at each position, but imposes no bound on spatial derivatives for an arbitrary preparation. The stability theorem below requires small derivatives as well.

**Assumption**  The site labels and time follow the chosen foliation. This local open evolution has no wave propagation between sites. No continuum quantum stress tensor has been inferred from the site algebra.

## 07  A nonlinear metric with an invertible response

### For Advanced Placement students

**Deduction / Checks 208, 210, 214**  A small change in a reading can stretch the geometry in one direction and compress it in another. Including a square keeps all spatial lengths positive. We must still be able to recover the readings from the geometry near equilibrium.

### For first-year graduate students

**Assumption**  Prescribe the mean spatial metric and its time derivative by the following local response, with a dot denoting $\partial_t$ and $h_0 B$ the bilinear form $h_0(\cdot,B\cdot)$.

$$
g=-N^2dt^2+h,\quad H=h_0^{-1}h=I+Q+Q^2,\qquad
 L\dot h=h_0\mathcal D_Q(P),\qquad
 \mathcal D_Q(Y)=Y+QY+YQ .
$$

The basis, lapse and reference metric are prescribed structures. The physical metric is a classical function of means.

**Check 214**  Completing the square gives $H=3I/4+(Q+I/2)^2$. In an $h_0$-orthonormal eigenbasis with eigenvalues $q_i$ of $Q$, $\mathcal D_Q$ multiplies entry $ij$ by $1+q_i+q_j$. If $\|Q\|_{\rm op}\le1/4$ all these factors are at least $1/2$. The branch through equilibrium is

$$
Q=\tfrac12(\sqrt{4H-3I}-I),\qquad
 P=\mathcal D_Q^{-1}(Lh_0^{-1}\dot h).
$$

The square root is the positive matrix root. The convergent binomial series near identity makes this inversion smooth even at repeated eigenvalues.

**Checks 208, 214**  The quantum means satisfy $Q_s=P,\ P_s=-Q-2P$. Differentiating the response gives a target acceleration expressed only in $h,\dot h$ and the fixed background,

$$
\mathcal A=\frac{h_0}{L^2}\left[\mathcal D_Q(-Q-2P)+2P^2\right].
$$

The order of matrix factors matters. The two terms from differentiating $QP+PQ$ that contain $P^2$ add. Conversely $\ddot h=\mathcal A$ gives the same two first-order equations by invertibility.

**Deduction / Checks 210, 214, 216**  Every sufficiently small smooth pair $h-h_0,\dot h$ with the stated support gives a small $Q,P$ by this inverse. All six independent components are allowed. The velocity and displacement data can be prepared simultaneously as means.

## 08  Einstein evolution and the four constraints

### For Advanced Placement students

**Deduction / Checks 214, 215**  Six equations determine the six accelerations. Four more give the density and three components of momentum. I choose a stress response that cancels part of the Einstein evolution. This is a strong assumption about matter and is the reason the remaining equations can be solved exactly.

### For first-year graduate students

**Definition**  Use the sign of curvature for which $R_{\mu\nu}=\partial_\lambda\Gamma^\lambda_{\mu\nu}-\partial_\nu\Gamma^\lambda_{\mu\lambda}+\cdots$. Let $\mathcal B_{ij}$ be the spatial Einstein tensor evaluated from the metric and its derivatives at the event with $\partial_t^2 h$ set to zero. Keep all other derivatives unchanged. Write $\mathcal R_h X=X-h\,\mathrm{tr}_h X$, where $\mathrm{tr}_h X=h^{ij}X_{ij}$.

**Check 215**  Vary only $\partial_t^2 h$ by $X$. In spatially orthonormal coordinates the second-derivative part of Ricci gives

$$
\delta R_{00}=-\mathrm{tr}_h X/2,\quad \delta R_{0i}=0,\quad
 \delta R_{ij}=X_{ij}/(2N^2),\quad \delta R=\mathrm{tr}_h X/N^2 .
$$

Here the subscript $0$ denotes time coordinate $t$. Thus $\delta G_{0\mu}=0$, and exactly

$$
G_{ij}=\mathcal B_{ij}+\mathcal R_h(\ddot h)_{ij}/(2N^2),\qquad
 \mathcal R_h^{-1}Y=Y-\tfrac12 h\,\mathrm{tr}_h Y .
$$

**Assumption**  **Spatial stress law.** Before evolution prescribe

$$
\kappa T_{ij}=\mathcal B_{ij}+\mathcal R_h(\mathcal A)_{ij}/(2N^2).
$$

This law contains spatial curvature, the reference structure and the target acceleration function. It has no unknown second time derivative.

**Deduction / Checks 211, 214, 215**  Subtract the equations. Trace reversal forces $\ddot h=\mathcal A$. For the unit normal $n=N^{-1}\partial_t$, set $\kappa\rho=G(n,n)$ and $\kappa j_i=-G(n,\partial_i)$ on each slice. These are the four constraints, independent of accelerations. Together with the stresses they define the complete source. Conservation follows from $\nabla^\mu G_{\mu\nu}=0$ and the unaltered join. Density and flux are reconstructed, with no independent matter initial data. The constraints hold by construction at all times.

## 09  Nonlinear stability in three spatial dimensions

### For Advanced Placement students

**Deduction / Checks 208, 211, 214, 215, 216**  One bump can face north, another east, and each can change its shape. A single decay estimate controls them all, including their spatial slopes and curvatures. It works because the selected stress response removes propagation from the equation for these disturbances.

### For first-year graduate students

**Definition**  For a tensor pair $Y=(Q,P)$, let $\nabla^h_0$ be the spatial connection of $h_0$ and use its pointwise Euclidean tensor norms. Put

$$
\|Y\|_{2,L}=\max_{0\le j\le2}\sup_{\rm space} L^j |(\nabla^h_0)^jY|,\qquad
 \delta=\|Y(0)\|_{2,L} .
$$

Take $\delta<1/128$ and reduce it further as needed for the strict geometric bounds below. The data are smooth and supported inside the stated annulus.

**Deduction / Checks 208, 210, 214, 215, 216**  The solution is $Y(t)=S_{t/L}Y(0)$. The matrix acts on the pair index only. It commutes with spatial covariant differentiation. Therefore

$$
\boxed{\ \|Y(t)\|_{2,L}\le d(t/L)\delta\le\delta,\qquad d(t/L)\longrightarrow0.\ }
$$

The inverse chart never fails, and the support does not expand. The explicit solution exists and is unique in the chosen gauge and branch. These conclusions hold for all central directions and all future times.

**Deduction / Checks 208, 214, 216**  For the spatial metric write $H-I=Q+Q^2$. Its order zero, scaled first and scaled second derivative bounds are $u+u^2,\ u+2u^2,\ u+4u^2$, respectively, where $u=d(t/L)\delta$. This follows from the product rule and submultiplicativity. The same rule applied to $\mathcal D_Q(P)$ gives a bound $u+8u^2$ through order two. The smooth inverse near equilibrium bounds initial $\delta$ by a constant times the initial scaled metric and velocity norm. These estimates establish nonlinear Lyapunov stability and attraction in that norm.

**Deduction / Checks 211, 214, 215, 216**  Spatial derivatives through order two and the required time and mixed derivatives converge uniformly. Consequently the curvature and constrained stress converge uniformly on the annulus. The exterior stays exactly Schwarzschild with the same mass $m$. For each larger mass the time scale $L$ increases, with unchanged dimensionless estimates.

## 10  A material energy test

### For Advanced Placement students

**Deduction / Checks 211, 214, 215, 216**  A deliberately chosen stress might require a negative energy density. Here the background has more energy density than pressure by a definite amount. Small changes preserve a gap even when the measuring observer moves.

### For first-year graduate students

**Definition**  Use the positive background metric $b=N^2dt^2+h_0$ to measure errors, and write $T_0$ for the static stress. The dominant energy test is $T(v,w)\ge0$ for all future causal vectors $v,w$. On the annulus normalize nonzero vectors to unit positive time component in the static orthonormal frame.

**Deduction / Checks 211, 214, 215, 216**  Since $H\ge3I/4$, the spatial parts of normalized causal vectors have norm at most $2/\sqrt3<2$. The background tangential pressure is at most $\rho_0/12$. For any such pair,

$$
T_0(v,w)\ge\rho_0(1-4/12)=2\rho_0/3,\qquad
 |(T-T_0)(v,w)|\le5\|T-T_0\|_b .
$$

The second estimate uses the product of the two $b$-lengths, each at most $\sqrt5$. Thus $\|T-T_0\|_b\le\rho_0/12$ suffices for $T(v,w)\ge\rho_0/4$.

**Deduction / Checks 208, 211, 214, 215, 216**  The stress is a smooth expression in the metric, inverse and derivatives through order two. In scaled coordinates the closed annulus is compact and $\kappa L^2\rho_0=3/4$. The uniform estimates, including $\mathcal A$, imply that the stated stress error holds for all $t$ for some sufficiently small positive $\delta$, independent of $m$. Outside the support the original energy condition applies. At the edge take each one-sided limit. There is no distributional surface source.

### What has been assumed

**Assumption**  The energy test supplies no microscopic justification for the stress. Sound propagation, an independent constitutive law for density and flux, and stability under changes to the stress response are **NOT COMPUTED**. The exact reduction relies on the prescribed spatial derivative terms.

## 11  A clock that excludes trapped surfaces

### For Advanced Placement students

**Deduction / Checks 211, 212, 213**  Give every event a clock reading that decreases with distance at fixed time. Any closed surface has a lowest reading. Two independent directions in its tangent plane cannot both point radially. The angular direction forces the clock to bend down, contradicting a minimum on a trapped surface.

### For first-year graduate students

**Definition**  Put $\sigma=1/2$, and away from the center define

$$
\tau=t-\sigma\int_0^\ell \frac{du}{N(u)},\quad
 D=\ker d\tau,\quad \gamma_0=g_0|_D,\qquad W=\frac{\sigma r_\ell}{Nr}>0 .
$$

Let $B_0=\nabla^2_{g_0}\tau|_D$.

**Checks 211, 212**  The background gradient is past timelike, with squared norm $-(1-\sigma^2)/N^2$. In $(t,\ell)$ the Hessian block is

$$
\begin{pmatrix}
 \sigma N_\ell&-N_\ell/N\\
 -N_\ell/N&\sigma N_\ell/N^2
 \end{pmatrix}.
$$

The radial vector $\partial_\ell+(\sigma/N)\partial_t$ has squared length $1-\sigma^2$. The angular entries follow by differentiating $r^2d\Omega^2$. The three eigenvalues in the $\gamma_0$ metric are

$$
-\sigma N_\ell/N^2,\quad -W,\quad -W.
$$

The first is nonpositive. The trace on every $\gamma_0$-orthonormal two-plane is at most $-W$ since the squared angular projection lengths of an orthonormal pair sum to $1+z^2\ge1$, where $z$ is the absolute radial component of the unit plane normal.

![tensor slice](../figures/tensor-slice.png)

**Worst plane.** For a unit plane normal with absolute radial component $z$, the angular contribution to minus the trace in units of $W$ is $1+z^2$. The radial contribution is nonnegative. Checks 211–213.

## 12  A bound for arbitrary perturbation shapes

### For Advanced Placement students

**Deduction / Checks 212, 213, 216**  The clock test still works if the metric and its first derivatives change a little. No symmetry of the test surface or the perturbed geometry is needed. This step tests the entire future geometry, so it must be combined with control of the evolution.

### For first-year graduate students

**Definition**  Let $\gamma=g|_D$ and $B=\nabla_g^2\tau|_D$. Require the gradient to stay past timelike, and the bilinear operator bounds

$$
\|\gamma-\gamma_0\|_{\gamma_0}\le1/4,\qquad
 \|B-B_0\|_{\gamma_0}\le W/4 .
$$

**Deduction / Checks 212, 213**  On any two-plane in $D$, diagonalize the restricted $\gamma$ in a $\gamma_0$-orthonormal basis. The two eigenvalues lie between $3/4$ and $5/4$. Both background diagonal Hessian entries are nonpositive. Dividing by these eigenvalues gives

$$
\mathrm{tr}_{\gamma,\rm plane} B
 \le -W/(5/4)+2(W/4)/(3/4)=-2W/15 .
$$

### Sufficient conditions in the annulus

**Deduction / Checks 211, 212, 213, 214, 216**  Write $e=g-g_0$ and $\nabla^0$ for the spacetime connection of $g_0$. Suppose $\|e\|_b\le1/16,\ L\|\nabla^0 e\|_b\le1/64$ in operator norms. On $D$, $b\le(5/3)\gamma_0$, giving metric error at most $5/48$. The positive restriction ensures the normal stays timelike, oriented by $\partial_t\tau=1$. The inverse metric norm is at most $16/15$. The connection difference formula has three terms of magnitude at most $\|\nabla^0 e\|_b$, each multiplied by half the inverse. Since $|d\tau|_b=\sqrt5/(2N)$,

$$
\|B-B_0\|_{\gamma_0}
 \le\frac{\sqrt5}{2N}\frac32\frac{16}{15}\frac53\frac1{64L}
 =\frac{\sqrt5}{48NL}
 \le \frac{\sqrt5}{12}W<W/4 .
$$

Here $r\le L$ and $r_\ell\ge1/2$. Smooth background coefficients on the scaled annulus and the uniform metric bounds ensure both hypotheses for sufficiently small initial data. Elsewhere the errors vanish.

## 13  The minimum argument, including the center

### For Advanced Placement students

**Deduction / Checks 211, 212, 213**  A smooth surface can pass through the center of the star or cross into the empty exterior. Neither case provides a place to hide the earliest clock reading. This closes the argument for surfaces of any shape.

### For first-year graduate students

**Definition**  For a smooth compact spacelike two-surface $\mathcal S$ without boundary let $\mathcal H$ be the trace of the normal projection of $\nabla_XY$ for tangent fields $X,Y$. A future null normal $k$ has expansion $\theta_k=-g(k,\mathcal H)$. A weakly future trapped surface has both future expansions nonpositive everywhere, including the case that both vanish.

**Deduction / Checks 212, 213**  If both signs are nonpositive then $\mathcal H$ is past causal or zero. At an off-center minimum of $\tau|_{\mathcal S}$, the tangent plane lies in $D$. Take the intrinsic Laplacian with the positive trace of second derivatives convention. The Gauss formula gives

$$
0\le\Delta_{\mathcal S}\tau
 =\mathrm{tr}_{T\mathcal S}\nabla^2_g\tau+
 g(\nabla_g\tau,\mathcal H)\le-2W/15<0 ,
$$

a contradiction. At the join, $N$ is continuously differentiable in $\ell$, so $\tau$ is twice continuously differentiable. The connection is continuous and the calculation remains valid.

**Deduction / Checks 211, 212, 213**  At the center take a smooth surface curve with a nonzero tangent. In regular Cartesian coordinates its spatial velocity has norm $v>0$ because the tangent is spacelike. The two one-sided changes per unit positive curve parameter, using the two orientations, are

$$
\pm t'-\sigma v/N(0).
$$

Their minimum is negative. Thus the center cannot minimize the clock either. Compactness and continuity require a minimum somewhere. No such surface exists.

**Deduction / Checks 211, 212, 213, 216**  This argument allows any metric satisfying the stated inequalities throughout the future, with the regular center and matching conditions above. The evolution proof supplies such a metric only in the specified model. No conclusion about a surface with positive second expansion follows from this test.

## 14  A direct test with mixed states

### For Advanced Placement students

**Deduction / Checks 210, 214, 217, 219**  Take a fair coin and use it to choose either sign of a disturbance. Ordinary quantum expectations average the two results. Computing a square after averaging the signs instead gives zero. The discrepancy occurs both in the chosen geometry and in the gravitational constraint.

### For first-year graduate students

**Definition**  For two preparations $\omega_\pm$ write $\bar\omega=(\omega_++\omega_-)/2$. An affine readout returns the arithmetic mean on this mixture. Expectation of any state-independent observable is affine by linearity. Work in the same coordinates and foliation for both preparations.

**Checks 210, 214, 217**  Take one diagonal component, with $P=0$ and $Q$ equal to $\pm a$ in that component on a smooth plateau, $0<a\le1/128$. Multiply by a smooth cutoff elsewhere. The response $f(q)=1+q+q^2$ gives

$$
\tfrac12[f(a)+f(-a)]-f(0)=a^2 .
$$

At $a=1/128$ the gap is $1/16384$. For membership in the small derivative neighborhood take $a$ sufficiently small. This particular metric cannot be a fixed observable's expectation on all mixtures.

### An obstruction even for an affine metric

**Checks 210, 214, 215, 219**  Now give the two preparations identical initial $Q=0$ throughout space, and $P=\pm aI$ on an interior plateau, tapered smoothly to zero. At that instant the metric, lapse and intrinsic curvature agree. With $K=\dot h/(2N)$ one has $K_\pm=\pm a h_0/(2NL)$. The mixture has zero mean velocity. Using the scalar curvature $R^{(3)}$ of $h$,

$$
G(n,n)=\tfrac12[R^{(3)}+(\mathrm{tr}_h K)^2-\mathrm{tr}((h^{-1}K)^2)] .
$$

Thus the mean of the endpoint values exceeds the value for the mean initial data by

$$
\boxed{\ \tfrac12(G_+(n,n)+G_-(n,n))-G_{\rm mix}(n,n)
       =3a^2/(4N^2L^2)>0 .\ }
$$

The result uses only the initial data, so replacing $I+Q+Q^2$ by $I+Q$ leaves this second discrepancy unchanged.

## 15  What the constraint rules out

### For Advanced Placement students

**Deduction / Checks 211, 215, 217, 219**  Opposite velocities contribute equally to the local energy density in the constraint. Averaging the velocities first removes this contribution. For every nonzero speed the results differ, even though total mass stays fixed.

### For first-year graduate students

**Deduction / Checks 215, 217, 219**  **Conditional impossibility.** Suppose the two velocity preparations and their equal mixture are allowed, their intrinsic data agree, extrinsic curvature is read affinely, and the density on this slice is the expectation of one common observable. If the ordinary Hamiltonian constraint is applied to the mean geometry in each state, it cannot hold in all three states. The density side has zero mixture gap. The geometric side has a strictly positive one. The normal and the spatial two-jets agree, so no change of normalization or intrinsic curvature is involved.

![tensor mixture](../figures/tensor-mixture.png)

**Mixture gap.** For probabilities $p,1-p$, the magnitude of the mean velocity divided by $a$ is $|2p-1|$. The normalized values are $1$ and $(2p-1)^2$. After subtracting the common intrinsic term, the vertical unit for $\kappa$ times normal energy density is $3a^2/(4N^2L^2)$. Checks 217 and 219.

**Deduction / Checks 214, 215, 217, 219**  The engineered model uses a nonlinear reconstructed density, so the common-observable hypothesis fails. The discrepancy is a variance. An operator constraint could retain second moments or metric correlations. The calculation does not exclude such theories.

**Assumption**  Physical state selection, a quantum constraint algebra with consistent evolution, and the dynamics of those correlations are **NOT COMPUTED**.

## 16  Occupation number and physical energy

### For Advanced Placement students

**Deduction / Checks 207, 208, 209, 218**  There is no longest word. That does not make a fixed-mass star an unlimited supply of energy. If adding a letter costs energy, something else must pay for it. Even the open channel loses some of the energy of a single letter.

### For first-year graduate students

**Definition**  Let $\mathcal N|w\rangle=|w|\,|w\rangle$ and test a proposed positive energy $K_{\rm word}=\nu\mathcal N$, with fixed $\nu>0$. Use the finite word span for commutators. This tests a possible energy identification independently of the clock used by the channel.

**Checks 207, 208, 209, 218**  One has $[\mathcal N,C_i]=C_i$. On initial state $|1\rangle$ the channel can leave at most one letter, by the prefix construction. The probability of one remaining letter is

$$
\langle 1|\Phi_s(I-\Pi_0)|1\rangle
 =(S_s^{\mathsf T}S_s)_{11}=e^{-2s}[(1+s)^2+s^2].
$$

Its derivative is $-4s^2 e^{-2s}$. The energy of this copy decreases strictly for $s>0$. An isolated unitary dynamics commuting with this energy would keep it constant.

**Deduction / Checks 207, 209, 211, 218**  Every exact word state has zero initial $X_i$ means because the two terms change length. The mean metric can therefore remain static at any word length. If the total energy is required to be $m=E_{\rm rest}+\nu |w|$ with $E_{\rm rest}$ bounded below independently of length, then $|w|\le(m-\inf E_{\rm rest})/\nu$. Unlimited occupation and that energy accounting cannot both apply in one fixed mass sector. This conditional argument makes no assumption that a gravitational energy always splits this way.

### Verdict

**Deduction / Checks 207, 208, 209, 210, 211, 213, 214, 215, 216, 217, 218, 219**  The bounded operators and six-mode dynamics give a nonspherical stability theorem for a specified response, with a constant-mass exterior. The constraints are classical identities for a reconstructed source. The mixture and energy tests show why extending these results to a unified quantum theory requires additional physics.

**Assumption**  No covariant energy reservoir, universal quantum stress law, or all-energy quantum gravity has been established. General nonlinear stability outside the stated class is **NOT COMPUTED**. No literature search or claim of priority was made.
