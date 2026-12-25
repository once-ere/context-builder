# Provenance of the tensor model

## 01  Provenance of the proposed dynamics

### For Advanced Placement students

**Source**  The aim was to test nonspherical stability and quantum gravity at every energy while holding total mass fixed. I derived a model with bounded creation operators and chose a stress response. No web or literature search was performed. No historical priority is claimed.

**Deduction / Checks 207, 208, 209, 210, 211, 214**  A quantum excitation adds one letter to a word. A pair of bounded readings supplies motion in each of six independent directions of the spatial metric. The surrounding vacuum keeps the same total mass.

### For first-year graduate students

**Assumption**  Use four dimensions, signature $(-+++)$, light speed and reduced Planck constant one, Newton constant $G>0$, zero cosmological constant and $G_{\mu\nu}=\kappa T_{\mu\nu}$, $\kappa=8\pi G$. Physical mass $m>0$ and length $M=Gm$ are constant. Set $L=8M,\ s=t/L\ge0$. At each fixed position and for each component use an independent tensor factor with orthonormal basis all finite words on two letters.

**Checks 207, 208, 210**  Let $C_i$ prepend letter $i$, and $X_i=(C_i+C_i^*)/2$. Then $C_i^*C_j=\delta_{ij}I$, $\|X_i\|\le1$, and disjoint factors commute. A normalized superposition with amplitudes proportional to $(1,u_1,u_2)$ on vacuum and one-letter words gives means $u/(1+|u|^2)$ for real $u$. This prepares every vector $y$ with $|y|\le1/2$ using $u=2y/(1+\sqrt{1-4|y|^2})$.

**Deduction / Checks 207, 208, 209**  Set

$$
S_s=e^{-s}\begin{pmatrix}1+s&s\\-s&1-s\end{pmatrix},\qquad
 \|S_s\|=d(s)=e^{-s}(\sqrt{1+s^2}+s)\le1 .
$$

Use $T_i=\sum_j(S_s)_{ij}C_j$, products $T_w$ in word order, empty product $I$ and $\Delta=(I-\sum_i T_i T_i^*)^{1/2}$. The sum inside the defect acts by $S_s^{\mathsf T}S_s$ on the first letter. The map $V\psi=\sum_w |w\rangle\otimes\Delta T_w^*\psi$ is an isometry. Expanding $\Delta^2$ telescopes through each finite input length and density gives the extension. Removing a first letter gives $V^*(C_i\otimes I)V=T_i$. The unital completely positive channel $B\mapsto V^*(B\otimes I)V$ composes by matrix multiplication on $C_vC_w^*$. Their span contains every matrix unit by sandwiching $I-\sum_i C_i C_i^*$ between word shifts and their adjoints. Normality extends the law to all bounded observables.

## 02  Geometric and material assumptions

### For Advanced Placement students

**Deduction / Checks 208, 211, 214, 215, 216**  The rule for stress was chosen to produce a damped response. The proof allows bumps in every spatial direction within a band inside the star. The star is unchanged outside that band, including its edge and exterior.

### For first-year graduate students

**Definition**  Use proper radius $\ell$, sphere area $4\pi r^2$ and unit sphere metric $d\Omega^2$. Set $g_0=-N^2dt^2+h_0$, $h_0=d\ell^2+r^2d\Omega^2$, $r_\ell=\sqrt F$. For $r\le L$, $F=1-r^2/(4L^2)$, $N=(3/4)^{3/4}F^{-1/4}$. Outside take $F=1-2M/r$ and $N=\sqrt F$.

**Check 211**  The lapse and its proper derivative match, as do $r,r_\ell$. The exterior is vacuum with $r(1-F)/2=M$. The interior rest density satisfies $\kappa\rho_0=3/(4L^2)$, with zero radial pressure and tangential pressure ratio $r^2/(16L^2F)\le1/12$.

**Assumption**  Use the two channel means divided by 64 as components of symmetric endomorphisms $Q,P$ in a time-independent orthonormal tensor basis. Require smooth initial means compactly supported in $L/4<r<3L/4$. Keep lapse $N$ and zero shift. Set

$$
h=h_0(I+Q+Q^2),\quad
 \mathcal D_Q Y=Y+QY+YQ,\quad
 \mathcal A=h_0[\mathcal D_Q(-Q-2P)+2P^2]/L^2 .
$$

Define velocity by $L\partial_t h=h_0\mathcal D_Q(P)$. Prescribe the spatial stress times $\kappa$ as the spatial Einstein tensor with $\partial_t^2h$ replaced by $\mathcal A$, keeping the other derivatives.

**Deduction / Checks 208, 210, 214, 215, 216**  A change $X$ in that acceleration changes $G_{ij}$ by $(X-h\,\mathrm{tr}_h X)/(2N^2)$, invertible in three dimensions, and leaves $G_{0\mu}$ fixed. Thus $\partial_t^2h=\mathcal A$. Assign $T_{0\mu}=G_{0\mu}/\kappa$, so the constraints hold by definition. For $\|Q\|<1/4$ the factors $1+q_i+q_j$ for eigenvalues $q_i$ are positive. Differentiating the velocity and inverting the response gives $Q_s=P,\ P_s=-Q-2P$. Each spatial derivative through order two contracts by at most $d(s)\to0$, since $S_s$ is spatially constant. Smooth inversion and the product rule give nonlinear stability near equilibrium in the spatial $C^2$ norm with each derivative scaled by $L$.

## 03  The geometric test and the two failures

### For Advanced Placement students

**Deduction / Checks 212, 213, 217, 218, 219**  The clock test rules out a closed surface on which both future light fronts fail to grow. The quantum test finds a mismatch between averaging before and after computing local energy density at fixed total mass. Counting letters also fails as a conserved energy for the open dynamics.

### For first-year graduate students

**Deduction / Checks 211, 212, 213, 216**  Let $\tau=t-\int_0^\ell du/(2N(u))$, $D=\ker d\tau$ and $W=r_\ell/(2Nr)>0$ for $r>0$. On $D$ the background Hessian has eigenvalues $-N_\ell/(2N^2),-W,-W$. In the induced background norm, metric and Hessian errors at most $1/4,W/4$ give a perturbed two-plane trace at most $-4W/5+2W/3=-2W/15$. These strict margins follow for all times from sufficiently small initial data on the compact scaled annulus. At the clock minimum on a smooth compact spacelike two-surface without boundary the intrinsic Laplacian is this trace plus the inner product of the past timelike gradient with the traced normal curvature vector. Nonpositive future expansions make that vector past causal or zero. This contradicts a nonnegative Laplacian. The center cusp lowers the clock along one orientation of a spacelike tangent. The join is continuously differentiable with twice differentiable clock.

**Checks 214, 217, 219**  For sufficiently small $a>0$, mix two states with equal probabilities. For diagonal displacements $\pm a$ the mean of the two metric factors $1\pm a+a^2$ exceeds the factor at the mean by $a^2$. At identical intrinsic data $Q=0$ and opposite velocity $P=\pm aI$ on an interior plateau, $K=\partial_t h/(2N)=\pm a h_0/(2NL)$. The quadratic contribution $((\mathrm{tr}_h K)^2-\mathrm{tr}((h^{-1}K)^2))/2$ to the normal Einstein tensor is $3a^2/(4N^2L^2)$, zero for the equal mixture's mean velocity. Thus a density that preserves probabilistic mixtures and the classical constraint on mean geometry cannot both hold for all three states.

**Checks 207, 208, 209, 218**  A word of length $j$ assigned energy $\nu j$, $\nu>0$, gains $\nu$ per letter. The input word $1$ survives in the one-letter sector with probability $e^{-2s}[(1+s)^2+s^2]$, of derivative $-4s^2e^{-2s}$. This is energy loss. Holding $m=E_{\rm rest}+\nu j$ fixed bounds $j$ if the remaining energy $E_{\rm rest}$ is bounded below.

**Assumption**  A quantum source with dynamical correlations, all-energy unification and stability under unrestricted initial data are **NOT COMPUTED**.

## 04  Evidence and reproducibility

### For Advanced Placement students

**Source**  Six programs read identical integer instructions. Agreement can catch implementation errors. The proof for infinitely many words and every future time is analytic. Checking a finite number of examples cannot supply it.

### For first-year graduate students

| Check | Test | Per run |
|---|---|---|
| 207 | Word shifts and disjoint copies | 297 |
| 208 | Damped propagator | 1,100 |
| 209 | Dilation and prefix cancellation | 300 |
| 210 | Preparation of small means | 484 |
| 211 | Neutral static background | 945 |
| 212 | Clock Hessian and planes | 2,187 |
| 213 | Metric and trace margins | 40 |
| 214 | Metric and time derivatives | 1,372 |
| 215 | Einstein acceleration terms | 3,375 |
| 216 | Derivative and energy bounds | 160 |
| 217 | Metric mixture gap | 92 |
| 218 | Letter energy and survival | 368 |
| 219 | Hamiltonian mixture gap | 160 |

**Source**  Rust, C, C++, Python, Ruby and Wolfram Language each performed **10,880** new comparisons and **393,824** in the complete run. The deterministic local commit for the twelve calculation paths is

`ac07041c1b38d58e3dc6e517a49bfc08986dd5fd`

**Source**  The Wolfram program also derives the static Einstein tensor, projects the Hessian and computes the spatial acceleration terms independently. It checks the velocity gap with a time-dependent spatial scale and a static radial lapse. Finite prefix tests use words through length three. All time formulas are exact. No numerical integrator was used.

**Source**  Match /root/tensor_terms for terminology and /root/tensor_paper, /root/tensor_record and /root/tensor_master for text and ledger review. Review led to explicit suffix tests, direct mixed Ricci terms, a widened cone bound and a more precise statement of the velocity test. The six programs ran again. Review clarified the density units, join regularity and velocity definition. The graph uses the magnitude of the mean velocity, since averaging speeds would erase the sign difference.

## 05  Run and publication record

### For Advanced Placement students

**Source**  A local calculation identifier fixes the inputs and results. A separate Git tree describes every prepared project file. Only a successful GitHub comparison can identify an updated remote branch.

### For first-year graduate students

### From the configured Mac project root

**Source**  Activate the project environment. Run all six interpreters with the installed local Wolfram kernel. To inspect Rust separately, generate the identical integer stream, build the Cargo package offline and pass that stream to the executable. Then check and build the editions and test local staging.

**Run**  `source my-venv/bin/activate`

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

### Publication to main

**Source**  Run `scripts/Publish-and-Verify.command` on the networked Mac. The normal path publishes from an isolated clone, checks the exact candidate using a temporary validation tag and compares the reported commit and registered files with GitHub. The preflight option only tests local staging. The initial remote query in this session could not resolve github.com. No successful remote update is inferred from a local check.

### Limits of the evidence

**Source**  The computed entries bind each argument to checks of its algebraic components. The estimates for general data include mathematical reasoning beyond the sampled cases. The spatial response, the tensor copies and the rule for reading geometry from means are postulates. Independent text review checks the internal record and does not confer external peer review.
