# Provenance of the trapping tests

## 01  Provenance of the two trapping tests

### For Advanced Placement students

**Source**  The problem asks whether both outgoing and ingoing flashes of light can be kept from shrinking together. The starting metrics are inputs. The energy rule and its application to a whole sphere are hypotheses. Neither is attributed to the authors of the original collapse model.

**Deduction / Checks 167, 168, 173, 176, 177, 178, 179**  The original examples contain trapped spheres. The alternative examples avoid closed future trapped surfaces under a strict size bound and different sources. The calculations separate a geometric result from a proposed physical explanation.

### For first-year graduate students

### Definitions and conventions

**Definition**  Use signature $(-+++)$, light speed and reduced Planck constant one, zero cosmological constant, Newton constant $G$ and $\kappa=8\pi G$. The fixed total mass $m$ gives mass length $M=Gm$. A sphere of area $4\pi r^2$ has areal radius $r$, enclosed mass length $M_{\rm enc}$ given by $1-2M_{\rm enc}/r=(\nabla r)^2$, and compactness $C=2M_{\rm enc}/r$. The material boundary is $R=a\sin\chi_b$ for scale factor $a$ and angle $0<\chi_b<\pi/2$. Let $s=\sin\chi_b$. A dot denotes a proper time derivative.

**Checks 167, 168**  For a future null normal $k$ on a sphere the expansion is $2k(r)/r$. Use $+,-$ for outgoing and ingoing. The Schwarzschild future interior has $(r\theta_+,r\theta_-)=(1-2M/r,-2)$ with null inner product $-1$. The dust star with constant $A=2M/s^3>0$, $\dot a^2=A/a-1$, has surface values $R\theta_\pm=2(\dot a s\pm\cos\chi_b)$ with inner product $-2$. Both examples have two negative signs at radius $M$ on the collapsing side. Positive rescalings preserve these signs.

### The two extra assumptions

**Assumption**  The cell energy is $V F(D)$ with density $D=\mu j/V$, volume $V$, occupation $j$, particle rest energy $\mu$, cap $\rho_*>0$, and $F(D)=D[1+(D/\rho_*)^{2/3}]^{-3/2}$. Its ladder has squared lowering weight $V F(D)/\mu$. Independently assign $M_{\rm enc}(r)=G V_r F(M/(G V_r))$ for $V_r=4\pi r^3/3$. Use an exterior static metric with time coefficient $-(1-C)$ and radial coefficient $1/(1-C)$. For the homogeneous star evaluate $F$ at $D_R=M/(G V_R)$.

## 02  Derivation and evidence boundaries

### For Advanced Placement students

**Deduction / Checks 170, 171, 174, 175**  The surface of the star must move consistently with the matter on both sides. Matching just its radius misses the pressure. The pressure computed from the changing volume equals the radial pressure computed from the changing enclosed mass.

### For first-year graduate students

**Assumption**  Use the complete periodic extension of the modified star. Assume a continuously differentiable joined metric with smooth pieces. Continuity of curvature is not assumed.

**Checks 170, 171, 172, 173**  Primes mean derivatives with respect to the argument. Let $b^3=3M/(4\pi G\rho_*)$, $D_r=M/(G V_r)$. The exterior density and radial pressure are $\rho_e=M_{\rm enc}'/(4\pi G r^2)=F-D_r F'$ and $p_r=-\rho_e$. The interior pressure $P=D_R F'-F$ equals $p_r(R)$. The static profile is

$$
C(r)=\frac{2Mr^2}{(r^2+b^2)^{3/2}},\qquad
 C_{\rm pk}=C(\sqrt2 b)=\frac{4M}{3\sqrt3 b}.
$$

**Deduction / Checks 174, 175, 176, 177, 178, 179**  The boundary obeys $\dot R^2=C(R)-s^2$ and $\ddot R=C'(R)/2$. Under $s^2<C_{\rm pk}<1$ the two roots are simple. The timelike Killing field excludes closed trapped surfaces in the wholly static solution. For the matched solution the outgoing light label $U$ is continuous through the center, twice differentiable across the join and has future outgoing $k=-\nabla U$ off the center. A minimum on a candidate trapped surface is impossible at the center because the radial cusp decreases along a spacelike curve. Elsewhere the intrinsic Laplacian at contact equals $-2k(r)/r+g(\nabla U,\mathcal H)<0$, with $\mathcal H$ the past timelike trace of the normal second fundamental form. A minimum requires a nonnegative trace. This compactness argument is analytic.

### Two falsification tests

**Deduction / Checks 170, 180, 181**  At fixed cap, $C_{\rm pk}^3=256\pi G\rho_* M^2/(243\sqrt3)$ grows with mass. The local fluid has $dP/dF=-5x/[3(1+x)]<0$ at $x=(D/\rho_*)^{2/3}>0$. Any bounded increasing twice differentiable response on the entire interval $0<D<\infty$ with positive derivative and $P=DF'-F$ must have $F''<0$ somewhere, since a positive nondecreasing derivative would preclude boundedness.

**Assumption**  Quantum gravity at all energies, a covariant continuum limit, a microscopic interface and a stable effective material are **NOT COMPUTED**. Numerical samples cannot prove the global geometric theorems.

## 03  Calculation register

### For Advanced Placement students

**Source**  Every row identifies a group of exact arithmetic comparisons. All six implementations returned the same counts. They share the instructions, so agreement can detect interpreter mistakes while missing a common error in the question being tested.

### For first-year graduate students

| Check | Subject | Per implementation |
|---|---|---|
| 167 | Schwarzschild null vectors and area rates | 128 |
| 168 | Dust trajectory and crossing | 101 |
| 169 | Cell ladders and commuting tensor factors | 13,131 |
| 170 | Energy derivatives and pressure | 200 |
| 171 | Mean density and radial balance | 3,645 |
| 172 | Static Einstein tensor and stresses | 720 |
| 173 | Core limit and peak compactness | 164 |
| 174 | Interior Einstein evolution and constraints | 3,750 |
| 175 | Boundary geometry and flux | 1,183 |
| 176 | Two turns and a trapped counterexample | 7 |
| 177 | Outgoing sign on interior spheres | 990 |
| 178 | Optical derivatives at the join | 1,445 |
| 179 | Null plane and Killing contractions | 1,331 |
| 180 | Fixed cap versus mass scaling | 324 |
| 181 | Compressibility and redistribution | 57 |

### What the programs actually test

**Source**  The new rows sum to **27,176** comparisons per implementation. The full run gives **346,868** per implementation. These counts exclude the additional symbolic assertions. The common program checks integer identities after clearing denominators. In check 169 the top truncated state is omitted from the commutator comparison. It is only a finite matrix test. Checks 178 and 179 test local contractions. They do not enumerate surfaces.

**Source**  A separate symbolic path differentiates the area, cell energy and mass law, computes Einstein tensors from the metric, evaluates the junction conditions, and checks exact signs and limits. The turning-point argument uses first integrals. No numerical time integration was required.

## 04  Reproduction and source history

### For Advanced Placement students

**Source**  The historical pointers were J. Robert Oppenheimer and Hartland Snyder, *On Continued Gravitational Contraction*, [DOI 10.1103/PhysRev.56.455](https://link.aps.org/doi/10.1103/PhysRev.56.455), and the [model overview](https://en.wikipedia.org/wiki/Oppenheimer%E2%80%93Snyder_model). Neither link was opened. No literature search or priority claim was made. The model and calculations are conditional derivations from the stated inputs.

### For first-year graduate students

### Identity and scope

**Source**  The following local calculation identifier binds the arithmetic emitter, six implementations, CMake and Cargo metadata, the verification procedure and the six output blocks.

`d692acc775b4734aefef4c8de2c48d3bed663a75`

The identifier uses a fixed author and timestamp so the build can reconstruct it. The ledger records SHA-256 digests separately. This identifier records calculations and makes no assertion about GitHub publication.

### Commands on the configured Mac

**Source**  The first two commands execute all implementations. The next six reproduce the Rust run separately using the same instruction stream. The last command checks the ledger and registered files. Use a fresh temporary directory for the instruction stream.

**Run**  `source my-venv/bin/activate`

**Run**  `DIRECT_WOLFRAM_KERNEL=1 make verify`

**Run**  `work=$(mktemp -d)`

**Run**  `python checks/program.py "$work/ops"`

**Run**  `cd checks/rust`

**Run**  `/Users/nsh/.cargo/bin/cargo build --offline`

**Run**  `/Users/nsh/.cargo/bin/cargo run --offline -- "$work/ops"`

**Run**  `cd ../..`

**Run**  `make check`

### Review history

**Source**  The terminology review corrected a matrix diagonal label and clarified the static center calculation. The six implementations were rerun. Match assignments and replies in the activity record for /root/trapping_terms, /root/trapping_paper, /root/trapping_record and /root/trapping_master. Review separated assumptions from deductions and clarified which parts of the light-front argument apply at the center and at the join.
