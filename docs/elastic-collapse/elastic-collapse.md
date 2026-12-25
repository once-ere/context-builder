# Elastic matter and charged collapse

## 01  Two tests for a collapsing star

### For Advanced Placement students

**Deduction / Checks 183, 187, 188, 189, 190**  Can a very heavy star stop shrinking before it traps light? Can small ripples travel through its material without growing faster and faster at shorter wavelengths? **Both tests have a positive answer in a charged elastic model.** The charge grows with the amount of matter. Rigidity supplies the restoring force for ripples. These are separate mechanisms.

**Deduction / Checks 184, 185, 186, 187, 190, 191**  The example has a regular center, a moving surface and an electric field outside. It can be static or repeatedly contract and expand. Its maximum compactness stays below the trapping threshold for arbitrarily large masses. A separate argument covers distorted surfaces.

### For first-year graduate students

### Scope of the result

**Definition**  Use signature $(-+++)$, light speed and reduced Planck constant one, Newton constant $G>0$, $\kappa=8\pi G$ and zero cosmological constant. The fixed total mass $m>0$ gives mass length $M=Gm$. Use geometrized electric charge $Q$ in length units. The areal radius $r$ gives area $4\pi r^2$. Define enclosed mass length $M_{\rm enc}$ and compactness $C$ by $1-C=(\nabla r)^2,\ C=2M_{\rm enc}/r$.

**Assumption**  Retain $G_{\mu\nu}=\kappa T_{\mu\nu}$. Use a surface charge with a fixed ratio $\lambda=Q/M>1$, no interior electric field, and a homogeneous solid in isotropic strain. Fix a dimensionless amplitude $0\le e\le1/10$. The charge, constitutive law and boundary conditions specify a restricted class of initial data.

**Deduction / Checks 187, 188, 189, 190, 191**  On this family, with $c_L,c_T$ the longitudinal and transverse speeds measured in the material frame,

$$
\boxed{\quad C\le\lambda^{-2}<1,\qquad
 1/12\le c_L^2\le 1/2,\qquad c_T^2=3/4.\quad}
$$

The speed test concerns the principal part, the terms with the most derivatives. A global stability theorem for the moving star is **NOT COMPUTED**.

**Assumption**  An all-energy relativistic quantum theory of matter and dynamical geometry is **NOT COMPUTED**. The proposed occupation spectrum specifies a collective mode. The spacetime and elastic equations below are classical.

## 02  What the quantum rule changes

### For Advanced Placement students

**Deduction / Checks 182, 183, 184**  Suppose one more particle also adds charge. The field outside the sphere needs energy. Assign the remaining share to the inside. The energy added inside by the next particle now depends on how many are already there and on the radius. This is a proposed rule for counting energy.

### For first-year graduate students

**Definition**  At fixed surface radius $R>0$ let $|j\rangle$, $j=0,1,\ldots$, be orthonormal number states. Write $\widehat N|j\rangle=j|j\rangle$. A quantum has asymptotic energy $\mu>0$. Set $M_j=G\mu j,\ Q_j=\lambda M_j,\ u=\lambda^2G\mu/R$, and $x_j=uj$. In a selected sector $j=N\ge1$ write $M=M_N,\ Q=Q_N,\ x=x_N$.

**Assumption**  Choose a weighted lowering operator $B$ with $\Phi(0)=0,\ B|0\rangle=0$ and, for $j>0$,

$$
B|j\rangle=\sqrt{\Phi(j)}\,|j-1\rangle,\quad
 \Phi(j)=j h(uj),\quad h(x)=1-x/2+\big[\max(0,x-6/5)\big]^3 .
$$

The collective interior energy is $H_{\rm in}=\mu B^\dagger B$. On the orbit, its eigenvalue at $j=N$ is the enclosed mass length $M_{\rm enc}(R)$ divided by $G$. The cubic extension is arbitrary.

**Check 182**  On finite linear combinations the ladder obeys

$$
[\widehat N,B]=-B,\quad [B,B^\dagger]=\Phi(\widehat N+1)-\Phi(\widehat N).
$$

Below the join of the two pieces $h\ge2/5$. Above it the minimum of $2/5-y/2+y^3$, $y=x-6/5\ge0$, occurs at $y=1/\sqrt6$ and is positive. The two pieces agree through the second derivative.

**Deduction / Checks 182, 184, 187**  The occupied level has $uN\le11/10$, so its energy never samples the cubic term. The commutator also probes the next level, which can be above the join. Where $uj\le6/5$, the proposed eigenvalue satisfies

$$
\mu\Phi(j)=\mu j-\frac{Q_j^2}{2GR},\qquad
 \mu\Phi(j)+\frac{Q_j^2}{2GR}=\mu j .
$$

Adding the exterior energy cancels the quadratic shift exactly. The spectrum alone supplies no new interaction of the total energy in this sector.

## 03  From energy to pressure

### For Advanced Placement students

**Deduction / Checks 182, 183, 184**  As the star shrinks at fixed charge, more energy belongs to the outside field. The inside energy falls. Its change with volume gives a negative pressure, or tension. The field pulls in the radial direction by exactly the same amount at the surface.

### For first-year graduate students

**Definition**  Set $b=Q^2/M$, $x=b/R$, $V=4\pi R^3/3$, $D=M/(GV)$. Thus $x=\lambda^2G\mu N/R$. Here $b$ is a length set by the charge, $V$ the Euclidean volume computed from areal radius, and $D$ an energy density parameter. Use $x\le6/5$ throughout the material construction.

**Assumption**  Assign the isotropic solid the density $\rho=H_{\rm in}(N)/V$. This matches a homogeneous gravitational mass integral. It is an additional map from the collective level to the stress tensor.

**Check 183**  Differentiate at fixed $M,Q$, using $dD/dR=-3D/R,\ dx/dR=-x/R$. Then

$$
\rho=D(1-x/2),\qquad P=-\frac{d(V\rho)}{dV}
 =-\frac{Dx}{6}=-\frac{Q^2}{8\pi G R^4},
$$

$$
W=\rho+P=D(1-2x/3),\quad \rho+3P=D(1-x),\quad
 \frac{dP}{d\rho}=-\frac{2x}{3(3-2x)} .
$$

$W$ is the enthalpy per volume. In the stated range $dP/d\rho<0$ for $x>0$. This is the bulk slope before adding shear.

### Proper volume and local strain

**Deduction / Checks 183, 185**  For a closed homogeneous ball with scale factor $a$, angular radius $\chi_b$, $s=\sin\chi_b$, $R=as$, its proper volume is

$$
V_{\rm p}=4\pi a^3\int_0^{\chi_b}\sin^2\chi\,d\chi = J V,\qquad
 J=\frac{3(\chi_b-s\cos\chi_b)}{2s^3}.
$$

At proper number density $n=N/V_{\rm p}$, use $D=\mu J n$, $x=b(4\pi J n/(3N))^{1/3}$. Hold $J,N,b$ fixed under local strains. Then $n\rho_n=W$ and $P=n\rho_n-\rho$. The constitutive parameters carry information about the whole ball.

## 04  What produces the outside geometry

### For Advanced Placement students

**Deduction / Checks 183, 184, 190**  The field between the star and infinity carries a positive share of the energy. A sphere just outside the star encloses less mass than a much larger sphere. The field also changes the metric in the region light must traverse.

### For first-year graduate students

**Assumption**  For $r\ge R$ take a radial Maxwell field $F_{Tr}=Q/r^2=-F_{rT}$ with no other components, exterior time $T$ and unit sphere metric $d\Omega^2$. Use the normalization

$$
\kappa T^\mu{}_\nu=2(F^{\mu\alpha}F_{\nu\alpha}
 -\delta^\mu_\nu F^{\alpha\beta}F_{\alpha\beta}/4).
$$

Take the asymptotically flat exterior

$$
ds^2=-f(r)dT^2+dr^2/f(r)+r^2 d\Omega^2,\qquad
 f(r)=1-2M/r+Q^2/r^2 .
$$

**Check 184**  The sourceless radial equation is $\partial_r(r^2 F^{Tr})=0$. Direct curvature and stress calculations give

$$
G^\mu{}_\nu=\frac{Q^2}{r^4}\operatorname{diag}(-1,-1,1,1)
 =\kappa T^\mu{}_\nu.
$$

For example the time and radial entries equal $(rf'+f-1)/r^2$, the angular ones $f''/2+f'/r$. A prime here means $d/dr$.

**Deduction / Checks 182, 183, 184**  Since $1-2M_{\rm enc}(r)/r=f(r)$, the enclosed mass length and the field energy outside the edge are

$$
M_{\rm enc}(r)=M-Q^2/(2r),\quad \frac{M-M_{\rm enc}(R)}{G}
 =\int_R^\infty\frac{Q^2}{8\pi G r^4}4\pi r^2\,dr
 =\frac{Q^2}{2GR}.
$$

At the join $M_{\rm enc}(R)=GV\rho$. The exterior radial pressure is $P$ there. Only the region $r\ge R>0$ is used. The central region belongs to the solid.

**Deduction / Checks 184, 190**  In the neutral limit the exterior is Schwarzschild. A charge satisfying $Q>M$ changes it to a portion of the overcharged Reissner–Nordstrom metric. The construction cannot remove a trapped sphere while keeping its metric and null expansions fixed.

## 05  Evolution inside the star

### For Advanced Placement students

**Deduction / Checks 183, 185, 187**  The pressure and density together control acceleration. The star accelerates inward when its radius exceeds $b$ and outward when it falls below $b$. At a stop the acceleration equation decides which way the star moves next.

### For first-year graduate students

**Assumption**  Use proper time $\tau$ and a closed homogeneous interior. Put $0\le\chi\le\chi_b<\pi/2$, $s=\sin\chi_b>0$, $r=a\sin\chi$, $R=as$ and

$$
ds^2=-d\tau^2+a(\tau)^2(d\chi^2+\sin^2\chi\,d\Omega^2).
$$

A dot denotes $d/d\tau$. In the isotropic background $T^\mu{}_\nu=\operatorname{diag}(-\rho,P,P,P)$.

**Checks 183, 185**  Write $H=\dot a/a$, and $C(R)=2M/R-Q^2/R^2$. The independent time and spatial equations are

$$
3(H^2+a^{-2})=\kappa\rho,\qquad
 -(2\ddot a/a+H^2+a^{-2})=\kappa P .
$$

Substitution gives

$$
\boxed{\dot R^2=C(R)-s^2,\qquad
 \ddot R=-M/R^2+Q^2/R^3=-f'(R)/2.}
$$

The second equation holds also at rest. It gives $d(\dot R^2+s^2-C(R))/d\tau=0$. Energy conservation reads $\dot\rho+3H(\rho+P)=0$.

### All four constraints within this symmetry

**Deduction / Checks 183, 185**  With unit lapse and zero shift let $\gamma_{ij}=a^2\bar\gamma_{ij}$ for the unit three-sphere metric $\bar\gamma$, and choose $K_{ij}=\dot\gamma_{ij}/2$. The Hamiltonian constraint is $6(a^{-2}+H^2)=2\kappa\rho$. The three momentum constraints read $\nabla_j(-2H\delta^j_i)=0$ with the spatial metric connection. Spatial evolution gives

$$
\dot K_{ij}=(\dot a^2+a\ddot a)\bar\gamma_{ij}
 =[-2-\dot a^2+\kappa a^2(\rho-P)/2]\bar\gamma_{ij}.
$$

Symmetry relates the spatial components. The general inhomogeneous initial value problem is **NOT COMPUTED**.

## 06  The moving electric surface

### For Advanced Placement students

**Deduction / Checks 183, 184, 185, 186**  The electric field jumps at the surface. This requires charge there. The interior tension balances the field stress so the gravitational matching needs no additional mass sheet. The carrier of the surface charge is an assumption about the material.

### For first-year graduate students

**Definition**  Let $c_b=\cos\chi_b>0,\ v=\dot R$. Evaluate $f$ at $R$. The surface tangent $t$ and outward unit normal $\nu$, in coordinates $(T,r)$ outside and $(\tau,\chi)$ inside, are

$$
t_+=(c_b/f,v),\quad \nu_+=(v/f,c_b),\qquad
 t_-=(1,0),\quad \nu_-=(0,1/a).
$$

**Checks 185, 186, 190**  Since $f+v^2=c_b^2$ and $f>0$, the pairs are orthonormal with timelike $t$. The induced metric on both sides is $-d\tau^2+R^2d\Omega^2$. The angular component of the second fundamental form in a unit direction is $\nu(r)/R=c_b/R$. For the exterior worldline the acceleration components are

$$
-c_b f'v/f^2+f't^T v/f=0,\qquad
 -f'/2+ff'(t^T)^2/2-f'v^2/(2f)=0.
$$

The interior line is comoving and geodesic. The proper-time curvature is therefore zero on both sides, so the fundamental forms agree.

**Checks 183, 184, 186**  The Maxwell stress in the radial time plane is $-Q^2 g/(8\pi G R^4)$. On each side $T(t,\nu)=0,\ T(\nu,\nu)=P$. Thus the total stress has no distributional divergence at the edge. The exterior measurement $F(t,\nu)=Q/R^2$ and the interior zero field require geometrized surface charge density $Q/(4\pi R^2)$ with constant total $Q$.

**Assumption**  Use this surface current without a separate surface stress tensor, with a continuously differentiable joined metric that is smooth on each side. A microscopic realization and a stability analysis of charge transport on this ideal boundary are **NOT COMPUTED**.

## 07  An exact bounce with a static limit

### For Advanced Placement students

**Deduction / Checks 185, 187, 190**  Imagine following the star from its smallest size through one expansion and one contraction. It returns to the same radius and speed. Reducing the amplitude to zero gives a star at rest. Both versions have a positive minimum radius.

### For first-year graduate students

**Definition**  Choose $s^2=(1-e^2)/\lambda^2$, where $0\le e\le1/10$. Use phase $\psi$ increasing with proper time. Put $\tau=0$ at the small turning radius.

**Checks 185, 187, 190**  For every real phase,

$$
R=\frac{M}{s^2}(1-e\cos\psi),\quad
 \tau=\frac{M}{s^3}(\psi-e\sin\psi),\quad \frac{d\tau}{d\psi}=\frac{R}{s}>0.
$$

Differentiating verifies both equations of motion. The orbit also satisfies

$$
(\lambda\dot R)^2+(x-1)^2=e^2,\qquad
 R_{\min}=\frac{b}{1+e},\quad R_{\max}=\frac{b}{1-e}.
$$

A full cycle from one bounce to the next takes $2\pi M/s^3$ in proper time for $e>0$. At $e=0$, $R=b$ is static.

![elastic orbit](../figures/elastic-orbit.png)

**Two motions. Checks 185 and 187.** The horizontal coordinate is phase in turns. Its rate varies with radius. The vertical axis is radius divided by $b$. The plotted cases have $e=0$ and $e=1/10$.

**Deduction / Checks 185, 187**  At fixed $M,Q$ the derivative of the radial force at $b$ is $-M/b^3$. Its linearization has a restoring sign. Finite amplitudes above compare constrained data with different $s$. Stability under arbitrary perturbations remains open.

## 08  Why rigidity can change the sign

### For Advanced Placement students

**Deduction / Checks 183, 188, 189**  A ripple that compresses along one direction also changes the shape of a little cube. A solid resists this change of shape. Uniform expansion stretches all three sides equally and costs no shear energy. This lets us change the ripple equation while retaining the same homogeneous motion.

### For first-year graduate students

**Assumption**  Describe material positions by three scalar labels $X^A$ constant along material worldlines. The reference metric $h_{AB}$ is that of the unit three-sphere in these coordinates. Define the positive strain matrix in a material orthonormal frame by

$$
B^A{}_B=g^{\alpha\beta}\partial_\alpha X^A\partial_\beta X^C h_{CB},
 \quad n=n_0\sqrt{\det B},\quad \bar B=B/(\det B)^{1/3}.
$$

Here $B^A{}_B$ denotes strain, distinct from the ladder $B$. Choose $n_0$ so the integral of $n$ over the comoving ball is $N$. Postulate the matter Lagrangian per proper four-volume

$$
\mathcal L=-\rho(n)-\frac{\mathcal S(n)}4\operatorname{tr}[(\bar B-I)^2],
 \qquad \mathcal S=3W/4,\qquad W=n\rho_n.
$$

$\mathcal S$ is a shear modulus. This is a local material law in a fixed sector, specified near its isotropic trajectory.

**Deduction / Checks 183, 185, 188**  On the comoving background $B^A{}_B=a^{-2}\delta^A_B$, so $\bar B=I$. The squared difference and its first variation vanish. The isotropic density, pressure and metric equations are unchanged. The second variation need not vanish.

### Local plane disturbance

**Checks 183, 188**  Freeze the coefficients at an event in a rest frame. Perturb the material labels by $\boldsymbol{\xi}=(\xi_1,\xi_2,\xi_3)$ with spatial dependence only along local coordinate $z_1$. Write $p_i=\partial_1\xi_i,\ w_i=\partial_t\xi_i$, with $t$ local inertial time. Take the local labels proportional to $z_i+\xi_i$. Through degree two in derivatives,

$$
n/n_{\rm bg}=1+p_1-|w|^2/2,\qquad
 \operatorname{tr}[(\bar B-I)^2]=8p_1^2/3+2(p_2^2+p_3^2).
$$

The background density is $n_{\rm bg}$. Rotation of the spatial axes allows an arbitrary propagation direction.

## 09  The sound speeds throughout a cycle

### For Advanced Placement students

**Deduction / Checks 183, 188, 189**  A negative squared speed makes shorter waves grow more rapidly. The chosen rigidity lifts the longitudinal squared speed above zero throughout the cycle. The other two waves are transverse, like waves in a stretched string. All three speeds are below light speed.

### For first-year graduate students

**Checks 183, 188, 189**  Let $K=n^2\rho_{nn}=W\,dP/d\rho$ be the bulk modulus. The quadratic terms with two derivatives give

$$
2\mathcal L_2=W|w|^2-(K+4\mathcal S/3)p_1^2-\mathcal S(p_2^2+p_3^2).
$$

If $\mathcal S=0$, the negative bulk slope gives a negative longitudinal squared speed. With the specified shear, the kinetic coefficient is positive, $W/D\ge4/15$. For local wave number $k$ and frequency $\omega$, each polarization obeys $\omega^2=c_i^2 k^2$ at leading order, with

$$
c_T^2=\mathcal S/W=3/4,\qquad c_L^2=1-\frac{2x}{3(3-2x)}.
$$

![elastic waves](../figures/elastic-waves.png)

**A direct comparison. Checks 183, 187, 188 and 189.** The shaded strip marks the whole orbit for $e=1/10$. At $x=9/8$ longitudinal stiffness reaches zero. A larger excursion reaching $x=23/20$ fails the test.

**Deduction / Checks 183, 187, 188, 189**  For $9/10\le x\le11/10$ the decreasing $c_L^2$ lies between $1/12$ and $1/2$. This removes the negative short-wave eigenvalue. The bulk modulus remains negative. Boundary modes, slow gravitational modes, periodic amplification and nonlinear stability are **NOT COMPUTED**.

## 10  A compactness bound independent of mass

### For Advanced Placement students

**Deduction / Checks 182, 187, 190**  Doubling the particle count doubles the mass, the charge and both turning radii. The ratio of enclosed mass to radius stays bounded. The mechanism works because the star becomes larger with its mass. It does not allow arbitrarily much mass to fit in a fixed small sphere.

### For first-year graduate students

**Checks 184, 185, 187, 190**  For exterior $r$, complete the square with $y=b/r$,

$$
C(r)=\frac{2M}{r}-\frac{Q^2}{r^2}
 =\lambda^{-2}[1-(1-y)^2]\le\lambda^{-2}.
$$

The largest possible value occurs at $r=b$. In the interior $z=\sin\chi/s\in[0,1]$ and

$$
(\nabla r)^2=\cos^2\chi-\dot a^2\sin^2\chi=1-z^2 C(R)
 \ge 1-\lambda^{-2}>0 .
$$

Both expressions are unchanged by $(r,M,Q)\mapsto(Lr,LM,LQ)$ for $L>0$ with the corresponding rescaling of $a,R,\tau$. The occupation model realizes an unbounded discrete sequence $M=G\mu N$.

![elastic scale](../figures/elastic-scale.png)

**A fixed margin. Checks 184, 187 and 190.** The plot uses $\lambda=5/4$, $e=1/10$ and $s^2=396/625$. The peak is $16/25$ and the gap to unity is $9/25$. Only the part to the right of the instantaneous edge is exterior.

**Deduction / Checks 183, 187, 190**  At fixed phase, $\lambda$ and $e$, the density $\rho$ scales as $M^{-2}$. This is a low density mechanism for large objects. The assumptions do not impose a universal density threshold. At $\lambda=1$ the strict compactness margin is lost.

## 11  From round spheres to arbitrary shapes

### For Advanced Placement students

**Deduction / Checks 185, 186, 187, 190, 191**  All round spheres allow an outward light flash to spread. To check a bent surface too, label the outgoing wavefronts in order. A proposed closed trapped surface has an earliest label. At that contact its geometry would force the label to bend downward, contradicting a minimum.

### For first-year graduate students

**Definition**  A strictly future trapped surface $S$ is a smooth compact spacelike two-surface without boundary with both future null expansions negative. On round spheres the expansion of a future null normal $k$ is $2k(r)/r$. Use the complete periodic solution, or its static limit.

**Deduction / Checks 185, 186, 187, 190, 191**  Outgoing radial rays increase $r$. Indeed $\cos\chi>|\dot a|\sin\chi$ by the interior radial norm. Outside $f>0$. Define exterior retarded time $U=T-r_*(r)$ by $dr_*/dr=1/f$ and interior conformal time $d\eta=d\tau/a$. Across the edge choose

$$
U=L(\eta-\chi),\qquad
 L(\eta(\tau)-\chi_b)=T(\tau)-r_*(R(\tau)).
$$

The scale factor is bounded above and away from zero, so $\eta$ covers the real line. The edge derivative $dU/d\tau=1/(c_b+v)>0$ follows from the matching, since $f=c_b^2-v^2>0$. Thus $L$ exists at every required argument and $L'=a/(c_b+v)>0$.

**Deduction / Checks 186, 190, 191**  On both sides $\nu(U)=-1/(c_b+v)$ in the outward unit normal direction, and angular derivatives vanish. Thus $U$ is continuously differentiable across the join. Off the center $k=-\nabla U$ is future outgoing null with $k(r)>0$. In fact $U$ is twice differentiable across the join. Tangential differentiation of its matched gradient leaves only a possible Hessian jump $\alpha\,\nu^\flat\otimes\nu^\flat$ with $\nu^\flat=g(\nu,\cdot)$. Differentiating $(\nabla U)^2=0$ shows this jump annihilates $\nabla U$. Since $\nu(U)\ne0$, $\alpha=0$.

## 12  The minimum cannot exist

### For Advanced Placement students

**Deduction / Checks 190, 191**  A minimum is like the bottom of a bowl. The sum of the two principal curvatures of the graph of the light label there must be nonnegative. Outward expansion and strict trapping would make that sum negative. Even the center cannot provide the missing minimum.

### For first-year graduate students

**Definition**  Let $\mathcal H=\sum_{i=1}^2(\nabla_{e_i}e_i)^\perp$ in an orthonormal tangent frame of $S$. The superscript denotes normal projection. For any future null normal $\ell$ the expansion is $-g(\mathcal H,\ell)$. Let $\Delta_S$ be the intrinsic trace of the Hessian.

**Deduction / Checks 190, 191**  Strict trapping makes $\mathcal H$ past timelike in this convention. Compactness and continuity give a minimum of $U|_S$. At a minimum away from the center $k=-\nabla U$ is normal to $S$. Tangent vectors in $k^\perp$ differ from their angular projections only by multiples of $k$, and the projections remain orthonormal. The Hessian annihilates $k$ by the null identity. For a unit angular vector $E$, spherical symmetry gives $\nabla^2 U(E,E)=g(\nabla U,\nabla r)/r$ by differentiating the angular metric $r^2d\Omega^2$. Thus

$$
0\le\Delta_S U=\operatorname{tr}_S\nabla^2 U+g(\nabla U,\mathcal H)
 =-\frac{2k(r)}r+g(\nabla U,\mathcal H)<0.
$$

The last inner product is negative because its two arguments are past null and past timelike. The matching of second derivatives allows contact on the edge.

### The cusp at the center

**Deduction / Checks 187, 190, 191**  At the center use regular spatial normal coordinates $y$ on the unit three-sphere, so $\chi=|y|$ nearby. Along a spacelike surface curve with nonzero tangent through the center, $|\eta'|<|y'|$, where primes now mean curve derivatives. The right derivative of $\eta-\chi$ is $\eta'-|y'|<0$. Since $L'>0$, the label decreases. This excludes a central minimum as well. Hence the specified joined spacetime contains no smooth closed strictly future trapped surface, of any shape.

## 13  What would falsify the proposal?

### For Advanced Placement students

**Deduction / Checks 182, 183, 187, 189, 190**  Remove the charge and the support disappears. Increase the oscillation too much and the longitudinal restoring force changes sign. These are two different failure tests. Good behavior on a chosen set of stars does not settle how a general quantum state gravitates.

### For first-year graduate students

### Three controls

**Deduction / Checks 167, 168, 183, 184, 185, 187, 190**  **Neutral matter.** Setting $Q=0$ in the background equations gives $P=0,\ \dot R^2=2M/R-s^2$. During contraction the two future radial area rates at the edge have the signs of $\dot R\pm\cos\chi_b$. Both are negative once $R<2M$. The exact neutral Oppenheimer–Snyder collapse and the Schwarzschild future interior retain their trapped spheres. In the latter, in ingoing coordinates, write $v_{\rm in}$ for advanced time. The null normals $\partial_{v_{\rm in}}+(1-2M/r)\partial_r/2,-\partial_r$ give $r$ times the expansions $(1-2M/r,-2)$.

**Deduction / Checks 183, 187, 188, 189**  **Amplitude.** With this shear law the high frequency threshold is $x=9/8$, or $e=1/8$ at the small turn. At $e=3/20$ the orbit reaches $x=23/20$, where $c_L^2<0$. A bound on compactness alone cannot secure material stability.

**Deduction / Check 182**  **Locality.** At fixed $R$ on the quadratic branch, $\Phi(j+2)-2\Phi(j+1)+\Phi(j)=-u$ when all three levels are on the branch. For $u(i+j)\le6/5$, treating two independent occupations $i,j$ as one gives $\Phi(i+j)-\Phi(i)-\Phi(j)=-uij$. This rules out an additive decomposition into these independent energies. The complete exterior energy cancels the difference on this branch. Neither test constructs a spacelike local operator algebra.

### Unification remains open

**Assumption**  A covariant continuum limit of the modified ladder, spacelike commutation of interacting observables, derivation of the shear and charge from quantum dynamics, general quantum constraints, evolution on arbitrary spacetimes, and validity at every energy are **NOT COMPUTED**. An unbounded mass range refers to distinct large stars. It says nothing by itself about arbitrarily large local momenta.

**Assumption**  The input geometries are the standard spherical vacuum and closed dust examples specified in the problem. The charged material and collective spectrum are proposals. No literature search was performed and no historical priority is claimed.
