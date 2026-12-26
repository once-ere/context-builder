"""Reviewed transfer text. The same blocks feed Markdown, LaTeX and claims."""
from handoff_history import BASE

HOME="/Users/nsh/Developer/github/context-builder"
URL="https://github.com/once-ere/context-builder.git"
RULES="Owner rules A1-A5, B1-B5, C1-C6, D1-D5, E1-E6, F1-F4, G1-G3, H1, J1-J3, K1-K8"
MODEL="https://code.claude.com/docs/en/model-config"
CLI="https://code.claude.com/docs/en/cli-reference"
ART="Git main, baseline "+BASE
REVIEW="Owner transfer request and recorded project activity, 26 December 2026"
EVID="Baseline calculation tables, IDs 1-666 and six-language output"

def core(v):
    v.para("The owner’s checkout is `"+HOME+"`. The publication destination is `"+URL+"` on `main`.",RULES)
    v.para("Research baseline   `"+BASE+"`. The transfer commit follows this research snapshot. Keep later work if main has advanced.",ART)


def brief(v):
    v.start("Where to take over","01   /   RESEARCH BRIEF FOR CLAUDE FABLE",REVIEW)
    v.para("The assignment is to take custody of a research project on mathematical physics. Begin by checking the record and reporting what is still open. Further research and publication belong to the next owner-authorized task. No physical model or rule changes in this transfer.")
    core(v)
    v.sub("For Advanced Placement students")
    v.para("Imagine numbered boxes that can hold quanta. Opening an empty box and filling it are different events. We charge extra for each quantum above the box number. A bound on how often a box opens can miss a rare event that fills it. Checks 631-633, 640 and 648.", "Proposal pp. 624-629")
    v.para("The empty start admits a bound on every fixed power of that extra cost. With a wave already present, the proof covers the low range and the very far tail. The gap in between is the next problem. Checks 649-650 and 663-665.", "Proposal pp. 647-652, 667-671")
    v.sub("For graduate researchers")
    v.para("Keep positive cosmological constant, the single-reading Hamiltonian, the undisplaced coherent input, every original inclusion amplitude and all regular times. No history is supplied to the state or generator. The fixed finite-mode and zero-center theorems have different quantifiers. Checks 491-494, 508, 522-526 and 606-630.", "Proposal pp. 592-620")
    v.para("NOT COMPUTED. Uniform intermediate excess control at every regular center, the exponential shape moment even at the vacuum and the general unconditional recovery statement for this unchanged law remain unproved here. No dynamical counterexample was obtained.", "Proposal pp. 618, 646, 669-671")
    v.sub("Read the record as evidence")
    v.para("P and M below mean printed proposal and master page numbers. Check numbers label calculations that test pieces of the reasoning. The proofs carry the limiting arguments. Earlier chapters can use different assumptions.",EVID)

    v.start("Project map","02   /   KEEP THE MODEL CHANGES VISIBLE","Baseline ledger, proposal and master page headings")
    v.para("For an introductory reading, start with the question on each row. For technical work, preserve the preparation, generator and limiting order in that row. Page numbers locate evidence. The rows describe the subjects studied.")
    rows=[
        ("1-24","6-29","Loops, division, translations and twelve no-go results","1-74"),
        ("25-58","30-63","Loom geometry, detector models and the eleven-case comparison","75-105"),
        ("59-84","1-5, 64-84","Spinors, field signs, corrections, Lord status and evidence","1-105"),
        ("85-102","334-351","Eight revisions for positive cosmological constant","277-292"),
        ("103-267","169-333","Historical controls and comparison of eight studies","167-276"),
        ("268-323","352-407","Fixed resolution, overlapping readings and field laws","293-355"),
        ("324-379","408-463","Finite-time evolution, lower bound and prescribed binding","356-407"),
        ("380-438","464-522","Moving frame, representation, ordering and Hilbert spaces","408-466"),
        ("439-508","523-592","Prepared histories, initial data and fixed quantum scale","467-536"),
        ("509-565","593-649","One displacement and special undisplaced inputs","537-584"),
        ("566-591","650-675","Changed quantization on regular intervals","585-605"),
        ("592-620","676-704","Unchanged law, finite modes, vacuum and conditional recovery","606-630"),
        ("621-646","705-730","Activation, short windows and initial slopes","631-648"),
        ("647-673","731-757","Excess moments, projection estimates and the open range","649-666")]
    v.table(["P","M","Question investigated","Key IDs"],[.125,.184,.476,.135],
            [(x,"Proposal "+x[0]+", master "+x[1]) for x in rows])
    v.para("M1-5 record source corrections. M85-168 also preserve earlier gravity studies, a local solver incident, constraints, ordering and collapse. M329-333 contain the comparison of the eight controls. Use the title index for exact matches. Checks 106-166 and 167-292.", "Master pp. 1-5, 85-168, 329-351")
    v.para("Do not combine separate examples into a single theory. The grating comparison set aside case 11 and used specific sectors or limits. The earlier zero-constant studies serve as controls. Checks 89-105 and 277-292.", "Proposal pp. 39-58, 85-103")

    v.start("The field and clock to preserve","03   /   SPECIFICATION   /   CHECKS 296-297, 313-314, 491-498, 519, 524","Proposal pp. 464-470, 487-490, 592-593")
    v.para("For students, a wave changes both the energy of a ring and the direction of its motion. The background expands even when the wave starts at zero. Use the clock at the open end. For graduate readers the following definitions fix the conventions. Checks 493-494, 519 and 625.")
    v.sub("Units and radial variables")
    v.para(r"Let $L_*$ be the length unit, $\ell$ the axial period, $G$ Newton’s constant and $\hbar$ the quantum of action. The end clock is $L_*t$. Put $\Lambda>0$, $H=L_*\sqrt{\Lambda/3}$, $a=e^{Ht}$, $C_*=2\pi\ell L_*^2/(16\pi G)$ and $h=\hbar/C_*$. The spatial cylinder has a plane and a periodic axis.")
    v.para(r"On the plane let $x$ be position, $r=|x|$ and $d\mu=d^2x/(2\pi)$, equal to $r\,dr$ after angular integration. Take real radial coefficients $q=(\phi,xQ)$ and $p=(p_1,xp_2)$, respectively shape and momentum, with $u=(q,p)$. Primes mean radial derivatives.")
    v.sub("Energy density, current and lapse")
    v.para(r"$4e=(\phi')^2+r^2e^{2\phi}(Q')^2+a^{-4}(p_1^2+r^2 e^{-2\phi}p_2^2)$")
    v.para(r"$j_{\rm cur}=p_1(1+r\phi')+r^3p_2Q'$, $J=\int e\,d\mu$, $N=\exp(\phi/2-\int_r^\infty v e(v)\,dv)$, $D_t=2H\int (1-N)j_{\rm cur}\,d\mu$. The integration variable $v$ is a radius.")
    v.para(r"Classical energy $K_t=2a(1-e^{-J})+D_t$. The reference solves $\dot u=(\nabla_p K_t,-\nabla_q K_t)$ in the real plane pairing. The symbol compressed in the quantum problem is $k=2a(1-e^{-J})+h^{-1/8}\arctan(h^{1/8}D_t)$.")
    v.sub("Regularity")
    v.para(r"Write $w=xQ$ in this paragraph. The square of the $\mathcal Y_{m,l}$ norm sums the squared plane $L^2(d\mu)$ norms over all Cartesian derivatives of orders zero through $m$ of $q,p$ and the strain $(\nabla\phi,\partial_1w_1-\partial_2w_2,\partial_2w_1+\partial_1w_2)$, weighting each derivative by $(1+r^2)^{l/2}$. On a compact interval $I$ containing zero require continuity in $\mathcal Y_{6,3}$ and continuous differentiability in $\mathcal Y_{5,3}$, regular lifted fields at the axis and the weighted open end. Require $\inf y>0$ including the end, with $y(0)=1$ at the axis and $y'=-re y+(H/a)r e^{\phi/2}j_{\rm cur}$.")

    v.start("The exact reading law","04   /   SPECIFICATION   /   CHECKS 508, 519-526, 539, 606-609, 633-640","Proposal pp. 487-496, 592-596, 621-628")
    v.para("A prefix is the first group of spatial modes. A list says which modes were actually included in a reading. In particular an empty mode can still be measured. Its inclusion amplitude must stay in the equation. Checks 522-524.")
    v.sub("Mode convention")
    v.para(r"Let $e_j$ be the real unit eigenmodes of $-\Delta+r^2$ of eigenvalue $2j$, $j\ge1$, alternating radial scalar and equivariant arrow. At polynomial degree $k_0=0,1,\ldots$ use angular orders $l=0,1$, with radial part proportional to $r^l e^{-r^2/2}$ times the monic polynomial of degree $k_0$ orthogonal for $s^l e^{-s}ds$ on $s\ge0$, evaluated at $s=r^2$. Normalize with positive factor and multiply by $x/r$ for the arrow.")
    v.para(r"Use $n=\lfloor h^{-1/3}\rfloor$ for $0<h\le1$. Let $P_n$ project each slot onto the first $n$ modes. Set $b_j=1+\|(e_j,0)\|_{\mathcal Y_{5,3}}+\|(0,e_j)\|_{\mathcal Y_{5,3}}$ and $s_j=1/((j+1)^2 b_j)$.")
    v.sub("One reading per slot")
    v.para(r"Write $w_j=(q_{[j]},p_{[j]})$ for the real pair of coefficients in a reading $w$ and $\alpha_j=(q_{[j]}+\mathrm i p_{[j]})/\sqrt{2h}$. The measure $d\gamma$ is the product of complex planes with measure $d^2\alpha_j/\pi$, each augmented by a unit atom for omission. Set omitted and unavailable pairs to zero.")
    v.para(r"The isometry $T_n$ takes tensor products of the following number columns. For occupation $m>0$ the plane column is $e^{-|\alpha_j|^2/2}\bar\alpha_j^m/\sqrt{m!}$ and the atom value is zero. At $m=0$ multiply the plane column by $s_j$ and assign atom value $\sqrt{1-s_j^2}$.")
    v.sub("Preparation and evolution")
    v.para(r"Start the canonical coherent vector of label $P_n(q_0+\mathrm i p_0)/\sqrt{2h}$ for one fixed center $u_0=(q_0,p_0)$. Each factor of label $z$ has number coefficient $e^{-|z|^2/2}z^m/\sqrt{m!}$. Evolve $\mathrm i h\dot\Phi=T_n^*M_kT_n\Phi$, with $M_k$ multiplication by the symbol evaluated on the list. Restrict the symbol before quantization. The full law uses all modes with the same inclusion rule.")

    v.start("The unresolved estimate","05   /   RESEARCH BOUNDARY   /   CHECKS 606-666","Proposal pp. 592, 612-618, 621-646, 647-671")
    v.para("For students, a tiny probability can matter when the weight is enormous. Keep the probability in the test. Renormalizing the selected part would answer a different question. Checks 633-640, 649-651 and 666.")
    v.sub("Precise target")
    v.para(r"Let $\mathcal N_j$ count occupation, $x_+=\max(x,0)$ and $L_b=h\sum_{j\le n}j^b(\mathcal N_j-j)_+$. Use $b=2$ for excess and write $L_1^\phi$ for $b=1$ restricted to scalar indices. Let $\mathcal N=\sum_j\mathcal N_j$. Define $X_2=\sum_{j\le n}j^2|w_j|^2$ and $\mathcal W=1+2\sqrt{X_2}+\exp(\sup_{l\ge1}\|(P_l w)_\phi\|_\infty)$, where $\phi$ selects scalar shape and the norm is spatial supremum.")
    v.para(r"Condition (T) asks whether $\limsup_{h\downarrow0}\int_I\int\mathcal W^d|T_n\Phi(t)|^2d\gamma\,dt<\infty$ for every fixed positive integer $d$. This sufficient criterion for recovery is NOT COMPUTED in general. Necessity is NOT COMPUTED. Checks 606-630.")
    v.para(r"Recovery means that the canonical quantum phase for each real linear field probe, applied to the evolved full state, approaches that state multiplied by the classical phase in Hilbert norm. Each phase is the exponential of $\mathrm i$ times the respective probe. Convergence is uniform over $t\in I$ and each fixed bounded ball of plane $L^2$ probes as $h\downarrow0$. Checks 606, 622-630.")
    v.sub("What is established")
    v.para(r"At $u_0=0$, $\sup_I\langle L_2\rangle=O_I(n^{-1})$ and $\sup_I\langle L_2^d\rangle=O_{I,d}(n^{-1/2})$. Brackets mean the expectation in the evolving prefix. The proof uses a weighted projection estimate and transfers polynomial moments back from a localized comparison. Checks 652-665. This differs from full vacuum phase recovery, checks 625-626.")
    v.para(r"For any fixed regular center, $L_2\le M$ with fixed $M\ge0$ and the far tail $L_2>U n^2 h^{-5/4}$ are controlled separately for large enough fixed $U$. The latter threshold diverges. The unresolved range is $M<L_2\le U n^2h^{-5/4}$ with $\mathcal N\le\lceil U h^{-9/4}\rceil$. Checks 632-640 and 649-650.")
    v.sub("One sufficient route")
    v.para(r"Let $\xi$ be the unnormalized projection of $\Phi$ onto that range. Bound, uniformly as $h\downarrow0$, the time integrals of $\langle\xi,L_2^d\xi\rangle$ for all $d$ and $\langle\xi,e^{\tau L_1^\phi}\xi\rangle$ for some fixed $\tau>0$. These would suffice by check 651 and its analytic argument. NOT COMPUTED. Polynomial control alone cannot imply the shape test on arbitrary vectors. Check 666 uses a static example.")

    v.start("A safe first research review","06   /   ACCEPTANCE CRITERIA","Proposal pp. 592-673 and owner rules, sections A-K")
    v.sub("First report")
    v.para("Identify the checkout, branch, commit, active model and test results. State in plain language what was proved for empty boxes and what remains unknown for a wave. Then write the quantifiers in the technical question. Distinguish an interval fixed in physical time from a window that shrinks to zero. Checks 621-630, 641-650 and 665.")
    v.sub("What to challenge")
    v.para(r"Test a proposed moving-center estimate at a mode crossing zero. The compressed position and momentum commutator divided by $\mathrm i h$ is $1+(1-s_j^2)(Z_{j1}-Z_{j0})$, where $Z_{jm}$ projects onto occupation $m$ in mode $j$. Subtracting the classical center velocity can leave a bottom-level contribution. Check 566 and the moving-center discussion on P671.", "Proposal pp. 534-565 and 671, check 566")
    v.para("A proof via (T) must keep every dependence on the resolution explicit, justify the operator domains, control the exponential of the projected scalar shape supremum after projection and return from any auxiliary evolution to the stipulated one. A counterexample must arise from a single admissible initial center under this dynamics. Changing the center with the resolution or prescribing late-time vectors does not meet that test. Checks 643-648 and 664-666.")
    v.sub("Custody and review")
    v.para("Work only in the authorized checkout. Read the active five-page rules in full before editing. Preserve originals and untracked items. Use the registered generator, local six-language verification, an independent terminology reviewer for each stage, and a separate text-and-ledger audit for each edition. Record any issue and its correction. Exceeding 360 seconds triggers A5 for that process. Keep unrelated work separate.",RULES)
    v.para("Rebuild all formats, inspect the pages and publish completed, authorized changes through the protected publisher. Do not claim that a workflow check proves a theorem. Report any unresolved condition explicitly.",RULES)
    v.sub("Provenance")
    v.para("This transfer restates the baseline checked law and its limits. It adds no physical result. The action register separates commit evidence, calculation objects, historical diagnoses and open research. The current owner request is a transfer and exit.",REVIEW)


def instructions(v):
    v.start("Start here on the owner’s Mac","01   /   OWNER PROCEDURE   /   READ BEFORE LAUNCH",REVIEW)
    v.para("Use Claude Code in the existing checkout. This is the shortest path because the Mac already holds the working files, tools and local evidence. The owner chooses when to begin a session. Local preparation sends nothing to Claude. Starting an online session can transmit the text or files the client reads. Limit its access to approved project material.")
    core(v)
    v.sub("For Advanced Placement students")
    v.para("A repository is a collection of files with a version history. A commit is a saved version. Main is the published line of versions. A bundle is a portable copy of Git history. The private archive also contains inputs the public repository omits. Keep that archive on storage you control.")
    v.para("Begin with pages 2 and 3. Give the receiving agent the task on page 4. Ask it to describe the last result and the remaining problem before it changes any files. Check its answer against page 4. Use pages 5 and 6 only when you authorize more work. Page 7 covers recovery.")
    v.sub("For graduate researchers")
    v.para("The research brief is `docs/guide/claude-handoff.md`. The operational history is `docs/guide/project-actions.md`. Each has LaTeX and PDF editions. The project also includes the checked proposal, master provenance, calculation sources, figures, evidence, archived stops and protected publisher. Treat the task as a transfer of evidence and constraints. Session memory and credentials do not travel with it.","Transfer inventory in scripts/layout.py, HANDOFF")
    v.sub("Keep the two copies separate")
    v.para("The local export is `.local/claude-fable-handoff.zip`. Keep it private. The archive format includes the committed history, a revision receipt, checksums, transfer guides, original inputs, supplementary notebooks and earlier evidence bundles. It omits chat logs, prompts, authentication data, virtual environments and unrelated drafts. Existing local files stay in place. No upload of the archive is needed.", "scripts/handoff_package.py, original_set and prepare")
    v.para("Use the existing checkout for normal work. A downloaded GitHub source ZIP lacks Git ancestry, original private inputs and installed tools. Do not work inside the frozen historical ZIP under the collapse study.",RULES)

    v.start("Verify the working copy","02   /   MAC TERMINAL   /   BEFORE EDITING",RULES+" and scripts/handoff_history.py, handoff_package.py, install-hooks.sh, published receipt")
    v.para("Open Terminal. Run the following block in the same window you will use for Claude. Read the complete rules. If the PDF cannot be read, stop and resolve that first. Near-identical files at the root can be old copies.")
    v.code("cd "+HOME+r"""
pwd
pdftotext -layout docs/guide/HARD-RULES.pdf -
git status --short --branch
git branch --show-current
git remote get-url origin
git remote get-url --push origin
git rev-parse HEAD""")
    v.para("The path must be the owner’s project, the branch `main` and both URLs `"+URL+"`. Only after confirming both URLs, run `git ls-remote origin refs/heads/main`. Compare the full commit IDs. Resolve any difference before the next block, then repeat the checks from the top. On the delivered Mac the transfer revision is also recorded in the private ZIP. A later tip can legitimately differ. Inspect its history before proceeding.")
    v.code(r"""git status --porcelain --untracked-files=no
cmp AGENTS.md CLAUDE.md
base=d6ca8864418f4a1faab27072bf6e3907332f65ab
git merge-base --is-ancestor "$base" HEAD && echo "Base present"
source my-venv/bin/activate
make check
make install-hooks
python scripts/handoff_history.py --audit
python scripts/handoff_package.py""")
    v.para("Expect a blank tracked status, matching instructions, Base present and passing checks. The last two commands require full Git history and the local research inputs respectively. A missing environment is covered on page 5. An existing conflicting hook must be preserved and integrated before any push.")
    v.para("If the IDs differ, fetch with `git fetch --no-tags origin main` and inspect `git log --left-right --oneline HEAD...origin/main`. Only for a clean, confirmed behind-only main use `git merge --ff-only origin/main`. If the histories diverge or the worktree has unexplained changes, preserve them, identify their owner and resolve the difference first. Never erase local files to force a match.")

    v.start("Select Claude Fable deliberately","03   /   CLAUDE CODE   /   OWNER CONTROLS ACCESS",MODEL+" sections Work with Fable and Fable and usage credits, "+CLI+" model, permission-mode and update")
    v.para("The installed command reported Claude Code 2.1.222 at preparation. Authentication, billing consent and Fable entitlement were not tested. This transfer did not start a model session, change the installed client or send research to Anthropic.",REVIEW)
    v.code("command -v claude\nclaude --version\nclaude --help")
    v.para("Anthropic lists version 2.1.321 or later for Fable 5.2 and 2.1.257 or later for Fable 5.1. To use the current Fable alias on this older client, update with the approved installation method. For the native updater run the two lines below. If centrally managed, ask the administrator to supply a compatible version.")
    v.code("claude update\nclaude --version")
    v.para("For an eligible current client start an interactive planning session from the verified directory. Review any project trust prompt, configured integrations and account selection. Approve only resources you intend to share. Use the official login flow if required. Keep passwords, keys and tokens out of the conversation.")
    v.code("claude --permission-mode plan --model fable")
    v.para("Inside Claude, run `/model` and verify the selected Fable model and version. For the Claude apps gateway choose `/model claude-fable-5-2` explicitly. For other providers use their authorized Fable identifier. If an older Fable is actually intended, select its explicit supported identifier. Do not accept a different family silently. A model alias can change over time.")
    v.para("If Fable is disabled, unavailable, switches model or requires additional credits, pause. Check account access, the usage notice and the active model again. Decide whether to authorize cost yourself. Plan mode is an initial working mode. Review permissions and actual operations separately.")
    v.link("Anthropic model selection, versions and billing",MODEL)
    v.link("Anthropic CLI reference for model and permission flags",CLI)

    v.start("Give the task and check receipt","04   /   FIRST SESSION   /   NO RESEARCH EDITS YET",REVIEW)
    v.para("In the existing session, give the receiving agent the following intake task. The task below is sufficient to begin from the local checkout. Leave private sources out of the initial request.")
    v.sub("Intake task to give Claude")
    v.para("Take custody of Context Builder in the current directory. Begin with the active rules in `docs/guide/HARD-RULES.pdf` and the root agent instructions. If the rules cannot be read, stop and report that fact. Exclude private inputs, .local, private archives, credentials and unrelated files. Name the B4 reviewer. Tell the owner how to locate the assignment and reply in the activity record. Read `docs/guide/claude-handoff.md` and identify the baseline, current main commit and local changes. Inspect the action register and the evidence for the latest result. Keep this first session read-only. Do not publish, start a watcher or ingest unrelated files.")
    v.para("Return a receipt stating the law and preparation that must remain fixed, what is proved, what is open, and a first test that could falsify your proposed next step. Identify the source pages and check IDs. Distinguish a mechanical test from a proof. Wait for my research instruction.")
    v.sub("How to recognize a correct receipt")
    v.para("For students, a box can hold many quanta after it opens. Knowing the opening probability is insufficient to bound the contents. The empty start admits decay of every fixed polynomial excess moment. For a general wave the unresolved range sits between a fixed low threshold and a growing upper threshold. Checks 631-633, 648-650 and 663-666.", "Proposal pp. 621-629, 647-652 and 667-671")
    v.para("For graduate readers, the target uses positive cosmological constant, a fixed regular center, a single undisplaced coherent state and the original positive-inclusion Hamiltonian. The full exponential shape test remains NOT COMPUTED, even at the vacuum. The revised two-reading result and the shrinking time window do not settle it. Checks 585-630, 641-651 and 665-666.", "Proposal pp. 566-621, 641-652 and 667-671")
    v.para("Compare the commit with your Terminal output, record the actual model shown by the client, and require a corrected receipt if either scope or history is wrong. Once satisfied, retain the receipt privately. End the session here if custody alone is the goal.")

    v.start("Authorize and reproduce work","05   /   AFTER THE RECEIPT   /   CONFIGURED MAC",RULES+" and scripts/environment.sh, scripts/verify.sh, local tool paths")
    v.para("For a new research task, tell Claude the exact objective and what files it may modify. Use the normal interactive mode for edits. Confirm that `claude --help` lists manual before using that flag. You can start a fresh session with `claude --permission-mode manual --model fable` and repeat the intake if necessary. Keep terminal commands and approvals visible.",CLI)
    v.sub("Check prerequisites")
    v.code(r"""cd /Users/nsh/Developer/github/context-builder
command -v git gh make timeout python3 cmake clang++ ruby
command -v pdflatex pdftotext pdfinfo pdftoppm shasum
ls /Users/nsh/.cargo/bin/{cargo,rustc}
ls /Applications/Wolfram.app/Contents/MacOS/WolframKernel
ls /Applications/WolframScript.app/Contents/MacOS/wolframscript""")
    v.para("Use the configured tools. If the environment alone is absent, use `/Users/nsh/.local/bin/uv venv --offline my-venv` once from the project root. The scripts use the standard library. Restore missing licensed tools and the TeX installation with the owner before calculation. Run the following in order. Check each return status before the next step.")
    v.code(r"""source my-venv/bin/activate
make check
make install-hooks
DIRECT_WOLFRAM_KERNEL=1 timeout 300 make verify
git diff -- checks/evidence/run.txt""")
    v.para("A baseline replay should leave the saved output unchanged. The direct setting runs the installed kernel. Two older launcher probes stalled. No cloud Wolfram service is authorized. The six programs must agree before a revised result is written. For a solver use the owner’s IDA or CVODE requirements in F. The saved excess proof uses no numerical evolution.", "Master pp. 94-95, 756-757 and rules A4, D, E6, F")
    v.sub("Time and independent review")
    v.para("Limit each process, stage and reviewer to 360 seconds. If one exceeds that limit, stop that process, record the command and why it matters, write a named continuation handoff with provenance, notify the owner and continue unaffected stages. Use a separate terminology reviewer per stage and an independent text-and-ledger reviewer per document. If independent review is unavailable, arrange a separate reviewer before publication. Record and retest genuine corrections under B4.")

    v.start("Build and publish only authorized work","06   /   CHECKPOINTS   /   MAIN ONLY",RULES+" and scripts/layout.py, scripts/documents.py, scripts/handoff.py, archive inventory")
    v.para("For students, a passing check says the saved evidence and the files agree. A person still needs to examine the argument. For maintainers, put calculation programs in `checks/`, results in `checks/evidence/`, research editions in `docs/` and diagrams in `docs/figures/`. Register published paths in `scripts/layout.py`. Keep source inputs, chat material, secrets, caches and local copies private.")
    v.para("Edit `scripts/documents.py` for research and `scripts/guide.py` for the main guide. This transfer uses `scripts/handoff.py` and `scripts/handoff_text.py` through that same generator. Preserve the dated snapshot. The active rules require separate owner authorization to change. Keep the three old stop records intact.")
    v.code(r"""python scripts/documents.py --write
python scripts/documents.py --gate
git diff --stat
git diff --check""")
    v.para("Stop on any failure. Pause here for independent text and ledger review. Resolve any findings and obtain re-review before compiling.")
    v.code(r"""timeout 340 make build
make check
git status --short --branch
git diff
bash scripts/Publish-and-Verify.command --preflight""")
    v.para("Review source changes before generation. Obtain the independent audits of generated text and ledger before building. Inspect the rendered pages, claims, new files and all revisions. Fix any discrepancy and repeat the affected verification and audit. Preflight assembles a local test tree. It does not publish.", "scripts/build.sh and scripts/Publish-and-Verify.command, preflight")
    v.sub("After an explicit research assignment that includes publication")
    v.para("Stop on any failure. Check the exact file list and permissions before continuing.")
    v.code(r"""gh auth status --hostname github.com &&
make check &&
timeout 340 make publish &&
git rev-parse HEAD origin/main
git ls-remote origin refs/heads/main
bash scripts/Publish-and-Verify.command --check-local""")
    v.para("Use the one-time publisher. It tests the candidate using a temporary hard-rules/ tag, waits for GitHub’s HARD RULES check and updates main by fast-forward. Confirm identical tips, the successful job on that commit and removal of the temporary tag. If the remote moves or checks fail, preserve local changes, inspect the reason and repeat the checks. Never force publication or disable validation.", "scripts/push_to_main.sh, validate-commit.sh and workflow hard-rules.yml")

    v.start("Recover without overwriting work","07   /   OWNER-ONLY BACKUP   /   OPTIONAL", "scripts/handoff_package.py and Git main baseline")
    v.para("Skip this page for the working checkout. If you need recovery, keep the ZIP private and unpack it into a new empty temporary directory. On another Mac, first set the archive variable to the actual saved location. Run each line only after the previous one succeeds. These commands inspect the backup. They do not authorize project edits outside the required path.")
    v.code(r"""cd /Users/nsh/Developer/github/context-builder
archive="$PWD/.local/claude-fable-handoff.zip"
recovery=$(mktemp -d)
unzip -q "$archive" -d "$recovery"
cd "$recovery"
shasum -a 256 -c SHA256SUMS
git clone --branch main main.bundle restored
git -C restored fsck --full
git -C restored rev-parse HEAD
cat REVISION
git -C restored rev-parse 'HEAD^{tree}'
cat TREE""")
    v.para("If the checkout is gone, omit the first line and use an absolute path to your saved ZIP. Require both pairs of identifiers to agree. The file list checks consistency. Compare the revision independently with the publication receipt. An offline clone points to the bundle. It does not yet point to GitHub.")
    v.para("Keep the restored checkout separate until you have confirmed the required destination is absent and preserved any previous local work. Only then, from the recovery directory, restore it to the authorized path. The private folder includes a hidden historical rules directory. Copy only into this newly restored checkout.")
    v.code(r"""dest=/Users/nsh/Developer/github/context-builder
test ! -e "$dest" && test ! -L "$dest" &&
mv restored "$dest" &&
cd "$dest" &&
git remote set-url origin https://github.com/once-ere/context-builder.git &&
cp -Rn "$recovery/private/." . &&
git fetch --no-tags origin main""")
    v.para("Stop immediately if any step fails. Do not repeat the last lines separately. Keep earlier/ and evidence/ in the private recovery folder. They hold alternative Git objects, not extra production branches. Return to page 2. Without a backup, clone the stated remote into an absent destination with `git clone --branch main` followed by the URL and destination. Restore owner inputs separately.")
    v.para("Provenance. Procedure assembled from the active rules, registered publisher, installed CLI help, Anthropic’s model and CLI references on page 3 and the transfer inventory. No Claude login or research execution is implied.",REVIEW)


def actions(v):
    v.start("What the record can establish","ACTION PROVENANCE   /   SCOPE AND EVIDENCE",ART)
    v.para("This is a reconstruction of the project through the last research publication and the preparation of its transfer. It records scientific work at the level of a derivation, test, correction, figure, review or publication decision. It also inventories every file change in the recorded main history. The current transfer is a separate administrative operation.")
    core(v)
    v.sub("For Advanced Placement students")
    v.para("A commit is a saved version of a project. Comparing adjacent versions shows what changed. A research page explains a step. A check tests part of a calculation. Repeating a calculation in several languages can catch errors, while its proof still needs human examination. Read the short history first. Use a page, check or filename to locate a particular action.")
    v.sub("For graduate researchers")
    v.para("H01-H50 name the 50 reachable commits in ancestry order at the baseline. They contain 1,040 path actions, comprising 303 additions, 711 modifications and 26 deletions. B01-B10 are alternative historical snapshots sharing H29 as parent. Their 878 parent-relative changes overlap. They must not be added to the main changes as unique work.", "handoff-history.json, commits and candidates")
    v.para("The baseline index covers 27 ledger documents, 9,698 rows, 757 master pages, 673 proposal pages, 666 numbered calculations and 136 registered drawings. Titles, check lists, baseline file modes, Git object identifiers and per-row text fingerprints are retained in the electronic evidence. Repeated content in different editions is indexed separately.", "Baseline ledger, tree and history snapshot")
    v.sub("Disclosure of limits")
    v.para("The available evidence contains no continuous project-wide log of all commands, conversations, drafts or discarded attempts. I cannot certify every transient action or attribute every commit personally to an AI. Git records the author name and email supplied with a commit. Neither field authenticates who did the work. The chronology records project work supported by the version history, archived findings, prior review records and visible activity. It does not reconstruct missing events or private reasoning.",REVIEW)

    v.start("How to trace an action","READING KEY   /   DECISIONS AND LOCATORS","H01-H50, baseline master and check tables, scripts/handoff_history.py public and --audit, "+REVIEW)
    v.para("For example, find the derivation of the vacuum-center bound in H50. In the subject index use M737-752 for the proof, especially M751-752. Checks 652-665 include the quadratic expansion, projection estimates, commutators, transport and moment interpolation. M755 states the restriction on moving centers. Run 51958939760 tested the publication.", "Baseline master pp. 737-755, recorded run 51958939760")
    v.sub("Evidence layers")
    v.para("The following narrative explains the action and correction. The history register gives its date, revision and available run. The work index covers every master section and records the corresponding proposal titles. The calculation register identifies all tests by name, check number, count and evidence object. The path register records each change, including removed names. The illustration and input registers identify the drawings and source versions.")
    v.para("P refers to a printed proposal page and M to a master page. A range of checks identifies a line of work. It does not assert that every check tests the whole result. Historical titles report what was investigated. They do not certify assumptions, experiment, priority or generality. NOT COMPUTED marks an unsettled statement.")
    v.sub("Independent reconstruction in a complete clone")
    v.code("cd "+HOME+r"""
source my-venv/bin/activate
python scripts/handoff_history.py --audit
git show --stat d6ca886
git diff-tree --root -r --no-renames d6ca886
git show d6ca886:checks/evidence/claims.json | less""")
    v.para("The audit regenerates the public baseline using Git, the original ledger and the headings. It checks against `checks/evidence/handoff-history.json`. In records, the position in each document list is the one-based row number when counted from one. Each element gives the page when present, ledger status, check IDs and SHA-256 of the original text in UTF-8. Repeated rows retain their own positions.")
    v.para("Commit is the name of a main revision in the published timeline. An evidence object may instead identify just calculation inputs and output. Local candidates, calculation objects and GitHub run numbers have separate registers. The workflow tests consistency on GitHub. Calculations execute on the owner’s Mac.",RULES)

    def narrative(title,scope,ref,sections):
        v.start(title,scope,ref)
        for heading,paragraph in sections:
            v.sub(heading)
            v.para(paragraph)

    narrative("From the manuscript to the loop","H01-H09   /   SOURCE REVIEW AND FIRST EDITION",
              "M1-12, 64-79 and 84. First B4 archive. Checks 1-56",[
        ("Established the source set",
         "Preserved the initial license. Added a scoped main publisher and repeated launcher. Retained the original manuscript, identified 1,602 source lines and recorded source fingerprints. The earlier review covered the six-page guide, ten papers totaling 267 pages and the original five-page rules. It used full-page text extraction, optical recognition for scanned material and selected visual equation checks. A character-by-character audit of all scans is unestablished."),
        ("Corrected the framing and symbols",
         "Compared the abstract with the actual constructions. Separated a metric construction from quantization. Made coframe invertibility and local choices explicit. Separated the orientation, split norm, matrix and metric conventions, spinor densities, trace and two polarization coefficients. Restricted triality statements to their demonstrated scope. Removed unsupported observational, statistical and supplementary claims. Classified open claims explicitly. See M1-5 and checks 1-28."),
        ("Constructed and tested the definitions",
         "Built the six implementations and their shared exact instruction stream. Checked both division orders, the complex norm, Clifford products, split zero divisors, bracketing, multiplicative representations, two curvature examples, coframe contractions, variation signs and the null-wave quotient. Drew the division, norm, spin, bracketing and polarization figures. Audited Lord equations 1 through 51 individually and retained open rows. Checks 1-56 include the connection and trace checks 13 and 14."),
        ("Recorded the first interruption",
         "The introduction gave 22.5 degrees where 45 degrees was required for the axes. Replaced an ambiguous label with elements of norm one. Checked the finite rotation and retained the stop decision, test and ledger. After authorization, completed the definitions, diagrams, matching proposal and master editions. Checks 29-56 and the archived first decision distinguish the original error from the revised text.")])

    narrative("Rules, theorems and translations","H10-H19   /   FRAMEWORK AND TWO FURTHER REVIEWS",
              "M1-5, 13-29 and 79-84. Amplitude and translation stop archives. Checks 57-74",[
        ("Reorganized and protected the repository",
         "Separated editions, diagrams, guides, checks, evidence, maintenance scripts and dated archives. Added an inventory and link validation, synchronized the two root agent guides and made the structure mandatory. Installed a pre-push check that preserves existing hooks. Added the owner-approved workflow, candidate tags and required exact-commit GitHub status for main. The early historical stop records preserve the rules in force at those times."),
        ("Investigated the twelve no-go questions",
         "Checked the associative quotient, tangent brackets, weights and the group image obstruction. Matched the hypotheses of the named theorems to the proposed constructions. Recorded which comparisons lacked physical models and which changed a hypothesis. Distinguished evading applicability from refuting a theorem. Checked the inverse conic parameter and lattice chirality example. Checks 57-67 and M13-29."),
        ("Repaired the amplitude statement",
         "Withheld the draft when a complex amplitude was described using an ordinary square. Recorded the stop and the affected proposal and master pages. After authorization, corrected the squared modulus, tested the distinction and integrated the reviewed argument. The amended record retains the initial finding as well as the repair. Checks 64-67."),
        ("Examined the full multiplication group",
         "Treated left and right translations separately from representations of loop multiplication. Tested generated subgroups, Lorentz embeddings, the Poincaré subgroup, a time translation sign reversal and the positive-energy obstruction. Distinguished group identity from Lie algebra zero. Stopping over the conventional word “kills” was an editorial mistake. The owner refined B4. Genuine issues now require a record, correction, repeated checks and independent re-review while other work continues. Checks 68-74.")])

    narrative("Loom and the scope of the examples","H20-H29   /   GEOMETRY AND MODEL TESTS",
              "P25-58, M30-63 and M81-83. Checks 75-105",[
        ("Constructed the spacetime",
         "Used nonassociativity and an octonion associator to construct Loom. Worked out its three spatial directions, one clock, metric, identifications, curvature, transport and geodesic tests. Distinguished finite spatial periods from unbounded time, local measurements from global transport and a superposition from a single translation. Corrected a bracket and simplified a limit with positive density and gap. Checks 75-88."),
        ("Tested separate mechanisms",
         "Developed the detector, interaction symmetries, scattering, thermal and long-range examples, helicity test, chirality example, string comparison and compactification. Added a switched exchange calculation and a separate constrained oscillator. Required normalized packets with disjoint supports and tested the level-two norms. The auxiliary oscillator space is separate from the four-dimensional geometry. Checks 75-88."),
        ("Asked whether one theory could do everything",
         "Derived the joint positivity obstruction. Built a driven interacting array, traced the detector’s parity and occupation, and separated site exchange from local driving. Clarified which conclusions were algebraic and which were assumed. The record does not supply a physically positive realization evading all twelve tests. Checks 89-95."),
        ("Treated the eleven remaining questions",
         "Excluded case 11, built the coupled grating model and considered a warped defect solution. Replaced a sharp trial phase with a smooth grating. Added an empty reference branch, normalized box modes and the even probe. Checked current continuity, relative phase, spin gap, line fluctuations and timelike spectral bounds. Clarified the polar direction and which symmetry is absent. Kept exact sectors, limits and assumptions distinct in the eleven outcomes. Checks 96-105.")])

    narrative("Early gravity studies and recovery","H30   /   PRECURSOR WORK AND LOCAL INCIDENTS",
              "M85-168, checks 106-166, local launcher record and publication logs",[
        ("Investigated scattering and the extra mode",
         "Developed the extra gravitational field, tensor waves, collision amplitudes, rate and a second-energy test. Restored the tensor calculation and source, clarified the contact term, normalization and pole numerator, replaced a trial fit outside the budget, tested both masses and limited the sensitivity claim. Repeated verification. Checks 106-112."),
        ("Recovered local verification",
         "Two local WolframScript probes stalled. The original interruption requests had no confirmed process-exit result. Preserved the timed handoff and the startup diagnostics, tested script mode, then completed the symbolic tests and six-way comparison with the direct installed Wolfram kernel. The cause of the launcher failure remains unknown. M95 records both probes."),
        ("Revised the energy and constraints",
         "Examined unbounded energy, positive-metric coordinates, creation and ordering. Repaired a bracket, an exponential divided difference, a matrix comparison and the heat bound. Restored the missing creation term of the zero-mode shear and tested the seven vacuum contributions. Worked through the constraint repair, admissible initial data and evolution assumptions. Checks 113-134, specifically 119."),
        ("Tested order, transport and collapse",
         "Distinguished endpoint and midpoint sampling, a scaled Jacobian column, symmetric ordering and self-adjointness. Added rotation, packet and filter tests. Investigated collapse and locality, split an oversized input literal, fixed a factor of four and isolated scalar entries from matrix variables. Rechecked momentum signs, turning points, boundary flux and the difference between marginal and trapped spheres. Preserved the earlier distribution as a frozen ZIP. Checks 135-166.")])

    narrative("Eight gravity investigations","H31   /   HISTORICAL CONTROLS AND REVISIONS",
              "M169-328. B03-B10 and H31. Checks 167-276",[
        ("1. Trapping and collapse   /   Checks 167-181",
         "Examined exterior and stellar trapping with a spherical response, distinguished assumptions from center and light-front deductions, repaired the matrix diagonal label and repeated the six implementations."),
        ("2 and 3. Elastic and neutral matter   /   Checks 182-206",
         "Studied charged collapse and support, corrected the scaling note, added connection and acoustic determinant tests and separated two notions of acceleration. For constant mass studied neutral radial stability. Corrected the clock coefficient, pulse counts and lapse cancellation, distinguished mass from mass length, fixed stale names and restricted the exterior statement to centered spheres."),
        ("4 and 5. Tensors and correlations   /   Checks 207-234",
         "Checked suffixes of creation words, mixed Ricci terms, the cone estimate and velocity definitions. Distinguished magnitude of a mean from mean speed. Propagated the fixed-mass correlations, clarified normalization, covariance and speed assumptions, isolated the vacuum, tested the energy floor and added a curvature contraction. Repeated the six runs."),
        ("6 and 7. Cylindrical waves   /   Checks 235-262",
         "Quantized the metric at fixed mass and examined energy-cutoff removal. Added independent budget boundaries, two-species projection, screen, Bessel and trace tests. Clarified angular distance, support, classical norms and commutator order. Replaced a scalar check with an operator projection test."),
        ("8. Full metric   /   Checks 263-276",
         "Tested metric commutativity, energy and the constraints. Factored a literal that exceeded an input range and corrected the cutoff, overlap, squared norm and curvature descriptions. Specified channel labels, the spacelike region and ground-state assumptions. Retained each study’s own evidence and rendering.")])

    narrative("Publication recovery and positive Lambda","B01-B10, H30-H32   /   PRESERVED ALTERNATIVES",
              "M203, 245, 268, 288, 308, 328-351. Local publication logs. Checks 167-292",[
        ("Recovered the publication sequence",
         "Earlier network attempts failed to resolve GitHub. Historical review also records a denied escalation. Preparation continued locally with calculation objects, staged clones, bundle and ZIP exports, preflight runs and a publication launcher. Logs include repeat attempts, overlap rejection and local file-remote tests. A simulated remote result proves only the rehearsal. H30 and H31 record the integrated public versions."),
        ("Distinguished alternative snapshots",
         "Inspected the ten saved bundles separately. Each candidate descends directly from H29. A larger bundle therefore repeats earlier changes. Preserved their own identifiers, the protected publisher and its checks against upstream changes. Compared the collected studies with their source pages and clarified which arguments need static geometry, which need a clock and which require operator norm continuity."),
        ("Corrected the cosmological assumption",
         "The owner rejected using zero cosmological constant as the physical baseline. Retained the original zero-constant work as controls, derived the positive-constant exterior, distinguished both horizons and updated the collapse, charged and neutral analyses. Revised the surface test, reference star and perturbations, expanding waves and laboratory test. Reworked curvature powers, angular order, area factors, normalization, propagation scope and sign labels. Checks 277-292."),
        ("Kept the comparison reproducible",
         "Integrated the eight studies, their provenance, the positive-constant revisions, check tables and figures into the project editions. Preserved the earlier sources. Recorded the controls and their different assumptions explicitly. No later result is licensed to remove the positive constant by reusing an old label.")])


    narrative("Changes to the cylinder model","H33-H38   /   QUANTIZATION AND ENERGY",
              "P268-379, M352-463. Evidence tables for checks 293-407",[
        ("H33   Quantized at fixed resolution",
         "Specified two polarizations, an open radial end and the nonlinear energy on the expanding cylinder. Distinguished clock and radial conventions. Corrected the argument order of symbolic maximization, increased the ladder buffer and separated a variance check from an ordered product. Tested finite resolution and the open-end limit. Checks 293-316."),
        ("H34   Replaced the measurement rule",
         "Introduced overlapping finite measurement lists and examined the sharp limit. Distinguished an empty first sector from the vacuum, and fixed from vanishing smoothing. Simplified the Gaussian test under positive width, revised the late limit, and added vacuum, matrix-entry and adjacent-sector cases. Checks 317-335."),
        ("H35   Moved to fields",
         "Constructed the field formulation and derived the late entangling phase. Reviewed radial intervals, regularity, gradient placement, unit states and the enlarged pulse estimate. Distinguished direct coupling from higher orders and a finite statement from its limiting interpretation. Checks 336-355."),
        ("H36   Removed the fixed Gaussian reference in this model",
         "Constructed finite-time evolution using half-densities. Check 362 exposed a reflection about the wrong midpoint. Corrected both normalization and product tests. Specified the derivative topology and frame, corrected the figure references, removed a duplicate window label and withdrew a positivity claim for a shifted quadratic cost. Checks 356-375."),
        ("H37   Bounded the energy below",
         "Studied the lower edge and classical limit with a changed response. Expanded the matrix commutator, split an undecided bound into nonnegative terms, tested the exponential identity and evaluated the pulse modulus with its conjugate. Kept a lower bound separate from attainment. Checks 376-391."),
        ("H38   Constructed a bound state with an added interaction",
         "Specified binding, transport cost and the gap. Clarified nested spectral windows, finite kernel regularity, operator domain and endpoint multipliers. Separated the one-endpoint and two-endpoint examples and extended the mixture and limit tests. The extra interaction is an assumption. Checks 392-407.")])

    narrative("From representation to spatial limits","H39-H44   /   WHAT THE QUANTUM LAW ASSUMES",
              "P380-508, M464-592. Evidence tables for checks 408-536",[
        ("H39   Derived the moving-frame energy",
         "Derived a positive Einstein energy in a moving radial frame. Treated the gapless vacuum under a specified quantization. Reviewed radial spacing, frequency weighting, finite regularity and the zero profile. Added a nonconstant integral and symmetric slot sum. Checked derivatives and endpoints where simplification stalled. Checks 408-426."),
        ("H40   Compared representation and ordering",
         "Investigated what classical gravity selects. Exhibited different representations and orderings, keeping the uniqueness result conditional. Distinguished frozen covariance from dynamics. Separated scalar and matrix uses, checked both phase signs and fixed a helper that assumed two slots in a fourteen-slot test. Checks 427-446."),
        ("H41   Transported the Hilbert spaces",
         "Constructed unitary transport between time-dependent spaces, checked linear covariance and treated the interacting propagator. Corrected a source locator to printed page 127, compared the complete resonant matrix identity and clarified Hessian factors, sampled matrices, phase probes and the inequivalence claims. Checks 447-466."),
        ("H42   Tracked prepared histories",
         "Tested selected regular histories and a counterexample to inferring motion from static tests. Clarified derivatives, mean squared deviation and linked samples. Expanded the real Taylor polynomial, restricted the selection domain, specified graph domains and the odd axis approximants. Recorded that the history preparation restricted the result. Checks 467-490."),
        ("H43   Used only initial data in a slice construction",
         "Built a semiclassical argument using the current spatial slice. Corrected stretch weights, added the common speed test, distinguished linked variations, localized an inherited symbol and replaced a precomputed zero with cancellation of nonzero terms. Checked the current and covariance identities. Checks 491-514."),
        ("H44   Examined fixed nonzero quantum scale",
         "Identified freezing in the earlier spatial limit. Constructed a different interacting limit using positive inclusion. Strengthened annulus and ball tests, treated forced inclusion, checked the phase sum explicitly and corrected conditioning to leave both coordinates free. Separated reading and input coordinates. Checks 515-536.")])

    narrative("Recovery under competing preparations","H45-H49   /   FIXED CENTERS AND TIME SCALES",
              "P509-646, M593-730. Evidence tables for checks 537-648",[
        ("H45   Introduced one vanishing displacement",
         "Studied semiclassical trajectory recovery under a Hessian condition after one initial random displacement. Split a complex comparison into real and imaginary parts, separated vacuum normalization, added ordering-shift and squeezed-marginal tests and aligned the metric quotient. No later displacement was part of that protocol. Checks 537-558."),
        ("H46   Removed that initial displacement for special data",
         "Constructed a short-time proof for explicit two-polarization waves. Specified amplitude dependence, the independent-strain axis condition, strip exponent and first omitted degree. Aligned signs and added direct centered-moment and ordered-reading tests. The result did not cover arbitrary waves on every regular interval. Checks 559-584."),
        ("H47   Obtained the broader result with a revised law",
         "Used two readings for arbitrary admissible centers on regular intervals. Distinguished a nonzero label from certain occupation. Clarified the lapse, squared norm, heat multiplier, cutoff, heat derivative sign and residual. Added the lowering reference and checked both kernel orders. This result changes the generator. Checks 585-605."),
        ("H48   Returned to the original single-reading law",
         "Proved fixed-mode transport and full vacuum phase recovery. Isolated a sufficient time-integral condition for the general conclusion. Corrected a helper collision and reversed test bracket. Specified support, domains, ordering, residuals and limiting measures. Separated current density from its integral. General unconditional recovery remained open. Checks 606-630."),
        ("H49   Controlled activation and short windows",
         "Split activation from excess, derived conditional gamma bounds and tested the angular shifts. Established high-mode activation control on fixed intervals and moment control on shrinking windows. Split a symbolic inequality into rational tests, clarified the virial slope and rare occupations, and distinguished a varying-center example from a fixed-center disproof. Checks 631-648.")])

    narrative("Derived the vacuum-center bound","H50   /   EXACT LAW AND LIMITS OF THE RESULT",
              "P647-673, M731-757. Checks 649-666, baseline GitHub run 51958939760, "+REVIEW,[
        ("Located the outer tail",
         "Used a weighted number estimate, isolated the unnormalized far component and transferred its reading test. Compared with a finite total-number evolution and controlled the error on compact intervals. The threshold grows as the quantum scale decreases. Checks 649-650. Derived the scalar exponential criterion on M753 using the tilt and square margin tested by check 651."),
        ("Built the vacuum comparison",
         "Completed the scalar momentum square, retained the positive cosmological constant and derived a local nonlinear remainder estimate. Chose separate fluctuation and comparison radii and weighted actual included slots. Proved the projection kernel, product and defect estimates and recovered the measuring energy from its compression. Checks 652-658."),
        ("Propagated and transferred moments",
         "Calculated the plane mass commutator and restored the omitted outcome in both directions. Summed the one-slot errors before taking norms. Differentiated the inclusion cost, justified the number domains, propagated fixed powers and bounded the initial vacuum. Controlled leakage and transferred every fixed polynomial moment to the unchanged dynamics. Checks 659-665."),
        ("Repaired and retested",
         "A symbolic matrix-power test failed on a singular projection. A finite-table rewrite still failed. Replaced it with multiplication from the identity. Adjusted the tilt and scale labels, checked both directions, aligned leakage powers and added a two-point interpolation test. Replayed all six implementations twice with matching evidence. Corrected the mass wording, scope, threshold and references after review. Verified five figures, repeated the gate tests and confirmed publication."),
        ("Recorded the failure to complete the broader proof",
         "Check 666 separates a static rare-vector example from actual dynamics. The general fixed-threshold estimate and exponential shape control remain NOT COMPUTED. I ended the research response with these obligations open despite the instruction to continue. The next owner request directed a transfer and exit. No claim of a general solution accompanies it.")])

    narrative("Prepared the transfer","AFTER H50   /   ADMINISTRATIVE WORK AND LIMITATIONS",REVIEW,[
        ("Established custody",
         "Entered the designated checkout, read the complete active rules and the PDF guidance, checked initial status, local hooks and validation. Assigned the terminology review. Inspected the Git history, archived stops, claims ledger, inventory, generation code, transfer logs and local evidence repositories. Compared the remote tip and branch protection. The ruleset was active with zero bypass actors."),
        ("Reconstructed the evidence",
         "Read the GitHub workflow history and separated two outside candidates from the main timeline. Inspected all ten historical bundles in a temporary bare store. Compared the original inputs by digest. A first inventory query expected every policy row to have a printed page. I handled absent page fields explicitly. Distinguished check-table rows from other numbered tables by requiring the matching single check ID."),
        ("Verified the baseline",
         "Replayed the six languages using the installed direct kernel and compared output byte for byte. The retained stream records 786,995 integer comparisons per implementation over 666 IDs. Separate Wolfram assertions supplement that common stream. Reconstructed the history export independently from the baseline in the complete checkout. No new physical calculation or time integration was introduced."),
        ("Prepared a controlled handoff",
         "Checked the installed CLI version and help without launching Claude. Consulted Anthropic’s official model configuration and CLI reference. Prepared a research brief, an owner procedure and this action history. Added their Markdown, LaTeX and PDF paths to the inventory, the two text forms to the existing gate, the claims to the shared ledger and the PDF targets to the build. Prepared the private bundle export. Review tightened the restore guard, excluded unapproved inputs, corrected check ranges and clarified the field norm, phase objective and review sequence. Further review separated the criterion from its algebraic test, qualified authorship and added archive, workflow and verification locators."),
        ("Where the record ends",
         "Review assignments and replies are identifiable in the activity record by /root/terminology, /root/master_audit and /root/record_audit. The transfer cannot include its own eventual Git identifier in its committed text. The distribution records the publication commit and tree separately. The final owner receipt reports the actual validation and package test outcomes. No research was sent to Claude as part of this preparation.")])
    v.start("Reproduce the handoff evidence","OPERATOR NOTES   /   ONE-TIME CAPTURE AND REPLAY",RULES+", scripts/handoff_history.py, scripts/handoff_package.py prepare, scripts/verify.sh and "+REVIEW)
    v.para("H50 is the research baseline. A full clone suffices for --audit. Run both blocks below on the configured owner Mac with all private inputs. The shallow GitHub checkout verifies the saved snapshot digest, generated editions and claims ledger. It does not download alternative histories or inspect private inputs.", "scripts/handoff_history.py and scripts/handoff.py")
    v.code("cd "+HOME+r"""
source my-venv/bin/activate
make check
python scripts/handoff_history.py --audit
python scripts/handoff_package.py
DIRECT_WOLFRAM_KERNEL=1 timeout 300 make verify
git diff --exit-code -- checks/evidence/run.txt""")
    v.para("For a reviewed transfer revision, use the generator, independent reviews and the normal build. The owner’s private export is a separate step after synchronized publication. The packaging command refuses an existing archive. Do not overwrite an earlier receipt. The package requires this Mac’s private sources and historical bundles.")
    v.code(r"""python scripts/documents.py --write
python scripts/documents.py --gate
timeout 340 make build
make check
bash scripts/Publish-and-Verify.command --preflight""")
    v.para("For owner-authorized publication use `make publish`. Confirm the remote commit and the HARD RULES result. After synchronization use `python scripts/handoff_package.py --pack`. Keep the resulting ZIP private. The project license and rights in the owner’s separate sources are distinct.", "scripts/handoff_package.py, prepare and scripts/push_to_main.sh")
    v.para("The one-time capture used an isolated old.git containing the main reference from each known bundle under a separate local tag. The actions.tsv export retained the run ID, head revision, start time, conclusion and attempt from the paginated hard-rules.yml runs endpoint. The script’s capture operation requires an absent snapshot. Normal verification uses --audit and never refreshes the dated observations.", "scripts/handoff_history.py, capture")
    v.link("Workflow runs for this repository","https://github.com/once-ere/context-builder/actions/workflows/hard-rules.yml")
    v.link("Anthropic model configuration consulted for the owner procedure",MODEL)
    v.link("Anthropic command-line options",CLI)
