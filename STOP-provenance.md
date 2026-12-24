# Why the proposed context was withheld

24 December 2026 · Rule B4 · Project stopped

## Why work stopped

Rule B4 requires the project to stop with provenance when the independent reviewer detects a breach of mathematical precision. The reviewer named /root/terminology reported two problems in my draft. I hereby record that I stopped the project. The original manuscript remains unchanged. The proposed context was withheld.

## For Advanced Placement students

I wrote “a quarter of a right angle” for the rotation between the two patterns. I also wrote “unit elements” where I meant “elements of norm one.” The latter phrase states the algebraic norm condition explicitly and avoids confusing those elements with the identity for multiplication.

## Check 41

The first pattern stretches along one axis and contracts along the other. In the second pattern these axes are diagonal. Turning a horizontal axis to the upward diagonal takes half a right angle, or 45 degrees. My introductory explanation gave half the required angle.

## For first-year graduate students

Check 23 compares both matrix commutators below. In the transverse plane let $H_+$ and $H_\times$ denote the two symmetric polarization matrices, and let $J$ generate positive rotations. Write $[A,B]=AB-BA$ for the commutator of matrices $A,B$.

$$
H_+=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad H_\times=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

The checked identities are $[J,H_+]=2H_\times$ and $[J,H_\times]=-2H_+$. Hence a rotation $R(\theta)=\exp(\theta J)$ through angle $\theta$ gives the following consequence by exponentiating this two-dimensional action. The superscript $\mathsf T$ denotes transpose.

$$
R(\theta)H_+R(\theta)^{\mathsf T}=\cos(2\theta)H_++\sin(2\theta)H_\times.
$$

Set $2\theta=\pi/2$, where $\pi$ radians is a half turn. Then $\theta=\pi/4$. Check 41 verifies the finite rotation and principal axes directly. A rotation through $\pi/8$ fails the same matrix test.

## Scope and verification

The independent reviewer compared draft lines 137 and 138 with lines 338 through 342 and 363. The agent creation record and returned finding identify the reviewer. The six integer implementations each recorded 32 component comparisons for check 23 and 22 for check 41. They used one shared arithmetic specification. Wolfram also tested the rotation symbolically.

Calculation commit fe9d232c5c32249ae5e9611ebefdfd209f5c0849. In the project directory activate the local environment with $\texttt{source my-venv/bin/activate}$. Run $\texttt{python stop-check.py}$ with the local Wolfram kernel outside the sandbox. This builds Rust through Cargo and C through CMake and compares Rust, C, C++, Python, Ruby and Wolfram. Run $\texttt{python stop-record.py}$ to check the ledger and compile this record.
