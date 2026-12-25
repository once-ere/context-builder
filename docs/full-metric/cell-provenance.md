# Provenance of the local metric

## 01  Origin of the metric construction

### For Advanced Placement students

**Source**  The question concerns spacelike commutativity of the whole metric at fixed mass. I chose a four-dimensional Schwarzschild exterior with ten operator perturbations supported in a ball. The construction and tests were developed without web or literature search. No claim of historical priority is made.

**Deduction / Checks 263, 264, 265, 267, 268**  The distant mass stays fixed because every change is confined to a bounded region. Signals can cross that region before two clock windows that share complementary quantum quantities can overlap.

### For first-year graduate students

**Assumption**  Use light speed and reduced Planck constant one, Newton constant $G>0$, zero electric charge and cosmological constant, $m>0$ constant and $M=Gm$. Use static time $t$, Cartesian spatial coordinates $x$, $r=|x|>2M,\ n=x/r,\ F=1-2M/r$. Take

$$
e^0=\sqrt F\,dt,\quad e^i=dx^i+(F^{-1/2}-1)n^i\,dr,\quad
 \bar g=\eta_{ab}e^a\otimes e^b,\quad\eta={\rm diag}(-1,1,1,1).
$$

Frame indices run from zero to three, spatial indices from one to three.

**Check 263**  The spatial metric is $\bar h_{ij}=\delta_{ij}+2M n_i n_j/(r-2M)$. The reference Ricci tensor is zero. The ADM surface mass, meaning the limit of the integral of $n^i(\partial_j\bar h_{ij}-\partial_i\bar h_{jj})$ divided by $16\pi G$, is $\lim_{r\to\infty}r M/(G(r-2M))=m$.

**Deduction / Checks 263, 267, 274**  Use $x_0=(10M,0,0)$, the ball of radius $M$ about $x_0$, and $w=(1-|x-x_0|^2/M^2)_+^6$, with positive part denoted by a subscript plus. This cutoff is $C^5$. A straight path within the ball has optical length at most $\int |dx|/F\le18M/7$, since $r\ge9M$ there. The optical length is the travel time of a null path along the specified segment.

## 02  Creation, locality and the timelike check

### For Advanced Placement students

**Deduction / Checks 264, 268, 269**  Each oscillator appears in two windows. Different quantities of that oscillator can disagree about their order. The window centers are five units apart and the widths are one, using $M$ as the time unit.

### For first-year graduate students

**Assumption**  Use symmetric Fock space over $L^2(\mathbb R,du;\mathbb C^{10})$, inner product linear in the second slot, creation $a^\dagger(v)$, adjoint $a(v)$, and $[a(v),a^\dagger(z)]=\langle v,z\rangle I$ with identity $I$. Use the Weyl relations for the exponentials of $Q(v)=a^\dagger(v)+a(v)$.

**Definition**  For real profiles $f$ supported in $[-M/2,M/2]$ write $f_t(u)=f(u-t)$, $D=5M$. Assign creation $a^\dagger(f_t+i f_{t-D})$ and field $X_f(t)=Q(f_t+i f_{t-D})$. Use one profile $f_A$ per unordered pair $A=(a,b)$. Put

$$
S_{ab}=\sin X_{f_A},\quad
 L=\eta-\epsilon w(I_4+S/8),\quad
 \widehat g=L_{ab}e^a\otimes e^b,\qquad0<\epsilon\le1/4 .
$$

Here $I_4$ is the numerical identity and $S$ is symmetric.

**Deduction / Checks 264, 265, 266, 267, 268**  The commutator of $X_f(t),X_h(s)$ is $2iI$ times $\langle f_t,h_{s-D}\rangle-\langle f_{t-D},h_s\rangle$. Both terms vanish for $|s-t|\le4M$, which covers every reference-spacelike pair in the ball. At equal time the joint spectra give $\|S\|\le4$, so $I_4+S/8$ lies between $I_4/2$ and $3I_4/2$. Thus $L$ has Lorentz signature, $\|L\|\le11/8$, $\|L^{-1}\|\le8/5$ and the reference cones can only widen. Weyl commutativity gives commuting spectral functions for every metric and inverse entry at spacelike separation. Outside the ball the metric is numerical.

**Checks 264, 269**  For the same real unit profile $f$ in one channel at both times, $X=X_f(0),Y=X_f(D)$ satisfy $[X,Y]=2iI$. Their vacuum Weyl product for signs $\sigma,\tau=\pm1$ has expectation $e^{-2-i\sigma\tau}$ in the order $e^{i\sigma X}e^{i\tau Y}$. The sine commutator has expectation $2ie^{-2}\sin(1)$, nonzero.

## 03  Two independent restrictions on time evolution

### For Advanced Placement students

**Deduction / Checks 263, 269, 270, 271, 272**  The model has an independent way to advance the clock. Replacing it by one fixed mass would stop the motion. A different test checks what a lowest-energy state would allow.

### For first-year graduate students

**Deduction / Checks 264, 269, 270**  Translation on the oscillator labels is $U_t f(u)=f(u-t)$ with generator $i\,d/du$ in the convention $e^{itK}$. The Fourier variable on $e^{-iku}$ runs over all real $k$. The generator on Fock space adds these frequencies. Its vacuum is invariant and its spectrum is unbounded below.

**Assumption**  For the first test assume a physical observable $A(t)$ with fixed compact spatial support and a Hamiltonian $H$ whose commutator is a boundary limit. Specifically assume on a dense test space

$$
\partial_t\langle\xi,A(t)\zeta\rangle
 =i\lim_{R\to\infty}\langle\xi,[B_R(t),A(t)]\zeta\rangle
$$

for boundary observables $B_R$ localized on shells spacelike to the support at sufficiently large radius $R$. Assume spacelike commutativity.

**Deduction / Checks 263, 268, 271**  Every sufficiently distant commutator vanishes. Hence $A(t)$ is constant for bounded observables, by the mean value theorem and density. When $H=mI$ on a sector preserved by $A$, the two phases in $e^{itH}Ae^{-itH}$ cancel directly.

**Assumption**  For the second test assume $H\ge0,\ H\Omega=0$, bounded self-adjoint point observables $A_x$ for $x$ in an open spatial set with $H^{1/2}A_x\Omega$ continuous in position, and commutativity of $A_x$ with $A_y(t)=e^{itH}A_y e^{-itH}$ on an open time interval about zero for each $x\ne y$.

**Deduction / Checks 268, 269, 272**  The derivative at zero of $\langle\Omega,[A_x,A_y(t)]\Omega\rangle$ is $2i\,{\rm Re}\langle H^{1/2}A_x\Omega,H^{1/2}A_y\Omega\rangle$. The spectral theorem gives this by bounding the difference quotient by energy and applying Cauchy–Schwarz. The derivative vanishes at distinct points. Continuity then gives $A_x\Omega\in\ker H$, excluding the nonzero same-point vacuum commutator under these assumptions. Singular fields need not meet the continuity condition.

## 04  Constraint and stability calculations

### For Advanced Placement students

**Deduction / Checks 266, 273, 274, 275**  The metric readings stay bounded as time passes. Yet some of the allowed readings require negative energy density in Einstein's equation. The two tests address different questions.

### For first-year graduate students

**Deduction / Checks 264, 268, 269, 274**  Take $f_A=c(1-4u^2/M^2)_+^6v_A$, with real orthonormal channel vectors $v_A$ and normalization $c>0$ giving unit norm. On a time interval shorter than $4M$ all the fields commute. The translated profiles have square integrable derivatives. At one time the vacuum fields and their derivatives have a joint Gaussian law with independent channels and diagonal covariance $2,2\|f_A'\|^2>0$ per channel by integration by parts. The zero data lie in its support.

**Checks 263, 265, 273, 274**  There $S=\partial_t S=0$. Spatial metric $h=(1-\epsilon w)\bar h$ has zero extrinsic curvature since the shift and spatial metric velocity vanish. The vacuum Hamiltonian constraint reduces to zero spatial scalar curvature ${}^{(3)}R$. At the center, $\partial_i\partial_jw=-12\delta_{ij}/M^2$, $\partial_iw=0$, and ${\rm tr}(\bar h^{-1})=14/5$ in Cartesian coordinates. The conformal change gives

$$
M^2{}^{(3)}R=\frac{2\epsilon M^2\bar\Delta w}{(1-\epsilon)^2}
 =-\frac{336\epsilon}{5(1-\epsilon)^2} .
$$

Here $\bar\Delta$ uses $\bar h$. The value is $-384/35$ at $\epsilon=1/8$, requiring negative normal energy density by division of the curvature by $16\pi G$. The violation persists on an open set by continuity.

**Deduction / Checks 265, 266, 275, 276**  Compare two models at fixed mass and delay, replacing $\epsilon w$ by spatial amplitudes $p,\tilde p$ in $[0,\alpha]$, $\alpha\le1/4$, and profile distance $d=\max_A\|f_A-\tilde f_A\|_2$. For density matrices $\varrho,\tilde\varrho$ write $n_*={\rm Tr}(\varrho(N+I))<\infty$ with particle count $N$, and $\delta=\|\varrho-\tilde\varrho\|_1$ in trace norm. The common equal-time spectral calculus, sine slope and ladder bounds give mean absolute change at most $2\sqrt{2n_*}d$ per sine at equal time. Sum over the sixteen entries to obtain $B_*=\tfrac32\|p-\tilde p\|_\infty+4\alpha\sqrt{2n_*}d$. The inverse identity and trace duality bound changes of expected frame entries by $B_*+11\delta/8$ and inverse entries by $64B_*/25+8\delta/5$ for all times.

## 05  Calculation record and review

### For Advanced Placement students

**Source**  Six programs evaluate the same integer instructions. The symbolic calculation uses a different route to the curvature. Finite examples can expose mistakes. The claims about all points and times depend on the proofs.

### For first-year graduate students

| Check | Test | Per run |
|---|---|---|
| 263 | Exterior mass and coframe | 114 |
| 264 | Translated oscillator profiles | 930 |
| 265 | Ten symmetric directions | 113 |
| 266 | Signature and inverse bounds | 2,049 |
| 267 | Optical crossing time | 63 |
| 268 | Spacelike commutators | 922 |
| 269 | Timelike vacuum phase | 19 |
| 270 | Translation generator | 51 |
| 271 | Boundary time evolution | 240 |
| 272 | Ground state derivative | 160 |
| 273 | Hamiltonian residual | 7 |
| 274 | Cutoff and field derivatives | 17 |
| 275 | Profile and inverse changes | 114 |
| 276 | Trace estimates | 90 |

**Source**  Each of Rust, C, C++, Python, Ruby and Wolfram Language recorded **4,889** new comparisons and **414,164** overall. The deterministic calculation commit covering twelve registered paths is

`247ee8c5f7e09d2df9323ab5a2bbc318a4a43a05`

**Source**  A large integer literal exceeded the C++ reader's input range. I factored the integer into smaller operands before evaluation. I clarified the cutoff regularity, the interval of possible overlap, the squared norm, the commutator order and the curvature contraction. All six ran again. Document review clarified the spacelike region, channel labels, Gaussian variables and hypotheses of the ground state test.

**Source**  Match /root/cell_terms for terminology and /root/cell_paper, /root/cell_record and /root/cell_master for text and ledger checks. These are internal reviews.

## 06  Reproduction and limits

### For Advanced Placement students

**Deduction / Check 273**  At the zero data the slice scalar curvature equals twice the normal component of the spacetime Einstein tensor. Their common negative value violates the vacuum constraint.

### For first-year graduate students

**Source**  Start at the project root. Full verification runs all six languages, including the installed Wolfram kernel. The additional Cargo sequence repeats the Rust run. No time integration is used.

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

**Source**  The integer program checks translated support, matrix bounds, the slice curvature and finite trace examples. Wolfram also tests the restricted window overlap condition, the ADM integrand and twice the normal component of the four-dimensional Einstein tensor. The continuum spectral and stability arguments use the stated hypotheses.

**Assumption**  General nonlinear Einstein stability, a positive-energy realization of the delayed model, and unification at all energies are **NOT COMPUTED**.

**Source**  The initial Git request failed to resolve github.com. From the project root on a networked Mac run `scripts/Publish-and-Verify.command` to publish and verify main. Local validation cannot certify the remote commit.
