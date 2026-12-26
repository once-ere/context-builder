# Project action provenance

## 01  What the record can establish

**ACTION PROVENANCE   /   SCOPE AND EVIDENCE**

This is a reconstruction of the project through the last research publication and the preparation of its transfer. It records scientific work at the level of a derivation, test, correction, figure, review or publication decision. It also inventories every file change in the recorded main history. The current transfer is a separate administrative operation.

The owner’s checkout is `/Users/nsh/Developer/github/context-builder`. The publication destination is `https://github.com/once-ere/context-builder.git` on `main`.

Research baseline   `d6ca8864418f4a1faab27072bf6e3907332f65ab`. The transfer commit follows this research snapshot. Keep later work if main has advanced.

### For Advanced Placement students

A commit is a saved version of a project. Comparing adjacent versions shows what changed. A research page explains a step. A check tests part of a calculation. Repeating a calculation in several languages can catch errors, while its proof still needs human examination. Read the short history first. Use a page, check or filename to locate a particular action.

### For graduate researchers

H01-H50 name the 50 reachable commits in ancestry order at the baseline. They contain 1,040 path actions, comprising 303 additions, 711 modifications and 26 deletions. B01-B10 are alternative historical snapshots sharing H29 as parent. Their 878 parent-relative changes overlap. They must not be added to the main changes as unique work.

The baseline index covers 27 ledger documents, 9,698 rows, 757 master pages, 673 proposal pages, 666 numbered calculations and 136 registered drawings. Titles, check lists, baseline file modes, Git object identifiers and per-row text fingerprints are retained in the electronic evidence. Repeated content in different editions is indexed separately.

### Disclosure of limits

The available evidence contains no continuous project-wide log of all commands, conversations, drafts or discarded attempts. I cannot certify every transient action or attribute every commit personally to an AI. Git records the author name and email supplied with a commit. Neither field authenticates who did the work. The chronology records project work supported by the version history, archived findings, prior review records and visible activity. It does not reconstruct missing events or private reasoning.

## 02  How to trace an action

**READING KEY   /   DECISIONS AND LOCATORS**

For example, find the derivation of the vacuum-center bound in H50. In the subject index use M737-752 for the proof, especially M751-752. Checks 652-665 include the quadratic expansion, projection estimates, commutators, transport and moment interpolation. M755 states the restriction on moving centers. Run 51958939760 tested the publication.

### Evidence layers

The following narrative explains the action and correction. The history register gives its date, revision and available run. The work index covers every master section and records the corresponding proposal titles. The calculation register identifies all tests by name, check number, count and evidence object. The path register records each change, including removed names. The illustration and input registers identify the drawings and source versions.

P refers to a printed proposal page and M to a master page. A range of checks identifies a line of work. It does not assert that every check tests the whole result. Historical titles report what was investigated. They do not certify assumptions, experiment, priority or generality. NOT COMPUTED marks an unsettled statement.

### Independent reconstruction in a complete clone

```text
cd /Users/nsh/Developer/github/context-builder
source my-venv/bin/activate
python scripts/handoff_history.py --audit
git show --stat d6ca886
git diff-tree --root -r --no-renames d6ca886
git show d6ca886:checks/evidence/claims.json | less
```

The audit regenerates the public baseline using Git, the original ledger and the headings. It checks against `checks/evidence/handoff-history.json`. In records, the position in each document list is the one-based row number when counted from one. Each element gives the page when present, ledger status, check IDs and SHA-256 of the original text in UTF-8. Repeated rows retain their own positions.

Commit is the name of a main revision in the published timeline. An evidence object may instead identify just calculation inputs and output. Local candidates, calculation objects and GitHub run numbers have separate registers. The workflow tests consistency on GitHub. Calculations execute on the owner’s Mac.

## 03  From the manuscript to the loop

**H01-H09   /   SOURCE REVIEW AND FIRST EDITION**

### Established the source set

Preserved the initial license. Added a scoped main publisher and repeated launcher. Retained the original manuscript, identified 1,602 source lines and recorded source fingerprints. The earlier review covered the six-page guide, ten papers totaling 267 pages and the original five-page rules. It used full-page text extraction, optical recognition for scanned material and selected visual equation checks. A character-by-character audit of all scans is unestablished.

### Corrected the framing and symbols

Compared the abstract with the actual constructions. Separated a metric construction from quantization. Made coframe invertibility and local choices explicit. Separated the orientation, split norm, matrix and metric conventions, spinor densities, trace and two polarization coefficients. Restricted triality statements to their demonstrated scope. Removed unsupported observational, statistical and supplementary claims. Classified open claims explicitly. See M1-5 and checks 1-28.

### Constructed and tested the definitions

Built the six implementations and their shared exact instruction stream. Checked both division orders, the complex norm, Clifford products, split zero divisors, bracketing, multiplicative representations, two curvature examples, coframe contractions, variation signs and the null-wave quotient. Drew the division, norm, spin, bracketing and polarization figures. Audited Lord equations 1 through 51 individually and retained open rows. Checks 1-56 include the connection and trace checks 13 and 14.

### Recorded the first interruption

The introduction gave 22.5 degrees where 45 degrees was required for the axes. Replaced an ambiguous label with elements of norm one. Checked the finite rotation and retained the stop decision, test and ledger. After authorization, completed the definitions, diagrams, matching proposal and master editions. Checks 29-56 and the archived first decision distinguish the original error from the revised text.

## 04  Rules, theorems and translations

**H10-H19   /   FRAMEWORK AND TWO FURTHER REVIEWS**

### Reorganized and protected the repository

Separated editions, diagrams, guides, checks, evidence, maintenance scripts and dated archives. Added an inventory and link validation, synchronized the two root agent guides and made the structure mandatory. Installed a pre-push check that preserves existing hooks. Added the owner-approved workflow, candidate tags and required exact-commit GitHub status for main. The early historical stop records preserve the rules in force at those times.

### Investigated the twelve no-go questions

Checked the associative quotient, tangent brackets, weights and the group image obstruction. Matched the hypotheses of the named theorems to the proposed constructions. Recorded which comparisons lacked physical models and which changed a hypothesis. Distinguished evading applicability from refuting a theorem. Checked the inverse conic parameter and lattice chirality example. Checks 57-67 and M13-29.

### Repaired the amplitude statement

Withheld the draft when a complex amplitude was described using an ordinary square. Recorded the stop and the affected proposal and master pages. After authorization, corrected the squared modulus, tested the distinction and integrated the reviewed argument. The amended record retains the initial finding as well as the repair. Checks 64-67.

### Examined the full multiplication group

Treated left and right translations separately from representations of loop multiplication. Tested generated subgroups, Lorentz embeddings, the Poincaré subgroup, a time translation sign reversal and the positive-energy obstruction. Distinguished group identity from Lie algebra zero. Stopping over the conventional word “kills” was an editorial mistake. The owner refined B4. Genuine issues now require a record, correction, repeated checks and independent re-review while other work continues. Checks 68-74.

## 05  Loom and the scope of the examples

**H20-H29   /   GEOMETRY AND MODEL TESTS**

### Constructed the spacetime

Used nonassociativity and an octonion associator to construct Loom. Worked out its three spatial directions, one clock, metric, identifications, curvature, transport and geodesic tests. Distinguished finite spatial periods from unbounded time, local measurements from global transport and a superposition from a single translation. Corrected a bracket and simplified a limit with positive density and gap. Checks 75-88.

### Tested separate mechanisms

Developed the detector, interaction symmetries, scattering, thermal and long-range examples, helicity test, chirality example, string comparison and compactification. Added a switched exchange calculation and a separate constrained oscillator. Required normalized packets with disjoint supports and tested the level-two norms. The auxiliary oscillator space is separate from the four-dimensional geometry. Checks 75-88.

### Asked whether one theory could do everything

Derived the joint positivity obstruction. Built a driven interacting array, traced the detector’s parity and occupation, and separated site exchange from local driving. Clarified which conclusions were algebraic and which were assumed. The record does not supply a physically positive realization evading all twelve tests. Checks 89-95.

### Treated the eleven remaining questions

Excluded case 11, built the coupled grating model and considered a warped defect solution. Replaced a sharp trial phase with a smooth grating. Added an empty reference branch, normalized box modes and the even probe. Checked current continuity, relative phase, spin gap, line fluctuations and timelike spectral bounds. Clarified the polar direction and which symmetry is absent. Kept exact sectors, limits and assumptions distinct in the eleven outcomes. Checks 96-105.

## 06  Early gravity studies and recovery

**H30   /   PRECURSOR WORK AND LOCAL INCIDENTS**

### Investigated scattering and the extra mode

Developed the extra gravitational field, tensor waves, collision amplitudes, rate and a second-energy test. Restored the tensor calculation and source, clarified the contact term, normalization and pole numerator, replaced a trial fit outside the budget, tested both masses and limited the sensitivity claim. Repeated verification. Checks 106-112.

### Recovered local verification

Two local WolframScript probes stalled. The original interruption requests had no confirmed process-exit result. Preserved the timed handoff and the startup diagnostics, tested script mode, then completed the symbolic tests and six-way comparison with the direct installed Wolfram kernel. The cause of the launcher failure remains unknown. M95 records both probes.

### Revised the energy and constraints

Examined unbounded energy, positive-metric coordinates, creation and ordering. Repaired a bracket, an exponential divided difference, a matrix comparison and the heat bound. Restored the missing creation term of the zero-mode shear and tested the seven vacuum contributions. Worked through the constraint repair, admissible initial data and evolution assumptions. Checks 113-134, specifically 119.

### Tested order, transport and collapse

Distinguished endpoint and midpoint sampling, a scaled Jacobian column, symmetric ordering and self-adjointness. Added rotation, packet and filter tests. Investigated collapse and locality, split an oversized input literal, fixed a factor of four and isolated scalar entries from matrix variables. Rechecked momentum signs, turning points, boundary flux and the difference between marginal and trapped spheres. Preserved the earlier distribution as a frozen ZIP. Checks 135-166.

## 07  Eight gravity investigations

**H31   /   HISTORICAL CONTROLS AND REVISIONS**

### 1. Trapping and collapse   /   Checks 167-181

Examined exterior and stellar trapping with a spherical response, distinguished assumptions from center and light-front deductions, repaired the matrix diagonal label and repeated the six implementations.

### 2 and 3. Elastic and neutral matter   /   Checks 182-206

Studied charged collapse and support, corrected the scaling note, added connection and acoustic determinant tests and separated two notions of acceleration. For constant mass studied neutral radial stability. Corrected the clock coefficient, pulse counts and lapse cancellation, distinguished mass from mass length, fixed stale names and restricted the exterior statement to centered spheres.

### 4 and 5. Tensors and correlations   /   Checks 207-234

Checked suffixes of creation words, mixed Ricci terms, the cone estimate and velocity definitions. Distinguished magnitude of a mean from mean speed. Propagated the fixed-mass correlations, clarified normalization, covariance and speed assumptions, isolated the vacuum, tested the energy floor and added a curvature contraction. Repeated the six runs.

### 6 and 7. Cylindrical waves   /   Checks 235-262

Quantized the metric at fixed mass and examined energy-cutoff removal. Added independent budget boundaries, two-species projection, screen, Bessel and trace tests. Clarified angular distance, support, classical norms and commutator order. Replaced a scalar check with an operator projection test.

### 8. Full metric   /   Checks 263-276

Tested metric commutativity, energy and the constraints. Factored a literal that exceeded an input range and corrected the cutoff, overlap, squared norm and curvature descriptions. Specified channel labels, the spacelike region and ground-state assumptions. Retained each study’s own evidence and rendering.

## 08  Publication recovery and positive Lambda

**B01-B10, H30-H32   /   PRESERVED ALTERNATIVES**

### Recovered the publication sequence

Earlier network attempts failed to resolve GitHub. Historical review also records a denied escalation. Preparation continued locally with calculation objects, staged clones, bundle and ZIP exports, preflight runs and a publication launcher. Logs include repeat attempts, overlap rejection and local file-remote tests. A simulated remote result proves only the rehearsal. H30 and H31 record the integrated public versions.

### Distinguished alternative snapshots

Inspected the ten saved bundles separately. Each candidate descends directly from H29. A larger bundle therefore repeats earlier changes. Preserved their own identifiers, the protected publisher and its checks against upstream changes. Compared the collected studies with their source pages and clarified which arguments need static geometry, which need a clock and which require operator norm continuity.

### Corrected the cosmological assumption

The owner rejected using zero cosmological constant as the physical baseline. Retained the original zero-constant work as controls, derived the positive-constant exterior, distinguished both horizons and updated the collapse, charged and neutral analyses. Revised the surface test, reference star and perturbations, expanding waves and laboratory test. Reworked curvature powers, angular order, area factors, normalization, propagation scope and sign labels. Checks 277-292.

### Kept the comparison reproducible

Integrated the eight studies, their provenance, the positive-constant revisions, check tables and figures into the project editions. Preserved the earlier sources. Recorded the controls and their different assumptions explicitly. No later result is licensed to remove the positive constant by reusing an old label.

## 09  Changes to the cylinder model

**H33-H38   /   QUANTIZATION AND ENERGY**

### H33   Quantized at fixed resolution

Specified two polarizations, an open radial end and the nonlinear energy on the expanding cylinder. Distinguished clock and radial conventions. Corrected the argument order of symbolic maximization, increased the ladder buffer and separated a variance check from an ordered product. Tested finite resolution and the open-end limit. Checks 293-316.

### H34   Replaced the measurement rule

Introduced overlapping finite measurement lists and examined the sharp limit. Distinguished an empty first sector from the vacuum, and fixed from vanishing smoothing. Simplified the Gaussian test under positive width, revised the late limit, and added vacuum, matrix-entry and adjacent-sector cases. Checks 317-335.

### H35   Moved to fields

Constructed the field formulation and derived the late entangling phase. Reviewed radial intervals, regularity, gradient placement, unit states and the enlarged pulse estimate. Distinguished direct coupling from higher orders and a finite statement from its limiting interpretation. Checks 336-355.

### H36   Removed the fixed Gaussian reference in this model

Constructed finite-time evolution using half-densities. Check 362 exposed a reflection about the wrong midpoint. Corrected both normalization and product tests. Specified the derivative topology and frame, corrected the figure references, removed a duplicate window label and withdrew a positivity claim for a shifted quadratic cost. Checks 356-375.

### H37   Bounded the energy below

Studied the lower edge and classical limit with a changed response. Expanded the matrix commutator, split an undecided bound into nonnegative terms, tested the exponential identity and evaluated the pulse modulus with its conjugate. Kept a lower bound separate from attainment. Checks 376-391.

### H38   Constructed a bound state with an added interaction

Specified binding, transport cost and the gap. Clarified nested spectral windows, finite kernel regularity, operator domain and endpoint multipliers. Separated the one-endpoint and two-endpoint examples and extended the mixture and limit tests. The extra interaction is an assumption. Checks 392-407.

## 10  From representation to spatial limits

**H39-H44   /   WHAT THE QUANTUM LAW ASSUMES**

### H39   Derived the moving-frame energy

Derived a positive Einstein energy in a moving radial frame. Treated the gapless vacuum under a specified quantization. Reviewed radial spacing, frequency weighting, finite regularity and the zero profile. Added a nonconstant integral and symmetric slot sum. Checked derivatives and endpoints where simplification stalled. Checks 408-426.

### H40   Compared representation and ordering

Investigated what classical gravity selects. Exhibited different representations and orderings, keeping the uniqueness result conditional. Distinguished frozen covariance from dynamics. Separated scalar and matrix uses, checked both phase signs and fixed a helper that assumed two slots in a fourteen-slot test. Checks 427-446.

### H41   Transported the Hilbert spaces

Constructed unitary transport between time-dependent spaces, checked linear covariance and treated the interacting propagator. Corrected a source locator to printed page 127, compared the complete resonant matrix identity and clarified Hessian factors, sampled matrices, phase probes and the inequivalence claims. Checks 447-466.

### H42   Tracked prepared histories

Tested selected regular histories and a counterexample to inferring motion from static tests. Clarified derivatives, mean squared deviation and linked samples. Expanded the real Taylor polynomial, restricted the selection domain, specified graph domains and the odd axis approximants. Recorded that the history preparation restricted the result. Checks 467-490.

### H43   Used only initial data in a slice construction

Built a semiclassical argument using the current spatial slice. Corrected stretch weights, added the common speed test, distinguished linked variations, localized an inherited symbol and replaced a precomputed zero with cancellation of nonzero terms. Checked the current and covariance identities. Checks 491-514.

### H44   Examined fixed nonzero quantum scale

Identified freezing in the earlier spatial limit. Constructed a different interacting limit using positive inclusion. Strengthened annulus and ball tests, treated forced inclusion, checked the phase sum explicitly and corrected conditioning to leave both coordinates free. Separated reading and input coordinates. Checks 515-536.

## 11  Recovery under competing preparations

**H45-H49   /   FIXED CENTERS AND TIME SCALES**

### H45   Introduced one vanishing displacement

Studied semiclassical trajectory recovery under a Hessian condition after one initial random displacement. Split a complex comparison into real and imaginary parts, separated vacuum normalization, added ordering-shift and squeezed-marginal tests and aligned the metric quotient. No later displacement was part of that protocol. Checks 537-558.

### H46   Removed that initial displacement for special data

Constructed a short-time proof for explicit two-polarization waves. Specified amplitude dependence, the independent-strain axis condition, strip exponent and first omitted degree. Aligned signs and added direct centered-moment and ordered-reading tests. The result did not cover arbitrary waves on every regular interval. Checks 559-584.

### H47   Obtained the broader result with a revised law

Used two readings for arbitrary admissible centers on regular intervals. Distinguished a nonzero label from certain occupation. Clarified the lapse, squared norm, heat multiplier, cutoff, heat derivative sign and residual. Added the lowering reference and checked both kernel orders. This result changes the generator. Checks 585-605.

### H48   Returned to the original single-reading law

Proved fixed-mode transport and full vacuum phase recovery. Isolated a sufficient time-integral condition for the general conclusion. Corrected a helper collision and reversed test bracket. Specified support, domains, ordering, residuals and limiting measures. Separated current density from its integral. General unconditional recovery remained open. Checks 606-630.

### H49   Controlled activation and short windows

Split activation from excess, derived conditional gamma bounds and tested the angular shifts. Established high-mode activation control on fixed intervals and moment control on shrinking windows. Split a symbolic inequality into rational tests, clarified the virial slope and rare occupations, and distinguished a varying-center example from a fixed-center disproof. Checks 631-648.

## 12  Derived the vacuum-center bound

**H50   /   EXACT LAW AND LIMITS OF THE RESULT**

### Located the outer tail

Used a weighted number estimate, isolated the unnormalized far component and transferred its reading test. Compared with a finite total-number evolution and controlled the error on compact intervals. The threshold grows as the quantum scale decreases. Checks 649-650. Derived the scalar exponential criterion on M753 using the tilt and square margin tested by check 651.

### Built the vacuum comparison

Completed the scalar momentum square, retained the positive cosmological constant and derived a local nonlinear remainder estimate. Chose separate fluctuation and comparison radii and weighted actual included slots. Proved the projection kernel, product and defect estimates and recovered the measuring energy from its compression. Checks 652-658.

### Propagated and transferred moments

Calculated the plane mass commutator and restored the omitted outcome in both directions. Summed the one-slot errors before taking norms. Differentiated the inclusion cost, justified the number domains, propagated fixed powers and bounded the initial vacuum. Controlled leakage and transferred every fixed polynomial moment to the unchanged dynamics. Checks 659-665.

### Repaired and retested

A symbolic matrix-power test failed on a singular projection. A finite-table rewrite still failed. Replaced it with multiplication from the identity. Adjusted the tilt and scale labels, checked both directions, aligned leakage powers and added a two-point interpolation test. Replayed all six implementations twice with matching evidence. Corrected the mass wording, scope, threshold and references after review. Verified five figures, repeated the gate tests and confirmed publication.

### Recorded the failure to complete the broader proof

Check 666 separates a static rare-vector example from actual dynamics. The general fixed-threshold estimate and exponential shape control remain NOT COMPUTED. I ended the research response with these obligations open despite the instruction to continue. The next owner request directed a transfer and exit. No claim of a general solution accompanies it.

## 13  Prepared the transfer

**AFTER H50   /   ADMINISTRATIVE WORK AND LIMITATIONS**

### Established custody

Entered the designated checkout, read the complete active rules and the PDF guidance, checked initial status, local hooks and validation. Assigned the terminology review. Inspected the Git history, archived stops, claims ledger, inventory, generation code, transfer logs and local evidence repositories. Compared the remote tip and branch protection. The ruleset was active with zero bypass actors.

### Reconstructed the evidence

Read the GitHub workflow history and separated two outside candidates from the main timeline. Inspected all ten historical bundles in a temporary bare store. Compared the original inputs by digest. A first inventory query expected every policy row to have a printed page. I handled absent page fields explicitly. Distinguished check-table rows from other numbered tables by requiring the matching single check ID.

### Verified the baseline

Replayed the six languages using the installed direct kernel and compared output byte for byte. The retained stream records 786,995 integer comparisons per implementation over 666 IDs. Separate Wolfram assertions supplement that common stream. Reconstructed the history export independently from the baseline in the complete checkout. No new physical calculation or time integration was introduced.

### Prepared a controlled handoff

Checked the installed CLI version and help without launching Claude. Consulted Anthropic’s official model configuration and CLI reference. Prepared a research brief, an owner procedure and this action history. Added their Markdown, LaTeX and PDF paths to the inventory, the two text forms to the existing gate, the claims to the shared ledger and the PDF targets to the build. Prepared the private bundle export. Review tightened the restore guard, excluded unapproved inputs, corrected check ranges and clarified the field norm, phase objective and review sequence. Further review separated the criterion from its algebraic test, qualified authorship and added archive, workflow and verification locators.

### Where the record ends

Review assignments and replies are identifiable in the activity record by /root/terminology, /root/master_audit and /root/record_audit. The transfer cannot include its own eventual Git identifier in its committed text. The distribution records the publication commit and tree separately. The final owner receipt reports the actual validation and package test outcomes. No research was sent to Claude as part of this preparation.

## 14  Reproduce the handoff evidence

**OPERATOR NOTES   /   ONE-TIME CAPTURE AND REPLAY**

H50 is the research baseline. A full clone suffices for --audit. Run both blocks below on the configured owner Mac with all private inputs. The shallow GitHub checkout verifies the saved snapshot digest, generated editions and claims ledger. It does not download alternative histories or inspect private inputs.

```text
cd /Users/nsh/Developer/github/context-builder
source my-venv/bin/activate
make check
python scripts/handoff_history.py --audit
python scripts/handoff_package.py
DIRECT_WOLFRAM_KERNEL=1 timeout 300 make verify
git diff --exit-code -- checks/evidence/run.txt
```

For a reviewed transfer revision, use the generator, independent reviews and the normal build. The owner’s private export is a separate step after synchronized publication. The packaging command refuses an existing archive. Do not overwrite an earlier receipt. The package requires this Mac’s private sources and historical bundles.

```text
python scripts/documents.py --write
python scripts/documents.py --gate
timeout 340 make build
make check
bash scripts/Publish-and-Verify.command --preflight
```

For owner-authorized publication use `make publish`. Confirm the remote commit and the HARD RULES result. After synchronization use `python scripts/handoff_package.py --pack`. Keep the resulting ZIP private. The project license and rights in the owner’s separate sources are distinct.

The one-time capture used an isolated old.git containing the main reference from each known bundle under a separate local tag. The actions.tsv export retained the run ID, head revision, start time, conclusion and attempt from the paginated hard-rules.yml runs endpoint. The script’s capture operation requires an absent snapshot. Normal verification uses --audit and never refreshes the dated observations.

[Workflow runs for this repository](https://github.com/once-ere/context-builder/actions/workflows/hard-rules.yml)

[Anthropic model configuration consulted for the owner procedure](https://code.claude.com/docs/en/model-config)

[Anthropic command-line options](https://code.claude.com/docs/en/cli-reference)

## 15  Published history  H01 to H08

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

H01   2026-12-24 06:15:52-08:00   /   1 paths   /   Run -

Initial commit  `749c54996a76d730d0c870f8b64dc6f607e5bc6b`

H02   2026-12-24 07:08:49-08:00   /   2 paths   /   Run -

Add scoped non-forcing main publisher and periodic launcher  `f7e88cc6d9d1343edc0b856bb7e995ca1cc5a9a8`

H03   2026-12-24 07:13:04-08:00   /   12 paths   /   Run -

Verify the algebra, coframe and tensor wave conventions with six integer implementations  `f0564117372ecdba6fddbab7315d70f5289c5c8f`

H04   2026-12-24 07:15:03-08:00   /   3 paths   /   Run -

Check multiplicative representations, both curvature examples, and the null wave quotient  `4e17874cfe5a34e8a150b4dfcb1ee4fce5eb3aae`

H05   2026-12-24 07:24:45-08:00   /   2 paths   /   Run -

Record the finite rotation test for the rule B4 stop finding  `fe9d232c5c32249ae5e9611ebefdfd209f5c0849`

H06   2026-12-24 07:25:22-08:00   /   5 paths   /   Run -

Publish audited rule B4 stop provenance and claim ledger  `e108abf97cf753f0707e73cfb4bb0aa93faa2d20`

H07   2026-12-24 07:34:02-08:00   /   6 paths   /   Run -

Verify both loop divisions, the complex norm, spinor action, and polarization rotation  `24ba5f63599fab233b4a68f4155c0f55aa369f96`

H08   2026-12-24 07:40:06-08:00   /   3 paths   /   Run -

Test coframe contractions, the reduced equation sign and both finite divisions  `d59c1685d4d2024bd09bca3b9ac7e1a443835d5e`

## 16  Published history  H09 to H16

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

H09   2026-12-24 07:48:23-08:00   /   15 paths   /   Run -

Publish verified loop definitions, diagrams and master provenance  `7f9f3e4e07504f7d03da28f30711e77e148bcfbe`

H10   2026-12-24 07:56:06-08:00   /   61 paths   /   Run -

Organize research, archived records, checks and tools behind a verified repository guide  `bc13e790fa4e8901eab82c8331201ab5f5c9b0ab`

H11   2026-12-24 08:08:39-08:00   /   29 paths   /   Run -

Make the repository framework mandatory for OpenAI and Anthropic agents and validate pushes  `f2db3b1bed69d8c7f349f7b36bae4c256e830d49`

H12   2026-12-24 08:16:21-08:00   /   5 paths   /   Run -

Verify the associative quotient, tangent brackets and rotation weights in six languages  `16e4f81ebbc9d166a93c26018a3abcf466701a52`

H13   2026-12-24 08:19:43-08:00   /   19 paths   /   Run -

Require GitHub validation of the exact commit before main, including fresh checkouts  `65e20bc816d1d43dc92dfb7dbd77c3231a847fde`

H14   2026-12-24 08:32:22-08:00   /   7 paths   /   Run 51625550097

Record the independent B4 stop finding on the squared modulus and withhold the draft  `42c3c6434b3e040a5487b0318a71e196d469901a`

H15   2026-12-24 08:35:46-08:00   /   5 paths   /   Run 51626117986

Verify squared moduli, the inverse conic parametrization and a lattice chirality example  `15739fe61ec2728763d2e0a367a1d7f46bc7fce0`

H16   2026-12-24 08:41:10-08:00   /   12 paths   /   Run 51626992815

Prove the group image obstruction, assess twelve no-go results and correct the squared modulus with provenance  `a66ccf0f68ba629fe8f3589934f479587db315a5`

## 17  Published history  H17 to H24

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

H17   2026-12-24 08:55:45-08:00   /   5 paths   /   Run 51629326318

Verify the multiplication group, Lorentz embeddings and the time translation sign reversal  `880d474e6dbd42aecfddab49c5aeae2b417caa89`

H18   2026-12-24 09:02:17-08:00   /   7 paths   /   Run 51630363456

Record the B4 stop on the group and Lie algebra terminology and withhold research drafts  `42c147b2e70cae738d98e001f07f6a5621956961`

H19   2026-12-24 09:41:12-08:00   /   19 paths   /   Run 51636587468

Refine B4 and prove the multiplication group and positive energy obstructions with provenance  `9685ec54754c8ad8971fef569ac4e4654eeb8fe6`

H20   2026-12-24 09:45:45-08:00   /   6 paths   /   Run 51637295647

Verify the octonion construction, curvature, transport and auxiliary models for the twelve comparisons  `78b9bf2ab301d5d055bd1789a7c4f56b3850b74b`

H21   2026-12-24 09:53:05-08:00   /   19 paths   /   Run 51638426771

Construct Loom spacetime and distinguish twelve no-go tests with proofs, diagrams and provenance  `7e9c7fa5263b79e06449bcfc230583d1e6ec6313`

H22   2026-12-24 09:54:08-08:00   /   5 paths   /   Run 51638585829

Check exact graded exchange scattering and level two constrained oscillator norms  `237f59fdd8aa26132c1af435bc070f6c552dddc3`

H23   2026-12-24 09:57:06-08:00   /   15 paths   /   Run 51639036739

Extend Loom with exact exchange scattering and a constrained oscillator example beyond the dimension bound  `91f424f2e7ff417fa7de05dce6991eea14eaf3ae`

H24   2026-12-24 10:18:48-08:00   /   5 paths   /   Run 51642439118

Verify the physical positivity obstruction and one curvature driven Loom detector array  `9125e8d65d6815e3de4ffae6f30e938918c31840`

## 18  Published history  H25 to H32

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

H25   2026-12-24 10:25:31-08:00   /   16 paths   /   Run 51643486715

Prove the joint positivity obstruction and test one interacting Loom array against all twelve criteria  `37ebd8e5ae183c0e29479f9520182396fa5a7db5`

H26   2026-12-24 10:39:07-08:00   /   6 paths   /   Run 51645574475

Verify one coupled Loom probe model for the eleven remaining tests and a warped defect solution  `2cc9c1e07d6198dde8231f1fe8aaa76e745dfea9`

H27   2026-12-24 10:47:53-08:00   /   4 paths   /   Run 51646901591

Test coherent relative-phase readout, current continuity, spin gap and line fluctuations  `d48d66172bbf75820b4f5025cd85416776e919b9`

H28   2026-12-24 10:50:33-08:00   /   4 paths   /   Run 51647301783

Verify the timelike spectral bound and clarify nonzero momentum and polar directions  `4a732facdc5c5d1ca1e042735cbffffc63f28afa`

H29   2026-12-24 10:53:32-08:00   /   17 paths   /   Run 51647746191

Construct the coupled Loom grating model and document the scope and proofs of eleven outcomes  `13b21adc6dde3755f1aad54c1ae72cc4dfbd967c`

H30   2026-12-24 16:31:50-08:00   /   51 paths   /   Run 51694549192

Publish the gravity studies and full project snapshot  `e079250046564ba083f3300fd61493174c37ee1c`

H31   2026-12-25 07:03:14-08:00   /   104 paths   /   Run 51804005643

Publish eight gravity and collapse studies, their verification records and safer main publication  `292e4598e551fdb31ca0b813d7938055f88056cb`

H32   2026-12-25 07:49:01-08:00   /   32 paths   /   Run 51809728295

Rework eight gravity studies with positive Lambda and integrate proofs, controls and verification  `10e3aa617f804d963569148c9132862b11533d5d`

## 19  Published history  H33 to H40

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

H33   2026-12-25 08:18:25-08:00   /   30 paths   /   Run 51813364297

Quantize the nonlinear two-polarization expanding cylinder at fixed resolution and test the open-end limit  `5ef1469d922dde65c35134c686fd39c53c005232`

H34   2026-12-25 08:47:33-08:00   /   29 paths   /   Run 51816965017

Prove a nontrivial sharp limit for an overlapping measurement on the expanding positive-Lambda cylinder  `856a47044dbf56646fe417bd46665ff6e0e02aef`

H35   2026-12-25 09:11:35-08:00   /   29 paths   /   Run 51819900714

Quantize the expanding cylinder directly on fields and prove the late entangling phase  `578c779f7ea03d9c6775ed5104ca1cf6bcbf070c`

H36   2026-12-25 12:19:59-08:00   /   30 paths   /   Run 51842604585

Construct finite-time cylinder evolution on half-densities without a Gaussian reference or added energy form  `2b29ea7ec72a4a2faa8d9487550ba165ed9b689d`

H37   2026-12-25 12:44:31-08:00   /   30 paths   /   Run 51845480928

Bound the expanding cylinder Hamiltonian below and prove the spectral and classical limits  `83120958328cf6a3a81878cd772b3fa7b7ea0c00`

H38   2026-12-25 13:38:20-08:00   /   30 paths   /   Run 51851772716

Bind an entangled ground state on the expanding cylinder and prove the gap and transport cost  `b3f076928a2a36453fcbe488a1a2c4e84f99ba52`

H39   2026-12-25 14:12:27-08:00   /   29 paths   /   Run 51855695381

Derive positive Einstein energy in a moving cylinder frame and prove a gapless vacuum for a specified quantization  `52393ddef2ad85d6678d7f490659d66f6fc8b9f4`

H40   2026-12-25 14:51:22-08:00   /   29 paths   /   Run 51860114780

Prove conditional quantum selection and exhibit inequivalent cylinder representations and distinct energy orderings  `88718ea19176f85a0e7f2ae3b54f3b5d33f7c2e5`

## 20  Published history  H41 to H48

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

H41   2026-12-25 15:28:03-08:00   /   29 paths   /   Run 51864260672

Transport cylinder Hilbert spaces with exact linear covariance and a positive interacting propagator  `4b25cb478cc5a4af861a14468fa94e395909215b`

H42   2026-12-25 16:41:49-08:00   /   30 paths   /   Run 51872411569

Prove prepared quantum tracking of regular cylinder histories and disprove unconditional convergence from static tests  `180b2e88911112515340a32faef1adcedf90c9b1`

H43   2026-12-25 17:12:14-08:00   /   30 paths   /   Run 51875807082

Prove semiclassical convergence from initial data using the instantaneous nonlinear Einstein energy on the expanding cylinder  `987f9792e84af73d167c11aaf84016ed8eae3938`

H44   2026-12-25 17:52:48-08:00   /   30 paths   /   Run 51880203265

Prove fixed Planck scale collapse and construct a strongly convergent interacting spatial limit without histories  `07b8ab475bc4a5fd55af7b762459f27e087dd603`

H45   2026-12-25 18:43:23-08:00   /   30 paths   /   Run 51885660094

Prove semiclassical trajectory recovery for the full positive-inclusion dynamics with one vanishing initial displacement  `74807e22c7bbb78aa4e60bd4f5164d9297c517e3`

H46   2026-12-25 19:39:34-08:00   /   30 paths   /   Run 51891663386

Prove short-time nonlinear Einstein recovery from a single undisplaced coherent vector for explicit two-polarization data  `6095fa912da7c90214b692766d52016d12b557a1`

H47   2026-12-25 20:29:13-08:00   /   30 paths   /   Run 51896863784

Prove recovery on every regular interval for any admissible coherent center with a revised full cylinder quantization  `fcf58c4e453817e562370bdf0f803462c738b707`

H48   2026-12-25 21:34:24-08:00   /   31 paths   /   Run 51903658571

Prove finite-mode transport and vacuum recovery for the unchanged law and isolate the conditional extension  `ee5bd7ebac233cd9433e184c29ca03504cb2f807`

## 21  Published history  H49 to H50

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

H49   2026-12-26 03:30:02-08:00   /   31 paths   /   Run 51941362483

Bound high-mode activation on fixed intervals and prove short-time moment control for the unchanged law  `8ac087f0eb850ceb04a80603a6f6e163965326cb`

H50   2026-12-26 06:08:25-08:00   /   31 paths   /   Run 51958939760

Prove vacuum excess moment decay and uniform far-tail bounds for the original cylinder Hamiltonian  `d6ca8864418f4a1faab27072bf6e3907332f65ab`

## 22  Earlier gravity snapshots  B01 to B08

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

B01   2026-12-24 16:03:33-08:00   /   49 paths   /   Run -

Document five gravity studies, local observables and trapping in collapse  `e884a5677b0b9fab0882b5c881e27f86930be36e`

B02   2026-12-24 16:26:06-08:00   /   51 paths   /   Run -

Publish the gravity studies and full project snapshot  `6524f06d6ffaa99be4672e93b898ca1eda96ea75`

B03   2026-12-24 16:52:20-08:00   /   61 paths   /   Run -

Test Schwarzschild and stellar trapping with one spherical energy response  `32ce3af6e6703835dc364e5cd0189199b12dec9f`

B04   2026-12-24 17:15:37-08:00   /   72 paths   /   Run -

Test elastic support and charged collapse at unbounded mass and repair repeat publication  `27990ad606e3ac8d62156afcc2dac0298eaa4244`

B05   2026-12-24 17:48:09-08:00   /   82 paths   /   Run -

Keep total mass constant and prove nonlinear radial stability for neutral matter  `c6bbb54d4451a5237113428125209c98e2542305`

B06   2026-12-24 18:12:47-08:00   /   92 paths   /   Run -

Test a fixed-mass tensor response and bounded quantum creation operators  `8dafd872ef403fc42ed9cd4fb035ddeffdc9dd67`

B07   2026-12-24 18:36:46-08:00   /   102 paths   /   Run -

Carry quantum correlations through fixed-mass gravity and prove weighted wave stability  `0ebe9413ec8f879de92b373a82b02bc84d3fd9e7`

B08   2026-12-24 19:00:34-08:00   /   112 paths   /   Run -

Quantize a cylindrical gravitational metric at fixed mass and test stability and locality  `8ea76f0527054043cda7c06fa3167e32dbd6c886`

## 23  Earlier gravity snapshots  B09 to B10

**HISTORY   /   COMMIT RECORDS**

H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.

B09   2026-12-24 19:21:48-08:00   /   123 paths   /   Run -

Remove the wave energy cutoff at fixed mass and test gravitational locality and stability  `81fa47d4f9b2afe88fff0c2e1a3ec9c4b1b13b71`

B10   2026-12-24 19:41:46-08:00   /   134 paths   /   Run -

Test full metric commutativity, energy and Einstein constraints at constant ADM mass  `5609c78bb34309e9e86aa416c030d95b4fb0c21a`

## 24  Validation runs  51623726067

**GITHUB   /   HARD RULES**

The workflow tests a proposed Git object. A successful test by itself does not establish publication. Outside means the tested object is outside the fifty-commit main history. All times below are UTC.

| Run | Start in UTC | Commit | History | Result |
|---|---|---|---|---|
| 51623726067 | 2026-12-24 16:21:24 | 070c37242464 | Outside | success |
| 51623886966 | 2026-12-24 16:22:22 | b012be51dd97 | Outside | failure |
| 51625550097 | 2026-12-24 16:32:25 | 42c3c6434b3e | H14 | success |
| 51626117986 | 2026-12-24 16:35:50 | 15739fe61ec2 | H15 | success |
| 51626992815 | 2026-12-24 16:41:15 | a66ccf0f68ba | H16 | success |
| 51629326318 | 2026-12-24 16:55:49 | 880d474e6dbd | H17 | success |
| 51630363456 | 2026-12-24 17:02:22 | 42c147b2e70c | H18 | success |
| 51636587468 | 2026-12-24 17:41:17 | 9685ec54754c | H19 | success |
| 51637295647 | 2026-12-24 17:45:49 | 78b9bf2ab301 | H20 | success |
| 51638426771 | 2026-12-24 17:53:10 | 7e9c7fa5263b | H21 | success |
| 51638585829 | 2026-12-24 17:54:11 | 237f59fdd8aa | H22 | success |
| 51639036739 | 2026-12-24 17:57:10 | 91f424f2e7ff | H23 | success |
| 51642439118 | 2026-12-24 18:18:52 | 9125e8d65d68 | H24 | success |
| 51643486715 | 2026-12-24 18:25:36 | 37ebd8e5ae18 | H25 | success |
| 51645574475 | 2026-12-24 18:39:11 | 2cc9c1e07d61 | H26 | success |
| 51646901591 | 2026-12-24 18:47:57 | d48d66172bbf | H27 | success |
| 51647301783 | 2026-12-24 18:50:37 | 4a732facdc5c | H28 | success |
| 51647746191 | 2026-12-24 18:53:37 | 13b21adc6dde | H29 | success |
| 51694549192 | 2026-12-25 00:31:56 | e07925004656 | H30 | success |
| 51804005643 | 2026-12-25 15:03:19 | 292e4598e551 | H31 | success |
| 51809728295 | 2026-12-25 15:49:07 | 10e3aa617f80 | H32 | success |
| 51813364297 | 2026-12-25 16:18:31 | 5ef1469d922d | H33 | success |

## 25  Validation runs  51816965017

**GITHUB   /   HARD RULES**

The workflow tests a proposed Git object. A successful test by itself does not establish publication. Outside means the tested object is outside the fifty-commit main history. All times below are UTC.

| Run | Start in UTC | Commit | History | Result |
|---|---|---|---|---|
| 51816965017 | 2026-12-25 16:47:39 | 856a47044dbf | H34 | success |
| 51819900714 | 2026-12-25 17:11:41 | 578c779f7ea0 | H35 | success |
| 51842604585 | 2026-12-25 20:20:06 | 2b29ea7ec72a | H36 | success |
| 51845480928 | 2026-12-25 20:44:36 | 83120958328c | H37 | success |
| 51851772716 | 2026-12-25 21:38:25 | b3f076928a2a | H38 | success |
| 51855695381 | 2026-12-25 22:12:33 | 52393ddef2ad | H39 | success |
| 51860114780 | 2026-12-25 22:51:28 | 88718ea19176 | H40 | success |
| 51864260672 | 2026-12-25 23:28:09 | 4b25cb478cc5 | H41 | success |
| 51872411569 | 2026-12-26 00:41:55 | 180b2e889111 | H42 | success |
| 51875807082 | 2026-12-26 01:12:20 | 987f9792e84a | H43 | success |
| 51880203265 | 2026-12-26 01:52:55 | 07b8ab475bc4 | H44 | success |
| 51885660094 | 2026-12-26 02:43:30 | 74807e22c7bb | H45 | success |
| 51891663386 | 2026-12-26 03:39:40 | 6095fa912da7 | H46 | success |
| 51896863784 | 2026-12-26 04:29:19 | fcf58c4e4538 | H47 | success |
| 51903658571 | 2026-12-26 05:34:31 | ee5bd7ebac23 | H48 | success |
| 51941362483 | 2026-12-26 11:30:08 | 8ac087f0eb85 | H49 | success |
| 51958939760 | 2026-12-26 14:08:31 | d6ca8864418f | H50 | success |

## 26  Work by topic   M1 to M24

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 1 | 70 | Corrections after independent review | 17 | 0 |
| 2 | 71 | Corrections to the research argument | 18 | 0 |
| 3 | 72 | Corrections to the physical interpretation | 15 | 0 |
| 4 | 73 | Source conventions for products and spinors | 2 | 0 |
| 5 | 74 | Source conventions for gravitation | 4 | 0 |
| 6 | 1 | What the construction establishes | 43 | 0 |
| 7 | 2 | What makes a product a loop? | 2 | 1 |
| 8 | 3 | Defining the Lorentz super-loop | 3 | 0 |
| 9 | 4 | What the norm constraint selects | 3 | 1 |
| 10 | 5 | Why the parentheses matter | 5 | 1 |
| 11 | 6 | Where the Lorentz action enters | 5 | 1 |
| 12 | 7 | The extra spinor directions | 10 | 0 |
| 13 | 8 | Which no-go theorems are avoided? | 9 | 0 |
| 14 | 9 | Why every group image is trivial | 5 | 0 |
| 15 | 10 | From seven curves to the full loop | 7 | 0 |
| 16 | 11 | Coleman and Mandula | 10 | 0 |
| 17 | 12 | The group generated by translations | 5 | 0 |
| 18 | 13 | What either side generates | 4 | 0 |
| 19 | 14 | Which Lorentz action is meant? | 7 | 0 |
| 20 | 15 | A Poincaré subgroup does exist | 3 | 0 |
| 21 | 16 | Why positive energy blocks an extension | 4 | 1 |
| 22 | 17 | The obstruction inside a larger group | 3 | 0 |
| 23 | 18 | Haag, Łopuszański and Sohnius | 6 | 0 |
| 24 | 19 | Weinberg and Witten | 8 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 27  Work by topic   M25 to M48

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 25 | 20 | Three results on continuous symmetry | 4 | 0 |
| 26 | 21 | Fields, time evolution and localization | 4 | 0 |
| 27 | 22 | Lattice fermions and string states | 5 | 0 |
| 28 | 23 | Maldacena and Núñez | 7 | 0 |
| 29 | 24 | What would count as an exception? | 7 | 0 |
| 30 | 25 | Loom spacetime | 5 | 0 |
| 31 | 26 | A square that moves a point by half a turn | 3 | 1 |
| 32 | 27 | What a local observer can measure | 3 | 1 |
| 33 | 28 | Can a clock or light ray run off the edge? | 3 | 0 |
| 34 | 29 | A detector that stays dark, then fires | 3 | 1 |
| 35 | 30 | Which symmetries survive the interaction? | 3 | 0 |
| 36 | 31 | An exact scattering operator on Loom | 3 | 1 |
| 37 | 32 | What ordering one circle can teach | 2 | 0 |
| 38 | 33 | A long-range correlation at finite temperature | 2 | 1 |
| 39 | 34 | A charged helicity-two comparison | 2 | 0 |
| 40 | 35 | A single crossing and a positivity test | 6 | 1 |
| 41 | 36 | Crossing the string dimension bound | 2 | 1 |
| 42 | 37 | A warped compactification using the slice | 3 | 1 |
| 43 | 38 | Twelve tests of the Loom proposal | 17 | 0 |
| 44 | 39 | Can one theory pass all twelve tests? | 4 | 1 |
| 45 | 40 | One theory on Loom | 8 | 1 |
| 46 | 41 | A nonnegative Hamiltonian with a clock | 5 | 0 |
| 47 | 42 | One preparation, two observable effects | 4 | 1 |
| 48 | 43 | Symmetry, localization and stability | 7 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 28  Work by topic   M49 to M72

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 49 | 44 | One model against the twelve results | 12 | 0 |
| 50 | 45 | One coupled model for the other eleven | 12 | 1 |
| 51 | 46 | Where the extra dimensions live | 3 | 0 |
| 52 | 47 | A compactification with positive kinetic terms | 3 | 1 |
| 53 | 48 | One space of states and one Hamiltonian | 5 | 0 |
| 54 | 49 | The coupling that joins the sectors | 6 | 0 |
| 55 | 50 | Interacting fields and sharp position | 4 | 0 |
| 56 | 51 | A scattering detector with an exact delay | 4 | 1 |
| 57 | 52 | A continuous mixed scattering symmetry | 5 | 0 |
| 58 | 53 | A charged massless helicity-two state | 5 | 0 |
| 59 | 54 | A broken continuous symmetry in one dimension | 5 | 0 |
| 60 | 55 | Magnetization in the same stationary sector | 3 | 1 |
| 61 | 56 | Thermal coherence on the circle | 4 | 0 |
| 62 | 57 | One chirality in an exact charge sector | 5 | 0 |
| 63 | 58 | Eleven outcomes and their precise scope | 16 | 0 |
| 64 | 59 | Two different completeness identities | 5 | 0 |
| 65 | 60 | The six auxiliary directions | 3 | 0 |
| 66 | 61 | Local changes of spinor basis | 2 | 0 |
| 67 | 62 | From a connection to a metric | 6 | 0 |
| 68 | 63 | The second array and the matter fields | 8 | 0 |
| 69 | 64 | Which action is being varied? | 7 | 0 |
| 70 | 65 | Vacuum equations and curvature signs | 11 | 0 |
| 71 | 66 | The classical spinor test | 3 | 0 |
| 72 | 67 | Counting the two tensor waves | 5 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 29  Work by topic   M73 to M96

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 73 | 68 | Handedness and the mass question | 7 | 0 |
| 74 | 69 | A rotation through half a right angle | 3 | 1 |
| 75 | 75 | Lord, Section 4, equations 1 through 25 | 2 | 0 |
| 76 | 76 | Lord, Section 4, equations 26 through 51 | 2 | 0 |
| 77 | 77 | Calculation record, checks 1 through 28 | 28 | 0 |
| 78 | 78 | Calculation record, checks 29 through 56 | 28 | 0 |
| 79 | 79 | Calculation record, checks 57 through 67 | 11 | 0 |
| 80 | 80 | Which group can act on particles? | 7 | 0 |
| 81 | 81 | Loom construction and calculation record | 14 | 0 |
| 82 | 82 | Joint theory and verification record | 10 | 0 |
| 83 | 83 | The eleven-case construction record | 10 | 0 |
| 84 | 84 | Reproducing checks 1 to 105 | 0 | 0 |
| 85 | - | Can a collision reveal an extra gravity mode? | 6 | 1 |
| 86 | - | Change the gravitational action | 1 | 0 |
| 87 | - | Make the additional field explicit | 1 | 0 |
| 88 | - | What is second quantized? | 1 | 0 |
| 89 | - | Two tensor polarizations and a virtual exchange | 2 | 0 |
| 90 | - | One collision, two quantum amplitudes | 3 | 0 |
| 91 | - | From an amplitude to a measurable rate | 3 | 0 |
| 92 | - | A test that can fail at a second energy | 3 | 1 |
| 93 | - | Provenance and limits of the conclusion | 7 | 0 |
| 94 | - | How to reproduce the checks | 7 | 0 |
| 95 | - | Local Wolfram startup and recovery | 0 | 0 |
| 96 | - | A model with no maximum energy | 10 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 30  Work by topic   M97 to M120

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 97 | - | The Einstein dynamics to be matched | 0 | 0 |
| 98 | - | Quantum variables for a positive metric | 1 | 0 |
| 99 | - | One Hamiltonian at every energy | 0 | 0 |
| 100 | - | Second quantization and ordering | 0 | 0 |
| 101 | - | Why evolution exists for all energies | 3 | 0 |
| 102 | - | Does matter really couple to gravity? | 3 | 0 |
| 103 | - | From quantum states to classical motion | 3 | 0 |
| 104 | - | Finding the instability | 2 | 0 |
| 105 | - | Repairing the nonzero modes | 4 | 1 |
| 106 | - | The classical comparison with Einstein gravity | 4 | 0 |
| 107 | - | A flat geometry that fails the constraint test | 4 | 1 |
| 108 | - | An exact bound at arbitrarily high energy | 3 | 1 |
| 109 | 1 | What the construction establishes | 10 | 0 |
| 110 | - | Provenance and notation | 0 | 0 |
| 111 | 140 | Reproducing the calculations | 10 | 0 |
| 112 | - | Preserving the Einstein constraints | 12 | 0 |
| 113 | - | The four equations we must keep | 0 | 0 |
| 114 | - | Classical propagation without an energy expansion | 1 | 0 |
| 115 | - | Retesting a stretched coordinate on flat space | 2 | 1 |
| 116 | - | Solve first, then quantize | 2 | 0 |
| 117 | - | Three momentum equations and their zero modes | 2 | 0 |
| 118 | - | The remaining scalar equation | 3 | 0 |
| 119 | - | An exact wave and two ways to break it | 2 | 1 |
| 120 | - | Where the quantum rules change | 4 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 31  Work by topic   M121 to M144

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 121 | - | Two oscillator families and one joint readout | 1 | 0 |
| 122 | - | An interacting generator with no upper bound | 5 | 0 |
| 123 | - | Why time evolution stays unitary | 2 | 0 |
| 124 | - | The quantum preservation theorem | 7 | 0 |
| 125 | - | A test with ordinary canonical quantization | 1 | 0 |
| 126 | - | Interaction and an observable distinction | 5 | 1 |
| 127 | - | Scope, assumptions and provenance | 11 | 0 |
| 128 | - | Reproducing the checks | 12 | 0 |
| 129 | - | Can the order of creation affect gravity? | 16 | 0 |
| 130 | - | A different creation operator | 4 | 0 |
| 131 | - | Removal, energy and the change in statistics | 3 | 0 |
| 132 | - | A same-energy experiment with two orders | 5 | 1 |
| 133 | - | The metric, momentum and four constraints | 1 | 0 |
| 134 | - | The complete evolution test | 0 | 0 |
| 135 | - | Why valid snapshots can give the wrong motion | 4 | 0 |
| 136 | - | An exact repair for the expanding cell | 3 | 1 |
| 137 | - | Three quantum fields on a wave front | 5 | 0 |
| 138 | - | An exact spacetime with a quantum source | 5 | 0 |
| 139 | - | How to multiply a velocity by a field | 4 | 0 |
| 140 | - | Reconstruction from the moving metric | 4 | 0 |
| 141 | - | All four constraints at every time | 4 | 0 |
| 142 | - | The six momentum equations | 4 | 0 |
| 143 | - | A deliberate error in the gravitational source | 4 | 1 |
| 144 | - | A curvature measurement that distinguishes order | 5 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 32  Work by topic   M145 to M168

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 145 | - | A continuum of positive energies | 7 | 0 |
| 146 | - | Reversing two continuous wave packets | 3 | 0 |
| 147 | - | What carries over to general initial data? | 3 | 0 |
| 148 | - | A positive clock for complete histories | 4 | 0 |
| 149 | - | What the proposal changes and what it costs | 17 | 0 |
| 150 | - | Verification record | 18 | 0 |
| 151 | - | Provenance, notation and reproduction | 0 | 0 |
| 152 | - | Can collapse avoid trapping? | 13 | 0 |
| 153 | - | Local field pairs instead of ordered lists | 1 | 0 |
| 154 | - | What changes in second quantization? | 3 | 1 |
| 155 | - | A finite source from two quantum states | 2 | 0 |
| 156 | - | Closing the evolution on initial data | 3 | 0 |
| 157 | - | The metric and all four constraints | 2 | 0 |
| 158 | - | The dust solution forces trapping | 3 | 0 |
| 159 | - | Changing the source before the crossing | 4 | 0 |
| 160 | - | A bounce can come too late | 5 | 0 |
| 161 | - | An explicit family at any length scale | 5 | 1 |
| 162 | - | Joining the star to its exterior | 4 | 0 |
| 163 | - | The cost of the exterior stress | 4 | 0 |
| 164 | - | Testing a surface of any shape | 4 | 0 |
| 165 | - | A global outgoing light label | 5 | 0 |
| 166 | - | What is established and what is assumed | 10 | 1 |
| 167 | - | Verification record | 14 | 0 |
| 168 | - | Provenance and reproduction | 0 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 33  Work by topic   M169 to M192

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 169 | 105 | Can both geometries avoid trapping? | 13 | 0 |
| 170 | 106 | Schwarzschild in a chart across the horizon | 2 | 0 |
| 171 | 107 | The Oppenheimer–Snyder crossing | 1 | 0 |
| 172 | 108 | A different rule for counting energy | 3 | 0 |
| 173 | 109 | Pressure follows from the cell spectrum | 2 | 1 |
| 174 | 110 | One law for two spherical sources | 4 | 0 |
| 175 | 111 | A regular alternative to Schwarzschild | 4 | 0 |
| 176 | 112 | A collapsing star with the same exterior | 5 | 0 |
| 177 | 113 | The join carries no thin shell | 4 | 0 |
| 178 | 114 | One bounce is early and one is late | 6 | 1 |
| 179 | 115 | Why checking round spheres is insufficient | 6 | 0 |
| 180 | 116 | A proof for a surface of any shape | 3 | 0 |
| 181 | 117 | The scale problem for massive objects | 6 | 1 |
| 182 | 118 | A stability test the proposal fails | 11 | 0 |
| 183 | 119 | Origins and limits of the calculation | 15 | 0 |
| 184 | 120 | Provenance of the two trapping tests | 7 | 0 |
| 185 | 121 | Derivation and evidence boundaries | 12 | 0 |
| 186 | 122 | Calculation register | 15 | 0 |
| 187 | 123 | Reproduction and source history | 0 | 0 |
| 188 | 124 | Two tests for a collapsing star | 9 | 0 |
| 189 | 125 | What the quantum rule changes | 4 | 0 |
| 190 | 126 | From energy to pressure | 4 | 0 |
| 191 | 127 | What produces the outside geometry | 4 | 0 |
| 192 | 128 | Evolution inside the star | 3 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 34  Work by topic   M193 to M216

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 193 | 129 | The moving electric surface | 5 | 0 |
| 194 | 130 | An exact bounce with a static limit | 3 | 1 |
| 195 | 131 | Why rigidity can change the sign | 4 | 0 |
| 196 | 132 | The sound speeds throughout a cycle | 4 | 1 |
| 197 | 133 | A compactness bound independent of mass | 6 | 1 |
| 198 | 134 | From round spheres to arbitrary shapes | 5 | 0 |
| 199 | 135 | The minimum cannot exist | 3 | 0 |
| 200 | 136 | What would falsify the proposal? | 10 | 0 |
| 201 | 137 | Provenance of the charged model | 8 | 0 |
| 202 | 138 | Geometric derivation and tests | 7 | 0 |
| 203 | 139 | Material derivation and limitations | 6 | 0 |
| 204 | 140 | Reproducing the calculations | 10 | 0 |
| 205 | 141 | Can a neutral star rebound safely? | 14 | 0 |
| 206 | 142 | What replaces the electric force? | 4 | 0 |
| 207 | 143 | Einstein equations without a slow-motion limit | 2 | 0 |
| 208 | 144 | The angular equation closes the system | 4 | 0 |
| 209 | 145 | Exact motion and an estimate for the tails | 3 | 0 |
| 210 | 146 | Synchronizing the layers | 3 | 0 |
| 211 | 147 | A nonlinear stability proof | 4 | 1 |
| 212 | 148 | What converges in spacetime? | 5 | 0 |
| 213 | 149 | A finite collapse beyond the small-data bound | 4 | 1 |
| 214 | 150 | The Schwarzschild exterior | 8 | 0 |
| 215 | 151 | Which mass is constant? | 11 | 0 |
| 216 | 152 | Trapped surfaces of any shape | 7 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 35  Work by topic   M217 to M240

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 217 | 153 | Testing a modified quantum evolution | 3 | 0 |
| 218 | 154 | The cost of damping a quantum mode | 4 | 1 |
| 219 | 155 | A neutral counterexample to universality | 10 | 0 |
| 220 | 156 | Provenance of the neutral construction | 9 | 0 |
| 221 | 157 | Clock and stability estimates | 5 | 0 |
| 222 | 158 | Exterior, trapping and quantum test | 11 | 0 |
| 223 | 159 | Calculation register and review | 15 | 0 |
| 224 | 160 | Reproduction and publication | 0 | 0 |
| 225 | 161 | What survives a nonspherical disturbance? | 13 | 0 |
| 226 | 162 | One fixed mass and a regular background | 1 | 0 |
| 227 | 163 | A bounded replacement for bosonic creation | 4 | 0 |
| 228 | 164 | Damping without an unbounded position tail | 5 | 1 |
| 229 | 165 | A positive channel on the entire word space | 3 | 0 |
| 230 | 166 | How the quantum state supplies six modes | 6 | 0 |
| 231 | 167 | A nonlinear metric with an invertible response | 4 | 0 |
| 232 | 168 | Einstein evolution and the four constraints | 3 | 0 |
| 233 | 169 | Nonlinear stability in three spatial dimensions | 6 | 0 |
| 234 | 170 | A material energy test | 5 | 0 |
| 235 | 171 | A clock that excludes trapped surfaces | 3 | 1 |
| 236 | 172 | A bound for arbitrary perturbation shapes | 5 | 0 |
| 237 | 173 | The minimum argument, including the center | 4 | 0 |
| 238 | 174 | A direct test with mixed states | 5 | 0 |
| 239 | 175 | What the constraint rules out | 5 | 1 |
| 240 | 176 | Occupation number and physical energy | 12 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 36  Work by topic   M241 to M264

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 241 | 177 | Provenance of the proposed dynamics | 6 | 0 |
| 242 | 178 | Geometric and material assumptions | 6 | 0 |
| 243 | 179 | The geometric test and the two failures | 11 | 0 |
| 244 | 180 | Evidence and reproducibility | 13 | 0 |
| 245 | 181 | Run and publication record | 0 | 0 |
| 246 | 182 | Which correlations does gravity need? | 15 | 0 |
| 247 | 183 | Changing the creation and measurement rules | 2 | 0 |
| 248 | 184 | A single joint outcome for an entire history | 4 | 0 |
| 249 | 185 | Restoring the missing term in the constraint | 3 | 0 |
| 250 | 186 | Two states that look the same one mode at a time | 3 | 1 |
| 251 | 187 | Why a covariance alone is insufficient | 4 | 1 |
| 252 | 188 | A smooth neutral background with constant mass | 4 | 0 |
| 253 | 189 | Nonlinear coordinates for all six metric entries | 1 | 0 |
| 254 | 190 | Wave evolution and all ten field equations | 4 | 0 |
| 255 | 191 | Evolution of the full correlation hierarchy | 3 | 0 |
| 256 | 192 | A global weighted stability estimate | 2 | 0 |
| 257 | 193 | Nonlinear stability on the entire spatial slice | 5 | 0 |
| 258 | 194 | Energy density and signal speed | 5 | 1 |
| 259 | 195 | A clock for surfaces of arbitrary shape | 3 | 0 |
| 260 | 196 | The minimum argument survives the waves | 4 | 0 |
| 261 | 197 | Occupation, frequency and a fixed energy budget | 7 | 0 |
| 262 | 198 | An obstruction even for a single preparation | 4 | 0 |
| 263 | 199 | Provenance of the correlation rule | 5 | 0 |
| 264 | 200 | Provenance of the nonlinear dynamics | 5 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 37  Work by topic   M265 to M288

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 265 | 201 | Stability and absence of trapping | 7 | 0 |
| 266 | 202 | The energy test and its scope | 6 | 0 |
| 267 | 203 | Checks, corrections and review | 15 | 0 |
| 268 | 204 | Reproducing the calculation | 0 | 0 |
| 269 | 205 | Can the gravitational field itself be quantum? | 13 | 0 |
| 270 | 206 | An exact reduction of the Einstein equations | 2 | 0 |
| 271 | 207 | Where the constant mass resides | 3 | 1 |
| 272 | 208 | Which waves are quantized? | 3 | 0 |
| 273 | 209 | Second quantization with a boundary clock | 5 | 0 |
| 274 | 210 | Why introduce a soft allowance? | 5 | 1 |
| 275 | 211 | A gravitational operator and its momentum | 5 | 0 |
| 276 | 212 | Solving the quantum radial and time constraints | 5 | 0 |
| 277 | 213 | Positive lengths and operator ordering | 5 | 0 |
| 278 | 214 | Nonlinear stability for arbitrary states on the fibre | 6 | 0 |
| 279 | 215 | What is stable and what can still change? | 5 | 0 |
| 280 | 216 | A spacelike commutator that survives | 5 | 1 |
| 281 | 217 | Why changing the weights cannot restore locality | 6 | 0 |
| 282 | 218 | A geometric test and the remaining limits | 11 | 0 |
| 283 | 219 | Provenance of the gravitational reduction | 4 | 0 |
| 284 | 220 | Provenance of the quantum rule | 7 | 0 |
| 285 | 221 | Provenance of the metric and stability bound | 7 | 0 |
| 286 | 222 | Locality, ordering and geometric limits | 8 | 0 |
| 287 | 223 | Execution and independent review | 14 | 0 |
| 288 | 224 | Reproduction and interpretation | 0 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 38  Work by topic   M289 to M312

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 289 | 225 | Which gravitational observables commute? | 12 | 0 |
| 290 | 226 | The geometry and the meaning of fixed mass | 3 | 0 |
| 291 | 227 | A clock that does not cut off wave energy | 2 | 1 |
| 292 | 228 | Second quantization at fixed total charge | 4 | 0 |
| 293 | 229 | Independent real fields and their domains | 4 | 0 |
| 294 | 230 | A spacelike zero without a frequency cutoff | 5 | 0 |
| 295 | 231 | Why the matter partner must change too | 4 | 1 |
| 296 | 232 | The two constraints as quantum forms | 4 | 0 |
| 297 | 233 | An obstruction for the absolute radial scale | 7 | 0 |
| 298 | 234 | A local alternative for relative geometry | 6 | 1 |
| 299 | 235 | An exact bound for a quantum length | 4 | 0 |
| 300 | 236 | Stability for arbitrary allowed preparations | 4 | 0 |
| 301 | 237 | A large-data classical estimate | 4 | 0 |
| 302 | 238 | How much has been unified? | 11 | 1 |
| 303 | 239 | Origin of the fixed-mass representation | 3 | 0 |
| 304 | 240 | Evidence for spacelike commutativity | 5 | 0 |
| 305 | 241 | Evidence for the radial obstruction | 7 | 0 |
| 306 | 242 | Evidence for nonlinear stability estimates | 8 | 0 |
| 307 | 243, 263 | Calculation record and review | 14 | 0 |
| 308 | 244 | Reproduction and scope | 0 | 0 |
| 309 | 245 | Can all ten metric components commute at spacelike separation? | 13 | 0 |
| 310 | 246 | A fixed mass in four dimensions | 3 | 0 |
| 311 | 247 | Where the quantum metric can fluctuate | 3 | 1 |
| 312 | 248 | A delayed creation rule | 4 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 39  Work by topic   M313 to M336

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 313 | 249 | All ten entries of the Lorentzian metric | 5 | 0 |
| 314 | 250 | Spacelike commutativity of the full matrix | 5 | 0 |
| 315 | 251 | A genuinely quantum timelike test | 6 | 1 |
| 316 | 252 | What generates time evolution? | 4 | 1 |
| 317 | 253 | The boundary Hamiltonian obstruction | 5 | 0 |
| 318 | 254 | A separate test for positive energy | 4 | 0 |
| 319 | 255 | Testing the Einstein initial data | 7 | 0 |
| 320 | 256 | An exact constraint violation | 4 | 1 |
| 321 | 257 | Nonlinear stability within the model | 5 | 0 |
| 322 | 258 | What has and has not been proved | 14 | 0 |
| 323 | 259 | Origin of the metric construction | 6 | 0 |
| 324 | 260 | Creation, locality and the timelike check | 6 | 0 |
| 325 | 261 | Two independent restrictions on time evolution | 7 | 0 |
| 326 | 262 | Constraint and stability calculations | 10 | 0 |
| 327 | 243, 263 | Calculation record and review | 14 | 0 |
| 328 | 264 | Reproduction and limits | 1 | 0 |
| 329 | 103 | Eight earlier studies at zero Lambda | 27 | 0 |
| 330 | 104 | Mass, collapse and the shape of a surface | 28 | 0 |
| 331 | 265 | Why averaging the geometry loses information | 14 | 0 |
| 332 | 266 | Which gravitational quantities commute? | 36 | 0 |
| 333 | 267 | Evidence for the eight studies | 110 | 0 |
| 334 | 85 | Gravity with a positive cosmological constant | 16 | 0 |
| 335 | 86 | Solve for the exterior before using it | 6 | 0 |
| 336 | 87 | Study 1. Two horizons and one static region | 3 | 1 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 40  Work by topic   M337 to M360

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 337 | 88 | Study 1. Let a dust star fall | 9 | 0 |
| 338 | 89 | Study 1. A density cap changes the answer | 9 | 1 |
| 339 | 90 | Study 2. A charged ball with two turns | 10 | 1 |
| 340 | 91 | Study 3. Rebuild the neutral pressure law | 6 | 0 |
| 341 | 92 | Study 3. Keep adjacent shells apart | 5 | 0 |
| 342 | 93 | Studies 1 to 3. Test a surface of any shape | 13 | 0 |
| 343 | 94 | Studies 4 and 5. A regular reference star | 5 | 0 |
| 344 | 95 | Studies 4 and 5. Perturb and then average | 18 | 0 |
| 345 | 96 | Studies 6 and 7. The old cylinder fails | 4 | 0 |
| 346 | 97 | A gravitational wave on the expanding cylinder | 6 | 0 |
| 347 | 98 | Studies 6 and 7. Which waves commute? | 5 | 1 |
| 348 | 99 | Study 8. A laboratory between the horizons | 11 | 0 |
| 349 | 100 | Study 8. The corrected vacuum test | 8 | 1 |
| 350 | 101 | What was corrected and how to check it | 16 | 0 |
| 351 | 102 | Notation, assumptions and review trail | 6 | 0 |
| 352 | 268 | Two polarizations inside an expanding wall | 22 | 1 |
| 353 | 269 | The geometry and the two clocks | 3 | 0 |
| 354 | 270 | From Einstein gravity to canonical variables | 4 | 0 |
| 355 | 271 | A gauge in which the radial equation is linear | 7 | 0 |
| 356 | 272 | Fix the lapse and the wall generator | 6 | 0 |
| 357 | 273 | Recover the coupled wave equations | 8 | 0 |
| 358 | 274 | A nonlinear prediction and a failed chart | 6 | 1 |
| 359 | 275 | Resolve the shapes without a last mode | 5 | 0 |
| 360 | 276 | Quantize the complete reading | 6 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 41  Work by topic   M361 to M384

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 361 | 277 | What the quantum constraints mean | 10 | 0 |
| 362 | 278 | The generator and its unitary propagator | 7 | 0 |
| 363 | 279 | A quantum response that survives all modes | 10 | 0 |
| 364 | 280 | Does this dynamics have a classical limit? | 9 | 0 |
| 365 | 281 | Two limits give different theories | 7 | 1 |
| 366 | 282 | Pass to an open expanding cylinder | 7 | 0 |
| 367 | 283 | The surface generator at infinity | 7 | 0 |
| 368 | 284 | Quantum evolution with an open end | 12 | 0 |
| 369 | 285 | An open-cylinder prediction and a limit test | 10 | 1 |
| 370 | 286 | What is proved and what remains open | 24 | 0 |
| 371 | 287 | Provenance of the nonlinear construction | 7 | 0 |
| 372 | 288 | Can the interaction survive a sharp limit? | 17 | 1 |
| 373 | 289 | Which geometry is being quantized? | 10 | 0 |
| 374 | 290 | One measurement on the entire Fock space | 6 | 0 |
| 375 | 291 | How large can one reading be? | 4 | 0 |
| 376 | 292 | A factorial gain from radial energy | 4 | 0 |
| 377 | 293 | Why large lists cannot dominate | 11 | 0 |
| 378 | 294 | The continuum Hamiltonian | 10 | 0 |
| 379 | 295 | Remove the regulators together | 12 | 0 |
| 380 | 296 | A signal at fixed quantum scale | 12 | 0 |
| 381 | 297 | Can a wave reach a higher pair? | 8 | 0 |
| 382 | 298 | An interaction test using product states | 8 | 0 |
| 383 | 299 | Recover the nonlinear initial response | 10 | 0 |
| 384 | 300 | Directions outside the prepared wave | 11 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 42  Work by topic   M385 to M408

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 385 | 301 | Two tests that answer different questions | 12 | 1 |
| 386 | 302 | What remains a choice? | 8 | 1 |
| 387 | 303 | Verification of the sharp limit | 19 | 0 |
| 388 | 304 | Provenance of the revised quantization rule | 13 | 0 |
| 389 | 305 | Can gravity evolve before a detector is chosen? | 24 | 1 |
| 390 | 306 | Why three old choices mattered | 11 | 0 |
| 391 | 307 | Isolate the energy outside each ring | 6 | 0 |
| 392 | 308 | Choose a representation without radial modes | 4 | 0 |
| 393 | 309 | Translations and canonical fields | 4 | 0 |
| 394 | 310 | Turn exterior energy into an operator | 6 | 0 |
| 395 | 311 | Control the drift without rejecting a state | 9 | 0 |
| 396 | 312 | A self-adjoint generator at every time | 10 | 0 |
| 397 | 313 | Why a changing clock still gives a unitary | 5 | 0 |
| 398 | 314 | Remove the choice of radial basis | 8 | 0 |
| 399 | 315 | Do the approximate states converge? | 6 | 0 |
| 400 | 316 | Recover the unsuppressed classical energy | 8 | 0 |
| 401 | 317 | What the classical test measures | 12 | 0 |
| 402 | 318 | An exact late-time quantum experiment | 8 | 0 |
| 403 | 319 | Separate a gravitational phase from a local phase | 8 | 1 |
| 404 | 320 | A quantum prediction without a detector model | 5 | 1 |
| 405 | 321 | Precisely what is independent | 18 | 0 |
| 406 | 322 | Tests for the continuum field construction | 20 | 0 |
| 407 | 323 | Provenance of the field Hamiltonian | 7 | 0 |
| 408 | 324 | Can the two extra inputs be removed now? | 20 | 1 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 43  Work by topic   M409 to M432

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 409 | 325 | What would an unchanged theory have to do? | 8 | 0 |
| 410 | 326 | Extract the motion of the radial labels | 8 | 0 |
| 411 | 327 | Amplitudes that carry their own density | 4 | 0 |
| 412 | 328 | Which vectors move continuously? | 4 | 0 |
| 413 | 329 | Build a state without a Gaussian field | 3 | 0 |
| 414 | 330 | Give the state a continuous scale motion | 4 | 0 |
| 415 | 331 | Different preparations can remain distinct | 5 | 0 |
| 416 | 332 | Measure momentum just outside a ring | 3 | 1 |
| 417 | 333 | Use a bounded current at every scale | 4 | 1 |
| 418 | 334 | Control the axis and the infinite end | 7 | 0 |
| 419 | 335 | The finite-time Hamiltonian | 8 | 0 |
| 420 | 336 | Every finite pair of clock readings | 10 | 0 |
| 421 | 337 | Test the sign and the energy range | 7 | 0 |
| 422 | 338 | Recover the momentum as the scale shrinks | 7 | 0 |
| 423 | 339 | Pass through the exterior exponential | 7 | 0 |
| 424 | 340 | The full nonlinear classical test | 11 | 0 |
| 425 | 341 | Find a signal shared by the two waves | 9 | 0 |
| 426 | 342 | Detect a phase that cannot factor | 5 | 1 |
| 427 | 343 | An interaction in every open time interval | 13 | 0 |
| 428 | 344 | Checks for the finite-time construction | 20 | 0 |
| 429 | 345 | Provenance of the finite-time result | 6 | 0 |
| 430 | 346 | Can the clock energy have a lower bound? | 24 | 0 |
| 431 | 347 | Keep the interacting part fixed | 9 | 0 |
| 432 | 348 | Bend only the negative branch | 3 | 1 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 44  Work by topic   M433 to M456

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 433 | 349 | A bound uniform in clock time | 12 | 0 |
| 434 | 350 | Use the outer end to move the spectrum | 10 | 0 |
| 435 | 351 | Locate the exact lower edge | 6 | 1 |
| 436 | 352 | Why there is no ground vector | 7 | 0 |
| 437 | 353 | Evolution with a lower energy bound | 11 | 0 |
| 438 | 354 | Does the classical energy change? | 9 | 0 |
| 439 | 355 | A family far from chart failure | 9 | 0 |
| 440 | 356 | Why one bound cannot cover every quantum scale | 5 | 1 |
| 441 | 357 | Which motions are preserved? | 13 | 0 |
| 442 | 358 | Does the bend create spurious coupling? | 12 | 0 |
| 443 | 359 | The late pulse survives | 9 | 1 |
| 444 | 360 | Tests for the lower bound | 16 | 0 |
| 445 | 361 | Provenance of the lower energy law | 9 | 0 |
| 446 | 362 | A ground state that survives expansion | 23 | 0 |
| 447 | 363 | What has to change? | 17 | 0 |
| 448 | 364 | Prepare a packet with two scale derivatives | 6 | 0 |
| 449 | 365 | Correlate the two polarizations | 6 | 1 |
| 450 | 366 | Bind the state with a single attraction | 6 | 0 |
| 451 | 367 | Prove global minimality and uniqueness | 7 | 0 |
| 452 | 368 | Where does the rest of the spectrum start? | 5 | 1 |
| 453 | 369 | Why this rank-one interaction? | 4 | 0 |
| 454 | 370 | The previous obstruction and its cancellation | 7 | 0 |
| 455 | 371 | A ground state along the whole evolution | 9 | 0 |
| 456 | 372 | The classical test still sees the original energy | 16 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 45  Work by topic   M457 to M480

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 457 | 373 | The price of keeping one ground ray | 13 | 0 |
| 458 | 374 | Compute the new late surface signal | 6 | 1 |
| 459 | 375 | Check that the two waves still interact | 13 | 0 |
| 460 | 376 | Can a weaker attraction bind a wave? | 9 | 0 |
| 461 | 377 | Solve an independent two-level test | 8 | 1 |
| 462 | 378 | Tests of the ground-state constructions | 16 | 0 |
| 463 | 379 | Provenance of the bound state | 11 | 0 |
| 464 | 380 | Can gravity supply the energy minimum? | 24 | 0 |
| 465 | 381 | The clock and the signed current | 12 | 0 |
| 466 | 382 | Follow the orbit shape | 5 | 0 |
| 467 | 383 | Lift the motion to the momenta | 6 | 0 |
| 468 | 384 | Where the negative contribution goes | 12 | 1 |
| 469 | 385 | Which oscillators does gravity suggest? | 9 | 0 |
| 470 | 386 | A nonlinear test with separated rings | 8 | 1 |
| 471 | 387 | The radial phase space | 4 | 0 |
| 472 | 388 | Why the empty state can have finite norm | 4 | 0 |
| 473 | 389 | How to approximate the nonlinear coefficient | 9 | 0 |
| 474 | 390 | Turn the coefficient into an operator | 5 | 0 |
| 475 | 391 | The ordered Einstein energy | 4 | 0 |
| 476 | 392 | Exact transport with no spectral gap | 5 | 1 |
| 477 | 393 | Measure the error on a coherent wave | 6 | 0 |
| 478 | 394 | Recover the full nonlinear energy | 7 | 0 |
| 479 | 395 | Does the coupling survive at fixed quantum scale? | 7 | 0 |
| 480 | 396 | What Einstein gravity has decided | 16 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 46  Work by topic   M481 to M504

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 481 | 397 | Checks for the moving frame | 19 | 0 |
| 482 | 398 | Provenance of the Einstein energy | 0 | 0 |
| 483 | 399 | What can Einstein gravity select? | 30 | 0 |
| 484 | 400 | Read the oscillators from the metric | 4 | 0 |
| 485 | 401 | Keep the observables fixed | 5 | 0 |
| 486 | 402 | What a frozen ground state would imply | 6 | 0 |
| 487 | 403 | Derive the vacuum law | 6 | 0 |
| 488 | 404 | Two clock readings give inequivalent vacua | 6 | 1 |
| 489 | 405 | Let expansion continue | 5 | 0 |
| 490 | 406 | A resonant test of the actual motion | 6 | 1 |
| 491 | 407 | Why one fixed Fock frame fails this test | 9 | 0 |
| 492 | 408 | Restore the entire nonlinear energy | 11 | 0 |
| 493 | 409 | One coefficient for all three orders | 9 | 0 |
| 494 | 410 | How a probe changes the energy domain | 5 | 0 |
| 495 | 411 | Permute the same positive factors | 9 | 0 |
| 496 | 412 | Same spectrum, different readings | 7 | 1 |
| 497 | 413 | Norm errors for the first two orders | 8 | 0 |
| 498 | 414 | Test the reversed order | 13 | 0 |
| 499 | 415 | Distinguish the orders on the cylinder | 8 | 0 |
| 500 | 416 | What extra rule would fix the ordering? | 12 | 0 |
| 501 | 417 | Tests of quantum selection | 20 | 0 |
| 502 | 418 | Provenance of the selection tests | 0 | 0 |
| 503 | 419 | A Hilbert space at every time | 27 | 0 |
| 504 | 420 | The two wave readings | 6 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 47  Work by topic   M505 to M528

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 505 | 421 | The complete transfer | 6 | 0 |
| 506 | 422 | Long waves need no cutoff | 6 | 0 |
| 507 | 423 | Transport the meaning of multiplication by i | 5 | 0 |
| 508 | 424 | One reading in several Hilbert spaces | 6 | 0 |
| 509 | 425 | A rotating system of coordinates | 8 | 1 |
| 510 | 426 | Lift the waves to quantum states | 7 | 0 |
| 511 | 427 | Exact evolution of every linear reading | 8 | 0 |
| 512 | 428 | Why the fixed-space obstruction survives | 9 | 0 |
| 513 | 429 | Why freezing each endpoint fails | 9 | 0 |
| 514 | 430 | A quantitative signature of transport | 7 | 1 |
| 515 | 431 | The energy of the changing coordinates | 10 | 0 |
| 516 | 432 | Choose a rate that preserves positivity | 11 | 1 |
| 517 | 433 | Quantize the interaction in this chart | 12 | 0 |
| 518 | 434 | The interacting unitary propagator | 11 | 0 |
| 519 | 435 | A preserved vacuum and a real interaction | 20 | 0 |
| 520 | 436 | Compare with the original Einstein energy | 17 | 0 |
| 521 | 437 | Tests of the Hilbert family | 20 | 0 |
| 522 | 438 | Provenance of the Hilbert family | 9 | 0 |
| 523 | 439 | When does a quantum wave follow Einstein? | 26 | 0 |
| 524 | 440 | The physical clock and the variables | 16 | 0 |
| 525 | 441 | Test the nonlinear Einstein equation | 12 | 0 |
| 526 | 442 | Regular histories and compact tests | 13 | 0 |
| 527 | 443 | Build a finite list before choosing the state | 6 | 0 |
| 528 | 444 | Select once at the initial time | 8 | 1 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 48  Work by topic   M529 to M552

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 529 | 445 | Keep the positive quantum evolution | 13 | 0 |
| 530 | 446 | Which derivatives matter? | 7 | 0 |
| 531 | 447 | Separate finitely many curves | 7 | 1 |
| 532 | 448 | Interpolate the local derivatives | 9 | 0 |
| 533 | 449 | Return to admissible phase sums | 9 | 0 |
| 534 | 450 | Control the unbounded frequency term | 7 | 0 |
| 535 | 451 | Keep errors small for an entire run | 9 | 0 |
| 536 | 452 | Move the packet to the vacuum | 11 | 0 |
| 537 | 453 | Bound every displaced word | 8 | 0 |
| 538 | 454 | Sum the one and two quantum terms | 7 | 0 |
| 539 | 455 | Match the force and the pair tensor | 7 | 1 |
| 540 | 456 | Follow one state for the whole interval | 7 | 0 |
| 541 | 457 | Make the two limits work together | 8 | 0 |
| 542 | 458 | Read out the evolving state | 15 | 0 |
| 543 | 459 | Recover a complete classical history | 13 | 0 |
| 544 | 460 | A counterexample with the exact initial center | 22 | 0 |
| 545 | 461 | What the construction selects | 16 | 1 |
| 546 | 462 | Tests of trajectory convergence | 24 | 0 |
| 547 | 463 | Provenance of the trajectory result | 10 | 0 |
| 548 | 464 | Can initial data alone suffice? | 22 | 0 |
| 549 | 465 | Write both waves on one plane | 6 | 0 |
| 550 | 466 | Measure the shear without a pole | 6 | 0 |
| 551 | 467 | Use the energy of just one slice | 7 | 1 |
| 552 | 468 | Find the force on both waves | 11 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 49  Work by topic   M553 to M576

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 553 | 469 | Make the highest derivatives cancel | 6 | 0 |
| 554 | 470 | Specify regularity at the open end | 5 | 0 |
| 555 | 471 | Control the two radial integrals | 10 | 0 |
| 556 | 472 | Smooth the Hamiltonian on both sides | 6 | 1 |
| 557 | 473 | Keep the derivative estimate uniform | 8 | 0 |
| 558 | 474 | Prove the commutator bound | 7 | 0 |
| 559 | 475 | Compare two solutions | 8 | 0 |
| 560 | 476 | Obtain solutions from genuine data | 11 | 0 |
| 561 | 477 | Replace the blur by finite matrices | 9 | 0 |
| 562 | 478 | Prove convergence of the classical centers | 9 | 0 |
| 563 | 479 | Quantize the instantaneous energy | 7 | 0 |
| 564 | 480 | Compute the exact quantum velocity | 6 | 0 |
| 565 | 481 | Count the noise twice | 4 | 1 |
| 566 | 482 | Choose the resolution before the experiment | 12 | 0 |
| 567 | 483 | Follow all bounded sets of probes | 10 | 0 |
| 568 | 484 | Recover the changing geometry | 13 | 1 |
| 569 | 485 | Tests of the initial value theorem | 24 | 0 |
| 570 | 486 | Provenance of the initial value result | 9 | 0 |
| 571 | 487 | Remove spatial resolution at fixed Planck scale | 23 | 0 |
| 572 | 488 | Separate the end charge and the current | 10 | 0 |
| 573 | 489 | Count the modes a blur must resolve | 6 | 0 |
| 574 | 490 | A rank bound with no fixed prefactor | 6 | 0 |
| 575 | 491 | Why the original evolution freezes | 12 | 0 |
| 576 | 492 | Identify the obstruction before changing the rule | 7 | 1 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 50  Work by topic   M577 to M600

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 577 | 493 | Keep the shape of every occupied mode | 5 | 0 |
| 578 | 494 | Let empty slots contribute coherently | 3 | 1 |
| 579 | 495 | Build the full field reading | 8 | 0 |
| 580 | 496 | Keep the exact even part | 7 | 0 |
| 581 | 497 | Remove three spatial approximations | 10 | 0 |
| 582 | 498 | Compare the exact unitaries | 10 | 0 |
| 583 | 499 | Test the energy on number states | 6 | 1 |
| 584 | 500 | One quantum at high radial mode index | 9 | 0 |
| 585 | 501 | Find an interaction that survives removal | 9 | 0 |
| 586 | 502 | Why the convergence is strong | 6 | 1 |
| 587 | 503 | Trace out every other oscillator | 3 | 0 |
| 588 | 504 | Compare with the unsmoothed classical energy | 8 | 0 |
| 589 | 505 | Sum the errors over the whole plane | 14 | 0 |
| 590 | 506 | Which choices still matter? | 15 | 0 |
| 591 | 507 | Tests at fixed nonzero Planck scale | 22 | 0 |
| 592 | 508 | Provenance of the fixed-scale limits | 11 | 0 |
| 593 | 509 | Recover a moving nonlinear cylinder | 18 | 0 |
| 594 | 510 | Choose the preparation before the experiment | 8 | 1 |
| 595 | 511 | Fix the equation and the hypotheses | 6 | 0 |
| 596 | 512 | Exhibit genuinely nonlinear data | 15 | 0 |
| 597 | 513 | Measure the cost of one high mode | 6 | 0 |
| 598 | 514 | Control spatial scales on the plane | 7 | 0 |
| 599 | 515 | Bound the Hessian before projecting | 9 | 0 |
| 600 | 516 | Estimate the third derivative on growing lists | 9 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 51  Work by topic   M601 to M624

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 601 | 517 | Keep the current response in the comparison | 8 | 0 |
| 602 | 518 | Bound the comparison flow uniformly | 8 | 0 |
| 603 | 519 | Track all the displaced centers at once | 7 | 0 |
| 604 | 520 | Estimate a small disk at one time | 6 | 0 |
| 605 | 521 | Avoid the vacuum disks throughout the interval | 6 | 1 |
| 606 | 522 | Build an exact quadratic packet for comparison | 9 | 0 |
| 607 | 523 | Verify the squeezed state and its spread | 7 | 0 |
| 608 | 524 | Control the vacuum on both sides | 10 | 0 |
| 609 | 525 | Estimate the error in the first modes | 10 | 0 |
| 610 | 526 | Count every extra empty mode | 7 | 1 |
| 611 | 527 | Control the tail after division by Planck scale | 11 | 0 |
| 612 | 528 | Return to the exact nonlinear evolution | 15 | 0 |
| 613 | 529 | Prove convergence for every bounded set of probes | 12 | 0 |
| 614 | 530 | Recover the geometry on regular slices | 19 | 0 |
| 615 | 531 | Read the scope of the limit | 12 | 1 |
| 616 | 532 | Check the propagation estimates | 22 | 0 |
| 617 | 533 | Provenance of the trajectory theorem | 9 | 0 |
| 618 | 534 | One coherent vector at exactly the given fields | 19 | 0 |
| 619 | 535 | Why a direct argument is needed | 12 | 1 |
| 620 | 536 | Specify a fixed nonlinear initial wave | 11 | 0 |
| 621 | 537 | Keep the exact response in the reference equation | 8 | 0 |
| 622 | 538 | Solve the radial equation on a common interval | 9 | 0 |
| 623 | 539 | Prove that the existence time stays positive | 8 | 0 |
| 624 | 540 | Extract the decay of both mode families | 6 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 52  Work by topic   M625 to M648

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 625 | 541 | Save the angular factor in the contour estimate | 4 | 0 |
| 626 | 542 | Prove the matching lower bound | 4 | 1 |
| 627 | 543 | A relative velocity bound on a fixed interval | 12 | 0 |
| 628 | 544 | Quantize the first transition exactly | 6 | 0 |
| 629 | 545 | Compress the quadratic, including its ordering term | 9 | 0 |
| 630 | 546 | Justify the quadratic evolution on number vectors | 8 | 0 |
| 631 | 547 | Set the scale for fluctuations | 7 | 0 |
| 632 | 548 | Control rows and columns of operator products | 6 | 0 |
| 633 | 549 | Compare the energy with four operator factors | 7 | 0 |
| 634 | 550 | Commute the weights through the energy | 5 | 0 |
| 635 | 551 | Use the center to pay for a vacuum term | 7 | 0 |
| 636 | 552 | Cancel the moving linear force | 8 | 0 |
| 637 | 553 | Differentiate the ordering correction too | 8 | 0 |
| 638 | 554 | Propagate the fourth graph norm | 7 | 0 |
| 639 | 555 | Compare multiplication and compression | 7 | 0 |
| 640 | 556 | Convert four operator products into eight moments | 8 | 0 |
| 641 | 557 | Use a larger range of extra modes | 10 | 1 |
| 642 | 558 | Bound the cubic remainder at the moving center | 11 | 0 |
| 643 | 559 | Keep the exact derivative in the tail estimate | 12 | 0 |
| 644 | 560 | Compare with the exact evolution | 14 | 1 |
| 645 | 561 | Read out the canonical fields | 11 | 0 |
| 646 | 562 | Recover the metric on each regular slice | 16 | 0 |
| 647 | 563 | Detect a genuinely nonlinear trajectory | 12 | 0 |
| 648 | 564 | Checks for the undisplaced state | 26 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 53  Work by topic   M649 to M672

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 649 | 565 | Provenance of the single-state proof | 11 | 0 |
| 650 | 566 | Every regular center on every regular interval | 19 | 0 |
| 651 | 567 | Which states and which times? | 8 | 0 |
| 652 | 568 | Keep the nonlinear energy of a slice | 13 | 0 |
| 653 | 569 | A test where the old velocity condition fails | 13 | 0 |
| 654 | 570 | Compute the missing part of the slope | 14 | 0 |
| 655 | 571 | Distinguish a slope from a trajectory | 9 | 1 |
| 656 | 572 | One generator with two energy readings | 9 | 1 |
| 657 | 573 | Read infinitely many coordinates at once | 6 | 0 |
| 658 | 574 | Remove external spatial approximations | 14 | 0 |
| 659 | 575 | Fix the scale without knowing the wave | 5 | 1 |
| 660 | 576 | Extend the weighted stability proof to heat | 10 | 0 |
| 661 | 577 | Introduce a cap only for the proof | 10 | 0 |
| 662 | 578 | Follow any regular classical center | 15 | 0 |
| 663 | 579 | Justify finite calculations and their limit | 12 | 0 |
| 664 | 580 | Use annihilation operators centered at the fields | 8 | 0 |
| 665 | 581 | Pay for all modes by a squared column sum | 8 | 0 |
| 666 | 582 | Control three centered factors in time | 11 | 0 |
| 667 | 583 | Estimate the oscillator energy and remove the list | 17 | 0 |
| 668 | 584 | Undo the cap and compare both generators | 11 | 0 |
| 669 | 585 | Transport the estimate without a restart | 11 | 1 |
| 670 | 586 | Recover phases and the instantaneous energy | 15 | 0 |
| 671 | 587 | Reconstruct geometry from both readings | 16 | 0 |
| 672 | 588 | Check the revised slope independently | 15 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 54  Work by topic   M673 to M696

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 673 | 589 | Test arbitrarily fine occupied modes | 12 | 0 |
| 674 | 590 | Verification of the regular interval theorem | 21 | 0 |
| 675 | 591 | Provenance of the revised quantization | 12 | 0 |
| 676 | 592 | What the unchanged law recovers | 27 | 0 |
| 677 | 593 | Fix the generator before taking any limit | 7 | 0 |
| 678 | 594 | Compare a growing prefix with the full evolution | 8 | 0 |
| 679 | 595 | Choose the comparison length for all regular data | 9 | 1 |
| 680 | 596 | State the outstanding estimate exactly | 8 | 0 |
| 681 | 597 | Prove the bound at the initial slice | 8 | 0 |
| 682 | 598 | Separate the few modes being tested | 8 | 0 |
| 683 | 599 | Estimate the error outside the transform range | 6 | 0 |
| 684 | 600 | Identify the exact velocity correction | 8 | 1 |
| 685 | 601 | Derive the transport identity with weights | 8 | 0 |
| 686 | 602 | Localize the correction to a zero pair | 10 | 0 |
| 687 | 603 | Take a limit in the transport identity | 10 | 0 |
| 688 | 604 | Measure the flux at an empty pair | 4 | 1 |
| 689 | 605 | Every fixed prefix follows its own classical flow | 13 | 0 |
| 690 | 606 | Control the fields on oscillator balls | 13 | 0 |
| 691 | 607 | Write the actual Einstein velocity | 10 | 0 |
| 692 | 608 | Bound the coefficients of transport | 10 | 0 |
| 693 | 609 | Estimate the difference from a regular wave | 9 | 0 |
| 694 | 610 | Cancel the highest derivatives in the difference | 8 | 0 |
| 695 | 611 | Use a logarithm to locate the whole distribution | 7 | 1 |
| 696 | 612 | Return to the canonical phase probes | 13 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 55  Work by topic   M697 to M720

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 697 | 613 | Full evolution at the vacuum center | 19 | 0 |
| 698 | 614 | Extend the vacuum estimate to the entire interval | 25 | 0 |
| 699 | 615 | A time integral suffices for uniform recovery | 18 | 0 |
| 700 | 616 | Rotate the later pairs by one angle | 8 | 1 |
| 701 | 617 | From averaged control to every time | 19 | 0 |
| 702 | 618 | What remains to prove for arbitrary data | 18 | 0 |
| 703 | 619 | Checks for the unchanged Hamiltonian | 25 | 0 |
| 704 | 620 | Provenance of the unchanged law analysis | 13 | 0 |
| 705 | 621 | Which parts of the moment bound follow? | 28 | 0 |
| 706 | 622 | Fix the state, clock and test | 15 | 0 |
| 707 | 623 | Separate the two time scales | 16 | 1 |
| 708 | 624 | Charge once for each active oscillator | 7 | 0 |
| 709 | 625 | Propagate activation on the whole interval | 8 | 0 |
| 710 | 626 | Identify the remaining large occupations | 6 | 1 |
| 711 | 627 | Read the radii on a number vector | 11 | 0 |
| 712 | 628 | Pass from radial cost to the shape field | 11 | 0 |
| 713 | 629 | Why the activation estimate alone cannot suffice | 8 | 0 |
| 714 | 630 | A rough estimate valid at every time | 8 | 0 |
| 715 | 631 | Move the radius weight through the transform | 11 | 0 |
| 716 | 632 | Justify the weighted evolutions | 12 | 0 |
| 717 | 633 | Keep a reserve for the far tail | 9 | 1 |
| 718 | 634 | Continue the symbol through complex angles | 8 | 0 |
| 719 | 635 | A gradient bound linear in the measured radius | 11 | 0 |
| 720 | 636 | Use the angular matrix elements exactly | 10 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 56  Work by topic   M721 to M744

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 721 | 637 | Turn a number weight into a reading estimate | 8 | 0 |
| 722 | 638 | Let the high-mode weight decrease in time | 10 | 0 |
| 723 | 639 | Estimate both ways of leaving the ball | 8 | 1 |
| 724 | 640 | Transfer the estimates to the unchanged law | 10 | 0 |
| 725 | 641 | Test the initial growth of the number cost | 17 | 0 |
| 726 | 642 | A slope obstruction for the exact generator | 18 | 0 |
| 727 | 643 | Evaluate the nonlinear force at the test center | 10 | 0 |
| 728 | 644 | Where the proof loses a fixed interval | 16 | 1 |
| 729 | 645 | Verification of the moment estimates | 18 | 0 |
| 730 | 646 | Provenance of the moment estimates | 13 | 0 |
| 731 | 647 | What can grow inside an occupied mode? | 23 | 0 |
| 732 | 648 | Keep the original time evolution | 11 | 0 |
| 733 | 649 | Locate a uniform outer threshold | 9 | 0 |
| 734 | 650 | Separate three occupation ranges | 6 | 1 |
| 735 | 651 | A finite calculation with a proved error | 6 | 0 |
| 736 | 652 | Compare the powers in the tail estimate | 5 | 1 |
| 737 | 653 | Build a positive energy at the vacuum | 9 | 0 |
| 738 | 654 | Bound the nonlinear symbol near zero | 11 | 0 |
| 739 | 655 | Use two radii in the comparison | 7 | 1 |
| 740 | 656 | Weigh the actual list of readings | 11 | 0 |
| 741 | 657 | Estimate a single projection kernel | 8 | 0 |
| 742 | 658 | Commute one factor and then a product | 6 | 0 |
| 743 | 659 | Control the part outside the range | 7 | 0 |
| 744 | 660 | Recover the energy from its compression | 8 | 1 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 57  Work by topic   M745 to M757

**RESEARCH   /   ACTION INDEX**

Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.

| M | P | Work recorded | IDs | Art |
|---|---|---|---|---|
| 745 | 661 | Calculate the ordinary mass commutator | 8 | 0 |
| 746 | 662 | Restore the omitted outcome exactly | 8 | 0 |
| 747 | 663 | Sum the errors before taking norms | 9 | 0 |
| 748 | 664 | Differentiate the inclusion cost | 10 | 0 |
| 749 | 665 | Justify the comparison equation | 9 | 0 |
| 750 | 666 | Propagate every fixed energy power | 10 | 0 |
| 751 | 667 | Start the estimate on the exact vacuum | 12 | 0 |
| 752 | 668 | Return to the unchanged Hamiltonian | 11 | 0 |
| 753 | 669 | Which extra test suffices for the shape? | 9 | 0 |
| 754 | 670 | Why polynomial estimates have a limit | 12 | 1 |
| 755 | 671 | What remains for a moving center? | 20 | 0 |
| 756 | 672 | Verification of the excess estimates | 18 | 0 |
| 757 | 673 | Provenance of the excess estimates | 12 | 0 |

IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.

## 58  Calculations   1 to 25

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 1 | Both orders of Clifford multiplication | 16,384 | 77 | 4a732facd |
| 2 | Self-adjoint basis contractions | 4,608 | 77 | 4a732facd |
| 3 | Counterexample and split zero divisors | 9 | 77 | 4a732facd |
| 4 | Three quaternion and octonion products | 24 | 77 | 4a732facd |
| 5 | Polarized Moufang identity | 18,432 | 77 | 4a732facd |
| 6 | Quaternion actions and a triality triple | 656 | 77 | 4a732facd |
| 7 | Event determinant and diagonal action | 16 | 77 | 4a732facd |
| 8 | Clifford relations, exchange form, Pfaffian | 2,745 | 77 | 4a732facd |
| 9 | Volume element and trace pairings | 769 | 77 | 4a732facd |
| 10 | Four-dimensional basic lemma | 272 | 77 | 4a732facd |
| 11 | Stabilizer kernels and constrained vector | 456 | 77 | 4a732facd |
| 12 | Frame selection and pair trace | 3,088 | 77 | 4a732facd |
| 13 | Covariance residual for each sign | 12 | 77 | 4a732facd |
| 14 | Frame trace and bivector coefficient | 112 | 77 | 4a732facd |
| 15 | Alternating contractions and determinant | 40 | 77 | 4a732facd |
| 16 | Trace coefficients with denominators cleared | 7 | 77 | 4a732facd |
| 17 | Inverse of the connection difference map | 576 | 77 | 4a732facd |
| 18 | Spinor Clifford and mass matrices | 1,408 | 77 | 4a732facd |
| 19 | Spinor density transpose signs | 768 | 77 | 4a732facd |
| 20 | Linear Ricci tensor for both patterns | 32 | 77 | 4a732facd |
| 21 | First-pair dual of metric curvature | 192 | 77 | 4a732facd |
| 22 | Spin curvature dual | 512 | 77 | 4a732facd |
| 23 | Transverse rotation commutators | 32 | 77 | 4a732facd |
| 24 | Two algebraic mass variations | 4 | 77 | 4a732facd |
| 25 | Quadratic action on coframe gradients | 650 | 77 | 4a732facd |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 59  Calculations   26 to 50

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 26 | Linearized torsion and frame conversion | 320 | 77 | 4a732facd |
| 27 | Circle expansion in real components | 12 | 77 | 4a732facd |
| 28 | Central sign pairs | 8 | 77 | 4a732facd |
| 29 | Oriented volume coefficients | 3 | 78 | 4a732facd |
| 30 | Jacobi coefficients of ordered products | 6 | 78 | 4a732facd |
| 31 | Cancellation of opposite outputs | 24 | 78 | 4a732facd |
| 32 | Left and right translations and trace products | 16,420 | 78 | 4a732facd |
| 33 | First variation at three frame scales | 144 | 78 | 4a732facd |
| 34 | Two example geometries and static coefficients | 16 | 78 | 4a732facd |
| 35 | Contraction on algebraic curvature tensors | 1,280 | 78 | 4a732facd |
| 36 | Left inverse of the torsion equations | 576 | 78 | 4a732facd |
| 37 | Null Ricci rank and displacement quotient | 112 | 78 | 4a732facd |
| 38 | Determinant variation at the reference frame | 16 | 78 | 4a732facd |
| 39 | Derivative cancellation on a test column | 5 | 78 | 4a732facd |
| 40 | Energy and first derivatives of the density | 9 | 78 | 4a732facd |
| 41 | Principal axes and finite rotation | 22 | 78 | 4a732facd |
| 42 | Signed quaternion table and two divisions | 661 | 78 | 4a732facd |
| 43 | Conjugation, identity, inverse, alternativity | 17,024 | 78 | 4a732facd |
| 44 | Marked points on the two real curves | 7 | 78 | 4a732facd |
| 45 | Quaternion matrices and determinant | 804 | 78 | 4a732facd |
| 46 | Automorphism and central spinor sign | 1,792 | 78 | 4a732facd |
| 47 | Norm differential and tangent curves | 69 | 78 | 4a732facd |
| 48 | Lorentz derivative and its rank | 102 | 78 | 4a732facd |
| 49 | Both bracketings on all basis triples | 8,192 | 78 | 4a732facd |
| 50 | Repeated rotation test for the drawing | 8 | 78 | 4a732facd |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 60  Calculations   51 to 75

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 51 | Lorentz curvature normalization | 2,304 | 78 | 4a732facd |
| 52 | Complementary minors and cofactor test | 156 | 78 | 4a732facd |
| 53 | Transport and inverse metric contraction | 288 | 78 | 4a732facd |
| 54 | Circle generator and quaternion pairing | 2,320 | 78 | 4a732facd |
| 55 | Reduced vacuum coefficient sign | 3 | 78 | 4a732facd |
| 56 | Division on the finite example | 1,088 | 78 | 4a732facd |
| 57 | Seven quadratic curves in the kernel | 280 | 79 | 4a732facd |
| 58 | Derivative of the product of seven curves | 56 | 79 | 4a732facd |
| 59 | Cyclic sum in the Jacobi identity | 32 | 79 | 4a732facd |
| 60 | Odd brackets and their scalar parts | 144 | 79 | 4a732facd |
| 61 | Common fixed vectors and the time axis | 112 | 79 | 4a732facd |
| 62 | Vector and tensor rotation weights | 22 | 79 | 4a732facd |
| 63 | Counterexample and physical witness conditions | 16 | 79 | 4a732facd |
| 64 | Contraction to the real unit sphere | 6 | 79 | 4a732facd |
| 65 | Complex square and squared modulus | 56 | 79 | 4a732facd |
| 66 | Inverse parametrization of a complex conic | 18 | 79 | 4a732facd |
| 67 | Jacobian signs of the eight lattice crossings | 9 | 79 | 4a732facd |
| 68 | Translation flows and both trace matrices | 8,736 | 80 | 4a732facd |
| 69 | Reflection products, all quadratic coefficients | 2,304 | 80 | 4a732facd |
| 70 | Sign projections and brackets on distinct axes | 22,288 | 80 | 4a732facd |
| 71 | Adjoint eigenvector and a nonunitary matrix | 291 | 80 | 4a732facd |
| 72 | Rotation and boost derivatives in both actions | 22,035 | 80 | 4a732facd |
| 73 | Null coordinates and the translation algebra | 2,968 | 80 | 4a732facd |
| 74 | Conjugation reversing the time generator | 548 | 80 | 4a732facd |
| 75 | Two associator projections and control | 24 | 81 | 4a732facd |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 61  Calculations   76 to 100

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 76 | Deck group, coframe and determinant | 1,931 | 81 | 4a732facd |
| 77 | Curvature in an orthonormal frame | 462 | 81 | 4a732facd |
| 78 | Geodesic equations and speed invariant | 486 | 81 | 4a732facd |
| 79 | Transport around a square | 10 | 81 | 4a732facd |
| 80 | Half-turn, graded bracket and pair energy | 77 | 81 | 4a732facd |
| 81 | Projection and detector overlap | 69 | 81 | 4a732facd |
| 82 | Spin exchange and graph Laplacians | 666 | 81 | 4a732facd |
| 83 | Uniform mode and correlation matrix | 3,268 | 81 | 4a732facd |
| 84 | Boosted polarization and conservation | 24 | 81 | 4a732facd |
| 85 | Pauli derivatives and seam jumps | 196 | 81 | 4a732facd |
| 86 | Warped Ricci tensor and matter source | 1,350 | 81 | 4a732facd |
| 87 | Graded exchange and scattering amplitudes | 2,832 | 81 | 4a732facd |
| 88 | Level-two oscillator constraints and norm | 543 | 81 | 4a732facd |
| 89 | Physical form and joint truth table | 4,116 | 82 | 4a732facd |
| 90 | Quotient sites and half-turn permutation | 722 | 82 | 4a732facd |
| 91 | Local spectra, switch and outgoing phases | 656 | 82 | 4a732facd |
| 92 | Detector, joint phase and reduced state | 47 | 82 | 4a732facd |
| 93 | Graded charge and occupation algebra | 936 | 82 | 4a732facd |
| 94 | Site exchange and signed channel phase | 136 | 82 | 4a732facd |
| 95 | Local commutation, projections and thermal weights | 11,242 | 82 | 4a732facd |
| 96 | Flat defect and expanding-coordinate metric | 162 | 83 | 4a732facd |
| 97 | Warped sphere field equations and signs | 472 | 83 | 4a732facd |
| 98 | Joint occupation phase and pulse area | 105 | 83 | 4a732facd |
| 99 | Pair grating and interaction minor | 198 | 83 | 4a732facd |
| 100 | Continuous and graded symmetry brackets | 4,616 | 83 | 4a732facd |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 62  Calculations   101 to 125

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 101 | Helicity, current and forward normalization | 108 | 83 | 4a732facd |
| 102 | Spin counting and equilibrium extrema | 230 | 83 | 4a732facd |
| 103 | Bose occupation, hopping and thermal kernel | 711 | 83 | 4a732facd |
| 104 | Grid charge and complete Weyl spectra | 8,434 | 83 | 4a732facd |
| 105 | Sidebands, projections and witness indices | 685 | 83 | 4a732facd |
| 106 | Auxiliary field, trace and normalization | 398 | 94 | 90148500a |
| 107 | Creation, removal and the finite boundary | 362 | 94 | 90148500a |
| 108 | Massless pole on conserved tensors | 180 | 94 | 90148500a |
| 109 | Vertices and four-momentum contractions | 400 | 94 | 90148500a |
| 110 | Coherent sum and angular ratio | 1,652 | 94 | 90148500a |
| 111 | Integrated rate and selected cut | 89 | 94 | 90148500a |
| 112 | Two energies and a contact interaction | 36 | 94 | 90148500a |
| 113 | Metric, constraint and curvature contractions | 4,378 | 111 | b4c3d1879 |
| 114 | Constraint corrections to the quadratic form | 2,187 | 111 | b4c3d1879 |
| 115 | Instability, frequencies and restoring force | 699 | 111 | b4c3d1879 |
| 116 | Variation on constrained data | 512 | 111 | b4c3d1879 |
| 117 | Lattice shells and kernel integrability | 24 | 111 | b4c3d1879 |
| 118 | Ordering analogues and energy bounds | 904 | 111 | b4c3d1879 |
| 119 | Commutators and packet estimate | 1,146 | 111 | b4c3d1879 |
| 120 | Matter coupling and mixed differences | 256 | 111 | b4c3d1879 |
| 121 | Flat data and smoothing discrepancy | 144 | 111 | b4c3d1879 |
| 122 | Response and occupation bounds | 560 | 111 | b4c3d1879 |
| 123 | Lapse, shift and constraint propagation | 16,416 | 128 | 2a7e2c053 |
| 124 | Trace split and clock coefficient | 315 | 128 | 2a7e2c053 |
| 125 | Momentum inversion and the TT data | 10,935 | 128 | 2a7e2c053 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 63  Calculations   126 to 150

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 126 | Conformal divergence and curvature | 216 | 128 | 2a7e2c053 |
| 127 | Barriers, comparison and maximum bound | 360 | 128 | 2a7e2c053 |
| 128 | Exact wave and both negative controls | 672 | 128 | 2a7e2c053 |
| 129 | Doubled oscillators and compressed products | 1,110 | 128 | 2a7e2c053 |
| 130 | Volume and mixed derivative | 372 | 128 | 2a7e2c053 |
| 131 | Clock and form comparisons | 144 | 128 | 2a7e2c053 |
| 132 | Flat coordinate regression | 240 | 128 | 2a7e2c053 |
| 133 | Products under common unitary conjugation | 336 | 128 | 2a7e2c053 |
| 134 | Homogeneous canonical quantization | 7,203 | 128 | 2a7e2c053 |
| 135 | Trace, shear and scalar momentum | 8,748 | 150 | 597a3a92d |
| 136 | Double commutator and clock projection | 473 | 150 | 597a3a92d |
| 137 | Null metric and inverse | 440 | 150 | 597a3a92d |
| 138 | Transverse curvature and scalar wave | 5,292 | 150 | 597a3a92d |
| 139 | Data, velocities and four constraints | 1,836 | 150 | 597a3a92d |
| 140 | All spatial momentum components | 972 | 150 | 597a3a92d |
| 141 | Symmetric ordering in a polynomial model | 2,688 | 150 | 597a3a92d |
| 142 | Ordinary oscillator controls | 2,860 | 150 | 597a3a92d |
| 143 | Frequency sums and bosonic controls | 76 | 150 | 597a3a92d |
| 144 | Anisotropic scalar solution | 3,459 | 150 | 597a3a92d |
| 145 | Clock translation and time rescaling | 2,500 | 150 | 597a3a92d |
| 146 | Perturbed source | 840 | 150 | 597a3a92d |
| 147 | Expansion and tidal components | 78 | 150 | 597a3a92d |
| 148 | Insertion, adjoint and cyclic span | 1,132 | 150 | 597a3a92d |
| 149 | Order reversal and overlap | 152 | 150 | 597a3a92d |
| 150 | Matter current and curvature | 27 | 150 | 597a3a92d |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 64  Calculations   151 to 175

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 151 | Transition derivatives and endpoint error | 329 | 150 | 597a3a92d |
| 152 | Packets, energy scaling and fractions | 584 | 150 | 597a3a92d |
| 153 | Quadratic observables and commuting inputs | 1,600 | 167 | befed231e |
| 154 | Pair ladder and energy spacing | 340 | 167 | befed231e |
| 155 | Common subtraction and relative kernels | 12,500 | 167 | befed231e |
| 156 | Local conservation and projections | 288 | 167 | befed231e |
| 157 | Metric momentum and Bianchi system | 720 | 167 | befed231e |
| 158 | Closed interior and source balance | 2,048 | 167 | befed231e |
| 159 | Dust contraction and the two expansions | 74 | 167 | befed231e |
| 160 | Two turning points and accelerations | 38 | 167 | befed231e |
| 161 | Boundary motion, normals and pressure work | 405 | 167 | befed231e |
| 162 | Exterior tensor and normal stress | 384 | 167 | befed231e |
| 163 | Optical Hessian and tangent planes | 5,000 | 167 | befed231e |
| 164 | Peak compactness and parameter interval | 62 | 167 | befed231e |
| 165 | Matching the optical label | 324 | 167 | befed231e |
| 166 | Magnetic stresses and scale dependence | 147 | 167 | befed231e |
| 167 | Schwarzschild null vectors and area rates | 128 | 186 | d692acc77 |
| 168 | Dust trajectory and crossing | 101 | 186 | d692acc77 |
| 169 | Cell ladders and commuting tensor factors | 13,131 | 186 | d692acc77 |
| 170 | Energy derivatives and pressure | 200 | 186 | d692acc77 |
| 171 | Mean density and radial balance | 3,645 | 186 | d692acc77 |
| 172 | Static Einstein tensor and stresses | 720 | 186 | d692acc77 |
| 173 | Core limit and peak compactness | 164 | 186 | d692acc77 |
| 174 | Interior Einstein evolution and constraints | 3,750 | 186 | d692acc77 |
| 175 | Boundary geometry and flux | 1,183 | 186 | d692acc77 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 65  Calculations   176 to 200

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 176 | Two turns and a trapped counterexample | 7 | 186 | d692acc77 |
| 177 | Outgoing sign on interior spheres | 990 | 186 | d692acc77 |
| 178 | Optical derivatives at the join | 1,445 | 186 | d692acc77 |
| 179 | Null plane and Killing contractions | 1,331 | 186 | d692acc77 |
| 180 | Fixed cap versus mass scaling | 324 | 186 | d692acc77 |
| 181 | Compressibility and redistribution | 57 | 186 | d692acc77 |
| 182 | Collective energy and level differences | 113 | 204 | f4d318432 |
| 183 | Pressure and enthalpy | 980 | 204 | f4d318432 |
| 184 | Exterior curvature and radial field | 2,560 | 204 | f4d318432 |
| 185 | Interior equations and constraints | 2,527 | 204 | f4d318432 |
| 186 | Moving edge and field jump | 1,331 | 204 | f4d318432 |
| 187 | Orbit, turns and static limit | 1,155 | 204 | f4d318432 |
| 188 | Strain and shear variation | 2,187 | 204 | f4d318432 |
| 189 | Acoustic eigenvalues and margins | 147 | 204 | f4d318432 |
| 190 | Mass scaling and compactness | 924 | 204 | f4d318432 |
| 191 | Null derivatives and screen trace | 1,100 | 204 | f4d318432 |
| 192 | Proper phase and tail bounds | 3,645 | 223 | 651a4cb16 |
| 193 | Time and radial Einstein equations | 3,750 | 223 | 651a4cb16 |
| 194 | Angular equation and conservation | 1,875 | 223 | 651a4cb16 |
| 195 | Clock integrating factor | 1,080 | 223 | 651a4cb16 |
| 196 | Uniform rational bounds | 10 | 223 | 651a4cb16 |
| 197 | Density and metric convergence | 2,500 | 223 | 651a4cb16 |
| 198 | Schwarzschild boundary matching | 847 | 223 | 651a4cb16 |
| 199 | Compactness and mass scaling | 1,452 | 223 | 651a4cb16 |
| 200 | Null Hessian and screen trace | 1,690 | 223 | 651a4cb16 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 66  Calculations   201 to 225

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 201 | Canonical drift and commutator | 2,016 | 223 | 651a4cb16 |
| 202 | Diffusion and stationary covariance | 1,978 | 223 | 651a4cb16 |
| 203 | Neutral black hole counterexample | 160 | 223 | 651a4cb16 |
| 204 | Finite inward pulse | 79 | 223 | 651a4cb16 |
| 205 | Constant total and shell fractions | 728 | 223 | 651a4cb16 |
| 206 | Constant mass in collapsing dust | 1,242 | 223 | 651a4cb16 |
| 207 | Word shifts and disjoint copies | 297 | 244 | ac07041c1 |
| 208 | Damped propagator | 1,100 | 244 | ac07041c1 |
| 209 | Dilation and prefix cancellation | 300 | 244 | ac07041c1 |
| 210 | Preparation of small means | 484 | 244 | ac07041c1 |
| 211 | Neutral static background | 945 | 244 | ac07041c1 |
| 212 | Clock Hessian and planes | 2,187 | 244 | ac07041c1 |
| 213 | Metric and trace margins | 40 | 244 | ac07041c1 |
| 214 | Metric and time derivatives | 1,372 | 244 | ac07041c1 |
| 215 | Einstein acceleration terms | 3,375 | 244 | ac07041c1 |
| 216 | Derivative and energy bounds | 160 | 244 | ac07041c1 |
| 217 | Metric mixture gap | 92 | 244 | ac07041c1 |
| 218 | Letter energy and survival | 368 | 244 | ac07041c1 |
| 219 | Hamiltonian mixture gap | 160 | 244 | ac07041c1 |
| 220 | First-letter effects | 152 | 267 | c899bee0f |
| 221 | Joint compression and vacuum | 176 | 267 | c899bee0f |
| 222 | Constraint covariance | 306 | 267 | c899bee0f |
| 223 | Bell distributions | 160 | 267 | c899bee0f |
| 224 | Static geometry and mass | 25 | 267 | c899bee0f |
| 225 | Wave and moment transport | 340 | 267 | c899bee0f |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 67  Calculations   226 to 250

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 226 | Weighted flux estimate | 845 | 267 | c899bee0f |
| 227 | Matrix jets and Einstein tensor | 1,458 | 267 | c899bee0f |
| 228 | Density and signal margins | 96 | 267 | c899bee0f |
| 229 | Clock Hessian | 16 | 267 | c899bee0f |
| 230 | Minimum and trace margin | 243 | 267 | c899bee0f |
| 231 | Frequency and operator norm | 96 | 267 | c899bee0f |
| 232 | Fixed energy bound | 363 | 267 | c899bee0f |
| 233 | Higher metric moments | 93 | 267 | c899bee0f |
| 234 | Clock phases and logarithm | 806 | 267 | c899bee0f |
| 235 | Cylindrical Einstein equations | 496 | 287 | 8359424bb |
| 236 | Wave and flux identities | 114 | 287 | 8359424bb |
| 237 | Conical mass | 45 | 287 | 8359424bb |
| 238 | Projected creation rule | 262 | 287 | 8359424bb |
| 239 | Soft allowance | 266 | 287 | 8359424bb |
| 240 | Radial energy integral | 428 | 287 | 8359424bb |
| 241 | Vacuum and momentum | 2,890 | 287 | 8359424bb |
| 242 | Nonlinear stability estimates | 156 | 287 | 8359424bb |
| 243 | Soft packet sequence | 52 | 287 | 8359424bb |
| 244 | Spacelike lower bound | 54 | 287 | 8359424bb |
| 245 | Null screen trace | 45 | 287 | 8359424bb |
| 246 | Time analyticity | 315 | 287 | 8359424bb |
| 247 | Ordering test | 104 | 287 | 8359424bb |
| 248 | Two species and one budget | 144 | 287 | 8359424bb |
| 249 | Signed clock and relative time | 1,088 | 307 | 973b290d7 |
| 250 | Independent oscillator relations | 432 | 307 | 973b290d7 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 68  Calculations   251 to 275

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 251 | Angular Laplace transform | 25 | 307 | 973b290d7 |
| 252 | Complex square root bound | 264 | 307 | 973b290d7 |
| 253 | Paired and independent channels | 184 | 307 | 973b290d7 |
| 254 | Real wave energy | 88 | 307 | 973b290d7 |
| 255 | Curvature and energy flux | 561 | 307 | 973b290d7 |
| 256 | Exterior commutator | 364 | 307 | 973b290d7 |
| 257 | Compact differences | 60 | 307 | 973b290d7 |
| 258 | Exponential of a field | 444 | 307 | 973b290d7 |
| 259 | Trace norm and smearing | 161 | 307 | 973b290d7 |
| 260 | Classical perturbation bound | 54 | 307 | 973b290d7 |
| 261 | Fixed mass and angle excess | 66 | 307 | 973b290d7 |
| 262 | Spacelike limit and contact term | 1,114 | 307 | 973b290d7 |
| 263 | Exterior mass and coframe | 114 | 327 | 247ee8c5f |
| 264 | Translated oscillator profiles | 930 | 327 | 247ee8c5f |
| 265 | Ten symmetric directions | 113 | 327 | 247ee8c5f |
| 266 | Signature and inverse bounds | 2,049 | 327 | 247ee8c5f |
| 267 | Optical crossing time | 63 | 327 | 247ee8c5f |
| 268 | Spacelike commutators | 922 | 327 | 247ee8c5f |
| 269 | Timelike vacuum phase | 19 | 327 | 247ee8c5f |
| 270 | Translation generator | 51 | 327 | 247ee8c5f |
| 271 | Boundary time evolution | 240 | 327 | 247ee8c5f |
| 272 | Ground state derivative | 160 | 327 | 247ee8c5f |
| 273 | Hamiltonian residual | 7 | 327 | 247ee8c5f |
| 274 | Cutoff and field derivatives | 17 | 327 | 247ee8c5f |
| 275 | Profile and inverse changes | 114 | 327 | 247ee8c5f |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 69  Calculations   276 to 300

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 276 | Trace estimates | 90 | 327 | 247ee8c5f |
| 277 | Vacuum, electric field and curvature | 540 | 350 | f04ec9062 |
| 278 | Null directions and horizon signs | 55 | 350 | f04ec9062 |
| 279 | Dust and homogeneous matching | 336 | 350 | f04ec9062 |
| 280 | Density cap and turning margins | 9 | 350 | f04ec9062 |
| 281 | Electric boundary, orbit and speeds | 120 | 350 | f04ec9062 |
| 282 | Moving shells and angular stress | 384 | 350 | f04ec9062 |
| 283 | Clock cancellation and spacing | 413 | 350 | f04ec9062 |
| 284 | Regular density and lapse | 64 | 350 | f04ec9062 |
| 285 | Tilted clock and tensor evolution | 81 | 350 | f04ec9062 |
| 286 | Joint kinetic term and common shift | 81 | 350 | f04ec9062 |
| 287 | Orbit area and expansion | 135 | 350 | f04ec9062 |
| 288 | Background and linear Ricci tensor | 38 | 350 | f04ec9062 |
| 289 | Time modes and normalization | 48 | 350 | f04ec9062 |
| 290 | Bessel bound and wave flux | 86 | 350 | f04ec9062 |
| 291 | Chord bound and time windows | 52 | 350 | f04ec9062 |
| 292 | Vacuum residual from metric derivatives | 24 | 350 | f04ec9062 |
| 293 | Orbit matrix and shape norm | 729 | 370 | 14550ba6a |
| 294 | Kinetic form and momenta | 972 | 370 | 14550ba6a |
| 295 | Spatial curvature and vacuum term | 324 | 370 | 14550ba6a |
| 296 | Radial elimination and canonical form | 324 | 370 | 14550ba6a |
| 297 | Radial solution and variations | 738 | 370 | 14550ba6a |
| 298 | Gauge preservation and clock | 648 | 370 | 14550ba6a |
| 299 | Wall term and generator derivative | 729 | 370 | 14550ba6a |
| 300 | Cross-polarization limit | 162 | 370 | 14550ba6a |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 70  Calculations   301 to 325

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 301 | Profile energy and mixed derivative | 63 | 370 | 14550ba6a |
| 302 | Failure of the positive chart | 12 | 370 | 14550ba6a |
| 303 | Radial basis and summable weights | 72 | 370 | 14550ba6a |
| 304 | Gaussian normalization and ladder action | 256 | 370 | 14550ba6a |
| 305 | Joint residuals and compression | 81 | 370 | 14550ba6a |
| 306 | Time ordering and unitarity coefficients | 567 | 370 | 14550ba6a |
| 307 | Gaussian moments and excess noise | 28 | 370 | 14550ba6a |
| 308 | Tail cost at fixed quantum scale | 54 | 370 | 14550ba6a |
| 309 | Wall bound and resolution scaling | 180 | 370 | 14550ba6a |
| 310 | Ordered products and commutators | 247 | 370 | 14550ba6a |
| 311 | Translations and initial response | 405 | 370 | 14550ba6a |
| 312 | Finite-amplitude contrast | 260 | 370 | 14550ba6a |
| 313 | Open basis and canonical potential | 90 | 370 | 14550ba6a |
| 314 | Asymptotic angle and tail bounds | 156 | 370 | 14550ba6a |
| 315 | Open cross response and gauge failure | 23 | 370 | 14550ba6a |
| 316 | C³ taper and exhaustion | 17 | 370 | 14550ba6a |
| 317 | Overlap and isometry | 412 | 387 | 499c141e5 |
| 318 | Rejection and joint residuals | 243 | 387 | 499c141e5 |
| 319 | Triangular radial derivative | 145 | 387 | 499c141e5 |
| 320 | Monic norm and weight bounds | 33 | 387 | 499c141e5 |
| 321 | Gaussian volume and factorials | 148 | 387 | 499c141e5 |
| 322 | Interpolation and middle interval | 73 | 387 | 499c141e5 |
| 323 | Radial source and growth estimates | 27 | 387 | 499c141e5 |
| 324 | Compact blocks and tails | 2,032 | 387 | 499c141e5 |
| 325 | Propagation and cutoff comparison | 3,092 | 387 | 499c141e5 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 71  Calculations   326 to 350

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 326 | Normalized future generator | 324 | 387 | 499c141e5 |
| 327 | Adjacent occupations and Hermite moments | 26 | 387 | 499c141e5 |
| 328 | Polarization factors and product minor | 849 | 387 | 499c141e5 |
| 329 | Bare and measured ladder entries | 440 | 387 | 499c141e5 |
| 330 | Gaussian response and remainders | 256 | 387 | 499c141e5 |
| 331 | Extra occupied pair | 20 | 387 | 499c141e5 |
| 332 | Normalized mixed force | 256 | 387 | 499c141e5 |
| 333 | Vacuum rectangle and positive bound | 506 | 387 | 499c141e5 |
| 334 | Spatial filter and noise cost | 32 | 387 | 499c141e5 |
| 335 | Dependence on overlap probability | 192 | 387 | 499c141e5 |
| 336 | Old radial permutation and response | 80 | 406 | 992bd2bdc |
| 337 | Classical exterior-energy identity | 7,776 | 406 | 992bd2bdc |
| 338 | Gaussian kernel and test translations | 95 | 406 | 992bd2bdc |
| 339 | Canonical shift and adjoint | 226 | 406 | 992bd2bdc |
| 340 | Weighted tail and local pairing | 1,912 | 406 | 992bd2bdc |
| 341 | Radial integration and form bounds | 1,090 | 406 | 992bd2bdc |
| 342 | Inverse and time regularity | 243 | 406 | 992bd2bdc |
| 343 | Drift ordering and square bound | 832 | 406 | 992bd2bdc |
| 344 | Unsuppressed growth on phase states | 512 | 406 | 992bd2bdc |
| 345 | Clock and conservation identities | 2,192 | 406 | 992bd2bdc |
| 346 | Basis change and variational inverse | 576 | 406 | 992bd2bdc |
| 347 | Phase conjugation and small scale | 1,024 | 406 | 992bd2bdc |
| 348 | Exterior energy at late times | 1,536 | 406 | 992bd2bdc |
| 349 | Exact profile and mixed derivative | 35 | 406 | 992bd2bdc |
| 350 | Four corners and product test | 768 | 406 | 992bd2bdc |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 72  Calculations   351 to 375

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 351 | Short pulse and energy bounds | 1,024 | 406 | 992bd2bdc |
| 352 | Phase determinant and squared modulus | 243 | 406 | 992bd2bdc |
| 353 | Exact radial remainder | 42 | 406 | 992bd2bdc |
| 354 | Final apparatus completeness | 432 | 406 | 992bd2bdc |
| 355 | Positive quantum correction | 768 | 406 | 992bd2bdc |
| 356 | Old variation and phase energy | 240 | 428 | 5f03cc88c |
| 357 | Radial measure and classical split | 1,054 | 428 | 5f03cc88c |
| 358 | Density changes and root distance | 2,131 | 428 | 5f03cc88c |
| 359 | Dilation group and derivative | 596 | 428 | 5f03cc88c |
| 360 | Translation sign and phase | 768 | 428 | 5f03cc88c |
| 361 | Laplace example and axis sectors | 60 | 428 | 5f03cc88c |
| 362 | Window endpoints and moments | 284 | 428 | 5f03cc88c |
| 363 | Telescope and disjoint supports | 1,033 | 428 | 5f03cc88c |
| 364 | Symmetric translation and sine | 512 | 428 | 5f03cc88c |
| 365 | Integrals of both current bounds | 6 | 428 | 5f03cc88c |
| 366 | Squares and symmetric products | 768 | 428 | 5f03cc88c |
| 367 | Signed dilation and remainder | 8,448 | 428 | 5f03cc88c |
| 368 | Ordered series and inverse | 60 | 428 | 5f03cc88c |
| 369 | Conjugation, differences and sectors | 2,560 | 428 | 5f03cc88c |
| 370 | Classical momentum shift | 128 | 428 | 5f03cc88c |
| 371 | Two tails and bulk exponents | 12 | 428 | 5f03cc88c |
| 372 | Variational minimum | 128 | 428 | 5f03cc88c |
| 373 | Mixed energy and first derivative | 131 | 428 | 5f03cc88c |
| 374 | Pulse scale and phase determinant | 384 | 428 | 5f03cc88c |
| 375 | Finite-time product test | 1,024 | 428 | 5f03cc88c |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 73  Calculations   376 to 400

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 376 | Original unbounded signed slope | 432 | 444 | bdd5e858e |
| 377 | Join, derivative and sharp error | 384 | 444 | bdd5e858e |
| 378 | Two-channel spectral sum | 1,161 | 444 | bdd5e858e |
| 379 | Integrated current bound | 1,512 | 444 | bdd5e858e |
| 380 | Endpoint phase and shift sign | 864 | 444 | bdd5e858e |
| 381 | Commutation with the interaction | 35,028 | 444 | bdd5e858e |
| 382 | Shifted box and lower edge | 1,024 | 444 | bdd5e858e |
| 383 | Commutator slope and eigenstate test | 648 | 444 | bdd5e858e |
| 384 | Ordered series and limiting phase | 39 | 444 | bdd5e858e |
| 385 | Classical expectation error | 648 | 444 | bdd5e858e |
| 386 | Profile and radial derivative | 63 | 444 | bdd5e858e |
| 387 | Chart margin and energy estimate | 60 | 444 | bdd5e858e |
| 388 | Growth with radial scale R | 375 | 444 | bdd5e858e |
| 389 | Band agreement and unequal shifts | 24 | 444 | bdd5e858e |
| 390 | Product derivative and tensor test | 3,888 | 444 | bdd5e858e |
| 391 | Free product and mixed pulse | 2,628 | 444 | bdd5e858e |
| 392 | Endpoint ranges and kernel derivatives | 53 | 462 | 7ad666903 |
| 393 | Joint packet and purity | 168 | 462 | 7ad666903 |
| 394 | Rank-one residual and norm | 768 | 462 | 7ad666903 |
| 395 | Complex square and energy bound | 3,328 | 462 | 7ad666903 |
| 396 | Complement and exact edge | 2,064 | 462 | 7ad666903 |
| 397 | Least positive subtraction | 2,048 | 462 | 7ad666903 |
| 398 | Commutator cancellation | 192 | 462 | 7ad666903 |
| 399 | Evolution and phase | 524 | 462 | 7ad666903 |
| 400 | Classical overlap and error | 5,232 | 462 | 7ad666903 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 74  Calculations   401 to 425

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 401 | Late surface change | 128 | 462 | 7ad666903 |
| 402 | Cost of a fixed ray | 512 | 462 | 7ad666903 |
| 403 | Two-endpoint support test | 8,704 | 462 | 7ad666903 |
| 404 | Mixed pulse determinant | 512 | 462 | 7ad666903 |
| 405 | Weak binding inequalities | 544 | 462 | 7ad666903 |
| 406 | Independent two-level root | 176 | 462 | 7ad666903 |
| 407 | Shifted inverse and gap | 192 | 462 | 7ad666903 |
| 408 | Characteristic motion and radial derivative | 1,600 | 481 | 245643574 |
| 409 | Fixed-radius variation and velocity | 1,200 | 481 | 245643574 |
| 410 | Momentum pairing and inverse | 1,200 | 481 | 245643574 |
| 411 | Sign of the energy correction | 525 | 481 | 245643574 |
| 412 | Radial integral and end cancellation | 925 | 481 | 245643574 |
| 413 | Positive density and chart failure | 801 | 481 | 245643574 |
| 414 | Reference energy and scaling | 1,325 | 481 | 245643574 |
| 415 | Two separated waves | 513 | 481 | 245643574 |
| 416 | Fourier energy and symplectic pairing | 800 | 481 | 245643574 |
| 417 | Particle removal and vacuum | 1,166 | 481 | 245643574 |
| 418 | Weyl phases and coherent variance | 864 | 481 | 245643574 |
| 419 | Positive factors and kernel | 1,600 | 481 | 245643574 |
| 420 | Soft shells and phase composition | 1,208 | 481 | 245643574 |
| 421 | Exponential and creation residuals | 1,375 | 481 | 245643574 |
| 422 | Slow scale and error bounds | 928 | 481 | 245643574 |
| 423 | Probe separation and mixed increment | 925 | 481 | 245643574 |
| 424 | Nonconstant ratios and scaling | 864 | 481 | 245643574 |
| 425 | Identity map with nonzero velocity | 925 | 481 | 245643574 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 75  Calculations   426 to 450

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 426 | Lift of the empty sector | 1,792 | 481 | 245643574 |
| 427 | Frozen energy and dual probes | 1,200 | 501 | 2469bbd5c |
| 428 | Weyl phase and associativity | 1,200 | 501 | 2469bbd5c |
| 429 | Frequency separation | 3,600 | 501 | 2469bbd5c |
| 430 | Vacuum differential equation | 1,600 | 501 | 2469bbd5c |
| 431 | Disjoint frequency bins | 956 | 501 | 2469bbd5c |
| 432 | Reciprocal fluctuations | 900 | 501 | 2469bbd5c |
| 433 | Linearized shear generator | 2,400 | 501 | 2469bbd5c |
| 434 | Rotation in conformal time | 3,600 | 501 | 2469bbd5c |
| 435 | Direct and transposed resonance | 3,600 | 501 | 2469bbd5c |
| 436 | Limiting norm defect | 900 | 501 | 2469bbd5c |
| 437 | Nonlinear energy ratios | 1,025 | 501 | 2469bbd5c |
| 438 | Weighted displacement | 960 | 501 | 2469bbd5c |
| 439 | Exponential word bounds | 1,210 | 501 | 2469bbd5c |
| 440 | Three positive forms | 6,400 | 501 | 2469bbd5c |
| 441 | Kernels and polar factors | 3,400 | 501 | 2469bbd5c |
| 442 | Square-root residual | 2,960 | 501 | 2469bbd5c |
| 443 | Reversed product residual | 2,160 | 501 | 2469bbd5c |
| 444 | Distinct ground rays | 1,425 | 501 | 2469bbd5c |
| 445 | Spectator matrix element | 925 | 501 | 2469bbd5c |
| 446 | Coherent polarization | 925 | 501 | 2469bbd5c |
| 447 | Generators of stretch and shear | 2,000 | 521 | 4c9cef20e |
| 448 | Length growth and both bounds | 1,200 | 521 | 4c9cef20e |
| 449 | Transfer products and inverse | 3,700 | 521 | 4c9cef20e |
| 450 | Metric and complex structure | 2,000 | 521 | 4c9cef20e |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 76  Calculations   451 to 475

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 451 | Dual pairing and oriented area | 250 | 521 | 4c9cef20e |
| 452 | Rotation and two endpoint charts | 1,500 | 521 | 4c9cef20e |
| 453 | Tensor phases and norm | 500 | 521 | 4c9cef20e |
| 454 | Pullback of all linear probes | 750 | 521 | 4c9cef20e |
| 455 | High frequency and weak limits | 1,050 | 521 | 4c9cef20e |
| 456 | Residual shear after freezing | 2,000 | 521 | 4c9cef20e |
| 457 | Resonance excess | 800 | 521 | 4c9cef20e |
| 458 | Positive rotation rate | 800 | 521 | 4c9cef20e |
| 459 | Hamiltonian of the chart | 3,200 | 521 | 4c9cef20e |
| 460 | Log separation and zero label | 1,200 | 521 | 4c9cef20e |
| 461 | Positive removal form | 1,600 | 521 | 4c9cef20e |
| 462 | Unitary evolution and phase shift | 4,000 | 521 | 4c9cef20e |
| 463 | Soft stretch packet | 800 | 521 | 4c9cef20e |
| 464 | Transition with an extra wave | 1,200 | 521 | 4c9cef20e |
| 465 | Coherent error bounds | 1,200 | 521 | 4c9cef20e |
| 466 | Return to the Einstein energy | 1,200 | 521 | 4c9cef20e |
| 467 | Hamilton equation and normalization | 450 | 546 | 351588717 |
| 468 | State and probe pairing | 450 | 546 | 351588717 |
| 469 | Static ripple and initial slope | 450 | 546 | 351588717 |
| 470 | Radial first variation | 675 | 546 | 351588717 |
| 471 | Compact test estimates | 450 | 546 | 351588717 |
| 472 | Orthogonal separation | 450 | 546 | 351588717 |
| 473 | Product derivatives | 1,125 | 546 | 351588717 |
| 474 | Force and pair cancellation | 3,150 | 546 | 351588717 |
| 475 | Real Taylor correction | 900 | 546 | 351588717 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 77  Calculations   476 to 500

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 476 | Phase derivatives | 900 | 546 | 351588717 |
| 477 | Clock change and rotation | 675 | 546 | 351588717 |
| 478 | Perturbation estimates | 1,125 | 546 | 351588717 |
| 479 | Displacement and phase sign | 450 | 546 | 351588717 |
| 480 | Ordered Weyl words | 450 | 546 | 351588717 |
| 481 | Sector sums and tails | 1,752 | 546 | 351588717 |
| 482 | Pair creation tensor | 2,925 | 546 | 351588717 |
| 483 | Coherent scalar phase | 675 | 546 | 351588717 |
| 484 | Integrated error | 477 | 546 | 351588717 |
| 485 | Probe moments and schedule | 477 | 546 | 351588717 |
| 486 | Phase readout | 450 | 546 | 351588717 |
| 487 | Ordered products | 1,800 | 546 | 351588717 |
| 488 | Residual comparison | 450 | 546 | 351588717 |
| 489 | Stationary counterexample | 2,250 | 546 | 351588717 |
| 490 | Free control and deviations | 900 | 546 | 351588717 |
| 491 | Canonical weights | 450 | 569 | 81f09be1c |
| 492 | Strain and elliptic symbol | 1,575 | 569 | 81f09be1c |
| 493 | Current and integrating factor | 450 | 569 | 81f09be1c |
| 494 | Variation at the open end | 1,975 | 569 | 81f09be1c |
| 495 | Transport adjoint and force | 675 | 569 | 81f09be1c |
| 496 | Differentiated velocity | 675 | 569 | 81f09be1c |
| 497 | Symmetry and common speed | 13,050 | 569 | 81f09be1c |
| 498 | Weight algebra and integrability | 675 | 569 | 81f09be1c |
| 499 | Gradients of radial coefficients | 450 | 569 | 81f09be1c |
| 500 | Adjoint smoothing | 1,125 | 569 | 81f09be1c |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 78  Calculations   501 to 525

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 501 | Cutoff product rules | 675 | 569 | 81f09be1c |
| 502 | Energy and commutator terms | 1,800 | 569 | 81f09be1c |
| 503 | Difference and growth factors | 450 | 569 | 81f09be1c |
| 504 | Two kernel errors | 900 | 569 | 81f09be1c |
| 505 | Active projection and cutoff | 1,125 | 569 | 81f09be1c |
| 506 | Residual and axis recovery | 450 | 569 | 81f09be1c |
| 507 | Nonlinear shear source | 450 | 569 | 81f09be1c |
| 508 | Kernel commutators | 3,175 | 569 | 81f09be1c |
| 509 | Gaussian second moments | 450 | 569 | 81f09be1c |
| 510 | Compression inequality | 450 | 569 | 81f09be1c |
| 511 | Norm cancellation and spread | 450 | 569 | 81f09be1c |
| 512 | Threshold and energy error | 1,075 | 569 | 81f09be1c |
| 513 | Quadrature and phase estimates | 2,550 | 569 | 81f09be1c |
| 514 | Mean square and probability | 450 | 569 | 81f09be1c |
| 515 | Annular expansion and projection | 1,350 | 591 | e009f95af |
| 516 | Current and weight bounds | 450 | 591 | e009f95af |
| 517 | Volume and dimension recurrence | 261 | 591 | e009f95af |
| 518 | Collapse and phase shift | 450 | 591 | e009f95af |
| 519 | End decomposition | 450 | 591 | e009f95af |
| 520 | Oscillator polynomial action | 900 | 591 | e009f95af |
| 521 | Gradient and virial | 450 | 591 | e009f95af |
| 522 | Inclusion and omission | 2,250 | 591 | e009f95af |
| 523 | Finite list normalization | 464 | 591 | e009f95af |
| 524 | Compression variance | 225 | 591 | e009f95af |
| 525 | Norm derivative | 225 | 591 | e009f95af |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 79  Calculations   526 to 550

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 526 | Products and evolution comparison | 900 | 591 | e009f95af |
| 527 | Coherent moments | 450 | 591 | e009f95af |
| 528 | Moment bounds | 450 | 591 | e009f95af |
| 529 | Momentum reversal | 225 | 591 | e009f95af |
| 530 | Large gradient interval | 675 | 591 | e009f95af |
| 531 | Connected energy | 450 | 591 | e009f95af |
| 532 | Phase sum and transpose minor | 2,475 | 591 | e009f95af |
| 533 | Operator norm comparison | 675 | 591 | e009f95af |
| 534 | Vacuum dependence | 1,125 | 591 | e009f95af |
| 535 | Absent channel | 2,025 | 591 | e009f95af |
| 536 | Reading error and tails | 450 | 591 | e009f95af |
| 537 | Centered input variance | 458 | 616 | 1eb9da147 |
| 538 | Vacuum Hessian and mass | 225 | 616 | 1eb9da147 |
| 539 | Nine raises and tail power | 377 | 616 | 1eb9da147 |
| 540 | Weights and scale | 458 | 616 | 1eb9da147 |
| 541 | Lapse variations | 225 | 616 | 1eb9da147 |
| 542 | Third derivatives | 458 | 616 | 1eb9da147 |
| 543 | Bounded response | 458 | 616 | 1eb9da147 |
| 544 | Energy cancellation | 1,808 | 616 | 1eb9da147 |
| 545 | Flow comparison | 908 | 616 | 1eb9da147 |
| 546 | Two-dimensional slicing | 1,133 | 616 | 1eb9da147 |
| 547 | Grid and encounter powers | 233 | 616 | 1eb9da147 |
| 548 | Symplectic packet transport | 1,350 | 616 | 1eb9da147 |
| 549 | Reading covariance | 233 | 616 | 1eb9da147 |
| 550 | Vacuum projections | 2,033 | 616 | 1eb9da147 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 80  Calculations   551 to 575

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 551 | Quadratic shift and remainder | 683 | 616 | 1eb9da147 |
| 552 | Largest-index tails | 233 | 616 | 1eb9da147 |
| 553 | Mixed tail remainder | 241 | 616 | 1eb9da147 |
| 554 | Unitary comparison | 458 | 616 | 1eb9da147 |
| 555 | Phase estimates | 233 | 616 | 1eb9da147 |
| 556 | Metric quotient and rate | 233 | 616 | 1eb9da147 |
| 557 | Ordered products | 908 | 616 | 1eb9da147 |
| 558 | Shear and summability | 458 | 616 | 1eb9da147 |
| 559 | No translation | 450 | 648 | b23f8c6ee |
| 560 | Response multiplier | 450 | 648 | b23f8c6ee |
| 561 | Radial divergence | 450 | 648 | b23f8c6ee |
| 562 | Strip estimate | 235 | 648 | b23f8c6ee |
| 563 | Coefficient extraction | 615 | 648 | b23f8c6ee |
| 564 | Profile integral | 285 | 648 | b23f8c6ee |
| 565 | Lower margin | 225 | 648 | b23f8c6ee |
| 566 | First transition | 1,350 | 648 | b23f8c6ee |
| 567 | Quadratic correction | 1,125 | 648 | b23f8c6ee |
| 568 | Auxiliary ladder | 225 | 648 | b23f8c6ee |
| 569 | Row bound | 228 | 648 | b23f8c6ee |
| 570 | Gram form | 228 | 648 | b23f8c6ee |
| 571 | Mass cancellation | 903 | 648 | b23f8c6ee |
| 572 | Low occupations | 1,728 | 648 | b23f8c6ee |
| 573 | Moving remainder | 1,344 | 648 | b23f8c6ee |
| 574 | Derivative of a square | 1,728 | 648 | b23f8c6ee |
| 575 | Sector exchange | 225 | 648 | b23f8c6ee |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 81  Calculations   576 to 600

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 576 | Centered moments | 268 | 648 | b23f8c6ee |
| 577 | Reading expansion | 420 | 648 | b23f8c6ee |
| 578 | Taylor remainder | 231 | 648 | b23f8c6ee |
| 579 | Extra modes | 231 | 648 | b23f8c6ee |
| 580 | Mixed error | 231 | 648 | b23f8c6ee |
| 581 | Norm transport | 228 | 648 | b23f8c6ee |
| 582 | Ordered probes | 903 | 648 | b23f8c6ee |
| 583 | Metric quotient | 237 | 648 | b23f8c6ee |
| 584 | Axis force | 225 | 648 | b23f8c6ee |
| 585 | Shear strain and force | 450 | 674 | 00d516923 |
| 586 | First inclusion amplitude | 450 | 674 | 00d516923 |
| 587 | Heat kernel and taper | 225 | 674 | 00d516923 |
| 588 | Weighted principal pairing | 1,800 | 674 | 00d516923 |
| 589 | Adjoint force | 225 | 674 | 00d516923 |
| 590 | Current response | 225 | 674 | 00d516923 |
| 591 | Subpower scale | 225 | 674 | 00d516923 |
| 592 | Gaussian monomials | 385 | 674 | 00d516923 |
| 593 | Two weights and symmetry | 1,800 | 674 | 00d516923 |
| 594 | Isometric comparison | 225 | 674 | 00d516923 |
| 595 | Moving annihilator | 610 | 674 | 00d516923 |
| 596 | Ordered product rule | 1,220 | 674 | 00d516923 |
| 597 | Squared column sum | 225 | 674 | 00d516923 |
| 598 | Sixth reading moment | 234 | 674 | 00d516923 |
| 599 | Oscillator weight | 234 | 674 | 00d516923 |
| 600 | Generator comparison | 900 | 674 | 00d516923 |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 82  Calculations   601 to 625

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 601 | Error powers | 237 | 674 | 00d516923 |
| 602 | Phase and energy products | 900 | 674 | 00d516923 |
| 603 | Radial reconstruction | 225 | 674 | 00d516923 |
| 604 | Connected charge | 225 | 674 | 00d516923 |
| 605 | Momentum and phase slopes | 450 | 674 | 00d516923 |
| 606 | Later inclusion and powers | 456 | 703 | 7505d84ce |
| 607 | Oscillator sums and scale | 251 | 703 | 7505d84ce |
| 608 | Vacuum atom correction | 225 | 703 | 7505d84ce |
| 609 | Projection block | 900 | 703 | 7505d84ce |
| 610 | Compression commutator | 900 | 703 | 7505d84ce |
| 611 | Taylor difference and powers | 231 | 703 | 7505d84ce |
| 612 | First two levels | 999 | 703 | 7505d84ce |
| 613 | Bracket orientation | 225 | 703 | 7505d84ce |
| 614 | Disk derivative | 450 | 703 | 7505d84ce |
| 615 | Positive mass comparison | 225 | 703 | 7505d84ce |
| 616 | Moving tube | 225 | 703 | 7505d84ce |
| 617 | Oscillator square | 225 | 703 | 7505d84ce |
| 618 | Weighted radial derivative | 225 | 703 | 7505d84ce |
| 619 | Square differences | 225 | 703 | 7505d84ce |
| 620 | Radial adjoint pairing | 450 | 703 | 7505d84ce |
| 621 | Weighted error derivative | 225 | 703 | 7505d84ce |
| 622 | Logarithm margin | 225 | 703 | 7505d84ce |
| 623 | Phase product | 225 | 703 | 7505d84ce |
| 624 | Slope comparison | 225 | 703 | 7505d84ce |
| 625 | Vacuum square | 225 | 703 | 7505d84ce |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 83  Calculations   626 to 650

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 626 | Zero linear force and costs | 2,031 | 703 | 7505d84ce |
| 627 | Vacuum exponential tilt | 225 | 703 | 7505d84ce |
| 628 | Rotation and chord | 1,350 | 703 | 7505d84ce |
| 629 | Number regularization | 900 | 703 | 7505d84ce |
| 630 | Convexity margin | 225 | 703 | 7505d84ce |
| 631 | Occupation blocks | 900 | 729 | 2bbfec5da |
| 632 | Activation and powers | 231 | 729 | 2bbfec5da |
| 633 | Excess occupation | 225 | 729 | 2bbfec5da |
| 634 | Radius fluctuations | 450 | 729 | 2bbfec5da |
| 635 | Weighted generator | 903 | 729 | 2bbfec5da |
| 636 | Band estimates | 228 | 729 | 2bbfec5da |
| 637 | Transport product | 225 | 729 | 2bbfec5da |
| 638 | Angle factors | 906 | 729 | 2bbfec5da |
| 639 | Gamma tilt | 225 | 729 | 2bbfec5da |
| 640 | Radial second moment | 228 | 729 | 2bbfec5da |
| 641 | Moving exponent | 231 | 729 | 2bbfec5da |
| 642 | Two escape thresholds | 234 | 729 | 2bbfec5da |
| 643 | Norm transfer | 228 | 729 | 2bbfec5da |
| 644 | Rare-event bound | 228 | 729 | 2bbfec5da |
| 645 | Exponential and time powers | 228 | 729 | 2bbfec5da |
| 646 | Quadratic derivative | 225 | 729 | 2bbfec5da |
| 647 | Opposite signs | 225 | 729 | 2bbfec5da |
| 648 | Rare number vector | 678 | 729 | 2bbfec5da |
| 649 | Number and outer powers | 234 | 756 | 267e2ce8d |
| 650 | Projection forcing | 906 | 756 | 267e2ce8d |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 84  Calculations   651 to 666

**EVIDENCE   /   SIX IMPLEMENTATIONS**

Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.

| ID | Test performed | Count | M | Object |
|---|---|---|---|---|
| 651 | Tilt and square margin | 453 | 756 | 267e2ce8d |
| 652 | Scalar mass square | 225 | 756 | 267e2ce8d |
| 653 | Taylor and cutoff orders | 231 | 756 | 267e2ce8d |
| 654 | Gaussian kernel | 225 | 756 | 267e2ce8d |
| 655 | Double commutator | 903 | 756 | 267e2ce8d |
| 656 | Tensor squares | 225 | 756 | 267e2ce8d |
| 657 | Projection defects | 225 | 756 | 267e2ce8d |
| 658 | Projection splitting | 1,800 | 756 | 267e2ce8d |
| 659 | Plane mass bracket | 225 | 756 | 267e2ce8d |
| 660 | Atom and vacuum block | 900 | 756 | 267e2ce8d |
| 661 | Gradient square margin | 228 | 756 | 267e2ce8d |
| 662 | Commutator of powers | 1,803 | 756 | 267e2ce8d |
| 663 | Vacuum mixture | 228 | 756 | 267e2ce8d |
| 664 | Leakage orders | 228 | 756 | 267e2ce8d |
| 665 | Moment interpolation | 453 | 756 | 267e2ce8d |
| 666 | Rare first mode | 453 | 756 | 267e2ce8d |

These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.

## 85  Files   1 to 19

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| .github/workflows/hard-rules.yml | A 13 | - |
| .gitignore | A 10 | - |
| AGENTS.md | A 11  M 13 | - |
| CLAUDE.md | A 11  M 13 | - |
| LICENSE | A 1 | - |
| MASTER-provenance.md | A 9  D 10 | - |
| MASTER-provenance.pdf | A 9  D 10 | - |
| MASTER-provenance.tex | A 9  D 10 | - |
| Makefile | A 10  M 11 | - |
| README.md | A 10  M 11, 13, 16, 19, 21, 23, 25, 29-50 | M 1-10 |
| STOP-provenance.md | A 6  D 10 | - |
| STOP-provenance.pdf | A 6  D 10 | - |
| STOP-provenance.tex | A 6  D 10 | - |
| archive/2026-12-24-amplitude-stop/STOP-provenance.md | A 14 | - |
| archive/2026-12-24-amplitude-stop/STOP-provenance.pdf | A 14 | - |
| archive/2026-12-24-amplitude-stop/STOP-provenance.tex | A 14 | - |
| archive/2026-12-24-amplitude-stop/stop-claims.json | A 14 | - |
| archive/2026-12-24-amplitude-stop/stop-record.py | A 14 | - |
| archive/2026-12-24-stop/STOP-provenance.md | A 10 | - |

## 86  Files   20 to 38

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| archive/2026-12-24-stop/STOP-provenance.pdf | A 10 | - |
| archive/2026-12-24-stop/STOP-provenance.tex | A 10 | - |
| archive/2026-12-24-stop/stop-check.py | A 10 | - |
| archive/2026-12-24-stop/stop-claims.json | A 10 | - |
| archive/2026-12-24-stop/stop-record.py | A 10 | - |
| archive/2026-12-24-stop/stop-run.txt | A 10 | - |
| archive/2026-12-24-translation-stop/STOP-provenance.md | A 18 | - |
| archive/2026-12-24-translation-stop/STOP-provenance.pdf | A 18 | - |
| archive/2026-12-24-translation-stop/STOP-provenance.tex | A 18 | - |
| archive/2026-12-24-translation-stop/stop-claims.json | A 18 | - |
| archive/2026-12-24-translation-stop/stop-record.py | A 18 | - |
| auto_push_every_60s.sh | A 2  D 10 | - |
| build.sh | A 9  D 10 | - |
| checks/c/CMakeLists.txt | A 3 | - |
| checks/c/main.c | A 3  M 26, 30-50 | M 1-10 |
| checks/cpp/main.cpp | A 3  M 32 | - |
| checks/evidence/claims.json | A 10  M 11-13, 15-17, 19-50 | M 1-10 |
| checks/evidence/rules.sha256 | A 11  M 13, 19 | - |
| checks/evidence/run.txt | A 10  M 12, 15, 17, 20, 22, 24, 26-28, 30-50 | M 1-10 |

## 87  Files   39 to 57

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| checks/mathematica/main.wls | A 3  M 4, 7-8, 12, 15, 17, 20, 22, 24, 26-28, 30-50 | M 1-10 |
| checks/program.py | A 3  M 4, 7-8, 12, 15, 17, 20, 22, 24, 26-28, 30-50 | M 1-10 |
| checks/python/main.py | A 3 | - |
| checks/ruby/main.rb | A 3 | - |
| checks/run.txt | A 3  M 4, 7-8  D 10 | - |
| checks/rust/Cargo.lock | A 3 | - |
| checks/rust/Cargo.toml | A 3 | - |
| checks/rust/src/main.rs | A 3 | - |
| checks/source-review.py | A 7  D 10 | - |
| claims.json | A 9  D 10 | - |
| context-proposed.md | A 9  D 10 | - |
| context-proposed.pdf | A 9  D 10 | - |
| context-proposed.tex | A 9  D 10 | - |
| docs/MASTER-provenance.md | A 10  M 11, 16, 19, 21, 23, 25, 29-50 | M 1-10 |
| docs/MASTER-provenance.pdf | A 10  M 11, 16, 19, 21, 23, 25, 29-50 | M 1-10 |
| docs/MASTER-provenance.tex | A 10  M 11, 16, 19, 21, 23, 25, 29-50 | M 1-10 |
| docs/all-energy-gravity.md | A 30 | A 1-10 |
| docs/all-energy-gravity.pdf | A 30 | A 1-10 |
| docs/all-energy-gravity.tex | A 30 | A 1-10 |

## 88  Files   58 to 76

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/constraint-repair.md | A 30 | A 1-10 |
| docs/constraint-repair.pdf | A 30 | A 1-10 |
| docs/constraint-repair.tex | A 30 | A 1-10 |
| docs/context-proposed.md | A 10  M 11, 16, 19, 21, 23, 25, 29, 32-50 | - |
| docs/context-proposed.pdf | A 10  M 11, 16, 19, 21, 23, 25, 29, 32-50 | - |
| docs/context-proposed.tex | A 10  M 11, 16, 19, 21, 23, 25, 29, 32-50 | - |
| docs/correlated-gravity/checks.json | A 31  M 32-50 | A 7-10 |
| docs/correlated-gravity/correlated-gravity.md | A 31 | A 7-10 |
| docs/correlated-gravity/correlated-gravity.pdf | A 31 | A 7-10 |
| docs/correlated-gravity/correlated-gravity.tex | A 31 | A 7-10 |
| docs/correlated-gravity/correlation-provenance.md | A 31 | A 7-10 |
| docs/correlated-gravity/correlation-provenance.pdf | A 31 | A 7-10 |
| docs/correlated-gravity/correlation-provenance.tex | A 31 | A 7-10 |
| docs/einstein-evolution.md | A 30 | A 1-10 |
| docs/einstein-evolution.pdf | A 30 | A 1-10 |
| docs/einstein-evolution.tex | A 30 | A 1-10 |
| docs/elastic-collapse/checks.json | A 31  M 32-50 | A 4-10 |
| docs/elastic-collapse/elastic-collapse.md | A 31 | A 4-10 |
| docs/elastic-collapse/elastic-collapse.pdf | A 31 | A 4-10 |

## 89  Files   77 to 95

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/elastic-collapse/elastic-collapse.tex | A 31 | A 4-10 |
| docs/elastic-collapse/elastic-provenance.md | A 31 | A 4-10 |
| docs/elastic-collapse/elastic-provenance.pdf | A 31 | A 4-10 |
| docs/elastic-collapse/elastic-provenance.tex | A 31 | A 4-10 |
| docs/figures/bare-disk.png | A 48 | - |
| docs/figures/bare-log.png | A 48 | - |
| docs/figures/bare-tail.png | A 48 | - |
| docs/figures/bare-turn.png | A 48 | - |
| docs/figures/bare-weights.png | A 48 | - |
| docs/figures/bracketings.png | A 10 | - |
| docs/figures/cell-delay.png | A 31 | A 10 |
| docs/figures/cell-domain.png | A 31 | A 10 |
| docs/figures/cell-energy.png | A 31 | A 10 |
| docs/figures/cell-residual.png | A 31 | A 10 |
| docs/figures/constraint-clock.png | A 30 | A 1-10 |
| docs/figures/constraint-flat.png | A 30 | A 1-10 |
| docs/figures/constraint-wave.png | A 30 | A 1-10 |
| docs/figures/correlation-bell.png | A 31 | A 7-10 |
| docs/figures/correlation-moments.png | A 31 | A 7-10 |

## 90  Files   96 to 114

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/figures/correlation-wave.png | A 31 | A 7-10 |
| docs/figures/cylinder-flow.png | A 33 | - |
| docs/figures/cylinder-limits.png | A 33 | - |
| docs/figures/cylinder-open.png | A 33 | - |
| docs/figures/cylinder-response.png | A 33 | - |
| docs/figures/division-table.png | A 10 | - |
| docs/figures/elastic-orbit.png | A 31 | A 4-10 |
| docs/figures/elastic-scale.png | A 31 | A 4-10 |
| docs/figures/elastic-waves.png | A 31 | A 4-10 |
| docs/figures/energy-constraint.png | A 30 | A 1-10 |
| docs/figures/energy-reflection.png | A 19 | - |
| docs/figures/energy-response.png | A 30 | A 1-10 |
| docs/figures/energy-spectrum.png | A 30 | A 1-10 |
| docs/figures/excess-bands.png | A 50 | - |
| docs/figures/excess-defect.png | A 50 | - |
| docs/figures/excess-energy.png | A 50 | - |
| docs/figures/excess-orders.png | A 50 | - |
| docs/figures/excess-rare.png | A 50 | - |
| docs/figures/fiber-balance.png | A 41 | - |

## 91  Files   115 to 133

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/figures/fiber-excess.png | A 41 | - |
| docs/figures/fiber-square.png | A 41 | - |
| docs/figures/field-corners.png | A 35 | - |
| docs/figures/field-order.png | A 35 | - |
| docs/figures/field-phase.png | A 35 | - |
| docs/figures/finite-pulse.png | A 36 | - |
| docs/figures/finite-rings.png | A 36 | - |
| docs/figures/finite-sine.png | A 36 | - |
| docs/figures/finite-state.png | A 36 | - |
| docs/figures/fixed-phases.png | A 44 | - |
| docs/figures/fixed-reversal.png | A 44 | - |
| docs/figures/fixed-slots.png | A 44 | - |
| docs/figures/fixed-volume.png | A 44 | - |
| docs/figures/floor-classical.png | A 37 | - |
| docs/figures/floor-law.png | A 37 | - |
| docs/figures/floor-mixing.png | A 37 | - |
| docs/figures/floor-shift.png | A 37 | - |
| docs/figures/flow-kasner.png | A 30 | A 1-10 |
| docs/figures/flow-source.png | A 30 | A 1-10 |

## 92  Files   134 to 152

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/figures/flow-tide.png | A 30 | A 1-10 |
| docs/figures/frame-balance.png | A 39 | - |
| docs/figures/frame-response.png | A 39 | - |
| docs/figures/frame-soft.png | A 39 | - |
| docs/figures/gravity-angles.png | A 30 | A 1-10 |
| docs/figures/gravity-test.png | A 30 | A 1-10 |
| docs/figures/ground-cost.png | A 38 | - |
| docs/figures/ground-gap.png | A 38 | - |
| docs/figures/ground-packets.png | A 38 | - |
| docs/figures/ground-root.png | A 38 | - |
| docs/figures/lambda-charge.png | A 32 | - |
| docs/figures/lambda-core.png | A 32 | - |
| docs/figures/lambda-horizons.png | A 32 | - |
| docs/figures/lambda-laboratory.png | A 32 | - |
| docs/figures/lambda-signals.png | A 32 | - |
| docs/figures/launch-ball.png | A 45 | - |
| docs/figures/launch-grid.png | A 45 | - |
| docs/figures/launch-rates.png | A 45 | - |
| docs/figures/launch-tail.png | A 45 | - |

## 93  Files   153 to 171

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/figures/loom-array.png | A 25 | - |
| docs/figures/loom-coupling.png | A 29 | - |
| docs/figures/loom-curvature.png | A 21 | - |
| docs/figures/loom-detector.png | A 21 | - |
| docs/figures/loom-exchange.png | A 23 | - |
| docs/figures/loom-lift.png | A 21 | - |
| docs/figures/loom-magnet.png | A 29 | - |
| docs/figures/loom-norm.png | A 23 | - |
| docs/figures/loom-physical-form.png | A 25 | - |
| docs/figures/loom-pulse.png | A 25 | - |
| docs/figures/loom-range.png | A 21 | - |
| docs/figures/loom-seam.png | A 21 | - |
| docs/figures/loom-sidebands.png | A 29 | - |
| docs/figures/loom-sphere.png | A 29 | - |
| docs/figures/loom-warp.png | A 21 | - |
| docs/figures/metric-budget.png | A 31 | A 8-10 |
| docs/figures/metric-locality.png | A 31 | A 8-10 |
| docs/figures/metric-mass.png | A 31 | A 8-10 |
| docs/figures/moment-buffer.png | A 49 | - |

## 94  Files   172 to 190

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/figures/moment-count.png | A 49 | - |
| docs/figures/moment-powers.png | A 49 | - |
| docs/figures/moment-slope.png | A 49 | - |
| docs/figures/moment-window.png | A 49 | - |
| docs/figures/neutral-noise.png | A 31 | A 5-10 |
| docs/figures/neutral-pulse.png | A 31 | A 5-10 |
| docs/figures/neutral-spacing.png | A 31 | A 5-10 |
| docs/figures/norm-sections.png | A 10 | - |
| docs/figures/path-contrast.png | A 42 | - |
| docs/figures/path-sectors.png | A 42 | - |
| docs/figures/path-separate.png | A 42 | - |
| docs/figures/path-windows.png | A 42 | - |
| docs/figures/polarizations.png | A 10 | - |
| docs/figures/quant-frozen.png | A 40 | - |
| docs/figures/quant-orders.png | A 40 | - |
| docs/figures/quant-turn.png | A 40 | - |
| docs/figures/regular-errors.png | A 47 | - |
| docs/figures/regular-law.png | A 47 | - |
| docs/figures/regular-scale.png | A 47 | - |

## 95  Files   191 to 209

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/figures/regular-slope.png | A 47 | - |
| docs/figures/sharp-choice.png | A 34 | - |
| docs/figures/sharp-overlap.png | A 34 | - |
| docs/figures/sharp-tests.png | A 34 | - |
| docs/figures/single-bond.png | A 46 | - |
| docs/figures/single-powers.png | A 46 | - |
| docs/figures/single-saddle.png | A 46 | - |
| docs/figures/single-split.png | A 46 | - |
| docs/figures/slice-adjoint.png | A 43 | - |
| docs/figures/slice-decay.png | A 43 | - |
| docs/figures/slice-noise.png | A 43 | - |
| docs/figures/slice-rings.png | A 43 | - |
| docs/figures/spin-actions.png | A 10 | - |
| docs/figures/tensor-decay.png | A 31 | A 6-10 |
| docs/figures/tensor-mixture.png | A 31 | A 6-10 |
| docs/figures/tensor-slice.png | A 31 | A 6-10 |
| docs/figures/trap-branches.png | A 31 | A 3-10 |
| docs/figures/trap-phase.png | A 31 | A 3-10 |
| docs/figures/trap-response.png | A 31 | A 3-10 |

## 96  Files   210 to 228

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/figures/wave-clock.png | A 31 | A 9-10 |
| docs/figures/wave-cone.png | A 31 | A 9-10 |
| docs/figures/wave-stability.png | A 31 | A 9-10 |
| docs/figures/wave-support.png | A 31 | A 9-10 |
| docs/full-metric/cell-provenance.md | A 31 | A 10 |
| docs/full-metric/cell-provenance.pdf | A 31 | A 10 |
| docs/full-metric/cell-provenance.tex | A 31 | A 10 |
| docs/full-metric/checks.json | A 31  M 32-50 | A 10 |
| docs/full-metric/full-metric.md | A 31 | A 10 |
| docs/full-metric/full-metric.pdf | A 31 | A 10 |
| docs/full-metric/full-metric.tex | A 31 | A 10 |
| docs/guide/HARD-RULES.md | A 11  M 13, 19 | - |
| docs/guide/HARD-RULES.pdf | A 11  M 13, 19 | - |
| docs/guide/HARD-RULES.tex | A 11  M 13, 19 | - |
| docs/guide/README.pdf | A 10  M 11, 13, 16, 19, 21, 23, 25, 29-50 | M 1-10 |
| docs/guide/README.tex | A 10  M 11, 13, 16, 19, 21, 23, 25, 29-50 | M 1-10 |
| docs/guide/agent-instructions.pdf | A 11  M 13 | - |
| docs/guide/agent-instructions.tex | A 11  M 13 | - |
| docs/kernel-handoff.md | A 30 | A 1-10 |

## 97  Files   229 to 247

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/kernel-handoff.pdf | A 30 | A 1-10 |
| docs/kernel-handoff.tex | A 30 | A 1-10 |
| docs/locality-and-collapse/context-builder-main-e884a5677b0b.zip | A 30 | A 2-10 |
| docs/locality-and-collapse/figures/collapse-bound.png | A 30 | A 1-10 |
| docs/locality-and-collapse/figures/collapse-pairs.png | A 30 | A 1-10 |
| docs/locality-and-collapse/figures/collapse-rays.png | A 30 | A 1-10 |
| docs/locality-and-collapse/locality-and-collapse.md | A 30  M 31 | A 1-10 |
| docs/locality-and-collapse/locality-and-collapse.pdf | A 30  M 31 | A 1-10 |
| docs/locality-and-collapse/locality-and-collapse.tex | A 30  M 31 | A 1-10 |
| docs/locality-and-collapse/provenance.json | A 30  M 31-50 | A 1-10 |
| docs/neutral-collapse/checks.json | A 31  M 32-50 | A 5-10 |
| docs/neutral-collapse/neutral-collapse.md | A 31 | A 5-10 |
| docs/neutral-collapse/neutral-collapse.pdf | A 31 | A 5-10 |
| docs/neutral-collapse/neutral-collapse.tex | A 31 | A 5-10 |
| docs/neutral-collapse/neutral-provenance.md | A 31 | A 5-10 |
| docs/neutral-collapse/neutral-provenance.pdf | A 31 | A 5-10 |
| docs/neutral-collapse/neutral-provenance.tex | A 31 | A 5-10 |
| docs/quantum-gravity.md | A 30 | A 1-10 |
| docs/quantum-gravity.pdf | A 30 | A 1-10 |

## 98  Files   248 to 266

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/quantum-gravity.tex | A 30 | A 1-10 |
| docs/quantum-metric/checks.json | A 31  M 32-50 | A 8-10 |
| docs/quantum-metric/metric-provenance.md | A 31 | A 8-10 |
| docs/quantum-metric/metric-provenance.pdf | A 31 | A 8-10 |
| docs/quantum-metric/metric-provenance.tex | A 31 | A 8-10 |
| docs/quantum-metric/quantum-metric.md | A 31 | A 8-10 |
| docs/quantum-metric/quantum-metric.pdf | A 31 | A 8-10 |
| docs/quantum-metric/quantum-metric.tex | A 31 | A 8-10 |
| docs/tensor-stability/checks.json | A 31  M 32-50 | A 6-10 |
| docs/tensor-stability/tensor-provenance.md | A 31 | A 6-10 |
| docs/tensor-stability/tensor-provenance.pdf | A 31 | A 6-10 |
| docs/tensor-stability/tensor-provenance.tex | A 31 | A 6-10 |
| docs/tensor-stability/tensor-stability.md | A 31 | A 6-10 |
| docs/tensor-stability/tensor-stability.pdf | A 31 | A 6-10 |
| docs/tensor-stability/tensor-stability.tex | A 31 | A 6-10 |
| docs/trapped-surfaces/checks.json | A 31  M 32-50 | A 3-10 |
| docs/trapped-surfaces/trapped-surfaces.md | A 31 | A 3-10 |
| docs/trapped-surfaces/trapped-surfaces.pdf | A 31 | A 3-10 |
| docs/trapped-surfaces/trapped-surfaces.tex | A 31 | A 3-10 |

## 99  Files   267 to 285

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| docs/trapped-surfaces/trapping-provenance.md | A 31 | A 3-10 |
| docs/trapped-surfaces/trapping-provenance.pdf | A 31 | A 3-10 |
| docs/trapped-surfaces/trapping-provenance.tex | A 31 | A 3-10 |
| docs/wave-locality/checks.json | A 31  M 32-50 | A 9-10 |
| docs/wave-locality/wave-locality.md | A 31 | A 9-10 |
| docs/wave-locality/wave-locality.pdf | A 31 | A 9-10 |
| docs/wave-locality/wave-locality.tex | A 31 | A 9-10 |
| docs/wave-locality/wave-provenance.md | A 31 | A 9-10 |
| docs/wave-locality/wave-provenance.pdf | A 31 | A 9-10 |
| docs/wave-locality/wave-provenance.tex | A 31 | A 9-10 |
| documents.py | A 9  D 10 | - |
| figures/bracketings.png | A 9  D 10 | - |
| figures/division-table.png | A 9  D 10 | - |
| figures/norm-sections.png | A 9  D 10 | - |
| figures/polarizations.png | A 9  D 10 | - |
| figures/spin-actions.png | A 9  D 10 | - |
| push_to_main.sh | A 2  M 7, 9  D 10 | - |
| scripts/Publish-and-Verify.command | A 30  M 31 | A 2-10 |
| scripts/auto_push_every_60s.sh | A 10 | - |

## 100  Files   286 to 303

**OPERATIONS   /   PATH HISTORY**

Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.

| Path | Main | Bundles |
|---|---|---|
| scripts/build.sh | A 10  M 11, 30-31 | M 1-10 |
| scripts/check.sh | A 10  M 11, 14, 18 | - |
| scripts/documents.py | A 10  M 11-12, 15-17, 19-26, 29-50 | M 1-10 |
| scripts/environment.sh | A 10 | - |
| scripts/guide.py | A 10  M 11, 13, 16, 19, 21, 23, 25, 29-50 | M 1-10 |
| scripts/hooks/pre-push | A 11  M 13, 31 | - |
| scripts/install-hooks.sh | A 11 | - |
| scripts/layout.py | A 10  M 11, 13-14, 18-19, 21, 23, 25, 29-50 | M 1-10 |
| scripts/policy.py | A 11  M 13, 19 | - |
| scripts/push_to_main.sh | A 10  M 11, 13, 31 | M 4-10 |
| scripts/source-review.py | A 10  M 11 | - |
| scripts/validate-commit.sh | A 13 | - |
| scripts/verify.sh | A 10  M 20, 30 | M 1-10 |
| stop-check.py | A 5  M 7  D 10 | - |
| stop-claims.json | A 6  D 10 | - |
| stop-record.py | A 6  D 10 | - |
| stop-run.txt | A 5  D 10 | - |
| verify.sh | A 3  D 10 | - |

## 101  Illustrations   1 to 44

**FIGURES   /   SOURCE AND RENDERING**

Each identifier links a drawing authored in the research generator to a rendered PNG file. M gives the master page. The inventory resolves the directory. Both columns are read downwards.

| M | Drawing | M | Drawing |
|---|---|---|---|
| 7 | division-table | 92 | gravity-test |
| 9 | norm-sections | 105 | energy-spectrum |
| 10 | bracketings | 107 | energy-constraint |
| 11 | spin-actions | 108 | energy-response |
| 21 | energy-reflection | 115 | constraint-flat |
| 31 | loom-lift | 119 | constraint-wave |
| 32 | loom-curvature | 126 | constraint-clock |
| 34 | loom-detector | 132 | flow-tide |
| 36 | loom-exchange | 136 | flow-kasner |
| 38 | loom-range | 143 | flow-source |
| 40 | loom-seam | 154 | collapse-pairs |
| 41 | loom-norm | 161 | collapse-bound |
| 42 | loom-warp | 166 | collapse-rays |
| 44 | loom-physical-form | 173 | trap-response |
| 45 | loom-array | 178 | trap-branches |
| 47 | loom-pulse | 181 | trap-phase |
| 50 | loom-coupling | 194 | elastic-orbit |
| 52 | loom-sphere | 196 | elastic-waves |
| 56 | loom-sidebands | 197 | elastic-scale |
| 60 | loom-magnet | 211 | neutral-spacing |
| 74 | polarizations | 213 | neutral-pulse |
| 85 | gravity-angles | 218 | neutral-noise |

## 102  Illustrations   45 to 88

**FIGURES   /   SOURCE AND RENDERING**

Each identifier links a drawing authored in the research generator to a rendered PNG file. M gives the master page. The inventory resolves the directory. Both columns are read downwards.

| M | Drawing | M | Drawing |
|---|---|---|---|
| 228 | tensor-decay | 352 | cylinder-flow |
| 235 | tensor-slice | 358 | cylinder-response |
| 239 | tensor-mixture | 365 | cylinder-limits |
| 250 | correlation-bell | 369 | cylinder-open |
| 251 | correlation-moments | 372 | sharp-overlap |
| 258 | correlation-wave | 385 | sharp-tests |
| 271 | metric-mass | 386 | sharp-choice |
| 274 | metric-budget | 389 | field-order |
| 280 | metric-locality | 403 | field-corners |
| 291 | wave-clock | 404 | field-phase |
| 295 | wave-cone | 408 | finite-state |
| 298 | wave-support | 416 | finite-rings |
| 302 | wave-stability | 417 | finite-sine |
| 311 | cell-domain | 426 | finite-pulse |
| 315 | cell-delay | 432 | floor-law |
| 316 | cell-energy | 435 | floor-shift |
| 320 | cell-residual | 440 | floor-classical |
| 336 | lambda-horizons | 443 | floor-mixing |
| 338 | lambda-core | 449 | ground-packets |
| 339 | lambda-charge | 452 | ground-gap |
| 347 | lambda-signals | 458 | ground-cost |
| 349 | lambda-laboratory | 461 | ground-root |

## 103  Illustrations   89 to 132

**FIGURES   /   SOURCE AND RENDERING**

Each identifier links a drawing authored in the research generator to a rendered PNG file. M gives the master page. The inventory resolves the directory. Both columns are read downwards.

| M | Drawing | M | Drawing |
|---|---|---|---|
| 468 | frame-balance | 605 | launch-grid |
| 470 | frame-response | 610 | launch-tail |
| 476 | frame-soft | 615 | launch-rates |
| 488 | quant-frozen | 619 | single-bond |
| 490 | quant-turn | 626 | single-saddle |
| 496 | quant-orders | 641 | single-split |
| 509 | fiber-square | 644 | single-powers |
| 514 | fiber-excess | 655 | regular-slope |
| 516 | fiber-balance | 656 | regular-law |
| 528 | path-windows | 659 | regular-scale |
| 531 | path-separate | 669 | regular-errors |
| 539 | path-sectors | 679 | bare-tail |
| 545 | path-contrast | 684 | bare-weights |
| 551 | slice-rings | 688 | bare-disk |
| 556 | slice-adjoint | 695 | bare-log |
| 565 | slice-noise | 700 | bare-turn |
| 568 | slice-decay | 707 | moment-window |
| 576 | fixed-volume | 710 | moment-count |
| 578 | fixed-slots | 717 | moment-buffer |
| 583 | fixed-reversal | 723 | moment-powers |
| 586 | fixed-phases | 728 | moment-slope |
| 594 | launch-ball | 734 | excess-bands |

## 104  Illustrations   133 to 136

**FIGURES   /   SOURCE AND RENDERING**

Each identifier links a drawing authored in the research generator to a rendered PNG file. M gives the master page. The inventory resolves the directory. Both columns are read downwards.

| M | Drawing | M | Drawing |
|---|---|---|---|
| 736 | excess-orders |  |  |
| 739 | excess-energy |  |  |
| 744 | excess-defect |  |  |
| 754 | excess-rare |  |  |

## 105  Calculation repositories

**LOCAL EVIDENCE   /   PRESERVED SEPARATELY**

These local repositories contain calculation inputs and results. Several cover the same range. Each object is retained separately. Their identifiers are distinct from the main publication timeline.

| Object | Checks |
|---|---|
| 1f64363f71f8ce782d58cb7cae6a2c9d0ff94e83 | 1-204 |
| 247ee8c5f7e09d2df9323ab5a2bbc318a4a43a05 | 1-276 |
| 2a7e2c053ffea659e58e527f996abf3b7bc9061e | 1-134 |
| 48c49803a8749bed9c5bc93a0d175954ab8f663b | 1-181 |
| 597a3a92d2d02d6682543d18ddd980cb097d0e31 | 1-152 |
| 651a4cb163b8a28082b92c9143810f513429c526 | 1-206 |
| 6536adc6d5bb4d760cc3c2852c6ffc6c1a08c152 | 1-181 |
| 8359424bb8821ba1804c2e857ebec430c5b7ea2f | 1-248 |
| 90148500ae280bf4e0889bf2049d4208bb236482 | 1-112 |
| 973b290d7c155778f828192827a6beab31b5a3e8 | 1-262 |
| ac07041c1b38d58e3dc6e517a49bfc08986dd5fd | 1-219 |
| b4c3d1879e52a7665f29010ff3ecd8391e7b2cde | 1-122 |
| befed231ed438c2431bc1499866d33d3e55d126f | 1-166 |
| c899bee0f4b79ee64076c0db518f4649b4542811 | 1-234 |
| d692acc775b4734aefef4c8de2c48d3bed663a75 | 1-181 |
| f4d31843294526f5d5640d5c55390726ffc54197 | 1-191 |

The owner package stores one bundle per object, named by its first twelve characters. The baseline also records later calculation identifiers computed from exact path contents. Those identifiers need not exist as checkout commits.

## 106  Input fingerprint register

**INPUTS   /   LOCAL ONLY**

Each original file was compared with its recorded SHA-256 digest. These fingerprints identify the versions used for comparison. The original rulebook remains historical. The active rules are those under docs/guide.

.local/original-rules/HARD-RULES.pdf   /   5 pages  `3c6c89a6f5955fc54576ecf143c1c1723c74ee1fb790819ec0ac31cde1f66d0b`

Super-loop avoids No-Go Theorems in High-Energy Physics.pdf   /   6 pages  `4c15c43b7527bb11e371018fde0c3c85d206d9e52020a221ba3823b1a0fbc1ce`

NASH/6dim dirac.pdf   /   14 pages  `8d2a2c77c7d0fa0a864e9254d465771b6164355b863f969e561eb0677cfcdc90`

NASH/A Remarkable Representation.pdf   /   10 pages  `56e95fadec54e9b72e63f9beb0ddf6e424796622a64e7039a21b7ec98fc8fb3f`

NASH/A new spin-half.pdf   /   5 pages  `8eddd3a6a63d38531d881e12be56e350cd3f14846c112b53c59f7099ee6a86f1`

NASH/Bryant-octon-17-2-185-txt.pdf   /   48 pages  `85a8fe5049e60b5b8a65bc531110bc371f96749360c120716b00c0daaebcc0cf`

NASH/Calibrated geometries.pdf   /   111 pages  `af0befdd8949c78ca55f3c4aac8fb4f741083df9f23415cbd48c875160df64e3`

NASH/General relativity from gauge invariance.pdf   /   20 pages  `c928b11e5721bb37093f9b19b19e8e9d4a743fcd3f8f4779e804845fcaff2275`

NASH/Identities satisfied.pdf   /   6 pages  `197d18bfe18917375b11703bbf0b2fe022d97afb41278024841cd0d0ead64d22`

NASH/On the structure of the split octonion algebra.pdf   /   11 pages  `27fbbfb90522fecb4f23ec77a23ea621a87b0c9a3ad5d8b29f97dff2cd18d0bc`

NASH/Second gravity.pdf   /   27 pages  `7be828aad7e05b1753f9b81fdb57f65983a8b38536b49f3bdafeaa16242fc36a`

NASH/Vector cross products.pdf   /   15 pages  `a436b29fd6b0e0d8ee9819398389619f4427b5384207bd404565ea569dde36c6`

info.tex   /   1602 lines  `ff2ad6c06e7e1fb3d60b72c8b8435be60441bd302713ca88ce1a4f04c0010247`
