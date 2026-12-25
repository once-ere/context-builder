# Quantum dynamics at all energies

## 01  A model with no maximum energy

### For Advanced Placement students

**Definition**  Imagine making a wave more energetic in two ways. Shorten its wavelength, or put more quanta into the same wave. An all-energy model needs rules for both operations, however far they go. Here a quantum is one excitation of a wave mode.

**Assumption**  I change gravity. I give space a preferred grid of coordinates and use one physical clock. The grid is continuous. A fixed length $\ell>0$ sets the resolution of the interaction. I keep the usual quantum rules for adding amplitudes and computing probabilities. I take one massless real matter field and the six independent entries of a spatial metric, the matrix used to measure distances.

**Deduction / Checks 117, 118, 119, 120, 122**  **What works.** One Hamiltonian, the operator that generates motion in time, acts on all these quantum fields. It couples them, has a lower energy bound and permits arbitrarily high energies. Its time evolution preserves probabilities for every real time. The proof uses an operator bound valid on the entire space of states.

**Deduction / Checks 113, 114, 115, 116, 121**  **What fails.** Two ways of labeling flat space can evolve differently. I give an explicit flat initial geometry that leaves Einstein's constraints. The model treats the labels as physical. It therefore leaves a serious gap in any claim to recover Einstein gravity fully.

### For first-year graduate students

**Definition**  The target is a quantum law in three spatial dimensions plus time, with unbounded energy, a positive Hilbert norm and interacting geometry and matter. A further test is recovery of Einstein evolution, including its gauge equivalences. A gauge equivalence identifies descriptions of the same physical situation.

**Deduction / Checks 113, 114, 115, 116, 117, 118, 119, 120, 121, 122**  The construction below gives a preferred-frame Hamiltonian with a controlled classical limit at fixed resolution. I compare its classical vector field to Einstein's on smooth constrained data and test the discrepancy at finite resolution. The free reference waves have $\omega^2=k^2$ in units with light speed one. The interacting model singles out a time slicing. Classical constraint preservation fails at fixed resolution. A quantum subspace enforcing the constraints, a viable cosmology and agreement with observation are **NOT COMPUTED**. A complete physical unification remains open.

### How to read the argument

**Definition**  Count the sixteen sections locally from this opening page. Sections 2–5 specify the law and its quantization. Sections 6–8 prove the energy, coupling and classical-limit statements. Sections 9–12 test gravity. Section 13 gives a bound on high-frequency response. The final sections distinguish calculations from physical assumptions and give reproduction instructions.

## 02  The Einstein dynamics to be matched

### For Advanced Placement students

**Definition**  Think of a movie of three-dimensional spaces. A lapse says how much time passes between frames. A shift says how the coordinate labels slide. Einstein's constraints restrict which initial frames and rates of change are allowed. Fixing the lapse and shift before varying the theory can lose those restrictions. Here the restrictions will serve as tests.

### For first-year graduate students

**Definition**  Set $c=1$. Use a flat reference three-torus of side $L$ with periodic coordinates $x^i$, $i=1,2,3$, coordinate volume $\mathcal V=L^3$ and measure $d^3x$. Sum repeated spatial indices. Write $q_{ij}$ for a positive spatial metric, $q=\det(q_{ij})$, $q^{ij}$ for its inverse and $\Pi^{ij}$ for its symmetric canonical momentum density of weight one. Lower its indices with the metric and set $\Pi=q_{ij}\Pi^{ij}$. The matter pair is $(\varphi,\pi)$. Write $\kappa^2=32\pi_{\rm c}G_N$ with $G_N>0$, $\kappa>0$ and circle constant $\pi_{\rm c}$.

**Assumption**  Use the Arnowitt–Deser–Misner (ADM) formulation of Einstein gravity with zero cosmological constant and a minimally coupled massless scalar as the reference law. With $R$ the spatial scalar curvature, take

$$
\begin{aligned}
 C&=\frac{\kappa^2}{2\sqrt q}\left(\Pi^{ij}\Pi_{ij}-\frac12\Pi^2\right)
       -\frac{2\sqrt q}{\kappa^2}R+\frac{\pi^2}{2\sqrt q}
       +\frac{\sqrt q}{2}q^{ij}\partial_i\varphi\,\partial_j\varphi,\\
 D_i&=-2q_{ij}\nabla_k\Pi^{jk}+\pi\,\partial_i\varphi,\qquad
 H_{\rm ADM}[N,N^i]=\int (NC+N^iD_i)\,d^3x .
\end{aligned}
$$

Here $N,N^i$ are lapse and shift. Vary them independently to require $C=D_i=0$. Use canonical Hamilton equations, differentiating before imposing constraints. Take the Einstein constraint propagation law for smooth solutions as a reference assumption.

**Definition**  Use $\partial_i=\partial/\partial x^i$, $\nabla_k\Pi^{jk}=\partial_k\Pi^{jk}+\Gamma^j_{ka}\Pi^{ak}$, and

$$
\begin{aligned}
\Gamma^i_{jk}&=\tfrac12 q^{ia}(\partial_jq_{ak}+\partial_kq_{aj}-\partial_a q_{jk}),\\
 R&=q^{ij}(\partial_a\Gamma^a_{ij}-\partial_j\Gamma^a_{ia}
       +\Gamma^a_{ab}\Gamma^b_{ij}-\Gamma^a_{jb}\Gamma^b_{ia}).
\end{aligned}
$$

All reference-coordinate traces and norms outside these metric formulas use the Euclidean matrix inner product $A:B=\operatorname{tr}(A^T B)$.

## 03  Quantum variables for a positive metric

### For Advanced Placement students

**Definition**  Lengths squared must stay positive in every spatial direction. For one number the exponential turns any real input into a positive output. Applying this idea to a symmetric matrix gives a metric even for a large wave. Its logarithm is the variable we quantize.

### For first-year graduate students

**Definition**  Use a real symmetric matrix $h$ and its conjugate $p$. In matrix notation set

$$
q_{\rm mat}=\exp(\kappa h),\qquad
 p=\mathcal J_h^*\Pi_{\rm mat},\qquad
 \mathcal J_h X=\kappa\int_0^1 e^{(1-r)\kappa h}X e^{r\kappa h}\,dr .
$$

Here $q_{\rm mat}=(q_{ij})$, $\Pi_{\rm mat}=(\Pi^{ij})$, and the star denotes the Euclidean adjoint. Use six coordinates in a Frobenius-orthonormal symmetric basis, so an off-diagonal component has coordinate $\sqrt2\,h_{ij}$ for $i<j$.

**Deduction / Check 113**  Diagonalize $h$ by an orthogonal transformation. Each metric eigenvalue is positive. On a matrix entry, the derivative $\mathcal J_h$ multiplies by $\kappa(e^a-e^b)/(a-b)$, with $a,b$ the two eigenvalues of $\kappa h$ involved. At coincidence use $\kappa e^a$. The integral above is strictly positive on each entry. Hence $p$ determines $\Pi_{\rm mat}$ uniquely. The identity $\Pi_{\rm mat}:\delta q_{\rm mat}=p:\delta h$ proves canonicity.

**Definition**  Denote the seven coordinate fields collectively by $Q=(h,\varphi)$ and their momenta by $P=(p,\pi)$. Use the free reference density and its integral

$$
C_0=\tfrac12\sum_{A=1}^7\left(P_A^2+|\nabla_0 Q_A|^2\right),\qquad H_0=\int C_0\,d^3x .
$$

Here $\nabla_0$ is the ordinary spatial gradient. In the full model each canonical pair evolves by $\dot Q_A=\delta H/\delta P_A$, $\dot P_A=-\delta H/\delta Q_A$. The dot means derivative in the preferred time $t$.

**Assumption**  Quantize the logarithmic variables. In the interaction evaluate the nonlinear metric formulas as classical symbols and apply the ordering in section 5 of this study. A sharp pointwise metric operator is **NOT COMPUTED**.

## 04  One Hamiltonian at every energy

### For Advanced Placement students

**Assumption**  Let every wave move freely and add a correction to the energy. The correction sees a blurred picture of the fields. If the blurred amplitudes or their derivatives become very large it smoothly switches off. Neither operation removes a wave from the state space. The switch is a physical assumption that makes the interaction finite.

### For first-year graduate students

**Definition**  Let $K=-\sum_i\partial_i^2$ and $S_\ell=e^{-\ell^2K/2}$. A Fourier vector $\mathbf k=2\pi_{\rm c}\mathbf n/L$, $\mathbf n\in\mathbb Z^3$, has length $k=|\mathbf k|$ and multiplier $e^{-\ell^2 k^2/2}$. Set $K^{-1}=0$ on constants and $1/k^2$ otherwise. Use $\langle f,g\rangle_x=\int f g\,d^3x$ for real functions.

**Definition**  Form a finite real list $Z(x)$ of $S_\ell Q,S_\ell P$, spatial derivatives of $S_\ell Q$ through order two and of $S_\ell P$ through order one. Take each distinct entry once. Fix positive scales $R_j$ in the units of those entries. With $z=\sum_j(Z_j/R_j)^2$, use

$$
b(y)=\begin{cases} e^{-1/y}&y>0,\\0&y\le0,\end{cases}
 \quad w(z)=\frac{b(4-z)}{b(4-z)+b(z-1)} .
$$

Thus $w=1$ through $z=1$ and $w=0$ from $z=4$ onward. Evaluate $C,D_i,C_0,p$ in the next line on the smoothed list. Define $U=w(C-C_0)$, $F=w C$, $J_i=w D_i$, $T=w\,\operatorname{tr}p$.

**Assumption**  The proposed classical law is

$$
\begin{aligned}
 H&=H_0+V,\\
 V&=\int U\,d^3x+\frac{\kappa^2}{8}\langle F,K^{-1}F\rangle_x
            +\frac{\kappa}{4}\langle T,K^{-1}\partial_i J_i\rangle_x .
\end{aligned}
$$

Only $H_0$ outside the correction uses the original fields. The two additional terms control scalar perturbations. Sections 9 and 10 derive their effect. No condition $C=D_i=0$ is imposed on this Hilbert space.

**Definition**  Model parameters are $L,\ell,\kappa$ and the scales $R_j$. Fix them once for the entire energy spectrum. Products in $V$ will use a single joint Weyl ordering, including products at two different points.

## 05  Second quantization and ordering

### For Advanced Placement students

**Definition**  A quantum state can contain a superposition of different wave counts. A creation operator adds an excitation to a chosen wave. Its adjoint removes one. The zero-frequency coordinates are ordinary quantum particles. This avoids dividing by zero when writing the wave operators.

### For first-year graduate students

**Assumption**  Use a real orthonormal sine and cosine basis on the torus, one pair per opposite nonzero Fourier pair, with normalized constant $\mathcal V^{-1/2}$. Let $j$ label field and real mode. Use the symmetric bosonic Fock space over the nonzero modes tensored with $L^2(\mathbb R^7)$ for the constants. For $k_j>0$ set

$$
b_j=\frac{\sqrt{k_j}Q_j+iP_j/\sqrt{k_j}}{\sqrt2},\quad
 [b_j,b_m^\dagger]=\hbar\delta_{jm},\qquad
 \widehat H_0=\sum_{k_j>0} k_j b_j^\dagger b_j+\tfrac12\sum_{k_j=0} P_j^2 .
$$

Here $i^2=-1$, $[A,B]=AB-BA$, $\dagger$ is adjoint, $\delta$ the label delta and $\hbar>0$ the reduced Planck constant. Annihilators commute. The integer occupation is the eigenvalue of $b_j^\dagger b_j/\hbar$. The free vacuum constant is subtracted. For the constants use position multiplication and $P_j=-i\hbar\partial_{Q_j}$. Define $b_j$ for them by replacing $k_j$ with a fixed reference frequency set to one in chosen units. Their kinetic Hamiltonian stays unchanged.

**Definition**  For square-summable complex coefficients $f$, put

$$
L_f=\sum_j(f_j b_j^\dagger+\overline f_j b_j),\qquad W(f)=e^{iL_f}.
$$

Use the regular Weyl representation in which $L_f$ is self-adjoint, $W(f)$ is unitary and $W(f)^\dagger=W(-f)$. Each real linear combination $\xi\cdot Z(x)+\eta\cdot Z(y)$ has this form by substituting the mode formulas. One-point terms use $\eta=0$.

**Assumption**  Fourier expand each ordinary function of the lists $Z$. For a function $g$ of $m$ real entries use $\widetilde g(\xi)=(2\pi_{\rm c})^{-m}\int e^{-i\xi\cdot z}g(z)\,d^mz$. Quantize a Fourier exponential as one $W(f)$. For a two-point product integrate its two Fourier weights against that single operator. This specifies all ordering choices without multiplying distributions at sharp points.

## 06  Why evolution exists for all energies

### For Advanced Placement students

**Deduction / Checks 117, 118**  Each exponential used in the correction preserves lengths of states. Adding them with finite total absolute weight can change a length by at most that weight. This one bound works even on a state with a trillion quanta or a wavelength much shorter than $\ell$.

### For first-year graduate students

**Deduction / Checks 113, 117**  Each local function $U,F,J_i,T$ is smooth with compact support in its list, since the inverse metric map is smooth there. Its Fourier transform has finite absolute moments of every order by repeated integration by parts. For a unit list coefficient, the largest nonzero-mode weight at large $k$ is a constant times $k^{3/2}e^{-\ell^2 k^2/2}$. Two position derivatives give $k^2/\sqrt{k}$ and one momentum derivative gives $k\sqrt{k}$. The shell $\max_i|n_i|=m>0$ contains $24m^2+2$ lattice points. The squared coefficients sum uniformly over positions.

**Deduction / Check 117**  The periodic inverse has an integrable kernel, as does its first derivative. Near a source subtract a smooth cutoff times $1/(4\pi_{\rm c}r)$, where $r$ is distance. Its flux for $K$ is one by spherical integration. The residual source is smooth with zero mean, so division of its rapidly decaying nonzero Fourier coefficients by $k^2$ gives a smooth remainder. The singularities $1/r,1/r^2$ are integrable against $r^2dr$. Move the derivative in the shift term to this kernel.

**Deduction / Checks 117, 118**  Push the complex weights and spatial kernels forward to the coefficient $f$. Call the resulting measure $\mu$ and write $M_a=\int\|f\|^a\,d|\mu|(f)$ for its absolute moments, with $M_0=\int d|\mu|$. The preceding bounds give $M_0,M_1,M_2<\infty$. Reality pairs $f$ with $-f$ at conjugate weight. Thus the integral on each state defines

$$
\widehat V=\int W(f)\,d\mu(f)=\widehat V^\dagger,\qquad
 \|\widehat V\|\le M_0,\qquad
 \widehat H=\widehat H_0+\widehat V\ \ge -M_0 .
$$

**Deduction / Check 118**  In the occupation and zero-mode momentum representation the free operator is real multiplication on its maximal square-integrability domain. Adding a bounded symmetric operator preserves self-adjointness there. Indeed at imaginary spectral parameter $i y$ with $|y|>M_0$, the free resolvent times the perturbation has norm below one. The geometric inverse works at both signs. Spectral calculus gives the unitary group $e^{-it\widehat H/\hbar}$ for every real $t$. Occupying any one mode $n$ times gives mean energy at least $\hbar k n-M_0$. The spectrum is unbounded above.

## 07  Does matter really couple to gravity?

### For Advanced Placement students

**Deduction / Check 120**  Change the momentum of a uniform matter field. Its energy cost depends on the metric. The test below subtracts off the energy changes of each field separately. A leftover term means that the two fields interact. The argument also checks that quantization cannot erase this dependence.

### For first-year graduate students

**Definition**  In the region $w=1$ use spatially constant data $h=uI_3$, $p=0$, $\varphi=0$, $\pi=P_*$, where $I_3$ is the identity matrix. These are allowed model data. They need not obey the Einstein constraints. Take all four combinations of $u$ or zero and $P_*$ or zero inside the window.

**Check 120**  The heat operator fixes constants. The inverse Laplacian removes constants. The energy per coordinate volume is $P_*^2 e^{-3\kappa u/2}/2$. Subtract the two separate changes to obtain

$$
\frac{H(u,P_*)-H(u,0)-H(0,P_*)+H(0,0)}{\mathcal V}
       =\tfrac12 P_*^2(e^{-3\kappa u/2}-1).
$$

The linear coefficient is $-3\kappa P_*^2/4$. For $e^{\kappa u/2}=2$, provided the window contains these data, the mixed difference per volume is $-7P_*^2/16$. A trace-free strain $h=\operatorname{diag}(a,-a,0)$ instead changes the matter gradient density to first order by $\kappa a[(\partial_2\varphi)^2-(\partial_1\varphi)^2]/2$, using smoothed fields in the correction.

**Assumption**  Use normalized coherent states with mean annihilation coordinates $\alpha$. Their characteristic function is

$$
\langle W(f)\rangle_\alpha=
 e^{-\hbar\|f\|^2/2}\exp\big(i\,2\operatorname{Re}\sum_j\overline f_j\alpha_j\big).
$$

Use uniqueness of the Fourier transform of finite measures on a separable real Hilbert space, obtained by finite-dimensional projections and uniqueness on cylinder sets.

**Deduction / Checks 118, 119, 120**  If $\widehat V$ were a sum of separate bounded metric and matter terms, its coherent expectation would have zero mixed finite difference for every base point and both translations. Each difference multiplies the Fourier measure by the two translation differences. Uniqueness forces that product measure to vanish. The Gaussian factor is strictly positive, so removing it preserves this zero. The classical symbol would have zero mixed difference everywhere, contradicting the calculation. Thus the coupling survives at every fixed $\hbar>0$.

## 08  From quantum states to classical motion

### For Advanced Placement students

**Deduction / Checks 117, 119**  Start with a quantum packet centered on a classical wave. Over a fixed time interval its spread about the predicted classical motion can be bounded. Making the quantum scale smaller improves the bound. This argument follows the modified law. Agreement with Einstein's law needs a further test.

### For first-year graduate students

**Definition**  Write $b$ for the column of annihilators and $\alpha(t)$ for their classical complex coordinates. The classical interaction is the Fourier integral with $W(f)$ replaced by $w_f(\alpha)=\exp(i\,2\operatorname{Re}\sum_j\overline f_j\alpha_j)$.

**Deduction / Checks 117, 119**  Differentiating the exponential with the canonical equations gives the interaction term in $\dot\alpha$. Its value is $\int f w_f\,d\mu$. Its Lipschitz constant is at most $2M_2$ since $|e^{ix}-e^{iy}|\le|x-y|$.

**Deduction / Checks 117, 119**  Free nonzero modes rotate at frequency $k_j$. Free zero modes shear by $Q_j(t)=Q_j(0)+tP_j(0)$, in units of the reference frequency. The shear generator has norm one in real phase coordinates. The integral equation in the rotating frame has a globally Lipschitz right side. Successive approximations on short intervals, repeated, give unique motion for all finite times.

**Deduction / Checks 118, 119**  Start with the coherent state of center $\alpha(0)$ and evolve it to $\Psi(t)$. Write $E=\| (b-\alpha(t))\Psi(t)\|_{\ell^2\otimes\mathcal H}$, where $\mathcal H$ is the state space. This measures centered annihilation amplitudes and excludes the ordinary coherent vacuum variance. The commutator $[b_j,W(f)]=i\hbar f_j W(f)$ gives the quantum force $\int f W(f)\,d\mu$. By spectral calculus and the commutator of a single projected mode,

$$
\|(W(f)-w_f(\alpha))\Psi\|\le
 \|f\|(E+\sqrt{E^2+\hbar})\le\|f\|(2E+\sqrt{\hbar}).
$$

Only the direction $f$ contributes a vacuum term. No sum of one vacuum term per mode occurs.

**Deduction / Check 119**  In the frame removing state evolution and free rotations, the two forces differ by at most $M_2(2E+\sqrt{\hbar})$. The seven constant modes contribute a shear. With $\delta b=b-\alpha$ its centered generator is $(\delta b-\delta b^\dagger)/(2i)$ on those modes. The creation column has squared norm $E_0^2+7\hbar$ on the state, where $E_0\le E$ is the annihilation norm for the constants. Therefore

$$
\text{shear contribution}\le\tfrac12(E_0+\sqrt{E_0^2+7\hbar})
 \le E+\tfrac12\sqrt{7\hbar}.
$$

For free motion alone, the exact deviation is $|t|\sqrt{7\hbar}/2$. Integrate the total differential inequality with $E(0)=0$ and $a_*=1+2M_2$. This gives

$$
E(t)\le (M_2+\sqrt7/2)\sqrt{\hbar}\,\frac{e^{a_*|t|}-1}{a_*}.
$$

For domain control use the norm $\|\Psi\|+\|b\Psi\|$. Weyl translations preserve its domain by the commutator and $M_1<\infty$. Free motion is bounded there on compact time intervals by the shear formula. The perturbation series therefore converges there for fixed $\hbar$, justifying the integrated identities first on finite smooth vectors and then by closure. The bound holds at fixed $\ell$, with no uniform claim as $\ell$ shrinks.

## 09  Finding the instability

### For Advanced Placement students

**Deduction / Checks 113, 115**  Short-distance blurring changes the balance between a wave's motion and the force that restores it. In the first attempt, one combination of metric components accelerates away from equilibrium. Testing only very long and very short waves would have missed the interval in between.

### For first-year graduate students

**Definition**  Expand at zero fields, so $w=1$. For each nonzero wave choose an orthonormal frame with axis 3 along the wave. Use a common profile of unit mean square. Modal energies below are per unit coordinate volume. Set $u=(h_{11}+h_{22})/\sqrt2$, $v=h_{33}$, with conjugate momenta $p_u,p_v$, and $d=e^{-\ell^2 k^2}$. A quadratic term in smoothed fields acquires weight $d$.

**Check 113**  At zero field, $\Pi_{\rm mat}=p/\kappa$. The kinetic part of twice the quadratic ADM energy is $\|p\|^2-(\operatorname{tr}p)^2/2$. For a metric amplitude $h$ the gradient part divided by $k^2$ is

$$
\|h\|^2-2\|h e_3\|^2+2v\,\operatorname{tr}h-(\operatorname{tr}h)^2
       =2(h_{12}^2-h_{11}h_{22}) .
$$

Here $e_3$ is the third unit vector. To obtain this expression take $h$ times a cosine of unit mean square. The linear connection is $\kappa(\delta_{i3}h_{aj}+\delta_{j3}h_{ai}-\delta_{a3}h_{ij})/2$ times the derivative of the profile for $\Gamma^a_{ij}$. In the integral the second-order connection derivative drops out. Contract the two connection products and the linear Ricci tensor times $\kappa[(\operatorname{tr}h)I_3/2-h]$. Two independent calculations give the displayed form.

**Definition**  Write the scalar quadratic energy as $(p_s^T A p_s+k^2 h_s^T B h_s)/2$, where $h_s=(u,v)^T$ and $p_s=(p_u,p_v)^T$. Omit the two nonlocal terms for this first trial only.

**Checks 113, 115**  Mix the ADM weights with the free identity weights. Hamilton's equations give $\ddot h_s=-k^2AB h_s$ with

$$
A=\begin{pmatrix}1-d&-d/\sqrt2\\-d/\sqrt2&1-d/2\end{pmatrix},\quad
 B=\operatorname{diag}(1-2d,1-d),\quad
 \det(AB)=(1-3d/2)(1-2d)(1-d).
$$

**Deduction / Check 115**  For $1/2<d<2/3$ the determinant is negative, so the two real eigenvalues have opposite signs. At $d=3/5$ it is $-1/125$. One solution grows exponentially if the torus admits such a wave. This rejects the first trial as a linearly stable vacuum model.

## 10  Repairing the nonzero modes

### For Advanced Placement students

**Deduction / Checks 114, 115**  Two extra terms change the balance of motion and restoring force. Each squared frequency below is positive at every finite nonzero wave number. Even the slowest waves in the box have a restoring force. A spatially uniform change needs a separate test.

![energy spectrum](figures/energy-spectrum.png)

**Squared frequency divided by squared wave number. Checks 113–115.** All three curves give the repaired classical equations. The shaded interval marks the first trial's negative determinant. The plotted continuum shows the formulas, with only discrete modes available in a fixed box.

### For first-year graduate students

**Checks 113, 114**  Before smoothing, the linear parts are $C^{(1)}=-2\sqrt2 k^2u/\kappa$ and $D_i^{(1)}=-2\partial_j p_{ij}/\kappa$. Thus $K^{-1}\partial_i D_i^{(1)}=2p_v/\kappa$. The two added energies are $d k^2u^2$ and $d(\sqrt2p_u+p_v)p_v/2$. The first reverses the negative gradient contribution. The second cancels the momentum mixing.

**Checks 114, 115**  Now $A=\operatorname{diag}(1-d,1+d/2)$ and $B=\operatorname{diag}(1,1-d)$. Thus $\omega_u^2/k^2=1-d$ and $\omega_v^2/k^2=(1-d)(1+d/2)$. At $d=3/5$ they are $2/5,13/25$. The two vector amplitudes $\sqrt2h_{13},\sqrt2h_{23}$ give $1-d$. The tensor pair $(h_{11}-h_{22})/\sqrt2,\sqrt2h_{12}$ and the matter field give one.

**Deduction / Checks 113, 114, 115, 118**  At $k=0$ the repairs vanish. For homogeneous $p=s_0 I_3$, the quadratic kinetic density is $-3s_0^2/4$. The full Hamiltonian has a lower bound because of the window. Flat space still has a negative homogeneous energy direction. A stable gravitational ground state is **NOT COMPUTED**.

## 11  The classical comparison with Einstein gravity

### For Advanced Placement students

**Deduction / Checks 116, 121**  An energy can equal zero and still produce motion. Think of the height of a road where it crosses sea level. The slope can be nonzero there. We therefore compare changes of the energies when the fields vary. The slopes determine motion.

### For first-year graduate students

**Definition**  Take a smooth classical configuration with $C=D_i=0$ and all lists inside $z<1$ with a uniform margin. First evaluate the comparison formula at $S_\ell=I$, the identity on smooth classical inputs. No quantum operator at zero smoothing length is assumed.

**Deduction / Check 116**  At this point $H_0$ cancels its subtraction. Differentiating the scalar penalty gives zero since $C=0$. In the last term the variation of $T$ multiplies $D_i=0$. Integrate by parts on the torus to get

$$
\delta H=\int (\delta C+\beta^i\delta D_i)\,d^3x,\qquad
 \beta^i=-\frac{\kappa}{4}\partial_i K^{-1}\operatorname{tr}p .
$$

This is the Einstein vector field with lapse one and shift $\beta^i$ held fixed during variation. The variation of a field-dependent shift in the ADM expression also multiplies zero on these data. This step tests all metric components, including nonlinear terms.

**Deduction / Checks 117, 121**  For finite $\ell$, $0\le1-e^{-x}\le x$ for $x\ge0$ by integrating $e^{-x}$. Hence

$$
\|(I-S_\ell)f\|_{H^m}\le \tfrac12\ell^2\|f\|_{H^{m+2}},
 \quad \|f\|_{H^m}^2=\sum_{\mathbf k}(1+k^2)^m|f_{\mathbf k}|^2
$$

in fixed reference units. Here $m$ is a nonnegative integer and $f_{\mathbf k}$ are orthonormal Fourier coefficients. For fixed smooth fields the same order holds for each required derivative in the uniform norm by absolute Fourier summation. Smooth compositions on bounded ranges, the integrable kernels and the outer smoothing in the variation preserve this order. Therefore the vector field differs by $O(\ell^2)$ on those data, with constants depending on their derivatives.

**Check 113**  As a normalization test insert $q_{ij}=(1-2\Phi)\delta_{ij}$ at zero metric momentum. Then $R^{(1)}=4\sum_i\partial_i^2\Phi$. The linear constraint gives $\sum_i\partial_i^2\Phi=4\pi_{\rm c}G_N\rho$ for nonzero Fourier modes of a weak matter source $\rho$ in $C$. This checks a reference constraint. A nonzero mean source on the torus needs a separate background solution.

**Definition**  An instantaneous comparison does not control the separation of entire solution histories. Uniform convergence of the evolution as $\ell$ tends to zero is **NOT COMPUTED**.

## 12  A flat geometry that fails the constraint test

### For Advanced Placement students

**Deduction / Checks 115, 121**  Take a flat ruler and mark it unevenly along one direction. Its spacing varies while its intrinsic curvature remains zero. Einstein gravity allows this relabeling. In the proposed model the markings begin to move. The effect becomes small for widely separated markings, yet it survives at every nonzero wave number.

### For first-year graduate students

**Definition**  Use $z_3=x^3$, $h_{33}=v(z_3)=A_*\cos(kz_3)$ and set all other variables to zero. Choose a nonzero allowed $k$ and $A_*\ne0$ small enough for the window plateau. The spatial line element is $dx_1^2+dx_2^2+e^{\kappa v}dz_3^2$.

**Deduction / Checks 113, 116, 121**  The only possible connection is $\Gamma^3_{33}=\kappa v'/2$. Its derivative and square cancel in the Ricci tensor. The same holds for $S_\ell v$. The metric is flat, with longitudinal circumference $\int_0^L e^{\kappa v/2}dz_3$. Use that circumference for the evenly marked comparison. Both constraints vanish. The first variation of integrated curvature is zero here. The Ricci term vanishes and the connection variation integrates to a boundary divergence. Both repairs have zero derivative since $C,D_i,T$ vanish.

**Deduction / Checks 115, 121**  Only the free energy minus its smoothed copy contributes. The exact initial momentum derivative and the linear part of the subsequent constraint derivative are

$$
\dot p_{33}=-k^2(1-d)v,\qquad
 \dot D_3=\frac{2k^2(1-d)}{\kappa}\partial_3 v+O(A_*^2).
$$

The nonzero linear term proves failure for all sufficiently small nonzero amplitudes. In uniform longitudinal coordinates with constant metric the force is zero. This discrepancy obstructs interpreting the preferred coordinates as pure gauge.

![energy constraint](figures/energy-constraint.png)

**Fraction of the free restoring force. Checks 115 and 121.** The curve is $1-e^{-(k\ell)^2}$. It approaches one at short wavelengths and behaves as $(k\ell)^2$ at long wavelengths. This is a classical diagnostic of the proposed law.

## 13  An exact bound at arbitrarily high energy

### For Advanced Placement students

**Deduction / Checks 117, 119, 122**  At high frequency the interaction can make only a small absolute change in the amplitude of one mode during a fixed time. At high occupation it can make only a small fractional change in that mode's mean population. These are distinct ways of raising energy. The bounds apply even when the other fields also contain many quanta.

### For first-year graduate students

**Definition**  Set $b_j(t)=e^{it\widehat H/\hbar}b_j e^{-it\widehat H/\hbar}$, with the same convention for $W_t$. For a nonzero mode define $B_j=\int |f_j|\,d|\mu|(f)$.

**Deduction / Checks 117, 119, 122**  Integrate the exact equation for a single mode to obtain

$$
b_j(t)-e^{-ik_jt}b_j
   =\int_0^t e^{-ik_j(t-s)}\int f_j W_s(f)\,d\mu(f)\,ds .
$$

First take vectors in the common annihilator domain. Truncation in the other modes approximates every vector in the single-mode domain in its graph norm. Closedness then extends the identity to that domain. The difference extends to a bounded operator of norm at most $|t|B_j$. The derivative weights from the list give $B_j\le C_* k_j^{3/2}e^{-\ell^2 k_j^2/2}$ with a finite mode-independent constant $C_*$ at fixed $L,\ell,R_j,\kappa$. Lower powers can be absorbed because $k_j\ge 2\pi_{\rm c}/L$.

**Deduction / Check 122**  Let $n_j(t)=\|b_j(t)\Psi\|^2/\hbar$ for a normalized state with finite initial mean in that mode. Put $\epsilon_j=|t|B_j/\sqrt{\hbar}$. The reverse triangle inequality gives

$$
|\sqrt{n_j(t)}-\sqrt{n_j(0)}|\le\epsilon_j,\qquad
 |n_j(t)-n_j(0)|\le2\epsilon_j\sqrt{n_j(0)}+\epsilon_j^2 .
$$

At fixed time the fractional bound goes to zero for large initial occupation. This is a restriction on energy transfer built into the model. Whether nature has such behavior is **NOT COMPUTED**.

![energy response](figures/energy-response.png)

**High-frequency envelope. Checks 117 and 122.** The vertical axis is $y^{3/2}e^{-y^2/2}$ for $y=k\ell$, after factoring out $C_*\ell^{-3/2}$. This bounds the amplitude response per unit time. The curve describes a bound on the model's dynamics.

## 14  What the construction establishes

### For Advanced Placement students

**Deduction / Checks 113, 115, 118, 120, 121, 122**  There is a meaningful difference between giving rules at any energy and finding the rules that govern nature. This model meets the first test. It assigns different classical motion to two coordinate descriptions of the same flat geometry in Einstein gravity. A claim that it reproduces all of Einstein gravity would already fail on flat space.

### For first-year graduate students

| Checks | Question | Conclusion |
|---|---|---|
| 117, 118 | Does a continuum quantum Hamiltonian exist for fixed positive smoothing length on a finite torus? | Yes, at all energies. |
| 119, 120 | Can the metric and matter evolve as two independent quantum systems? | The mixed difference rules this out. |
| 114, 115 | Are the nonzero linear frequencies real at the origin? | Yes, after both corrections. |
| 113, 118 | Is the flat origin a local energy minimum for the full classical model? | No. Test the uniform trace momentum. |
| 116, 121 | Do constrained classical data reproduce the Einstein vector field? | In the smooth comparison limit inside the window. |
| 115, 121 | Are the Einstein constraints preserved at fixed resolution? | No. The flat example fails. |
| 117, 122 | Can the amplitude of an arbitrarily short wave respond strongly in fixed time? | Its absolute change from free evolution is bounded by a decaying envelope. |

### What a stronger construction would have to change

**Deduction / Checks 113, 115, 121**  Reducing $\ell$ cannot make the constraint failure identically zero at finite $\ell$. Changing the two penalty coefficients alone cannot fix the flat example because both corrections have zero first variation there. Possible changes include modifying how the free subtraction treats longitudinal coordinates or reducing the phase space before applying the smoothing.

**Definition**  A proof of Einstein evolution on a physical quantum constraint space, a stable vacuum with the observed gravitational degrees of freedom, and a relativistic interacting theory without preferred coordinates are **NOT COMPUTED**. The construction gives no impossibility theorem for other approaches. It also gives no evidence of a black-hole resolution or of observational viability.

## 15  Provenance and notation

### For Advanced Placement students

**Source**  The question explicitly includes arbitrarily high energies. The model was developed algebraically without web or literature searches for this attempt. Its parameters were chosen to make a definite mathematical test possible. There are no fitted observations, external simulations or claims of historical priority.

### For first-year graduate students

**Definition**  The ADM constraints, bosonic representation, Weyl ordering and preferred spatial smoothing are inputs. The interaction and its two coefficients are a proposed choice. Theorems used as mathematical background include the spectral theorem, Fourier inversion and the canonical representation of free bosons. The analytic estimates concern the specified model. A program checking an identity is not a proof about an infinite-dimensional domain.

### Symbol choices

**Definition**  Here the metric is spatial and positive. $h$ is its logarithm divided by $\kappa$, with $p$ its conjugate. A spacetime perturbation about Minkowski space would have different components. $C$ is the scalar constraint density, $D_i$ a momentum constraint density, $K$ the positive reference Laplacian, $F$ a weighted constraint and $T$ a weighted trace. None denotes a spacetime curvature derivative or a stress tensor here. A hat denotes an operator, except that the mode and Weyl operators are written without hats. $\ell$ is a fixed length in the reference metric. It is independent of any algebraic length used to normalize a curvature action.

**Definition**  The symbol $\pi$ denotes scalar momentum and $\pi_{\rm c}$ is the circle constant. $b(y)$ is a real switch function and $b_j$ an annihilator scaled by $\sqrt{\hbar}$. $R$ is the curvature of a spatial slice and $R_j$ a positive window scale. $k$ is a spatial wave number. $d$ is the squared multiplier of the smoothing operator. $E$ in the packet estimate is a norm of a deviation. It is distinct from energy. The index $j$ is local to a list or a mode expansion.

### Checks and corrections

**Source**  The first symbolic run stopped at an unmatched bracket. A divided difference was then checked by integrating the exponential. A quantified inequality replaced a comparison of expression forms. The matrix test subtracts both sides before simplification. The heat bound uses its integral identity. All six calculations ran again after these corrections. Review found that I had omitted the creation part of the free zero-mode shear. Check 119 now tests the seven vacuum contributions, and the bound includes $\sqrt{7\hbar}/2$ in its forcing term. The full rerun passed. Review also clarified the modal volume convention, the distinction between momentum and velocity, the constraint test and the labels on the frequency plot.

## 16  Reproducing the calculations

### For Advanced Placement students

**Source**  Each program checks the same integer instructions. The numbers below count comparisons in one run. Separate symbolic work checks identities from formulas. Shared arithmetic can reproduce a shared mistake. The proof of the operator estimates is given in words and equations.

| Check | Subject | Comparisons per run |
|---|---|---|
| 113 | Metric, constraint and curvature contractions | 4378 |
| 114 | Constraint corrections to the quadratic form | 2187 |
| 115 | Instability, frequencies and restoring force | 699 |
| 116 | Variation on constrained data | 512 |
| 117 | Lattice shells and kernel integrability | 24 |
| 118 | Ordering analogues and energy bounds | 904 |
| 119 | Commutators and packet estimate | 1146 |
| 120 | Matter coupling and mixed differences | 256 |
| 121 | Flat data and smoothing discrepancy | 144 |
| 122 | Response and occupation bounds | 560 |

### For first-year graduate students

**Source**  Rust, C, C++, Python, Ruby and Wolfram Language each performed **10,810** additional comparisons, for **224,957** each overall. The common function $\mathrm{verify}(\mathrm{path})$ reads triples for literals, sums, products and equalities. The local calculation commit, independent of the publication state, is

`b4c3d1879e52a7665f29010ff3ecd8391e7b2cde`.

**Source**  From the project root run the commands below. The full verification builds the C program with CMake and the Rust package with Cargo. It uses the installed Wolfram kernel and compares all outputs. The last five commands repeat the Rust calculation alone.

**Run**  `source my-venv/bin/activate`

**Run**  `DIRECT_WOLFRAM_KERNEL=1 make verify`

**Run**  `python checks/program.py /tmp/context-instructions`

**Run**  `cd checks/rust`

**Run**  `/Users/nsh/.cargo/bin/cargo build --offline`

**Run**  `/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions`

**Run**  `cd ../..`

**Source**  For independent review, match the assignments and replies under /root/energy_terms, /root/energy_audit and /root/energy_master. These reviews concern terminology and coverage of statements by the ledger.
