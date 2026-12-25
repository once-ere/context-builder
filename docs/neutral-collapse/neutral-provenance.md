# Provenance of the neutral model

## 01  Provenance of the neutral construction

### For Advanced Placement students

**Source**  The task was to remove electric support, test nonlinear stability and decide whether the result could apply at all energies. The following model is a proposed material law. No web or literature search was performed. A charge-free example and a universal theory have different proof requirements.

**Deduction / Checks 193, 205, 206**  The total mass stays fixed. Each marked layer encloses the same share as it moves. A falling ball of dust also keeps its total mass, yet both inward and outward light fronts can shrink.

**Deduction / Checks 192, 193, 194, 195, 196, 197**  The material resists compression and damps motion. Each layer has its own clock. Controlling the change of clock readings from one layer to the next keeps each pair of distinct layers in order, with a lower bound on the fraction of their relaxed separation in areal radius.

### For first-year graduate students

**Definition**  Use light speed and reduced Planck constant one, signature $(-+++)$, zero cosmological constant, Newton constant $G$ and $\kappa=8\pi G$. Central proper time is $t$. The metric is $-N^2dt^2+A^2dx^2+R^2d\Omega^2$, with central lapse $N(t,0)=1$, unit sphere metric $d\Omega^2$, areal radius $R$ and comoving label $x\in[0,1]$. Set $D=N^{-1}\partial_t,\ E=A^{-1}\partial_x,\ U=DR,\ \Gamma=ER>0$. A prime means $\partial_x$ at fixed $t$. Use smooth limits at the center for the quotients below.

**Assumption**  Give the material relaxed radius $Lx,\ L>0$, constant total mass $m>0$, mass length $M=Gm=La(1)$ and fixed fractional label $\xi=x^3a(x)/a(1)$, with $0<a\le1/8,\ |a'/(2a)|\le1/4$. Use smooth center-even profiles. With $Z=R/(Lx)$, $V=U/(x\sqrt a)$, density $\rho$, tangential pressure $p_\perp$, zero radial pressure and no flux, prescribe

$$
F=Z^{-2}-(Z-1)-2V,\qquad
 p_\perp/\rho=x^2 a Z F/(2\Gamma^2).
$$

This formula is engineered to produce a damped radial response. The matter has no charge or electromagnetic field.

**Checks 193, 194, 195, 205**  The orthonormal Einstein equations for stress $\operatorname{diag}(\rho,0,p_\perp,p_\perp)$ give, with $c=E\log N$,

$$
\begin{aligned}
 \Gamma^2&=1+U^2-2M\xi/R,& \kappa\rho&=2M\xi'/(R^2R'),\\
 DU&=-M\xi/R^2+c\Gamma,& D\Gamma&=cU,\qquad cR=2\Gamma p_\perp/\rho.
 \end{aligned}
$$

The last pressure relation checks the angular equation separately. The normal and mixed components include the four constraints. No series approximation in velocity is used.

**Deduction / Checks 193, 197, 199, 205**  The mass check keeps $m$ fixed in time and space. In Schwarzschild vacuum $r(1-f)/2=M$ at every $r$, with $f=1-2M/r$. Each moving layer keeps $D(M\xi)=0$. Integrating $4\pi G\rho R^2R'=M\xi'$ gives $M$ from center to edge. Setting $\xi=1$ everywhere forces zero density away from the center and contradicts the regular central limit for $M>0$.

**Check 206**  In Oppenheimer–Snyder dust take scale $b_{\rm d}$, initial scale $b_0$ at rest, polar coordinate $\chi$ and edge $\chi_b$. For proper time $\tau$, $db_{\rm d}/d\tau=-\sqrt{b_0/b_{\rm d}-1}$. A sphere at $R=b_{\rm d}\sin\chi$ has enclosed mass length $b_0\sin^3\chi/2$, fixed along the motion. At $\chi=\chi_b=\pi/6,\ b_{\rm d}=b_0/8$, $R=M=b_0/16$. The fractional area rates along $\partial_\tau\pm b_{\rm d}^{-1}\partial_\chi$, multiplied by $R$, equal $-\sqrt7\pm\sqrt3<0$.

## 02  Clock and stability estimates

### For Advanced Placement students

**Deduction / Checks 192, 195, 196, 197, 204**  After a small disturbance the areal-radius difference between two layers stays at least thirteen sixteenths of their relaxed difference. A separate example with a large inward kick keeps at least one quarter of that difference.

### For first-year graduate students

**Definition**  Use local phase $Ds=\sqrt a/L,\ s(0,x)=0$, and $p=Z(0,x)-1,\ q=V(0,x)$. Write $B=\partial_xs|_t,\ J=R'/L,\ Z_{|x}=\partial_xZ|_s$. Set $\delta=\max_x\max(|p|,|q|,|p'|,|q'|)$.

**Checks 192, 195**  The exact solution of $Z_s=V,\ V_s=1-Z-2V$ is $Z=1+[p+(p+q)s]e^{-s}$, $V=[q-(p+q)s]e^{-s}$. Using $N'/N=xaFJ/\Gamma^2$ and $J=Z+x Z_{|x}+xVB$ gives

$$
\partial_s(B/\Gamma)=\frac{a'}{2a\Gamma}+
 \frac{xaF(Z+x Z_{|x})}{\Gamma^3},\qquad B(0,x)=0.
$$

**Deduction / Checks 192, 195, 196, 197**  For $\delta\le1/32$, $H=(1+2s)e^{-s}$ bounds each of $|Z-1|,|V|,|Z_{|x}|,|V_{|x}|$ after multiplication by $\delta$. Both $H,sH\le2$. Hence $15/16\le Z\le17/16,\ 4/5<\Gamma<6/5,\ 1/2<F<3/2$. The integral gives $|B|\le(3561/4096)s$. The spatial clock equation $s'=B$ with $s(t,0)=t\sqrt{a(0)}/L$ therefore extends to every $x$, with $s\ge s(t,0)/\mathrm e$. The time derivative is positive by the spatial variational equation.

**Deduction / Checks 192, 195, 196, 197**  Now $|J-1|\le6\delta$. The maximum of the scaled displacement $Z-1$, velocity $V$ and their first spatial derivatives in absolute value is bounded by $\delta\sup_{s\ge s(t,0)/\mathrm e}(1+3s)H\le8\delta$, tending to zero. This is nonlinear asymptotic stability at fixed $a,L$ under radial perturbations. The identity $\kappa\rho=2(3a+xa')/(L^2Z^2J)$ also gives uniform density convergence.

**Deduction / Checks 192, 195, 204**  For $a=1/8,\ p=0,\ q=-1$, $Z=1-se^{-s}\ge1-1/\mathrm e>5/8$. Here $3/5\le\Gamma^2\le1,\ 0<F<5,\ 0\le B\le3s/2$. For $0\le s\le1$, $x|VB|\le3s(1-s)/2\le3/8$. Later $VB\ge0$. Thus $J\ge1/4$ for this finite pulse.

## 03  Exterior, trapping and quantum test

### For Advanced Placement students

**Deduction / Checks 198, 199, 200, 201, 202, 203, 204**  The neutral star stays outside the trapping threshold. The Schwarzschild black hole in the comparison still contains trapped spheres. A damped oscillator can reproduce the mean motion of one layer, but its quantum uncertainty prevents a sharp bound on that layer by this argument.

### For first-year graduate students

**Deduction / Checks 193, 194, 198, 199, 204**  Join at $x=1$ to the vacuum Schwarzschild metric $-f\,dT^2+dr^2/f+r^2d\Omega^2$, $M=La(1)$, $f=1-2M/r$. At $r=R(t,1)$ the tangent and normal have components $(\Gamma/f,U),(U/f,\Gamma)$ in $(T,r)$. Both sides have equal induced metric and extrinsic curvature entries $-c,\Gamma/r,\Gamma/r$ in a unit frame with outward normal. No thin shell is needed. Inside $2M\xi/R=2x^2a/Z\le4/15$ for small data and at most $2/5$ for the pulse. Outside $2M/r$ decreases. The bounds hold for every $L>0$.

**Deduction / Checks 195, 196, 198, 199, 200, 204**  Extend $u_{\rm ret}=T-\int dr/f$ inside along outgoing rays $dt/dx=A/N$. Bounded travel time and positive time derivative give a label everywhere. At the join tangent and outward normal derivatives are $1/(\Gamma+U),-1/(\Gamma+U)$. The differentiated null equation removes the possible normal Hessian jump. At an off-center minimum on a smooth closed strictly future trapped surface, $k_{\rm out}=-\nabla u_{\rm ret}$ is future outgoing with $k_{\rm out}(r)>0$, where $r=R$ inside. Projecting the tangent plane onto the angular plane gives intrinsic Laplacian $-2k_{\rm out}(r)/r+g(\nabla u_{\rm ret},\mathcal H)<0$, since the tangent trace $\mathcal H$ of the normal second derivative is past timelike. This contradicts minimality. At the center the radial cusp decreases along a spacelike tangent. The proof is analytic.

**Check 203**  As a separate control, in the Schwarzschild future interior at $r=M$, the two area expansions multiplied by $r$ equal $(-1,-2)$ for the ingoing-coordinate null pair $(\partial_v+f\partial_r/2,-\partial_r)$ with advanced time $v$. The squared Riemann tensor is $48/M^4$. Retaining these signs is incompatible with universal exclusion.

**Assumption**  For one layer use canonical $[Q,P]=iI$, means $Z-1,Z-1+V$, Hamiltonian $P^2/2$ and loss operator $Q+iP$ in local phase.

**Checks 201, 202**  The mean propagator is $e^{-s}\left(\begin{smallmatrix}1&s\\0&1\end{smallmatrix}\right)$. Its determinant $e^{-2s}$ would shrink the canonical commutator acting alone. Quantum diffusion $I$ gives stationary symmetrized covariance $\left(\begin{smallmatrix}3&1\\1&2\end{smallmatrix}\right)/4$. Its position variance exceeds $1/256$, the maximum for support in $[-1/16,1/16]$.

**Assumption**  Microscopic stress, general nonlinear stability and all-energy quantum gravity are **NOT COMPUTED**.

## 04  Calculation register and review

### For Advanced Placement students

**Source**  The same integer instructions ran in six languages. Agreement tests implementation consistency. A separate symbolic calculation checks the geometry and the quantum mode. The estimates for every time and mass depend on analytic reasoning.

### For first-year graduate students

| Check | Subject | Per run |
|---|---|---|
| 192 | Proper phase and tail bounds | 3,645 |
| 193 | Time and radial Einstein equations | 3,750 |
| 194 | Angular equation and conservation | 1,875 |
| 195 | Clock integrating factor | 1,080 |
| 196 | Uniform rational bounds | 10 |
| 197 | Density and metric convergence | 2,500 |
| 198 | Schwarzschild boundary matching | 847 |
| 199 | Compactness and mass scaling | 1,452 |
| 200 | Null Hessian and screen trace | 1,690 |
| 201 | Canonical drift and commutator | 2,016 |
| 202 | Diffusion and stationary covariance | 1,978 |
| 203 | Neutral black hole counterexample | 160 |
| 204 | Finite inward pulse | 79 |
| 205 | Constant total and shell fractions | 728 |
| 206 | Constant mass in collapsing dust | 1,242 |

**Source**  Rust, C, C++, Python, Ruby and Wolfram Language each completed **23,052** new comparisons, bringing the full suite to **382,944** comparisons per language. The local calculation commit is

`651a4cb163b8a28082b92c9143810f513429c526`

It identifies inputs and results independently of GitHub publication.

**Source**  The symbolic path computes Einstein components from the connection with arbitrary spherical metric functions. It contracts the Schwarzschild Riemann tensor directly. The ladder test uses an eight-state block of twelve-state matrices to avoid endpoint artifacts. The exact oscillator moment identities also follow from the canonical commutator. No numerical time integrator was used.

### Corrections and scope

**Source**  Match assignments and replies for /root/neutral_terms, /root/neutral_paper, /root/neutral_record and /root/neutral_master. The source review corrected the cleared clock coefficient to $3561/4096$, separated the finite-pulse counts and included the lapse cancellation explicitly. All six runs were repeated. Review separated displacement from velocity, aligned the ray notation, specified an off-center minimum and corrected the operator product statement. No literature search was made.

**Source**  Review distinguished mass from mass length and restricted the exterior claim to centered spheres. The total is now $m$, its length is $M=Gm$, and an enclosed quantity carries the subscript ${\rm enc}$ or the explicit fraction $\xi$. A symbolic test caught stale names during the revision. The corrected expressions passed the complete rerun.

## 05  Reproduction and publication

### For Advanced Placement students

**Source**  The calculation identifier describes the inputs and recorded results. A local Git tree identifies the exact files prepared for publication. Only a separate successful comparison with GitHub can establish what reached the remote branch.

### For first-year graduate students

### Run the checks on the configured Mac

**Source**  The second command runs all six implementations using the installed Wolfram kernel. The next six commands separately reproduce the Rust run. The final commands validate and compile the editions and test local staging.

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

### Publication command

**Source**  On the networked Mac, run `scripts/Publish-and-Verify.command` from the project root to request publication. The launcher checks the base, runs the publisher for a recognized base, and compares the reported commit, remote contents and GitHub Actions result. A changed, unrecognized tip triggers a read-only comparison. The staging test alone makes no GitHub request.

**Source**  The first inventory change named ten neutral files before generation. This interrupted the local launcher. I restored the prior complete set, tested its staging, and prepared the new edition separately. Using the selected Python interpreter in the clean staging clone removed a dependency on a writable global package cache. The session reported disabled network access and Git could not resolve github.com during the initial remote check. This record makes no claim of remote publication.
