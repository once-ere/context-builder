# Context Builder

A proposed research context on loops, spinors and gravitation for use with OpenAI and Anthropic models. The definitions, assumptions and tested results are labeled separately.

[Read the proposal](docs/context-proposed.md)  ·  [Open the PDF](docs/context-proposed.pdf)  ·  [LaTeX source](docs/context-proposed.tex)

## Reading paths

**For Advanced Placement students.** Start with the multiplication table on page 2. The graphs on page 4 illustrate the norm condition. The two trees on page 5 show where parentheses enter a product.

**For graduate students.** Pages 3–7 give the algebra and the Lorentz action. Pages 8–18 examine the no-go theorems and prove the result about maps to groups. Pages 19–29 develop the field calculations. Pages 30–40 record corrections and verification.

[Master provenance](docs/MASTER-provenance.md)  ·  [PDF](docs/MASTER-provenance.pdf)  ·  [LaTeX source](docs/MASTER-provenance.tex)  ·  [Claims ledger](checks/evidence/claims.json)  ·  [Recorded results](checks/evidence/run.txt)

## Reproduce the work

Run commands from the repository root on the configured Mac. The checks use a local Python environment. The document build uses TeX Live and Poppler. The calculation uses Rust with Cargo, C with CMake, C++, Python, Ruby and a local Wolfram kernel outside the sandbox.

| Command | Purpose |
|---|---|
| `make install-hooks` | Enable the Git check before a push in this checkout. |
| `make check` | Validate registered paths, links, text and evidence without rebuilding. |
| `make verify` | Run all six implementations and compare their results. |
| `make build` | Compile the current editions, guide and figures. |
| `make archive` | Reproduce the historical stop record separately. |
| `make publish` | Check and publish registered files once to main. |
| `make watch` | Publish immediately and repeat every 60 seconds. |

## Mandatory repository framework

Read the [hard rules](docs/guide/HARD-RULES.pdf) before editing. [Section K](docs/guide/agent-instructions.pdf) is mandatory. The root files [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) carry identical instructions. Rule K5 requires GitHub to validate the exact commit before updating main. The publisher uses a temporary tag and waits for the result on the exact commit. The local hook is additional.

**.github/workflows/** is reserved for validation. **docs/** holds the current editions, illustrations and printable guide. **checks/** contains the calculation programs and their evidence. **scripts/** contains the build, review and publication tools. **archive/** holds the [earlier stop record](archive/2026-12-24-stop/STOP-provenance.md) and its supporting files.

Register new published paths in [the file inventory](scripts/layout.py). Edit the document sources in [the edition generator](scripts/documents.py) or [the guide generator](scripts/guide.py). After review, activate the project environment and run `python scripts/documents.py --write`, then `make build` and `make check`. Keep private inputs, local environments and temporary files outside the published inventory.

## Organization history

The reorganization preserves the research from commit `7f9f3e4`. It separates current work from the archived decision and uses one file inventory for validation and publication.
