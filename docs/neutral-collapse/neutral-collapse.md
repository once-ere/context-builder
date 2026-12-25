# Neutral collapse and radial stability

## 01  Can a neutral star rebound safely?

### For Advanced Placement students

**Deduction / Checks 192, 193, 195, 196, 197, 199, 200, 204, 205**  **Yes, for a particular material.** A neutral ball can shrink, rebound and settle without enclosing a trapped surface anywhere in its future. On a trapped surface, both inward and outward light fronts start shrinking in area. The total mass stays fixed. The material pushes along the surfaces of its spherical layers. I choose how that stress responds to compression and motion. A proof must also show that faster and slower layers never overtake each other.

**Deduction / Checks 192, 199, 204**  In one example each moving layer loses $1/\mathrm e$ of its initial radius, about 37 percent, before it turns. The mass has no upper limit in this family. A more massive member starts with a correspondingly larger radius.

### For first-year graduate students

### Precise scope

**Assumption**  Use classical Einstein gravity $G_{\mu\nu}=8\pi G T_{\mu\nu}$ with zero cosmological constant, Newton constant $G>0$, signature $(-+++)$, light speed and reduced Planck constant one. No charge, electric field or rotation is present. The matter consists of comoving spherical layers with a prescribed relaxed radius and a dissipative tangential pressure. This is a phenomenological assumption.

**Deduction / Checks 192, 193, 194, 195, 196, 197, 198, 199, 200, 205**  **Theorem.** For the stress law and small initial data specified below, the future spherical solution exists for all central proper times. The equilibrium is nonlinearly asymptotically stable for radial perturbations at fixed material profile in a scaled $C^1$ norm. The boundary joins to a Schwarzschild exterior. Fix the total mass $m>0$ and set $M=Gm$. With $\xi$ the fixed fraction inside a marked layer and $R$ its areal radius,

$$
\boxed{\quad R_x/L\ge13/16,\qquad 2M\xi/R\le4/15\quad}
$$

inside, where $x$ labels a layer and $L$ is the relaxed surface radius. No smooth compact strictly future trapped two-surface without boundary exists in this future region. The surface itself need not be spherical.

**Deduction / Checks 192, 196, 201, 202, 203**  The damped quantum mode needs noise. For the proposed one-mode dynamics the stationary Gaussian position distribution extends beyond the small-data displacement bound. A neutral Schwarzschild black hole also supplies a direct obstruction to a universal claim that keeps all Einstein geometries.

**Assumption**  A microscopic derivation, stability against nonspherical matter or metric perturbations, and a quantum-gravity unification valid at every energy are **NOT COMPUTED**.

## 02  What replaces the electric force?

### For Advanced Placement students

**Deduction / Checks 192, 193, 195**  Give each material layer a preferred radius. When displaced it tends to return. Motion is damped. Sliding one layer past another would spoil the description, so the actual radii must remain in order throughout the motion.

### For first-year graduate students

**Definition**  Take $0\le x\le1$, with relaxed radius $Lx$, $L>0$. A dot and prime denote partial derivatives with respect to central proper time $t$ and $x$ at fixed $t$, respectively. Use

$$
g=-N^2dt^2+A^2dx^2+R^2d\Omega^2,\qquad
 D=N^{-1}\partial_t,\quad E=A^{-1}\partial_x .
$$

$d\Omega^2$ is the unit sphere metric, $N(t,0)=1$, and $4\pi R^2$ is the area. Define $U=DR,\ \Gamma=ER>0,\ J=R'/L$, and $2M\xi/R=1+U^2-\Gamma^2$. Use the continuous central limits of ratios.

**Assumption**  Fix a smooth positive material profile $a(x)$, even at the center, and set $L=Gm/a(1)$. Use the fixed material label $\xi=x^3a(x)/a(1)$. Thus $\xi(0)=0,\ \xi(1)=1$ and $M\xi=Lx^3a(x)$. Set

$$
0<a\le1/8,\qquad |a'/(2a)|\le1/4,\qquad
 \omega=\sqrt a/L,\quad Z=R/(Lx),\quad V=U/(x\sqrt a).
$$

Here $\omega^2=M\xi/(Lx)^3$. Assume zero radial pressure and zero comoving energy flux. For energy density $\rho$ and equal tangential principal pressures $p_\perp$ use the orthonormal components

$$
T_{\hat\mu\hat\nu}=\operatorname{diag}(\rho,0,p_\perp,p_\perp),\quad
 F=Z^{-2}-(Z-1)-2V,\qquad
 \boxed{\ \frac{p_\perp}{\rho}=\frac{x^2aZF}{2\Gamma^2}\ }.
$$

**Deduction / Checks 193, 194, 195**  This law was designed by solving the radial force equation for the stress that gives a critically damped motion. It explicitly contains the support needed to oppose gravity. The term proportional to $-2V$ damps the motion. The engineering of this response is the central limitation of the example.

## 03  Einstein equations without a slow-motion limit

### For Advanced Placement students

**Deduction / Checks 193, 194**  Gravity must see the correct energy density and pressure in every direction. A radial equation alone cannot check this. The following calculation keeps the clock rate and the changing radial distance between layers separate.

### For first-year graduate students

**Definition**  Let $c=E\log N$ be the signed radial component of the comoving four-acceleration, $d=D\log A$ the radial expansion rate, $\kappa=8\pi G$ and $H_{ij}$ the Hessian of $R$ on the time and radial plane in the orthonormal frame $(D,E)$.

**Checks 193, 194**  Direct evaluation of the metric connection and curvature gives

$$
H_{00}=DU-c\Gamma,\qquad H_{01}=D\Gamma-cU,\qquad H_{11}=E\Gamma-dU,
 \qquad K=Dd+d^2-Ec-c^2 ,
$$

where $K$ is half the scalar curvature of the radial time metric. The nontrivial orthonormal Einstein components are

$$
\begin{aligned}
 G_{00}&=2M\xi/R^3-2H_{11}/R,& G_{01}&=-2H_{01}/R,\\
 G_{11}&=-2M\xi/R^3-2H_{00}/R,&
 G_{22}=G_{33}&=(H_{11}-H_{00})/R-K .
 \end{aligned}
$$

Apart from $G_{10}=G_{01}$, the remaining off-diagonal entries vanish. The time component is the Hamiltonian constraint and the three time-space components give the momentum constraints in this frame.

**Deduction / Checks 193, 194**  The radial pressure equation and the radial momentum equation become

$$
DU=-M\xi/R^2+c\Gamma,\qquad D\Gamma=cU.
$$

They preserve the mass inside each marked layer. Differentiating $2M\xi=R(1+U^2-\Gamma^2)$ gives $D(M\xi)=0$. From $D R'=U'+(N'/N)U$ and $A=R'/\Gamma$ one gets $d=U'/R'$. The lapse term is essential. Differentiating $\Gamma^2=1+U^2-2M\xi/R$ in $x$ now gives

$$
H_{11}=M\xi/R^2-\frac{M\xi'}{RR'},\qquad
 \kappa\rho=\frac{2M\xi'}{R^2R'} .
$$

No division by $U$ was used. These equations apply at a turning point.

## 04  The angular equation closes the system

### For Advanced Placement students

**Deduction / Checks 193, 194, 195**  Pressure along each curved layer changes its radial motion. The pressure also changes how clocks at neighboring layers compare. Both effects must come from the same stress.

### For first-year graduate students

**Checks 193, 194**  From $d=U'/R'$ and $N'/N=cR'/\Gamma$,

$$
Dd+d^2=\frac{(DU)'}{R'}+\frac{c}{\Gamma}(DU-Ud),\qquad
 \Gamma\Gamma'=UU'-M\xi'/R+M\xi R'/R^2.
$$

Substitute $DU=-M\xi/R^2+c\Gamma$ in the first equation. The $c'$ term cancels $Ec$, and the $c^2$ terms cancel. This leaves

$$
K=\frac{2M\xi}{R^3}-\frac{M\xi'}{R^2R'}-\frac{cM\xi'}{\Gamma RR'},\qquad
 G_{22}=G_{33}=\frac{cM\xi'}{\Gamma RR'}.
$$

Consequently the angular equation $\kappa p_\perp=G_{22}$ requires $2p_\perp/\rho=cR/\Gamma$. The conservation equations agree,

$$
c\rho=2\Gamma p_\perp/R,\qquad D\rho+d\rho+2U(\rho+p_\perp)/R=0 .
$$

### The force and the clocks

**Deduction / Checks 192, 193, 194, 195**  The chosen pressure and the clock equation supply

$$
c=\frac{xaF}{L\Gamma},\qquad
 \partial_x\log N=\frac{xaFJ}{\Gamma^2},\qquad
 DU=\frac{xa}{L}(1-Z-2V).
$$

In particular $F=1$ at $Z=1,V=0$, so the equilibrium is supported by nonzero tangential pressure away from the center. The radial pressure is zero right up to the free edge.

**Definition**  Use dimensionless local proper phase $s$ with $Ds=\omega,\ s(0,x)=0$. A subscript $s$ denotes differentiation on one material line. Write $Z_{|x}$ for a derivative at fixed $s$. A prime continues to mean a derivative at fixed $t$.

**Checks 192, 195**  The full nonlinear substitution reduces the motion on each layer to

$$
Z_s=V,\qquad V_s=1-Z-2V,\qquad
 \Gamma^2=1+x^2a(V^2-2/Z).
$$

The clock and radial distance equations are still coupled.

## 05  Exact motion and an estimate for the tails

### For Advanced Placement students

**Deduction / Checks 192, 195, 196**  The initial displacement and speed can vary with the layer. Each displacement fades according to its own clock. The next step is to prove that their spatial variations also fade on one shared time slice.

### For first-year graduate students

**Definition**  Prescribe smooth center-even functions $p(x)=Z(0,x)-1$ and $q(x)=V(0,x)$. Here $p$ is an initial displacement. The pressure has the subscript $\perp$. Use the norm

$$
\delta=\max_{[0,1]}\max\{|p|,|q|,|p'|,|q'|\}\le1/32 .
$$

The norm here and below is the maximum over the two functions and their first spatial derivatives.

**Check 192**  The unique solution in phase and the exact energy identity are

$$
Z=1+[p+(p+q)s]e^{-s},\qquad
 V=[q-(p+q)s]e^{-s},\qquad
 \partial_s[(Z-1)^2+V^2]=-4V^2.
$$

For $s\ge0$ write $E_0(s)=(1+2s)e^{-s}$. The absolute values of $Z-1,V,Z_{|x},V_{|x}$ are each bounded by $\delta E_0(s)$.

**Deduction / Checks 192, 196**  Two useful bounds are $E_0(s)\le2$ and $sE_0(s)\le2$. The first uses $e^s\ge1+s$. For the second use the cubic lower bound for the exponential and the identity

$$
2(1+s+s^2/2+s^3/6)-s(1+2s)
 =2+\frac{s}{12}\big[(2s-3)^2+3\big]\ge0.
$$

Thus $15/16\le Z\le17/16$ and $|V|\le1/16$. Since $x^2a\le1/8$,

$$
16/25<11/15\le\Gamma^2\le 1+1/2048<36/25,\qquad
 1/2<256/289-3/16\le F\le256/225+3/16<3/2 .
$$

These are uniform bounds in local phase. They do not yet exclude crossing.

## 06  Synchronizing the layers

### For Advanced Placement students

**Deduction / Checks 192, 195, 196**  Two clocks can separate farther and farther in their readings. What matters for layer crossing is the clock difference multiplied by a speed that decays. A cancellation makes that product controllable.

### For first-year graduate students

**Definition**  Let $B=\partial_xs|_t$ and $k=a'/(2a)$. The scaled areal-radius derivative is $J=Z+x Z_{|x}+xVB$. The variable $B$ is a field of derivatives, evaluated below as a function of $s,x$.

**Checks 192, 195**  Differentiate $s_t=\omega N$ across layers and divide by $s_t$. The lapse and radial metric give

$$
B_s=k+\frac{xaF}{\Gamma^2}(Z+x Z_{|x}+xVB),
 \qquad \frac{\Gamma_s}{\Gamma}=\frac{x^2aVF}{\Gamma^2}.
$$

The coefficient of $B$ is exactly the logarithmic derivative of $\Gamma$. With $B(0,x)=0$, integration gives

$$
\boxed{\ B(s,x)=\Gamma(s,x)\int_0^s
 \left[\frac{k}{\Gamma}+\frac{xaF(Z+xZ_{|x})}{\Gamma^3}\right]\!(u,x)\,du.\ }
$$

**Deduction / Checks 192, 195, 196**  Construct $s(t,x)$ by solving the scalar initial value problem in space,

$$
\partial_xs=B(s,x),\quad s(t,0)=\omega(0)t.
$$

Indeed, the integral is smooth on finite phase intervals. Since $|Z+xZ_{|x}|\le9/8$,

$$
|B|\le\frac{6/5}{4/5}\left(\frac14+
 \frac18\frac32\frac98\frac{25}{16}\right)s
 =\frac{3561}{4096}s<s\quad(s>0).
$$

At $s=0$ both sides of the non-strict bound vanish. Integration of $|\partial_x\log s|\le1$ for $t>0$ yields

$$
\mathrm e^{-1}\omega(0)t\le s(t,x)\le \mathrm e\,\omega(0)t.
$$

The solution extends to the whole interval. Differentiating in $t$ gives $\partial_xs_t=B_s s_t$. Hence $s_t>0$. Taking $N=s_t/\omega$ recovers the required lapse with $N(t,0)=1$. This proves existence and uniqueness in the stated comoving gauge.

## 07  A nonlinear stability proof

### For Advanced Placement students

**Deduction / Checks 192, 195, 196, 197**  Even after allowing the clocks to drift, adjacent layers keep at least thirteen sixteenths of their relaxed separation in areal radius. The estimate works for arbitrary sufficiently small smooth radial changes of both position and velocity. No term in the Einstein equations was dropped.

### For first-year graduate students

**Deduction / Checks 192, 195, 196**  For every central time $t\ge0$,

$$
|J-1|\le\delta(2+s)E_0(s)\le6\delta,\qquad
 \boxed{13/16\le J\le19/16}.
$$

In particular $R'>0$, so no shell crossing occurs. Also $0\le p_\perp/\rho\le1275/8192<1/6$. Since $M\xi'=Lx^2(3a+xa')$ and $|a'|\le a/2$, the density is positive. With zero radial pressure, the energy density dominates each absolute principal pressure.

**Deduction / Checks 192, 195, 196, 197**  For a common $t$, $Z'=Z_{|x}+VB$ and $V'=V_{|x}+(1-Z-2V)B$. In the same maximum norm as for the initial data,

$$
\|(Z-1,V)(t)\|_{C^1}
 \le\delta\sup_{s\ge \omega(0)t/\mathrm e}(1+3s)(1+2s)e^{-s}
 \le 8\delta .
$$

The supremum tends to zero. This proves Lyapunov stability and attraction at fixed $a,L$ for the nonlinear radial initial value problem. The time scale grows with $L$.

![neutral spacing](../figures/neutral-spacing.png)

**Guaranteed spacing. Checks 192, 195, 196 and 197.** The shaded envelope is $1\pm(2+s)(1+2s)e^{-s}/32$ on each layer. The dashed line is the coarser uniform lower bound for the full star.

## 08  What converges in spacetime?

### For Advanced Placement students

**Deduction / Checks 193, 195, 196, 197**  The estimate also controls density and physical distance. No layer is squeezed into zero volume. The center remains regular and time continues to advance everywhere. The equilibrium is a neutral ball held up by tangential pressure.

### For first-year graduate students

**Checks 193, 195, 197**  Set $C=2M\xi/R$, and denote equilibrium values by the subscript $0$ on $\Gamma_0,\rho_0,N_0$. Then

$$
\Gamma_0=\sqrt{1-2x^2a},\qquad
 \rho=\frac{3a+xa'}{4\pi G L^2 Z^2J}=\frac{\rho_0}{Z^2J},\qquad
 \Gamma^2-\Gamma_0^2=x^2a[V^2+2(Z-1)/Z].
$$

The identities

$$
Z^2J-1=(Z-1)(Z+1)J+J-1,\quad
 \frac{J}{\Gamma}-\frac1{\Gamma_0}
 =\frac{J-1}{\Gamma}+
 \frac{\Gamma_0^2-\Gamma^2}{\Gamma\Gamma_0(\Gamma+\Gamma_0)}
$$

show uniform convergence of $\rho$ and $A/L=J/\Gamma$ to their static values as the displacement and its spatial derivative decay.

**Deduction / Checks 193, 194, 195, 196, 197**  The bounded ratios keep $0\le\partial_x\log N<1/2$, hence $1\le N\le\exp(1/2)$. The lapse converges uniformly, since its logarithmic derivative converges uniformly to $xa/(1-2x^2a)$ and its central normalization is fixed. The same substitutions give convergence of $p_\perp$. In particular, the initial profile $a(x)$ need not be constant.

### Center and regularity

**Deduction / Checks 193, 195, 196, 197**  Smooth even data make $B$ odd under reflection through the center, so the phase is even by uniqueness. Then $R$ is odd, $\Gamma=1+O(x^2)$, $A(t,0)=R'(t,0)>0$ and $p_\perp=O(x^2)$. The ratio $M\xi/R^3=a/(L^2 Z^3)$ remains bounded. The directional stress thus extends regularly to the center. The estimates concern the named norm and observables, with no claim about every higher derivative.

## 09  A finite collapse beyond the small-data bound

### For Advanced Placement students

**Deduction / Checks 192, 195, 204**  Give every layer an inward speed proportional to its relaxed radius. The layers reach their smallest size at the same reading of their own dimensionless clocks. They need not stop simultaneously according to the central clock.

### For first-year graduate students

**Definition**  Take $a=1/8,\ p=0,\ q=-1$. This finite pulse lies outside the preceding small-data neighborhood. Write $\mathrm e=\exp(1)$.

**Checks 192, 204**  The exact solution gives $Z=1-se^{-s},\ V=(s-1)e^{-s}$. The minimum $Z=1-1/\mathrm e>5/8$ occurs at $s=1$. Thus $-1\le V\le\mathrm e^{-2}<1/7$, $3/5\le\Gamma^2\le1$, and $0<F<5$.

![neutral pulse](../figures/neutral-pulse.png)

**An inward pulse. Checks 192, 195, 199 and 204.** Radius is measured in units of the relaxed radius. The lower curve gives the surface compactness $1/(4Z)$ at its own phase. The minimum radius remains above the horizon radius.

**Deduction / Checks 192, 195, 199, 204**  Here $k=Z_{|x}=0$. The clock integral gives $0\le B\le(5/8)(5/3)^{3/2}s<3s/2$ for $s>0$. Before the bounce, $x|VB|\le3s(1-s)/2\le3/8$, hence $J\ge1/4$. Afterwards $VB\ge0$, so $J\ge5/8$. The same spatial construction extends to all future times. The pulse satisfies

$$
C\le2/5,\qquad 0\le p_\perp/\rho\le25/48 .
$$

Since $sV\to0$, the spacing also returns to one.

## 10  The Schwarzschild exterior

### For Advanced Placement students

**Deduction / Checks 193, 194, 198, 199, 204**  The outside is the ordinary vacuum field of a neutral sphere. There is no electric field and no extra material sheet at the edge. The exterior begins outside the radius where the Schwarzschild horizon would be. It does not include the vacuum black hole interior.

### For first-year graduate students

**Definition**  The total mass $m=M/G$ and its length $M=La(1)$ are constants. At the boundary $R_b=R(t,1)$ use the proper time $\tau$ of the edge. In the exterior $r\ge R_b$ put $f=1-2M/r$ and

$$
g=-f\,dT^2+dr^2/f+r^2d\Omega^2.
$$

**Checks 193, 198, 199**  The exterior Ricci tensor is zero. At the boundary write $U,\Gamma,c$ for the interior values there, so $f=\Gamma^2-U^2$. With $dR_b/d\tau=U$, the exterior unit tangent and outward unit normal in $(T,r)$ components are

$$
u=(\Gamma/f,U),\qquad n=(U/f,\Gamma).
$$

They have squared norms $-1,1$ and inner product zero. Using $D\Gamma=cU,\ DU=c\Gamma-M/R_b^2$ gives $\nabla_u u=c n$ in exterior coordinates. The same acceleration holds on the inside.

**Deduction / Checks 193, 194, 198, 199, 204**  The induced metric is $-d\tau^2+R_b^2 d\Omega^2$. With the convention $K_b(X,Y)=g(\nabla_X n,Y)$, the independent entries in an orthonormal frame of the boundary are $-c,\Gamma/R_b,\Gamma/R_b$ on either side. These agree also at rest. The normal flux and radial pressure are zero. In normal coordinates the induced metric and its first normal derivative therefore match. This yields a continuously differentiable metric with smooth pieces and no surface stress term. A density jump is allowed.

### No upper mass in this family

**Deduction / Checks 195, 196, 197, 199, 204**  For $Z\ge15/16$, interior compactness obeys $C=2x^2a/Z\le4/15$. For the finite pulse the bound is $2/5$. Outside, $2M/r$ decreases with $r$. Any $M>0$ can be obtained with $L=M/a(1)$. Comparing different stars by scaling $L,t,R,M$ together preserves all dimensionless bounds. Density at fixed phase scales as $L^{-2}$. This mechanism works even at low density for large objects.

## 11  Which mass is constant?

### For Advanced Placement students

**Deduction / Checks 193, 198, 199, 205**  **The total mass $m$ stays constant.** Every sphere centered on the star in the vacuum exterior surrounds the entire star. A sphere halfway through the material surrounds only part of it. Follow a marked layer as it moves. In this model its share of the total never changes. Comparing different layers is a different experiment.

### For first-year graduate students

### Constant total mass and the density constraint

**Checks 193, 194, 198, 199, 205**  Let $M=Gm=La(1)$. In the vacuum exterior, $f=1-2M/r$ gives

$$
\frac r2(1-f)=M,\qquad \frac{d}{dr}\left[\frac r2(1-f)\right]
 =\frac{1-f-r\,df/dr}{2}=0 .
$$

At the surface $R_b(t)$, the same identity gives $R_b(1-f(R_b))/2=M$, even during motion. Inside, the Hamiltonian constraint and zero radial pressure give

$$
4\pi G\rho R^2 R'=M\xi',\qquad D(M\xi)=0,\qquad
 \int_0^1 4\pi G\rho R^2 R'\,dx=M .
$$

The integral uses the areal radius differential. Dividing this integral by $G$ gives the gravitational mass $m$, which need not equal a proper-volume integral of rest energy.

**Deduction / Checks 193, 197, 203, 205**  Setting $\xi=1$ on every interior sphere would force $\rho=0$ wherever $R,R'>0$. Regularity at the center requires $R(1+U^2-\Gamma^2)/2\to0$, whereas the proposed substitution would keep it equal to $M>0$. An everywhere identical positive enclosed mass is incompatible with a smooth filled ball under these equations.

### Oppenheimer--Snyder dust with the same fixed total

**Definition**  Compare a closed dust interior with metric $-d\tau^2+b_{\rm d}^2(d\chi^2+\sin^2\chi\,d\Omega^2)$, edge $0<\chi_b<\pi/2$, proper time $\tau$, areal radius $R=b_{\rm d}\sin\chi$ and initial scale $b_0$ at rest. Here $v_{\rm d}=db_{\rm d}/d\tau$.

**Deduction / Checks 193, 205, 206**  Dust has zero pressure and comoving flux. Each shell preserves $R(1+U^2-\Gamma^2)/2$. Here $U=v_{\rm d}\sin\chi$ and $\Gamma=\cos\chi$, so comparison with rest gives $b_{\rm d}(1+v_{\rm d}^2)=b_0$.

**Check 206**  On the collapsing branch $v_{\rm d}=-\sqrt{b_0/b_{\rm d}-1}$. Thus

$$
\frac R2(1+v_{\rm d}^2\sin^2\chi-\cos^2\chi)
 =\frac{b_0}2\sin^3\chi
 = M\left(\frac{\sin\chi}{\sin\chi_b}\right)^3,\quad
 M=\frac{b_0}2\sin^3\chi_b .
$$

Neither the total nor any marked shell's share depends on the instantaneous scale. At $\chi=\chi_b=\pi/6,\ b_{\rm d}=b_0/8$ one has $R=M$. Along the future null normals $\partial_\tau\pm b_{\rm d}^{-1}\partial_\chi$, the fractional area rates satisfy

$$
R\theta_\pm=2(v_{\rm d}\sin\chi_b\pm\cos\chi_b)=-\sqrt7\pm\sqrt3<0 .
$$

**Deduction / Checks 192, 195, 199, 204, 205, 206**  The dust sphere is trapped with constant mass. In the rebounding solution the tangential stress changes the motion while preserving the same total mass.

## 12  Trapped surfaces of any shape

### For Advanced Placement students

**Deduction / Checks 195, 198, 199, 200, 204**  Every outgoing spherical light flash spreads, but a bent surface might cross many different layers. To test it, assign an increasing time label to the outgoing light fronts. A closed surface has an earliest label. If the surface were trapped, its label would have to bend downward there, which is impossible at a minimum.

### For first-year graduate students

**Definition**  A strictly future trapped surface is a compact smooth spacelike two-surface without boundary whose two future null expansions are everywhere negative. Work in the future development from the initial ball and a spacelike exterior continuation. Set $u_{\rm ret}=T-r_*(r)$ outside, with $dr_*/dr=1/f$.

**Deduction / Checks 193, 195, 196, 198, 199, 200, 204**  Outgoing rays expand since $\Gamma>|U|$ and $(D+E)R=U+\Gamma>0$. The exterior also has $f>0$. Inside follow $dt/dx=A/N$ out to the boundary and assign the exterior label there. Every ray exits in finite central time because $J,\Gamma^{-1}$ are bounded and $N\ge1$. For the pulse use $J=Z+xVB$ and bounded $sV$. Smooth dependence on starting time has a positive derivative, the exponential of the integral of $\partial_t(A/N)$ over the ray. At the edge

$$
u(u_{\rm ret})=1/(\Gamma+U),\qquad n(u_{\rm ret})=-1/(\Gamma+U).
$$

The derivatives from inside agree by continuity along the edge and the outgoing null equation. Thus $k_{\rm out}=-\nabla u_{\rm ret}$ is future outgoing null off the center. Tangential differentiation leaves only a possible Hessian jump proportional to $n^\flat\otimes n^\flat$, with $n^\flat=g(n,\cdot)$. The null equation forces this jump to annihilate $\nabla u_{\rm ret}$. Its normal component is nonzero, so the jump vanishes.

**Deduction / Checks 198, 199, 200**  At an off-center minimum on a candidate surface $S$, $k_{\rm out}$ is normal. Let $\mathcal H$ be the tangent trace of $(\nabla_XY)^\perp$. Strict trapping makes it past timelike because the expansion of a future null normal $\ell$ is $-g(\ell,\mathcal H)$. Tangent vectors differ from their angular projections by multiples of $k_{\rm out}$, which the Hessian annihilates. Tracing the angular derivatives of $r^2d\Omega^2$ with $r=R$ inside gives

$$
0\le\Delta_S u_{\rm ret}=-2k_{\rm out}(r)/r+g(\nabla u_{\rm ret},\mathcal H)<0.
$$

At the center, in a local inertial frame $(t_c,y)$, the label has leading change $b_c(dt_c-|dy|)$ with $b_c>0$, by outgoing transport and regularity. A spacelike tangent has $|dt_c|<|dy|$. The label decreases along it. A minimum is impossible there too.

## 13  Testing a modified quantum evolution

### For Advanced Placement students

**Deduction / Checks 192, 201, 202**  A classical ripple can die away entirely. A quantum oscillator has two observables that cannot both be squeezed to a point. Simply damping both operators would change their commutator. An open quantum evolution can reproduce the means, but it introduces fluctuations.

### For first-year graduate students

**Assumption**  Try a bosonic mode for one layer, with dimensionless quadratures $Q,P$, $[Q,P]=iI$, and $b=(Q+iP)/\sqrt2$. Identify only the means with $Z-1$ and $Z-1+V$, respectively. This canonical choice and its normalization are postulates. The time variable is the local phase $s$.

**Checks 192, 201**  For $X=(Q,P)^{\mathsf T}$ the desired mean drift is

$$
A_q=\begin{pmatrix}-1&1\\0&-1\end{pmatrix},\qquad
 S_s=e^{-s}\begin{pmatrix}1&s\\0&1\end{pmatrix},\qquad
 \Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

It satisfies $S_s\Omega S_s^{\mathsf T}=e^{-2s}\Omega$. Therefore $X\mapsto S_s X$ alone cannot be a unitary Heisenberg evolution of the canonical pair for $s>0$. Unitary conjugation preserves the central commutator.

### Keep the bosonic ladder and modify its dynamics

**Assumption**  Take a Gaussian open evolution with Hamiltonian $P^2/2$ and loss operator $\sqrt2\,b$. Its adjoint generator on an observable $O$ is

$$
\mathcal L^*(O)=i[P^2/2,O]+2b^\dagger O b-b^\dagger b O-O b^\dagger b .
$$

The reduced evolution allows an environment. No microscopic reservoir has been derived from the gravitational system.

**Checks 201, 202**  For symmetrized centered covariance $\Sigma_{ij}=\langle\{\Delta X_i,\Delta X_j\}\rangle/2$, where $\Delta X_i=X_i-\langle X_i\rangle$,

$$
\frac{d\langle X\rangle}{ds}=A_q\langle X\rangle,\qquad
 \frac{d\Sigma}{ds}=A_q\Sigma+\Sigma A_q^{\mathsf T}+I .
$$

The identity term is the diffusion. The adjoint evolution of a product generally differs from the product of the separately evolved operators.

## 14  The cost of damping a quantum mode

### For Advanced Placement students

**Deduction / Checks 201, 202**  The mean can return to equilibrium even while measurements remain spread out. The classical proof needs every layer to stay inside a narrow range. A good equation for the average cannot guarantee that.

### For first-year graduate students

**Checks 201, 202**  Solving the matrix equation gives

$$
\Sigma_*=\frac14\begin{pmatrix}3&1\\1&2\end{pmatrix},\quad
 Y_s=\int_0^s S_u S_u^{\mathsf T}\,du=\Sigma_*-S_s\Sigma_* S_s^{\mathsf T},
 \qquad \Sigma(s)=S_s\Sigma(0)S_s^{\mathsf T}+Y_s .
$$

The stationary determinant is $5/16>1/4$. The noise obeys the composition law $Y_{s+t}=Y_s+S_sY_t S_s^{\mathsf T}$. The Gaussian positivity matrix satisfies

$$
Y_s+\tfrac i2(\Omega-S_s\Omega S_s^{\mathsf T})
 =\int_0^s S_u(I+i\Omega)S_u^{\mathsf T}du\succeq0
$$

because $I+i\Omega$ has eigenvalues zero and two.

![neutral noise](../figures/neutral-noise.png)

**Damping and noise. Checks 201 and 202.** The shrinking area factor is $e^{-2s}$. The added position variance is $(Y_s)_{11}=3/4-e^{-2s}(3+2s+2s^2)/4$. The two dimensionless quantities have different meanings.

**Deduction / Checks 192, 196, 201, 202**  For this normalization a stationary Gaussian has position variance $3/4$. A variable supported on $[-1/16,1/16]$ has variance at most $1/256$. Even the stationary second moment rules out that support. Rescaling a nondegenerate Gaussian changes its width but never gives compact support. A theorem for classical means therefore cannot establish a quantum prohibition of trapping.

**Assumption**  A quantum metric, common constraint algebra and causal local field evolution on overlapping spacetime regions are **NOT COMPUTED**.

## 15  A neutral counterexample to universality

### For Advanced Placement students

**Deduction / Checks 199, 203**  Our material changes which part of the Schwarzschild geometry occurs. If the ordinary black hole interior is retained, a sphere there can still trap light. At the same fraction of the horizon radius, the curvature can be made arbitrarily small by increasing the mass.

### For first-year graduate students

**Definition**  Take the future Schwarzschild interior with mass length $M>0$. In ingoing coordinates $(v,r)$ use

$$
g=-f\,dv^2+2\,dv\,dr+r^2d\Omega^2,\qquad
 f=1-2M/r,\quad
 \ell=\partial_v+(f/2)\partial_r,\quad n_{\rm in}=-\partial_r.
$$

For a radial null normal $w$, define $\theta_w=2w(r)/r$, the fractional rate of change of the area.

**Check 203**  The two normals are future null and $g(\ell,n_{\rm in})=-1$. At $r=M$,

$$
(r\theta_\ell,r\theta_{n_{\rm in}})=(-1,-2),\qquad
 R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta}
 =\left.\frac{48M^2}{r^6}\right|_{r=M}=\frac{48}{M^4}.
$$

Both signs persist under changes of absolute size less than one in each scaled expansion with this choice of normalization.

**Deduction / Checks 199, 200, 203**  Consequently no theory can both retain these spheres with those small errors for arbitrarily large $M$ and exclude every strictly trapped surface. This conditional contradiction does not forbid a theory that changes the permitted states or their evolution before the relevant spheres occur. The neutral construction avoids the region through its matter law. A rule activated only above a high local curvature scale would have to explain how the low-curvature initial evolution changes.

### Limits of the construction

**Deduction / Checks 192, 195, 196, 197, 199, 200, 201, 202, 203, 204**  The exact classical result is future stability in the stated radial norm and exclusion of all shapes of closed strictly future trapped surfaces in that family. The one-mode quantum evolution reproduces a drift and fails the sharp support test. The classical proof applies to arbitrarily large neutral masses in the family.

**Assumption**  General nonlinear stability, a covariant quantum source for the stress law, and unification at all energies remain **NOT COMPUTED**. No literature search was performed. No priority claim is made.
