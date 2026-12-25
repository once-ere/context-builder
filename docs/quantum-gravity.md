# Quantum gravity at low energy

## 01  Can a collision reveal an extra gravity mode?

### For Advanced Placement students

**Assumption**  Keep the usual quantum rules. Change how spacetime bends by including the square of its scalar curvature, a number describing one aspect of the bending at each event. Treat gravity and two kinds of matter as quantum fields. Work close to flat spacetime, at energies where the leading terms are reliable. This is a proposed low-energy model. A complete theory at every energy is **NOT COMPUTED**.

**Checks 106, 107, 108, 109, 110**  In this model gravity has a massive vibration called the **scalaron** alongside two transverse tensor vibrations. Imagine colliding two particles of kind 1 head-on and counting pairs of kind 2. Gravity can transfer energy between the two kinds. At leading order the scalaron changes the pattern of outgoing directions.

**Definition**  Let $\theta$ be the angle from a beam to an outgoing particle and $x=\cos\theta$. The quantity $s$ is the square of the total energy in the frame where the beams balance. Write $M_s$ for the scalaron mass, $r_s=s/M_s^2$, and $D_s(x)$ for the differential cross section, which measures scattering per unit solid angle. Use units with light speed and the reduced Planck constant equal to one.

![gravity angles](figures/gravity-angles.png)

**Angular prediction. Checks 109–111.** Each curve is divided by its own value at a right angle. The ends are the beam directions. Exchanging the outgoing particles sends $x$ to $-x$ and leaves the shape unchanged. These curves show calculated shapes, with no experimental points.

### For first-year graduate students

**Checks 110, 111**  For two distinct massless real scalar species with minimal gravitational coupling, at $s=M_s^2/2$ the forward value divided by the sideways value is

$$
\frac{D_s(1)}{D_s(0)}=\frac{4}{25}.
$$

In the Einstein limit this ratio is zero for this channel at tree level. Tree level means that the calculation uses diagrams without a closed sequence of internal propagators. The ratios concern pointwise angular densities. Finite detector bins would require angular integration.

**Assumption**  The scalaron lies well below the cutoff, the energy where the chosen expansion loses accuracy. Higher-order interactions are small over the comparison range. The numerical benchmark illustrates a hypothesis. The mass, experimental feasibility and evidence that nature selects this model are **NOT COMPUTED**.

## 02  Change the gravitational action

### For Advanced Placement students

**Definition**  An action assigns a number to a history of the fields. The classical equations require its first change to vanish under small variations that vanish near the boundary. In the formula below $R$ is scalar curvature.

**Check 106**  The $R^2$ term changes the equation. We can identify the extra mode in two ways. One uses the trace, a sum of components of the field equation. The other rewrites the curvature square using a new variable. Both give the same mass $M_s$.

### For first-year graduate students

**Definition**  Use four coordinates $x^\mu$, with Greek indices from 0 through 3 summed when repeated in opposite positions. The matter metric $G_J$ has signature $(+---)$. For a metric $g$ write $dV_g=d^4x\sqrt{|\det g|}$, $(\partial u)_g^2=g^{\mu\nu}\partial_\mu u\,\partial_\nu u$, with $g^{\mu\nu}$ its inverse. Use the torsion-free metric derivative $\nabla$, $\Box_g=\nabla_\mu\nabla^\mu$ and $[\nabla_\mu,\nabla_\nu]v^\rho=R^\rho{}_{\lambda\mu\nu}v^\lambda$ on vectors. Contract $R_{\lambda\nu}=R^\rho{}_{\lambda\rho\nu}$, $R=g^{\lambda\nu}R_{\lambda\nu}$. Subscripts on curvature select the metric.

**Assumption**  Set $\kappa_g^2=32\pi G_N>0$ with Newton constant $G_N$, and choose $\kappa_g,M_s>0$. With zero vacuum term take the following leading action for real fields $\varphi_1,\varphi_2$.

$$
S_J=\int dV_{G_J}\left[-\frac{2}{\kappa_g^2} f(R_J)
       +\frac12\sum_{a=1}^2(\partial\varphi_a)_{G_J}^2\right],
 \qquad f(R)=R-\frac{R^2}{6M_s^2}.
$$

Keep the curvature square dynamically. Assume independent constant shifts and sign changes of each matter field and neglect other local operators at this order.

**Assumption**  Use the metric variation identity below with $g=G_J$, $F=df/dR$. The tensor $T_{\mu\nu}$ is twice the variation of the matter action with respect to the inverse metric per unit invariant volume. Boundary variations are discarded.

$$
\delta\!\int dV_g f(R)=\int dV_g\,\mathcal E_{\mu\nu}\,\delta g^{\mu\nu},\qquad
 \mathcal E_{\mu\nu}=F R_{\mu\nu}-\tfrac12 g_{\mu\nu} f
 +(g_{\mu\nu}\Box_g-\nabla_\mu\nabla_\nu)F .
$$

**Check 106**  Stationarity gives $\mathcal E_{\mu\nu}=\kappa_g^2 T_{\mu\nu}/4=8\pi G_N T_{\mu\nu}$. For $f=R$ the left side is $R_{\mu\nu}-g_{\mu\nu}R/2$, Einstein's tensor. For the quadratic choice, contraction in vacuum gives

$$
0=F R-2f+3\Box_g F=-R-\Box_g R/M_s^2,
 \qquad (\Box_g+M_s^2)R=0 .
$$

The zero on the left assumes zero source. A matter trace would source this equation.

## 03  Make the additional field explicit

### For Advanced Placement students

**Check 106**  Replace a square by a simpler expression with an adjustable variable $F$. Solving for that variable puts back exactly what was removed. After a change of the metric used to measure lengths, the derivatives of $F$ describe a propagating field. Its potential energy has a minimum at the flat vacuum.

### For first-year graduate students

**Check 106**  Inside the gravitational term replace $f(R_J)$ by

$$
F R_J+\tfrac32 M_s^2(F-1)^2.
$$

Varying $F$ gives $R_J+3M_s^2(F-1)=0$. Substitution yields the original $f$. On the branch $F>0$ define the Einstein metric $G_E=F G_J$, the scalaron $\chi=\sqrt6\log F/\kappa_g$ and $b_g=\kappa_g/\sqrt6$.

**Assumption**  Use the four-dimensional conformal identities

$$
dV_{G_J}=F^{-2}dV_{G_E},\quad G_J^{\mu\nu}=F G_E^{\mu\nu},\quad
 R_J=F\left[R_E+3\Box_{G_E}\log F-\tfrac32(\partial\log F)_{G_E}^2\right].
$$

Take fields and boundary terms such that the integrated wave operator on $\log F$ can be dropped. Quantize perturbatively in the Einstein variables. Equivalence of arbitrary quantum measures is **NOT COMPUTED**.

**Check 106**  The remaining factors of $F$ give the action and scalar potential

$$
\begin{aligned}
S_E&=\int dV_{G_E}\left[-\frac{2R_E}{\kappa_g^2}
 +\frac12(\partial\chi)_{G_E}^2-V_s(\chi)
 +\frac{e^{-b_g\chi}}2\sum_{a=1}^2(\partial\varphi_a)_{G_E}^2\right],\\
V_s(\chi)&=\frac{3M_s^2}{\kappa_g^2}(1-e^{-b_g\chi})^2 .
\end{aligned}
$$

The coefficient $3 b_g^2/\kappa_g^2=1/2$ fixes the kinetic sign. At $\chi=0$, $V_s=V_s'=0$ and $V_s''=M_s^2$, where primes denote derivatives with respect to $\chi$. The factor $e^{-b_g\chi}$ has derivative $-b_g$ there. This fixes the coupling used in the collision.

### Where the approximation enters

**Assumption**  Treat this as an effective field theory, an expansion valid below an assumed cutoff $\Lambda_{\rm cut}$. Use $0<s\le M_s^2/2$, $M_s\ll\Lambda_{\rm cut}$ and $\kappa_g^2s\ll1$. Assume a power counting in which all remaining symmetry-allowed local terms are subleading here. Include them as counterterms when going to higher orders. Their finite coefficients, the region near the scalaron resonance and a short-distance completion are **NOT COMPUTED**.

## 04  What is second quantized?

### For Advanced Placement students

**Definition**  One field can carry zero, one or many quanta. A creation operator adds one quantum in a chosen wave mode. Its adjoint removes one with a weight set by the occupation number. A state is a superposition of occupation patterns. The vacuum is the state with no quanta in any of the free modes.

**Check 107**  Represent a state of $n$ quanta by the unnormalized monomial $z^n$. Multiplication by $z$ creates and differentiation removes. On the vacuum $1$, two creations followed by two removals give $d^2z^2/dz^2=2$. This counts the two ways to remove a pair. The number 2 here is a matrix element in this basis, not a probability.

### For first-year graduate students

**Assumption**  Use the Minkowski background $\eta=\operatorname{diag}(1,-1,-1,-1)$ and write $G_E=\eta+h$ with $h=\kappa_g\gamma^{(g)}$. Quantize the two transverse tensor polarizations of the canonical field $\gamma^{(g)}$, the scalaron and both matter species. For the free expansion use mode labels $A=+,\times,\chi,1,2$, masses $m_\chi=M_s$ and all other $m_A=0$. The scalaron denotes a free perturbative mode. Exact stability is **NOT COMPUTED**.

**Definition**  For spatial momentum $\mathbf p$, set $\omega_A=\sqrt{|\mathbf p|^2+m_A^2}$, $p\cdot x=\omega_A x^0-\mathbf p\cdot\mathbf x$ and $d\Pi_A=d^3\mathbf p/[(2\pi)^3 2\omega_A]$. The dot on spatial vectors is Euclidean. The symbol $i$ squares to $-1$, and $\dagger$ means adjoint.

**Assumption**  Use bosonic Fock space, the direct sum of symmetric many-particle spaces. Let $a_A$ annihilate the vacuum and $a_A^\dagger$ create a quantum. With $[U,V]=UV-VU$, label delta $\delta_{AB}$ and spatial Dirac delta $\delta^3$, impose

$$
[a_A(\mathbf p),a_B^\dagger(\mathbf k)]
  =(2\pi)^3 2\omega_A\delta_{AB}\delta^3(\mathbf p-\mathbf k).
$$

Annihilators commute with each other, as do creators. For $X_\chi=\chi$ and $X_a=\varphi_a$ with $a=1,2$, use the free field expansion

$$
\widehat X_A(x)=\int d\Pi_A\big[a_A(\mathbf p)e^{-ip\cdot x}
             +a_A^\dagger(\mathbf p)e^{ip\cdot x}\big] .
$$

For the radiative tensor, multiply each annihilation term by its direction-dependent unit polarization tensor and the creation term by its complex conjugate, then sum over $+,\times$.

**Check 107**  For one normalized wave packet take $\langle z^m,z^n\rangle=n!\delta_{mn}$, where $n!$ is the factorial. Differentiation and multiplication are adjoints in this norm. Their commutator is one and $z\,d/dz$ has eigenvalue $n$. A finite test retaining $N$ states gives $1-N$ on the top state. The exact identity uses unrestricted polynomials. Each time factor solves the mode equation $(\partial_0^2+\omega_A^2)X=0$.

## 05  Two tensor polarizations and a virtual exchange

### For Advanced Placement students

**Check 108**  A tensor wave moving along the third spatial axis can stretch two perpendicular directions oppositely or shear them. The two patterns below are the two independent ways that a conserved source couples at the massless pole. A pole is a singular factor in a propagator, the rule for carrying an excitation from one interaction to another.

### For first-year graduate students

**Definition**  Raise and lower flat indices with $\eta$. Define $U:V=U^{\mu\nu}V_{\mu\nu}$, ${\rm tr}_\eta U=\eta_{\mu\nu}U^{\mu\nu}$. In the plane of axes 1 and 2 use the following blocks, extended by zeros along time and axis 3.

$$
H_+=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 H_\times=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 e_\lambda=H_\lambda/\sqrt2\quad(\lambda=+,\times).
$$

**Assumption**  Use the perturbative scattering prescription around flat spacetime. Use de Donder gauge $\partial^\mu\gamma^{(g)}_{\mu\nu}=\partial_\nu{\rm tr}_\eta\gamma^{(g)}/2$, with gauge fixing and the corresponding Faddeev–Popov determinant in the path integral. The determinant accounts for the gauge orbit measure. Take the graviton propagator contracted with symmetric sources $U,V$ and the scalaron propagator to be

$$
\frac{i\,\mathcal P_g(U,V)}{q^2+i0},\quad
 \mathcal P_g(U,V)=U:V-\tfrac12{\rm tr}_\eta U\,{\rm tr}_\eta V,\qquad
 \frac{i}{q^2-M_s^2+i0}.
$$

Here $q$ is the four-momentum carried between vertices, $q^2=q\cdot q$, and $i0$ is the positive infinitesimal imaginary displacement. These covariant rules are inputs. A derivation of the full gauge-fixed quantum measure is **NOT COMPUTED**.

**Check 108**  At $q=(1,0,0,1)$, source conservation $q_\mu U^{\mu\nu}=0$ equates rows 0 and 3. Symmetry equates the corresponding columns. Do the same for $V$. The remaining terms are

$$
\mathcal P_g(U,V)=\tfrac12(U^{11}-U^{22})(V^{11}-V^{22})+2U^{12}V^{12}
 =\sum_{\lambda=+,\times}(U:e_\lambda)(V:e_\lambda).
$$

The six independent symmetric sources span this constrained space. Their pairwise contractions test the bilinear identity. Each $e_\lambda$ has unit norm and the two are orthogonal.

**Deduction / Checks 108, 109**  For $V=U^*$, where the star conjugates entries, the numerator $\mathcal P_g(U,U^*)$ is a sum of two squared moduli. In the collision the exchanged momentum is timelike, $q^2=s>0$. There we use the covariant numerator. Substituting only the two on-shell patterns into that exchange would apply the null-momentum identity outside its domain.

## 06  One collision, two quantum amplitudes

### For Advanced Placement students

**Checks 109, 110**  Two particles can disappear from one field and two can appear in another. The two possible mediators lead to the same final state. Add their amplitudes before taking the squared modulus. At exactly zero angle the tensor-exchange diagram gives zero. Only the scalaron diagram contributes to this forward amplitude at the stated order.

### For first-year graduate students

**Definition**  Write $11\to22$ for $\varphi_1\varphi_1\to\varphi_2\varphi_2$. With $E=\sqrt{s}/2$, choose four-momenta

$$
p_{1,2}=E(1,0,0,\pm1),\qquad
 p_{3,4}=E(1,\pm\sqrt{1-x^2},0,\pm x).
$$

The first sign in each pair goes with the first index. For incoming momenta $a,b$ at one vertex set

$$
W^{\mu\nu}(a,b)=a^\mu b^\nu+b^\mu a^\nu-\eta^{\mu\nu}a\cdot b,\qquad
 W_i=W(p_1,p_2),\quad W_f=W(-p_3,-p_4).
$$

**Assumption**  Use plane waves $e^{-ip\cdot x}$, weight $e^{iS_E}$ and define $i\mathcal M$ as the connected scattering coefficient after removing the overall four-momentum delta factor. At the order retained include the two exchange diagrams. Use $\delta\sqrt{|\det G_E|}={\rm tr}_\eta h/2$ and $\delta G_E^{\mu\nu}=-h^{\mu\nu}$ to first order about $\eta$.

**Checks 106, 109**  Taking the term bilinear in two incoming waves of the same species gives vertices $i\kappa_g W^{\mu\nu}/2$ and $i b_g\,a\cdot b$. The two derivatives contribute $(-i)^2$. The scalaron vertex uses the derivative of $e^{-b_g\chi}$. For $q=p_1+p_2=p_3+p_4$ all four external squares are zero and

$$
q_\mu W_i^{\mu\nu}=q_\mu W_f^{\mu\nu}=0,\qquad
 {\rm tr}_\eta W_i={\rm tr}_\eta W_f=-s,\qquad
 \mathcal P_g(W_i,W_f)=-s^2(1-x^2)/4 .
$$

**Checks 109, 110**  Multiplying each pair of vertices by its propagator and dividing by $i$ gives, away from the poles,

$$
\begin{aligned}
 \mathcal M_g&=-\frac{\kappa_g^2}{4s}\mathcal P_g(W_i,W_f)
       =\frac{\kappa_g^2s}{16}(1-x^2),&
 \mathcal M_\chi&=-\frac{b_g^2s^2}{4(s-M_s^2)},\\
 \mathcal M_{\rm tree}&=\mathcal M_g+\mathcal M_\chi
       =C_s[B_s-P_2(x)],&
 C_s&=\frac{\kappa_g^2s}{24},\qquad B_s=\frac{1}{1-r_s}.
\end{aligned}
$$

Here $P_2(x)=(3x^2-1)/2$ is the second Legendre polynomial. At fixed $s$, sending $M_s^2$ formally to infinity recovers $\mathcal M_g$. Sending $\kappa_g$ to zero removes the exchange amplitude.

## 07  From an amplitude to a measurable rate

### For Advanced Placement students

**Checks 110, 111, 112**  A cross section is an effective area. A differential cross section tells us how that area is distributed over directions. Measuring the same collision at two angles cancels an overall factor. That is why a shape can give information about a mass even when the overall scale is uncertain. We assume a probability-conservation rule that relates forward scattering to a sum over possible outcomes. We calculate the term for a pair of kind 2.

### For first-year graduate students

**Assumption**  Use relativistically normalized incoming states, flux $2s$ and massless two-body phase space $d\Phi_2=d\Omega/(32\pi^2)$, including the four-momentum delta factor in the definition of phase space. A solid angle element is $d\Omega=d\phi\,dx$ with azimuth $\phi$ and $x$ increasing from $-1$ to 1. Integrate over the whole sphere and divide by $2!$ for the identical 22 pair.

**Checks 110, 111**  With $\sigma_{22}$ the cross section for $11\to22$, the leading result is

$$
D_s(x)=\frac{d\sigma_{22}}{d\Omega}
 =\frac{1}{2s}\,\frac{1}{2!}\,\frac{|\mathcal M_{\rm tree}|^2}{32\pi^2}
 =\frac{C_s^2}{128\pi^2s}[B_s-P_2(x)]^2 .
$$

Define the angular average by $\langle u\rangle=\tfrac12\int_{-1}^1u(x)\,dx$. The averages of $1,x^2,x^4$ are $1,1/3,1/5$. Thus $\langle P_2\rangle=0$ and $\langle P_2^2\rangle=1/5$. Integrating gives

$$
\sigma_{22}=\frac{C_s^2}{32\pi s}(B_s^2+1/5).
$$

The interference between the constant and $P_2$ parts integrates to zero. The constant part includes a contribution from Einstein exchange.

### A quantum consistency condition

**Assumption**  Assume the perturbative optical theorem, which relates the imaginary part of forward elastic scattering to a sum over physical intermediate states. A cut selects a term in that sum by putting the indicated particles on their mass shells. Use this rule to predict the contribution required from a pair of kind 2 to $11\to11$ at fourth order in $\kappa_g$.

**Check 111**  Writing ${\rm Im}$ for the imaginary part, this single contribution is

$$
\left.2\,{\rm Im}\,\mathcal M_{11\to11}^{(1)}(s,0^\circ)\right|_{22}
 =\frac{1}{2!}\int d\Phi_2\,|\mathcal M_{\rm tree}|^2
 =\frac{C_s^2}{16\pi}(B_s^2+1/5)=2s\sigma_{22}.
$$

Here the superscript $(1)$ denotes one loop and $0^\circ$ specifies the forward angle. The calculation evaluates the right-hand integral. An independent loop evaluation, cuts through gravitons, the full forward limit with long-range contributions and a proof of unitarity are **NOT COMPUTED**.

## 08  A test that can fail at a second energy

### For Advanced Placement students

**Checks 110, 112**  If one unknown mass sets the shape, inferring it at two beam energies should give the same answer. A different interaction can pass an angular test at a single energy. The example below shows how changing the beam energy can expose that ambiguity.

### For first-year graduate students

**Checks 110, 112**  Below the resonance in our range the amplitude is real and positive. Write $Y_s(x)=\sqrt{D_s(x)}$ and $y_s=Y_s(1)/Y_s(0)$. Then

$$
y_s=\frac{B_s-1}{B_s+1/2}=\frac{2r_s}{3-r_s},\qquad
 \widehat M_s^2(s)=\frac{s(2+y_s)}{3y_s},\qquad
 2Y_s(1/\sqrt2)=Y_s(0)+Y_s(1).
$$

The inferred mass squared $\widehat M_s^2$ requires $y_s>0$. The midpoint identity follows because $Y_s$ is linear in $x^2$ plus a constant. The normalized curve is $[1-(1-y_s)x^2]^2$. At $r_s=1/2$, $y_s=2/5$. Squaring produces the ratio $4/25$.

**Assumption**  For a competing model add a direct local interaction $c_d(\partial\varphi_1)^2_\eta(\partial\varphi_2)^2_\eta$ to the flat-space density with $c_d=\kappa_g^2/(24M_s^2)$. This deliberately tests the assumption that other terms are small.

**Check 112**  The two assignments within each pair give $\Delta\mathcal M=4c_d(p_1\cdot p_2)(p_3\cdot p_4)=c_d s^2$. This shifts $B_s$ to $B_s+r_s$ and preserves the midpoint relation. Applying the original estimator to the altered rates gives

$$
\frac{\widehat M_s^2}{M_s^2}=\frac{1+r_s-r_s^2}{2-r_s}.
$$

In a common unit of energy squared take $M_s^2=4$ and $s=1,4/3$. The inferred values are $19/7$ and $44/15$. Both exceed their respective $2s$, so each fit is in range. No single mass reproduces both ratios.

![gravity test](figures/gravity-test.png)

**Tests over an energy range. Checks 110–112.** Left, the total cross section for this channel and the selected cut share the dimensionless factor $B_s^2+1/5$. Right, the dashed curve shows the inferred mass squared divided by the input value when the extra contact term is present. Only the two marked fits have been tested against the energy bound. Elsewhere the dashed curve shows the formal estimate. Values at zero are limits from positive energy.

## 09  Provenance and limits of the conclusion

### For Advanced Placement students

**Source**  The requested choice was to change gravity, quantum theory or both. This calculation changes gravity. It keeps the familiar rule for combining amplitudes and uses the same quantum description for the gravitational waves and the matter fields. The collision is a thought experiment. The work contains no new measurements and makes no claim of historical priority.

**Deduction / Checks 106, 107, 108, 109, 110, 111, 112**  The result is conditional. It connects an action, free quantum states, a tree amplitude and the contribution that one channel must make under a probability-conservation rule. It supplies a way to reject a one-mass description. Agreement would leave open other explanations for the same angular pattern.

### For first-year graduate students

**Assumption**  Start from a reduced torsion-free metric theory. Its coordinate metric $G$ becomes $G_J$ before the field change and $G_E$ labels the rescaled variable. Match the curvature coefficient $8 k_R/\ell^2=-2/\kappa_g^2$ for a length $\ell>0$ and dimensionless $k_R<0$, with zero volume coefficient $\Lambda_v$. The limits on quantization of the original classical system still apply. This calculation begins with a new metric model. Quantization of an unrestricted connection or of additional spinor sectors is **NOT COMPUTED**.

**Checks 106, 108**  For either transverse pattern the metric coefficient in $h$ is $\kappa_g/\sqrt2$ times the corresponding unit-mode field. Thus a reduced kinetic coefficient $-4k_R/\ell^2$ becomes $1/2$. Here $G_N$ is a coupling, $\gamma^{(g)}$ a tensor field, $F$ a curvature derivative, $M_s$ a mass, $s$ an invariant and $x$ without an index the angular cosine in a scattering formula. The symbols $\varphi_a$ label matter and $\phi$ is an azimuth. The symbol $q$ in a propagator denotes momentum. A loop in a scattering diagram refers to an internal momentum integration.

### Origins of the inputs

**Source**  The effective-field-theory prescription follows J. F. Donoghue, *General relativity as an effective field theory*, [gr-qc/9405057](https://arxiv.org/abs/gr-qc/9405057), pp. 9–10, 12 and 14. The assumption that one extra scalar is light enough to retain explicitly is part of this model.

**Source**  Y. Ema, *Dynamical Emergence of Scalaron in Higgs Inflation*, [arXiv 1907.00993](https://arxiv.org/abs/1907.00993), pp. 6, 8–9, 11 and 18–19, supplies context for the curvature square, scalar exchange and conformal convention. Here the Ricci sign is reversed relative to Ema, matter is minimally coupled in the original metric and we retain its original field coordinates.

**Source**  Scattering conventions use the Particle Data Group, [Kinematics](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-kinematics.pdf) (2024), pp. 6–7, and University of Texas notes, [Optical Theorem](https://web2.ph.utexas.edu/~vadim/Classes/2024f-qft/Optical.pdf), pp. 1–3. The flux, state normalization and cutting rule are assumptions. The contractions and integrals were evaluated locally.

## 10  How to reproduce the checks

### For Advanced Placement students

**Source**  A check number identifies a calculation. The six implementations use the same list of integer operations. Agreement checks the arithmetic across languages. An error in the common list could survive that comparison. The additional symbolic calculation starts from field and momentum formulas. It does not use the list to derive its identities.

| Check | What was compared | Comparisons per run |
|---|---|---|
| 106 | Auxiliary field, trace and normalization | 398 |
| 107 | Creation, removal and the finite boundary | 362 |
| 108 | Massless pole on conserved tensors | 180 |
| 109 | Vertices and four-momentum contractions | 400 |
| 110 | Coherent sum and angular ratio | 1652 |
| 111 | Integrated rate and selected cut | 89 |
| 112 | Two energies and a contact interaction | 36 |

### For first-year graduate students

**Source**  The seven additions contribute **3,117** of the **214,147** comparisons per implementation. These counts exclude symbolic assertions. The local calculation snapshot in `.local/gravity-evidence.git` has identifier

`90148500ae280bf4e0889bf2049d4208bb236482`.

The ledger records the digest of each input and result. The build checks the snapshot from the registered files independently of publication.

**Source**  Run the following commands from the project root on the configured Mac. Each language implements `verify(path)`. Its input is a list of triples, with operations for integer literals, sums, products and equality tests. The negative of a check number selects an equality test. Rust, C, C++, Python, Ruby and Wolfram Language must agree.

**Run**  `source my-venv/bin/activate`

**Run**  `DIRECT_WOLFRAM_KERNEL=1 make verify`

**Run**  `python checks/program.py /tmp/context-instructions`

**Run**  `cd checks/rust`

**Run**  `/Users/nsh/.cargo/bin/cargo build --offline`

**Run**  `/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions`

**Run**  `cd ../..`

**Source**  The first program comments left the tensor normalization and contact term ambiguous. The revised comments distinguish a unit tensor from its coefficient and a full amplitude from its dimensionless factor. The complete verification was repeated. Match the assignments and replies for /root/terminology, /root/study_audit and /root/master_audit in the activity record. Review is separate from execution.

**Source**  Review restored the tensor check and the source link, identified the numerator in the pole argument and removed an implication of experimental sensitivity. One trial fit exceeded the allowed energy range. The replacement tests both fitted masses against that bound.
