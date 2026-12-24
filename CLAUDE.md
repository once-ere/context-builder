# K. Mandatory repository framework

K1. Scope. Every contributor and every OpenAI or Anthropic agent must follow these rules for every task in this repository. Before editing, enter `/Users/nsh/Developer/github/context-builder` with `cd` and read `docs/guide/HARD-RULES.pdf` in full. If you cannot read it, stop and report the problem. Apply the review, calculation, documentation and publication requirements to delegated work as well.

K2. Root directory. The only tracked files at the root are `.gitignore`, `LICENSE`, `Makefile`, `README.md`, `AGENTS.md` and `CLAUDE.md`. The two agent instruction files must have identical text derived from this section. Do not add another root file or directory, change these rules or weaken their enforcement without an explicit instruction from the owner.

K3. File placement. Use exactly four tracked top-level directories. Place current editions and provenance in `docs/`, illustrations in `docs/figures/` and guides and rules in `docs/guide/`. Place calculation programs in `checks/` and the ledger and results in `checks/evidence/`. Place maintenance and publication tools in `scripts/`. Preserve superseded records with their evidence in dated directories under `archive/`.

K4. Inventory. Register each intended published path in `scripts/layout.py`. Validation and publication must use the same inventory. Keep private inputs, prompts, local environments, caches, temporary files and unrelated changes out of Git. Do not publish symbolic links, duplicate drafts or unexplained deletions.

K5. Before work. On the configured Mac, run `make install-hooks` in each new checkout to enable the local Git check before a push. Preserve existing hooks. Run `make check` before editing and again before publication. Investigate any failure, correct it within scope and repeat the check. Never skip a failed check.

K6. Source and review. Edit `docs/guide/HARD-RULES.tex` for an authorized rule change. For the current research editions and guide edit `scripts/documents.py` and `scripts/guide.py`, respectively. Run `make verify` for calculation changes before writing results. In the activated project environment run `python scripts/documents.py --write` for reviewed source changes. Obtain the required independent reviews. Run `make build` and inspect the compiled pages. Use `make archive` only for the historical stop record.

K7. Publication. Inspect the exact changes. Publish completed work directly to `main` at <https://github.com/once-ere/context-builder.git> under J1 through J3. Use `make publish` for one publication or `make watch` for repeated publication. Never force a push or bypass validation. Confirm the remote commit and report the checks performed and any unresolved limitations.

K8. Examples. For Advanced Placement students, a new diagram belongs in `docs/figures/` with its source and a registered filename. For graduate students, a revised calculation requires the program, its verified output, the matching ledger entries and the regenerated editions in their designated directories.
