# Provenance of the metric model

## 01  Provenance of the gravitational reduction

### For Advanced Placement students

**Source**  I sought a model where the length of a spatial direction is itself a quantum observable. I chose a cylindrical geometry and a boundary clock. These choices restrict the physical problem. No web or literature search was performed. I make no historical priority claim.

**Deduction / Checks 235, 236, 237**  The spacetime has two closed directions. Their area is fixed by the radius, but a gravitational wave can stretch one direction and shorten the other. Distant circles measure one total mass through their missing angle.

### For first-year graduate students

**Assumption**  Use signature $(-+++)$, light speed and reduced Planck constant one, Newton constant $G>0$, zero cosmological constant and no electric charge. Let $T$ be auxiliary time, $R>0$ the area coordinate, and $\theta,z$ periodic with periods $2\pi,\ell$. Write $g=G/\ell$ and keep $m>0,\ 4gm<1$ fixed. Define the mass length $M=Gm$. Put

$$
ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2.
$$

Use the trace-reversed Einstein equation with source $2\sum_{u=\chi,\sigma,\rho}du\otimes du$, where each $u$ is a massless scalar multiplied by $\sqrt{4\pi G}$.

**Checks 235, 236**  For $q=(\psi,\chi,\sigma,\rho)$ take $q_{TT}=q_{RR}+q_R/R$, $\gamma_R=R(|q_T|^2+|q_R|^2)$, $\gamma_T=2R\,q_T\cdot q_R$. Substitution gives the required Ricci tensor, and the two mixed derivatives of $\gamma$ agree.

**Assumption**  Choose an axial defect with clock energy $p\ge0$, $\gamma(0)=4gp$. Define conical mass by the asymptotic deficit angle divided by $8\pi g$.

**Deduction / Checks 235, 237, 240**  With $H=\int_0^\infty\gamma_R\,dR/(4g)$, set $E=p+H$. For vanishing asymptotic $\psi$, $\gamma_\infty=4gE$ gives $m=(1-e^{-4gE})/(4g)$. This is an end with one compact direction and a mass ceiling at fixed $\ell$.

## 02  Provenance of the quantum rule

### For Advanced Placement students

**Deduction / Checks 237, 238, 239, 243, 248**  The clock gives up energy when a wave quantum appears. A separate allowance limits the combined effect of low frequencies while permitting arbitrarily many quanta. All states have the same mass. The clock and waves divide the auxiliary energy between them.

### For first-year graduate students

**Assumption**  Retain two positive-frequency complex pairs $F_0=\psi+i\chi$, $F_1=\sigma+i\rho$. Use symmetric Fock space over two copies of $L^2(dk)$, $k>0$. The energy $H=\sum k_i$ counts all wave modes. Include clock measure $dp$ for $p>0$ and fix a fibre of $E=p+H$ by this linear change of variable. Define the projection $P$ by

$$
H<E,\qquad C=\sum_i\sqrt{k_i/E}\le B,\qquad B\ge1 .
$$

Use $e^{ipT}$ as relative clock phase.

**Deduction / Checks 237, 238, 241**  Removing $e^{iET}$ leaves $e^{-iHT}$ since $p=E-H$.

**Checks 238, 248**  For the ordinary annihilator $a(f)$ on a packet $f$, put $b(f)=P a(f)P$. Removal remains allowed. On finite-particle vectors in the retained space, with $I$ the identity on the indicated space (full Fock space in $I-P$),

$$
[b(f),b^\dagger(h)]=\langle f,h\rangle I-P a(f)(I-P)a^\dagger(h)P .
$$

For normalized packets in different channels supported above $E/2$ and below $E$, this commutator sends the single $f$ state to minus the single $h$ state. Both cannot be created together.

**Deduction / Checks 238, 239, 243, 244**  To see the need for a soft bound, omit $C\le B$. Take bands $[\epsilon4^{-j}/2,\epsilon4^{-j}]$, $j=1,\ldots,J$, with $0<\epsilon<E$ and $\epsilon R\le1$. In channel zero use normalized constant packets and superpose occupations $n_j=\lfloor4^j/(4j^2)\rfloor$ and $n_j-1$ with equal positive amplitudes. Energy stays below $\epsilon\pi^2/24$. The lowering expectation is $\sqrt{n_j}/2$. At $T=0$, the real field with kernel $\sqrt{2g}J_0(kR)$ receives a positive contribution at least $3\sqrt{2g\epsilon}/(32j)$. The harmonic sum diverges. With the cut one can still put $n$ quanta below $E/n^2$.

## 03  Provenance of the metric and stability bound

### For Advanced Placement students

**Deduction / Checks 236, 239, 240, 241, 242**  I form the gravitational length directly from wave operators. At each radius I subtract the exterior wave contribution from a constant to control one metric exponent. A separate estimate controls the wave itself. The bound holds at every time without requiring the waves to fade away.

### For first-year graduate students

**Definition**  Use the Bessel function $J_\nu$ of order $\nu$, the projected annihilation distribution $b_j(k)$, and set

$$
F_j=\sqrt{2g}\int_0^E J_0(kR)e^{-ikT}b_j(k)\,dk .
$$

Real and imaginary parts mean $(F+F^\dagger)/2$ and $(F-F^\dagger)/(2i)$. Set $A_j=F_{j,T}$, $D_j=F_{j,R}$. Adopt the ordered density ${\cal U}=R\sum(A_j^\dagger A_j+D_j^\dagger D_j)$ and flux ${\cal V}=R\sum(A_j^\dagger D_j+D_j^\dagger A_j)$.

**Assumption**  Use the radial Fourier isometries of orders zero and one with measures $k\,dk$ and $R\,dR$. Exponentiate each bounded self-adjoint exponent as a whole.

**Deduction / Checks 236, 237, 238, 239, 240**  The Bessel equation gives the radial wave law, implying ${\cal U}_T={\cal V}_R$. The isometries give $\int_0^\infty{\cal U}\,dR=4gH$. Thus $\Gamma=4g(EI-H)+\int_0^R{\cal U}\,dr$ obeys both reduced constraints and tends strongly to $4gE I$. Weighted Cauchy–Schwarz gives $\|\psi\|^2\le2gB\int_0^E J_0(kR)^2\sqrt{E/k}\,dk$. The integral tends to zero by dominated convergence since $J_0$ is bounded by one and decays at infinity. Thus the boundary mass is $mI$.

**Deduction / Checks 239, 240, 242**  On a common space compare the maps supported in $0<k<E$, $\xi\mapsto(b_j(k)\xi)_j$ in the two weighted $L^2$ operator norms with weights $k,\sqrt{k/E}$. Their norms are at most $\sqrt E,\sqrt B$. Write $d_h,d_c$ for norms of the difference. The prescribed phases $e^{-ikT}$ preserve both. Weighted Cauchy–Schwarz gives $\|\psi\|\le D=2\sqrt{gEB}$, $\|\delta\psi\|\le2\sqrt{gE}d_c$. The derivative map on radii above $R$ has norm at most $2\sqrt{gE}$ and changes by at most $2\sqrt g d_h$. Subtracting its operator squares gives $\|\delta\Gamma\|\le8g\sqrt E d_h$.

**Deduction / Checks 239, 240, 242**  For each normalized metric magnitude, removing the angular $R^2$ factor, integrate the exponential difference along $e^{(1-v)X}e^{vY}$ for its two exponents $X,Y$. The uniform change is at most $e^{8gE+2D}(16g\sqrt E\,d_h+4\sqrt{gE}\,d_c)$.

## 04  Locality, ordering and geometric limits

### For Advanced Placement students

**Deduction / Checks 241, 244, 246**  Reversing a product of operators can change its vacuum average. For a wave and its momentum this is a quantum effect. For two fields outside light contact it violates spacelike commutativity.

### For first-year graduate students

**Checks 238, 239, 241, 244**  For the vacuum $\Omega$ and reduced momentum $\Pi=R\psi_T/(2g)$, the expected equal-event commutator is $iR\int_0^E kJ_0(kR)^2dk/2\ne0$. For $0<R<S$, $ES\le1$, and $0<t<S-R$, the expected commutator of $\psi(0,R)$ with $\psi(t,S)$ is

$$
ig\int_0^E J_0(kR)J_0(kS)\sin(kt)\,dk .
$$

Angular averaging of the cosine yields $J_0(x)\ge1-x^2/4$. For $0\le x\le1$, $\sin x\ge x/2$. The magnitude is at least $9gE^2t/64$.

**Deduction / Checks 239, 241, 244, 246**  With bounded $H$, the relative time evolution of a bounded operator extends analytically to all complex times by the exponential series. If every pair of distinct radii had an open spacelike interval of commutativity, each pair would commute at all times. Taking the radii together by norm continuity and differentiating would contradict the momentum commutator.

**Check 247**  For $Y=X'$ the difference $\tfrac32(X^2Y+YX^2)-(X^3)'$ is $[X,[X,Y]]/2$. Reduction followed by ordering therefore needs its own justification before identification with a quantized four-dimensional tensor.

**Deduction / Checks 235, 245**  For the classical metric, the null clock $T-R$ has Hessian annihilating its gradient. Any spacelike two-plane tangent to a level of that clock projects invertibly onto the orbit directions since the kernel of projection there is null. The Hessian trace is $-e^{-2(\gamma-\psi)}/R$ from the area factor $R$. Use the trace of the normal part of $\nabla_X Y$ as mean curvature vector. If both future expansions are nonpositive it is past causal or zero. At a minimum on a compact spacelike surface without boundary the tangent plane lies in the clock level. The intrinsic Laplacian is the negative trace value plus a nonpositive inner product, a contradiction away from the axis.

**Assumption**  A smooth replacement for the defect, a quantum trapped-surface theorem, general stability and unification at all energies are **NOT COMPUTED**.

## 05  Execution and independent review

### For Advanced Placement students

**Source**  All six programs evaluated the same exact integer instructions. Independent symbolic calculations tested key equations. The proofs also use continuous mathematics. A finite test cannot establish a result for every state by itself.

### For first-year graduate students

| Check | Test | Per run |
|---|---|---|
| 235 | Cylindrical Einstein equations | 496 |
| 236 | Wave and flux identities | 114 |
| 237 | Conical mass | 45 |
| 238 | Projected creation rule | 262 |
| 239 | Soft allowance | 266 |
| 240 | Radial energy integral | 428 |
| 241 | Vacuum and momentum | 2,890 |
| 242 | Nonlinear stability estimates | 156 |
| 243 | Soft packet sequence | 52 |
| 244 | Spacelike lower bound | 54 |
| 245 | Null screen trace | 45 |
| 246 | Time analyticity | 315 |
| 247 | Ordering test | 104 |
| 248 | Two species and one budget | 144 |

**Source**  Rust, C, C++, Python, Ruby and Wolfram Language each recorded **5,371** new comparisons and **404,370** in total. The deterministic identifier for the twelve calculation paths is

`8359424bb8821ba1804c2e857ebec430c5b7ea2f`

**Source**  The initial examples reached only one budget. I added independent boundary cases, the projected two-species test, the null screen contraction and finite Bessel norm checks. I checked the angular series coefficients and simplified the screen trace over a common denominator. Review led to tests of trace duality and of the condition that each packet cost lies between half and all the available energy. All six programs ran again.

**Source**  Match /root/metric_terms for terminology and /root/metric_paper, /root/metric_record and /root/metric_master for text and ledger review. Review also clarified the logarithmic rate, soft allowance, energy split, operator domains, the full identity in the discarded projection, dependence on every distinct pair of radii and restriction of tangent planes to a null level. These are internal reviews.

## 06  Reproduction and interpretation

### For Advanced Placement students

**Source**  The full verification runs all six programs. The additional Rust commands show how to repeat one implementation. The local preflight compares every registered file without contacting the remote server.

### For first-year graduate students

### Configured Mac

**Source**  Start at the project root. Use the installed local Wolfram kernel and the project Python environment. The generator emits integer instructions. The Wolfram program additionally derives the four-dimensional Ricci tensor and evaluates symbolic identities. No numerical time integration was used.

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

### Evidence boundaries

**Source**  The finite integer tests include 31 sets of local metric derivatives and a projected two-mode space. The symbolic tests include Bessel coefficients through degree twenty, the derivative of each finite radial norm and the trace under an arbitrary invertible screen projection. Infinite-space isometries, functional calculus and the analytic identity principle enter the proofs separately.

### Publication

**Source**  The initial query for main failed to resolve github.com. On a networked Mac the standard `scripts/Publish-and-Verify.command` stages registered paths, requests validation on the exact candidate and checks the remote files. Local success alone does not establish a remote update.
