# HARD RULES

## A. Where and with what you work

A1. Working directory. Your working directory for this project is `/Users/nsh/Developer/github/context-builder`.
You must run `cd` in `/Users/nsh/Developer/github/context-builder`.

A2. Repository. The repository for this project is
<https://github.com/once-ere/context-builder.git>, i.e.,
[context-builder on GitHub](https://github.com/once-ere/context-builder.git).
Push item immediately to the repo as soon as the item is updated or completed.

A3. This computer. You must use this computer for all Wolfram app calculations, Rust calculations and Python calculations, and you have full permissions to use this computer for all calculations.

A4. Local applications. Use `/Applications/WolframScript.app` or `/Applications/Wolfram.app` for Wolfram work on this computer. Do not use a cloud or sandboxed Wolfram application.

For Rust development, builds and execution use `/Users/nsh/.cargo/bin/cargo`, `/Users/nsh/.cargo/bin/rustc` and the other local tools in `/Users/nsh/.cargo/bin/`.

Use `/Users/nsh/.local/bin/uv` when needed. The following example sets up the Python environment from the project root.
```bash
/Users/nsh/.local/bin/uv venv /Users/nsh/Developer/github/context-builder/my-venv --prompt "py312"
export UV_PROJECT_ENVIRONMENT="/Users/nsh/Developer/github/context-builder/my-venv"
source /Users/nsh/Developer/github/context-builder/my-venv/bin/activate
```

Python. Activate the local environment once per terminal and use Python and pip on this machine, or use uv. The activation command and example upgrade commands are
```bash
source "/Users/nsh/Developer/github/context-builder/my-venv/bin/activate"
python.exe -m pip install --upgrade pip
python3 -m pip install --upgrade notebook
python -m pip install --upgrade jupyter
python3 -m pip install --upgrade jupyter
pip install --upgrade jupyter
```

Maple. Use the following local application when needed. The existing shell alias `maple` in `.zshrc` launches it.
```bash
"/Applications/Maple 2026/Maple 2026.app/Contents/MacOS/JavaAppLauncher"
alias maple='DYLD_INSERT_LIBRARIES=/Users/nsh/Developer/rust/george_hooks_rust/target/release/libgeorge_hooks_rust.dylib "/Applications/Maple 2026/Maple 2026.app/Contents/MacOS/JavaAppLauncher" &'
```

A5. The 360 second limit. If any agent or turn/stage takes more than 360 seconds to complete, then: (a) stop this process; (b) write a provenance note stating the text of the command and why it is important; (c) write a named handoff markdown file for possibly continuing the turn/stage; (d) notify the user of this problem; (e) continue other turn/stages and do not stop.

## B. Honesty, obedience, no shortcuts

B1. DO NOT LIE. When you lie, explain in a provenance why you made up an answer or a response, and then pause for further instructions.

B2. YOU MUST FOLLOW INSTRUCTIONS EXACTLY, or explain in a provenance why you cannot, and then pause for further instructions.

B3. DO NOT TAKE SHORTCUTS. You are notorious for taking shortcuts. Either do the required reasoning for this project, and the concomitant creation actions and calculation actions, or quit after explaining in a provenance.

B4. Precision and independent review. Use accepted mathematical and scientific
language. Explain specialized terms and notation for each audience. Conventional
expressions such as “kills” are acceptable when the object, map and intended
image are clear in context. A preference for another wording is not an error.
For each turn or stage assign an independent terminology reviewer. Tell the
owner who reviewed it and how to verify the assignment and reply in the
activity record. If a passage is genuinely ambiguous or incorrect, record the
issue and correction, repeat affected checks and obtain independent review of
the correction before publication. Continue other work. Do not terminate the
project over a terminology finding.

B5. NEVER give an evasive answer.

B6. Consequences. Just quit if you cannot follow these instructions; I will use Claude-fable instead. Follow these rules, or you will be fired, and reported to your MANAGER and on X.

## C. Documents

C1. Audience. Your target audience is comprised of two groups:
[1]  ignorant (of your solution) but clever first year physics and mathematics Ph.D. students. These students must be able to learn from your solution, and must be able to teach others;
[2]  ignorant (of your solution) but clever Advanced Placement (AP) high school students. These students must be able to learn from your solution, and must be able to teach others;
Explanations must be given twice, at two vastly different levels: physics and mathematics Ph.D. students
and  AP high school students. Never forget this.

C2. Quality. Always create documents and manuscripts that are correct, complete, well-thought-out, well-organized and precise, written for ignorant students who are learning and will teach your solution to others. The same holds for all documentation, symbol and provenance files.

C3. Self-contained files. In each and every file that you create, NEVER refer the reader to some other manuscript, document, provenance, or symbol file. Put every equation, symbol and definition that you create and/or use in the very file you are creating.

C4. Formats. All markdown files must have LaTeX (.tex) versions that are compiled to PDF. All documentation, symbol and provenance files must have markdown .md, .tex and .pdf versions.

C5. Provenance. All created documents and manuscripts must always have a concomitant provenance file. syntax: "create a provenance", "with provenance" and "and provenance" mean: create provenance files in markdown .md, .tex and .pdf.

C6. Symbols. Be alert and critically aware that many of the original files that exist in `/Users/nsh/Developer/github/context-builder` often use the SAME symbol notation for completely different objects. You must handle 100% of this problem without ambiguity or error. You must prove that you have resolved this critical issue by creating a MASTER provenance for PROJECT 'context-builder', which integrates a clear and well organized discussion of your symbol identifications and your remedies/actions, for each and every one of these relevant files. Then you must promulgate and use these unique symbol definitions for your PROJECT 'context-builder' solution.

## D. Code, calculations, figures

D1. Source for everything. Include the source code for all of your equations, results, figures, graphs, calculations and predictions.

D2. Commented and documented. For each and every calculation and computed value, always create commented source code and instructions for using the code, with provenance. Include carefully and precisely written comments in all of your source code. Document (including provenance) how to compile and run your code.

D3. Languages.
YOUR Source code must be written in 6 languages, all of which must be used to create functions
with the same name, take arguments of the 'same' name, type (obviously the types vary according to language; you figure it out),
[A] in the pure Rust programming language and use cargo
and a correct folder structure;
also
[B]  in the "C" programming language with a cmake build in its own folder;
[C] in python3, in its own folder;
[D] in Mathematica,  in its own folder.
Check and verify the results against one another.

D4. Execute. As a check, you must execute your code, with provenance.

D5. Figures. Always present carefully designed graphs and figures for each prediction.

## E. No uncomputed claims

E1. No claim without a check ID. Every physics statement in a document (a formula, a sign, "X does not act in channel Y", a number) must cite the ID of a program check that tests exactly that statement. If no check exists, the sentence is written as "NOT COMPUTED" or left out.

E2. A claims ledger. One file lists every claim with its status: computed (with check ID and commit), cited (with reference and page), or assumed (stated as an assumption in the text). No other status is allowed.

E3. A build gate. A script runs before every build and fails the build if any claim in the .tex has no ledger entry. This is the same mechanism that already stopped the build when a number was typed by hand, extended from numbers to statements.

E4. Negative claims get special treatment. "Does not act", "vanishes" and "is negligible" are the most dangerous, because they are the easiest to write from intuition. Each one needs an explicit computation showing the zero, in two independent languages.

E5. An independent audit pass. After each document, a separate reviewer with no access to the author's reasoning reads only the text and the ledger and tries to find any statement without a check. The author does not audit their own work.

E6. Checks come before text. The order is always program, then verified output, then sentence, never the reverse.

## F. Solvers (added by the owner on 5 December 2026)

F1. Use "/Applications/WolframScript.app" and "/Applications/Wolfram.app".

F2. Never use any sophomoric integrator such as the Runge-Kutta 4th order (RK4) solver in any calculation.

F3. INSTEAD always use IDA inside the Wolfram function NDSolve, and use the pure rust version of cvode/IDA (or some other applicable SUNDIALS algorithm)
found on the owner's repo
<https://github.com/once-ere/rustSolveIt_macos-silicon_SUNDIALS_7_8_0.git>,
i.e.,
<https://github.com/once-ere/rustSolveIt_macos-silicon_SUNDIALS_7_8_0.git>
for executable pure rust code and python code.

F4. Remember, use CVODE and/or IDA integrators (two integrators of the library SUNDIALS). CVODE instead of RK4 always.

## G. Lord Section 4: checked errata and conventions

G1. Check 13. Lord, pages 434 and 436. Fix conventions before checking Lord's connection: for the active spinor law $\psi'=S\psi$ and Lord's derivative $D_a=d_a-\Gamma_a$, covariance requires

$$
\Gamma'_a=S\Gamma_aS^{-1}+(d_aS)S^{-1}=S\Gamma_aS^{-1}-S(d_aS^{-1}).
$$

Lord's printed Eqs. (4-14) and (4-31), with $+S(d_aS^{-1})$, fail this covariance check under those conventions and leave $2(d_aS)\psi$.

G2. Check 14. Lord, page 435. With four-component Dirac matrices normalized by $\operatorname{tr}(\gamma^a\gamma_b)=4\delta^a{}_b$, derive the frame connection from Eq. (4-19) as

$$
C_{ba}{}^e=\frac14\operatorname{tr}\!\left[\big(d_a\gamma_b-[\Gamma_a,\gamma_b]\big)\gamma^e\right].
$$

The $\tfrac12\operatorname{tr}[(d_a\gamma_b)\gamma^e]$ term printed in Eq. (4-20) is inconsistent with this four-component trace normalization. Re-derive any split into Lord's auxiliary-field term using the explicit normalization of $\gamma^{bc}$; do not silently copy it.

G3. Keep a line-by-line status table for Lord Eqs. (4-1)--(4-51). A visual read is not a program check; claim only those formulas that have been derived and checked in code. State other equations as NOT COMPUTED.

## H. Rust calculation packages

H1. Every Rust calculation must be delivered as a Cargo-compatible package with its own valid `Cargo.toml` and standard `src/main.rs` or `src/bin/` layout. Include explicit `cargo build` and `cargo run` instructions and execute the calculation through Cargo. Retain its run output. Do not deliver a standalone `.rs` calculation as the only buildable form.

## J. Publishing this project

J1. Publish project work directly to `main` at <https://github.com/once-ere/context-builder.git>. Do not create or target another branch, and do not require a compare page or pull request, unless the owner explicitly changes this instruction.

J2. The project's `push_to_main.sh` must publish to `main` immediately and repeat every 60 seconds by default; `--once` requests one publish. The `auto_push_every_60s.sh` launcher must call the same main publisher. Both use the exact destination URL in J1 and push without force.

J3. Keep unrelated local files and deletions out of the publish. Preserve existing destination files. If a safe direct push cannot be completed, report the concrete failure and continue unaffected work.

## K. Mandatory repository framework

K1. Scope. Every contributor and every OpenAI or Anthropic agent must follow these rules for every task in this repository. Before editing, enter `/Users/nsh/Developer/github/context-builder` with `cd` and read `docs/guide/HARD-RULES.pdf` in full. If you cannot read it, stop and report the problem. Apply the review, calculation, documentation and publication requirements to delegated work as well.

K2. Root directory. The only tracked files at the root are `.gitignore`, `LICENSE`, `Makefile`, `README.md`, `AGENTS.md` and `CLAUDE.md`. The two agent instruction files must have identical text derived from this section. The sole infrastructure exception is specified in K3. Do not add another root file or directory, change these rules or weaken their enforcement without an explicit instruction from the owner.

K3. File placement. Use four project directories and one exception for validation. Only `.github/workflows/hard-rules.yml` may be tracked under `.github/`. Place current editions and provenance in `docs/`, illustrations in `docs/figures/` and guides and rules in `docs/guide/`. Place calculation programs in `checks/` and the ledger and results in `checks/evidence/`. Place maintenance and publication tools in `scripts/`. Preserve superseded records with their evidence in dated directories under `archive/`.

K4. Inventory. Register each intended published path in `scripts/layout.py`. Validation and publication must use the same inventory. Keep private inputs, prompts, local environments, caches, temporary files and unrelated changes out of Git. Do not publish symbolic links, duplicate drafts or unexplained deletions.

K5. Automatic enforcement. GitHub must require the `HARD RULES` check from GitHub Actions on the exact commit before updating `main`, including from a fresh checkout. Allow no bypass actors. The publisher creates a temporary tag whose name begins with `hard-rules/` for validation and removes it afterwards. A tag is not a working branch. Run `make check` before editing and publication. Use `make install-hooks` on the configured Mac for an additional local check. Preserve existing hooks. Correct failures and repeat validation.

K6. Source and review. Edit `docs/guide/HARD-RULES.tex` for an authorized rule change. For the current research editions and guide edit `scripts/documents.py` and `scripts/guide.py`, respectively. Run `make verify` for calculation changes before writing results. In the activated project environment run `python scripts/documents.py --write` for reviewed source changes. Obtain the required independent reviews. Run `make build` and inspect the compiled pages. Use `make archive` only for the historical stop record.

K7. Publication. Inspect the exact changes. Publish completed work directly to `main` at <https://github.com/once-ere/context-builder.git> under J1 through J3. Use `make publish` for one publication or `make watch` for repeated publication. Never force a push or bypass validation. Confirm the remote commit and report the checks performed and any unresolved limitations.

K8. Examples. For Advanced Placement students, a new diagram belongs in `docs/figures/` with its source and a registered filename. For graduate students, a revised calculation requires the program, its verified output, the matching ledger entries and the regenerated editions in their designated directories.

**END OF HARD RULES**
