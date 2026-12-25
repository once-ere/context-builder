# Provenance of the correlation model

## 01  Provenance of the correlation rule

### For Advanced Placement students

**Source**  I tested whether joint quantum probabilities can repair missing terms in Einstein's constraints and support a stability theorem. I chose a joint measurement of two signs per mode. No web or literature search was used. No historical priority is claimed.

**Deduction / Checks 220, 221, 222, 223, 233**  Two directions of stretching at one point can have identical individual statistics yet different joint signs. Use their full joint probabilities when multiplying quantities. This restores the square of a motion whose average is zero.

### For first-year graduate students

**Assumption**  Use signature $(-+++)$, four dimensions, light speed and reduced Planck constant one, $G>0$, $\kappa=8\pi G$, $G_{\mu\nu}=\kappa T_{\mu\nu}$ and zero cosmological constant. The neutral mass $m>0$ is constant, $M=Gm$ and $L=8M$. Evolve gravity classically for each outcome. Use a finite tensor product of word spaces, each with orthonormal basis all finite words on two letters. Creation $C_i$ prepends letter $i$.

**Checks 220, 221**  On each fixed suffix let $Z=\mathrm{diag}(1,-1)$ distinguish first letters and $X$ swap them. Both annihilate the empty word. For two signs $u,v$, the effects $E_{uv}=(I+\lambda u Z+\mu v X)/4$ with real $\lambda,\mu\ge0$, $\lambda^2+\mu^2=1$ sum to identity and are positive by anticommutation. For the list $\omega$ of signs use the product effect $E_\omega$. For scalar outcome values $F_\omega$, set ${\cal J}(F)=\sum E_\omega F_\omega$. This is diagonal compression by the isometry $\psi\mapsto\sum|\omega\rangle\otimes E_\omega^{1/2}\psi$ with orthonormal labels.

**Checks 222, 223**  For lapse $N$, zero shift, spatial metric $h$, set $A=h^{-1}\partial_t h/(2N)$. The kinetic term $D(A)=[(\mathrm{tr}\,A)^2-\mathrm{tr}(A^2)]/2$ in the normal Einstein tensor gains $\mathbb E D(A-\mathbb E A)$ over the value at the mean. Expectations use the state probabilities of $E_\omega$. For equal opposite $A=\pm aI/(2NL)$ the gain is $3a^2/(4N^2L^2)$. For $A=a\,\mathrm{diag}(u_1,u_2,0)/(2NL)$, using $|ij\rangle=|i\rangle\otimes|j\rangle$ across modes, the Bell states $(|11\rangle+|22\rangle)/\sqrt2$ and $(|12\rangle+|21\rangle)/\sqrt2$ give opposite means of $D$, respectively $\pm\lambda^2a^2/(4N^2L^2)$.

**Check 233**  If $h=(1+\chi)h_*$, $\partial_t h=a h_*/L$, the kinetic factor includes $(1+\chi)^{-2}$. Compare equal $\pm d$ with $0,\pm2d$ weighted $6,1,1$ in eighths. Both have moments $0,d^2,0$. For $0<d<1/2$ the second average of the factor exceeds the first by $3d^4(5-15d^2+4d^4)/[(1-d^2)^2(1-4d^2)^2]$.

## 02  Provenance of the nonlinear dynamics

### For Advanced Placement students

**Deduction / Checks 224, 225, 226, 227**  For every possible result I set a shape and velocity everywhere in space. Waves transport them, and the same measurement outcomes appear at all times. The matter response was designed to produce these waves. The total mass stays fixed by the distant field.

### For first-year graduate students

**Definition**  Set $y=x/L,\ s=t/L,\ w=\sqrt{1+|y|^2},\ u_0=1/(16w),\ b=1+u_0,\ N=(1-u_0)/b$. Here $x$ is Cartesian position. Take $g=-N^2dt^2+h_{ij}dx^idx^j$, $H=b^{-4}h=S^2$, with $S$ positive, $Q=S-S^{-1}$, $P=Q_s$.

**Checks 224, 227**  The equilibrium $Q=P=0$ gives density $\kappa L^2\rho_0=3/(4 b^5 w^5)$ and pressure $p_0=\rho_0 u_0/[3(1-u_0)]$. Its mass length at infinity is $-L\lim_{r\to\infty}r^2\partial_r b^4/2=L/8$ for $r=|y|$. The inverse is $S=(Q+\sqrt{Q^2+4I})/2$. For $R=S^{-1}$, $B=S_s$, $C=S_{ss}$, one has $P=B+RBR$, $P_s=C+RCR-2RBRBR$, $H_{ss}=SC+CS+2B^2$.

**Assumption**  Evaluate $\kappa T_{ij}$ as $G_{ij}$ with $\partial_t^2h$ replaced by $b^4H_{ss}/L^2$ computed with $P_s=\Delta_y Q/16-2P-Q$. Take $\kappa T_{0\mu}=G_{0\mu}$ on each slice.

**Deduction / Checks 221, 225, 227**  An acceleration change $Y$ leaves $G_{0\mu}$ unchanged and changes $2N^2G_{ij}$ by $Y-h\,\mathrm{tr}_h Y$, invertible in three dimensions. The maps $C\mapsto SC+CS$ and $C\mapsto C+RCR$ have strictly positive factors in an eigenbasis of $S$. Invertibility forces the prescribed wave law. Thus all ten field equations hold in each history. Applying ${\cal J}$ to each residual gives zero. Density and flux are reconstructed.

**Deduction / Checks 225, 226**  The field $U=e^sQ$ solves $U_{ss}=\Delta_y U/16$. Fourier modes oscillate at $|\xi|/4$ for spatial frequency $\xi$. The zero frequency evolves linearly in $s$. The linear map on $(Q,P)$ acts on every argument of a joint moment by multilinearity.

## 03  Stability and absence of trapping

### For Advanced Placement students

**Deduction / Checks 226, 227, 228, 229, 230**  The wave estimate includes extra weight far away. This keeps weak disturbances smaller than the increasingly thin atmosphere. A smooth clock then excludes any closed surface on which both future light fronts have nonpositive expansion.

### For first-year graduate students

**Deduction / Checks 225, 226, 227**  For $s\ge0$ and smooth initial $Q,P$ on $\mathbb R^3$ use the finite norm $\delta_0$ given by the sum of spatial $L^2$ norms with weight $W=w^5$ multiplying the fields and their derivatives through orders four and three respectively. Take $E$ to be half the sum of squares of these weighted norms for $U_s,\nabla_y U/4$ through order three. Integration by parts produces only the weight flux, with $|\nabla\log W|\le5/2$. Hence $E'\le5E/4$. Integrate $U_s$ to control $U$. Restoring $e^{-s}$ bounds the evolved data norm by $C_0 e^{-3s/8}\delta_0$, for a constant $C_0$. Weighted derivatives of $Q$ through spacetime order two are bounded pointwise by the same rate up to a constant, by spatial Sobolev embedding and the wave equation. Smooth matrix inversion transfers the estimate to $h-b^4I$ with a constant depending on $\delta_0$. The mass integral is unchanged.

**Deduction / Checks 224, 226, 227, 228**  For small $\delta_0$, $I/2\le h\le2I$. Stress errors are bounded by $\rho_0/10$ in bilinear operator norm in a static orthonormal frame by smoothness and the same weight. Future causal vectors normalized to time component one have spatial norm below two. The paired stress is at least $(1-4/45-5/10)\rho_0>0$. Coordinate speed $1/4$ lies within the metric light cone.

**Deduction / Checks 226, 229, 230**  For the clock $\tau=t-Lw/2$ the tangent graph has time component $y\cdot v/(2w)$ for spatial vector $v$. In each tangent two-plane choose orthonormal spatial projections with one perpendicular to $y$. The Hessian of the clock scaled by $Lw$ has background upper bounds $-7/16,5/24$ on their lifts. Their squared lengths are $b^4$ and at least $3b^4/4$. Thus the induced scaled trace is at most $-23/288$. The metric and connection estimates limit its change to $1/24$ for sufficiently small data. At the minimum on a smooth compact spacelike two-surface without boundary, the intrinsic Laplacian is this unscaled trace plus the inner product of the past timelike gradient with the traced normal curvature vector. Nonpositive future expansions make that vector past causal or zero. The Laplacian would be negative, a contradiction.

## 04  The energy test and its scope

### For Advanced Placement students

**Deduction / Checks 231, 232, 234**  We do not assume that word length measures energy. If a clock and the measured system share a fixed total and each has nonnegative energy, the system has a limited energy range. Exact exponential fading of a nonzero bounded signal conflicts with this closed-system interpretation.

### For first-year graduate students

**Deduction / Checks 220, 225, 226, 231, 232**  At fixed amplitude the peak magnitude of the fourth spatial derivative of a localized sine grows as the fourth power of frequency on its plateau. The wave result has no frequency cutoff but restricts initial derivatives for the geometric guarantees. If $m=\nu j+E_{\rm rest}$, $\nu>0$, $E_{\rm rest}\ge E_{\min}$, then $j\le(m-E_{\min})/\nu$ for word length $j$. The suffix can be arbitrarily long only if this energy accounting is relaxed. Unitary conjugation preserves operator norm, so a nonzero operator tending to zero in norm cannot be such a conjugation.

**Assumption**  As a separate hypothesis use a clock and system with additive nonnegative energies totaling $m$. At system energy $E$ the clock bra supplies a phase $e^{i(m-E)t}$.

**Deduction / Checks 231, 232, 234**  Remove the common phase. Use an inner product linear in the second argument. Let the resulting time-independent self-adjoint generator $H_c$ have spectrum in $[0,m]$. For a normalized state $\psi$ and bounded observable $A_c$, the signal $F(z)=\langle\psi,e^{iH_c z} A_c e^{-iH_c z}\psi\rangle$ is entire. In the upper half-plane $e^{imz}F(z)$ is bounded by $\|A_c\|$ because both exponentials after distributing the phase are contractions.

**Deduction / Checks 226, 231, 234**  If $F$ is nonzero, take $\eta>0$ with $F(i\eta)\ne0$ and $C>\|A_c\|$. Map the disk to the upper half-plane by $z=i\eta(1+\zeta)/(1-\zeta)$ and set $f=e^{imz}F(z)/C$. The circular mean of $\log|f|$ is at least $\log|f(0)|$ by removing interior zeros with factors of unit modulus on the circle and using harmonic averaging. Fatou's inequality for $-\log|f|$ gives a finite integral of $\log(C/|F(t)|)$ against $\eta\,dt/[\pi(t^2+\eta^2)]$. A positive-time exponential bound on the signal forces a divergent logarithmic tail. The wave rate $3/(8L)$ is therefore impossible for a nonzero signal of a fixed bounded observable under this clock hypothesis.

**Assumption**  Fixed gravitational mass alone does not impose the clock hypothesis. A dynamical quantum metric, a universal energy law and general nonlinear stability with independent matter are **NOT COMPUTED**.

## 05  Checks, corrections and review

### For Advanced Placement students

**Source**  Each program evaluated the same sequence of exact arithmetic instructions. Separate symbolic calculations checked key identities. Finite examples can expose mistakes in formulas. The global conclusions also require the mathematical arguments.

### For first-year graduate students

| Check | Calculation | Per run |
|---|---|---|
| 220 | First-letter effects | 152 |
| 221 | Joint compression and vacuum | 176 |
| 222 | Constraint covariance | 306 |
| 223 | Bell distributions | 160 |
| 224 | Static geometry and mass | 25 |
| 225 | Wave and moment transport | 340 |
| 226 | Weighted flux estimate | 845 |
| 227 | Matrix jets and Einstein tensor | 1,458 |
| 228 | Density and signal margins | 96 |
| 229 | Clock Hessian | 16 |
| 230 | Minimum and trace margin | 243 |
| 231 | Frequency and operator norm | 96 |
| 232 | Fixed energy bound | 363 |
| 233 | Higher metric moments | 93 |
| 234 | Clock phases and logarithm | 806 |

**Source**  Each of Rust, C, C++, Python, Ruby and Wolfram Language recorded **5,175** new comparisons and **398,999** in total. The deterministic calculation commit for twelve paths is

`c899bee0f4b79ee64076c0db518f4649b4542811`

**Source**  I replaced an oversized instruction literal by checked multiplication and split a symbolic contraction test into the modulus identity and the sign of the exponent. Review clarified the Bell normalization and speed assumption. The code now checks the vacuum separately and derives the energy bound from the remainder floor. Review also clarified the limits of the plotted statistic and the fixed observable hypothesis. A separate curvature contraction was added. Review clarified the relevant covariances and the nine arithmetic samples. All six programs ran again.

**Source**  Match /root/correlation_terms for terminology and /root/correlation_paper, /root/correlation_record and /root/correlation_master for independent text and ledger review. This is internal review.

## 06  Reproducing the calculation

### For Advanced Placement students

**Source**  The first calculation runs all six implementations. The short Rust sequence shows how to run that implementation by itself. A local comparison of files cannot confirm publication to a remote server.

### For first-year graduate students

### Configured Mac

**Source**  Start in the configured project root. The stream generator emits integer operations and comparisons. Each language implements the same verifier. The installed Wolfram kernel also checks the analytic expressions independently. No numerical time integrator was used.

**Run**  `source my-venv/bin/activate`

**Run**  `make check`

**Run**  `DIRECT_WOLFRAM_KERNEL=1 make verify`

**Run**  `work=$(mktemp -d)`

**Run**  `python checks/program.py "$work/ops"`

**Run**  `cd checks/rust`

**Run**  `/Users/nsh/.cargo/bin/cargo build --offline`

**Run**  `/Users/nsh/.cargo/bin/cargo run --offline -- "$work/ops"`

**Run**  `cd ../..`

**Run**  `make check`

**Run**  `make build`

**Run**  `scripts/Publish-and-Verify.command --preflight`

### Publication

**Source**  The initial attempt to read GitHub main failed during name resolution for github.com. The normal `scripts/Publish-and-Verify.command` invocation stages only the registered paths, requests validation of the exact candidate and checks the remote commit and files. A local preflight or calculation identifier is insufficient evidence of a push.

### Interpretation

**Source**  The measurement, initial profile assignments, background, slicing and stress response are postulates. The proofs use an explicit solution and inequalities for continuous variables. Comparison counts refer to individual arithmetic components. They cannot validate the postulates as physical laws.
