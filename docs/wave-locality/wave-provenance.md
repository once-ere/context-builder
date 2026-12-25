# Provenance of the wave calculation

## 01  Origin of the fixed-mass representation

### For Advanced Placement students

**Source**  The goal was to keep one constant mass while allowing quantum gravitational waves of every energy. I chose cylindrical symmetry, independent real waves and an auxiliary clock whose balance can be negative. No external search was used. I make no priority claim.

**Deduction / Checks 249, 250, 261**  Every quantum that appears debits the clock. A clock with no lower balance allows any wave energy. The mass is determined by the angle missing at large distance.

### For first-year graduate students

**Assumption**  Use light speed and reduced Planck constant one, Newton constant $G>0$, no electric charge and zero cosmological constant. With time $T$, radius $R>0$ and periodic coordinates $(\theta,z)$ of periods $(2\pi,\ell)$, take

$$
ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2.
$$

Use $g=G/\ell,\ M=Gm,\ 0<4gm<1$. Take $\psi\to0,\ \gamma\to4gE$ as classical boundary data and $\gamma(T,0)=4gp$. The clock momentum $p$ ranges over the real line.

**Deduction / Checks 249, 261**  The conical mass $m=(1-e^{-4gE})/(4g)$ is the limiting angle deficit divided by $8\pi g$. The constant $E=-\log(1-4gm)/(4g)$ is split as $p+H$. On each quantum particle sector $H$ multiplies by $\sum_i k_i$ for positive frequencies $k_i$. Classically, $p<0$ with smooth waves at the axis gives the excess angle $2\pi(e^{-4gp}-1)$.

**Deduction / Checks 249, 250**  Use symmetric Fock space over $L^2((0,\infty),dk;\mathbb C^4)$ and clock measure $dp$. Trading $p$ for $E$ has unit Jacobian. On a fixed fibre each creation of frequency $k$ translates $p$ by $-k$. The inverse shift accompanies annihilation. The shifts cancel in the contraction, so $[b_i(k),b_j^\dagger(l)]=\delta_{ij}\delta(k-l)I$ with identity $I$, Kronecker and Dirac deltas. The remaining phase in $e^{ipT}/e^{iET}=e^{-iHT}$ gives an unbounded positive generator. The charge is $mI$.

## 02  Evidence for spacelike commutativity

### For Advanced Placement students

**Deduction / Checks 250, 251, 253, 262**  Average over pairs of points on two rings. When light cannot connect any pair, a mathematical kernel becomes real. Its imaginary part gives the wave commutator, which therefore vanishes. An alternative that pairs gravity and matter through one oscillator uses the real part of this kernel instead, giving a nonzero imaginary commutator.

### For first-year graduate students

**Definition**  Use four independent real waves $q_j=(\psi,\chi,\sigma,\rho)_j$, $j=0,1,2,3$. Only $\psi$ is gravitational. The others are massless scalars scaled by $\sqrt{4\pi G}$. With the Bessel function $J_0$ set

$$
q_j(T,R)=\sqrt g\int_0^\infty J_0(kR)
 (e^{-ikT}b_j(k)+e^{ikT}b_j^\dagger(k))\,dk .
$$

Smear in $R\,dR$ against smooth compactly supported tests away from the axis.

**Deduction / Checks 250, 251, 252, 253, 262**  For $0<R<S$, $|t|<S-R$, the commutator $[q_j(T,R),q_j(T+t,S)]$ is $2igI$ times the imaginary part of the limit as $\epsilon\downarrow0$ of

$$
\int_0^\infty e^{-(\epsilon-it)k}J_0(kR)J_0(kS)\,dk
 =\frac1{2\pi}\int_0^{2\pi}\frac{d\phi}{\sqrt{d^2+(\epsilon-it)^2}},\quad
 d^2=(S-R)^2+2RS(1-\cos\phi).
$$

Average the plane wave over a common rotation and apply the Laplace transform of $J_0(kd)$, with square root positive for positive real argument. The binomial series at large positive Laplace parameter fixes the analytic continuation.

**Deduction / Checks 250, 252, 253, 262**  For $\Delta=(S-R)^2-t^2>0$, the radicand has real part at least $\Delta$. The derivative of the inverse square root has magnitude at most $1/(2\Delta^{3/2})$ along the vertical segment of length $2\epsilon|t|$ to the real axis. The imaginary part tends uniformly to zero on compact spacelike subsets. Taking instead the real and imaginary parts of the same annihilation integral with coefficient $\sqrt{2g}$ gives a mixed equal-time commutator $igI$ times the angular mean of $1/d$, at least $1/(R+S)$ for that mean. Independent species remove the term.

## 03  Evidence for the radial obstruction

### For Advanced Placement students

**Deduction / Checks 254, 255, 256, 257**  The absolute radial potential uses all the energy outside a ring. A difference of readings cancels their common tail. Exterior waves distinguish the two cases even when the readings are simultaneous.

### For first-year graduate students

**Checks 254, 255**  For the classical metric, $q_{TT}=q_{RR}+q_R/R$, $\gamma_R=R(|q_T|^2+|q_R|^2)$ and $\gamma_T=2R q_T\cdot q_R$ give the Ricci tensor $2\sum_{u=\chi,\sigma,\rho}du\otimes du$. The subscripts are derivatives. The symbolic test substitutes the equations after computing curvature.

**Assumption**  Use vacuum normal ordering, indicated by colons in formulas. Work in matrix elements on finite sums of products of smooth rapidly decreasing momentum waves on $[0,\infty)$. Use the two radial Fourier isometries with kernels $J_0,J_1$ and measures $k\,dk,R\,dR$.

**Deduction / Checks 250, 254, 255, 261**  Define $U=R\sum_j :\!(q_{j,T}^2+q_{j,R}^2)\!:$ and $V=R\sum_j :\!(q_{j,T}q_{j,R}+q_{j,R}q_{j,T})\!:$. The wave law gives $U_T=V_R$, with zero flux at the axis. Integrating $U$ cancels the two like-ladder terms by opposite time and radial signs. The mixed terms supply $4gH$ by the isometries. Thus

$$
\Gamma=4g(EI-H)+\int_0^R U\,dr=4gEI-\int_R^\infty U\,dr,
 \qquad \Gamma_R=U,\quad\Gamma_T=V .
$$

**Deduction / Checks 254, 255, 256, 257, 262**  For a compact smooth radial test $a$, set $A=\int a\,dR$, $\Gamma_a=\int a\Gamma\,dR$. A simultaneous gravitational wave $Q_h=\int Rh\psi\,dR$ with test $h$ strictly farther out commutes with the interior integral because equal-time field commutators and their derivatives have diagonal support. Thus $[\Gamma_a,Q_h]=4igA\,\partial_T Q_h$ as a form, with derivative nonzero for $h\ne0$ by its one-particle wave function. For $A=0$, the primitive $F_a(R)=\int_0^R a\,dr$ is compactly supported and $\Gamma_a=-\int F_a U\,dR$. Each product term in the commutator vanishes for a wave spacelike to the whole support of $F_a$, including any intervening intervals where $a=0$ but $F_a\ne0$.

## 04  Evidence for nonlinear stability estimates

### For Advanced Placement students

**Deduction / Checks 258, 259, 260**  A rare state can make an exponential length very large. Ordinary closeness of preparations misses that possibility. The estimate gives greater weight to states with many quanta. A separate estimate compares classical waves.

### For first-year graduate students

**Assumption**  Use the self-adjoint Fock fields $Q(f)=b^\dagger(f)+b(f)$, with inner product linear in its second argument and Weyl relations. For the gravitational channel choose $f_T(k)=\sqrt g e^{ikT}\int Rh(R)J_0(kR)\,dR$ for a real test $h$. Use $N$ for particle number and $0<r<1$.

**Deduction / Checks 250, 258, 259, 262**  Radial integration by parts gives rapid decay and the phases preserve $\|f_T\|$. Spacelike fields have commuting spectral projections by the Weyl relations. For $w=\lambda f_T$ with real $\lambda$, put $u=rw/(1-r^2)$, $C=(1+r^2)\|w\|^2/(2(1-r^2))$. With $D(u)=e^{b^\dagger(u)-b(u)}$,

$$
r^N e^{Q(w)}r^N=e^C D(u)r^{2N}D(-u).
$$

On the exponential vector $\bigoplus_n z^{\otimes n}/\sqrt{n!}$ both sides give the exponential vector of $r^2z+rw$ times $e^{\|w\|^2/2+r\langle w,z\rangle}$. The resulting bounded form extends by density and closedness of $e^{Q(w)/2}r^N$. Its norm is $e^C$.

**Deduction / Checks 249, 258, 259**  For density matrices with ${\rm Tr}(\varrho_i r^{-2N})<\infty$, trace duality bounds the change of expectation by $e^C\|r^{-N}(\varrho_1-\varrho_2)r^{-N}\|_1$ uniformly in time. Here $\|\cdot\|_1$ is trace norm and $N,H$ commute. Mixing the vacuum with weight $1/n$ of a normalized coherent state of amplitude $nf$, $\|f\|=1$, costs at most $2/n$ in trace norm but increases the mean of $e^{Q(f)}$ by $e^{1/2}(e^{2n}-1)/n$.

**Deduction / Checks 254, 260, 261**  Replace $b_j,b_j^\dagger$ by smooth integrable classical amplitudes $\alpha_j,\bar\alpha_j$ with rapid decay. For both data sets take $H=\sum_j\int k|\alpha_j|^2dk\le K^2$. Use the four-component $L^2(k\,dk)$ norm. Let $d_k$ be that norm of the difference. Each exterior derivative pair has norm at most $2\sqrt g K$ in $L^2(R\,dR)$. Subtract squares at fixed $E$ to obtain $|\delta\gamma|\le8gK d_k$. The wave change is at most $2\sqrt g$ times the summed $L^1(dk)$ distance by $|J_0|\le1$.

## 05  Calculation record and review

### For Advanced Placement students

**Source**  The six programs check common arithmetic instructions. A separate symbolic calculation tests continuous formulas. The finite examples can expose an error. They cannot establish an identity on the entire space of quantum states.

### For first-year graduate students

| Check | Test | Per run |
|---|---|---|
| 249 | Signed clock and relative time | 1,088 |
| 250 | Independent oscillator relations | 432 |
| 251 | Angular Laplace transform | 25 |
| 252 | Complex square root bound | 264 |
| 253 | Paired and independent channels | 184 |
| 254 | Real wave energy | 88 |
| 255 | Curvature and energy flux | 561 |
| 256 | Exterior commutator | 364 |
| 257 | Compact differences | 60 |
| 258 | Exponential of a field | 444 |
| 259 | Trace norm and smearing | 161 |
| 260 | Classical perturbation bound | 54 |
| 261 | Fixed mass and angle excess | 66 |
| 262 | Spacelike limit and contact term | 1,114 |

**Source**  Each of Rust, C, C++, Python, Ruby and Wolfram Language recorded **4,905** new comparisons and **409,275** overall. The deterministic calculation commit covering the twelve registered input and output paths is

`973b290d7c155778f828192827a6beab31b5a3e8`

**Source**  I clarified the scaled angular distance, distinguished tensor examples from field contractions, corrected the clock commutator label, specified the endpoint data and replaced a scalar identity with a projector test. All six ran again. Manuscript review clarified the commutator order, the difference between contractions and commutators, classical norms, and the full support of the primitive.

**Source**  Match the assignments and replies of /root/wave_terms for terminology and /root/wave_paper, /root/wave_record and /root/wave_master for the text and ledger. These are internal reviews.

## 06  Reproduction and scope

### For Advanced Placement students

**Source**  The record separates the computer checks from the arguments about continuous waves. No external source or search was used to establish the results.

### For first-year graduate students

**Source**  Start at the repository root. The full verification uses all six languages and the installed local Wolfram kernel. The additional Cargo sequence repeats the Rust run. All calculations are algebraic or symbolic. No numerical time integrator is used.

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

**Source**  Python samples the limiting square root at spacelike angular nodes. Wolfram evaluates its imaginary part symbolically on the open region. The symbolic program also evaluates the Laplace integral, Ricci tensor and coherent displacement identities. The integer checks include finite oscillator paths, disjoint tensor products and tests of energy normalization. The extension to all frequencies and states under the stated assumptions uses the mathematical arguments.

**Assumption**  General nonlinear stability, a physical replacement for the signed clock, the unrestricted quantum constraint algebra and unification at all energies are **NOT COMPUTED**.

**Source**  The first query failed to resolve github.com. From the project root on a networked Mac run `scripts/Publish-and-Verify.command` to publish the registered tree to main and verify the remote commit and required check. Local checks alone cannot certify publication.
