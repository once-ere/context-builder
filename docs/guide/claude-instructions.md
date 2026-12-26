# Owner transfer instructions

## 01  Start here on the owner’s Mac

**01   /   OWNER PROCEDURE   /   READ BEFORE LAUNCH**

Use Claude Code in the existing checkout. This is the shortest path because the Mac already holds the working files, tools and local evidence. The owner chooses when to begin a session. Local preparation sends nothing to Claude. Starting an online session can transmit the text or files the client reads. Limit its access to approved project material.

The owner’s checkout is `/Users/nsh/Developer/github/context-builder`. The publication destination is `https://github.com/once-ere/context-builder.git` on `main`.

Research baseline   `d6ca8864418f4a1faab27072bf6e3907332f65ab`. The transfer commit follows this research snapshot. Keep later work if main has advanced.

### For Advanced Placement students

A repository is a collection of files with a version history. A commit is a saved version. Main is the published line of versions. A bundle is a portable copy of Git history. The private archive also contains inputs the public repository omits. Keep that archive on storage you control.

Begin with pages 2 and 3. Give the receiving agent the task on page 4. Ask it to describe the last result and the remaining problem before it changes any files. Check its answer against page 4. Use pages 5 and 6 only when you authorize more work. Page 7 covers recovery.

### For graduate researchers

The research brief is `docs/guide/claude-handoff.md`. The operational history is `docs/guide/project-actions.md`. Each has LaTeX and PDF editions. The project also includes the checked proposal, master provenance, calculation sources, figures, evidence, archived stops and protected publisher. Treat the task as a transfer of evidence and constraints. Session memory and credentials do not travel with it.

### Keep the two copies separate

The local export is `.local/claude-fable-handoff.zip`. Keep it private. The archive format includes the committed history, a revision receipt, checksums, transfer guides, original inputs, supplementary notebooks and earlier evidence bundles. It omits chat logs, prompts, authentication data, virtual environments and unrelated drafts. Existing local files stay in place. No upload of the archive is needed.

Use the existing checkout for normal work. A downloaded GitHub source ZIP lacks Git ancestry, original private inputs and installed tools. Do not work inside the frozen historical ZIP under the collapse study.

## 02  Verify the working copy

**02   /   MAC TERMINAL   /   BEFORE EDITING**

Open Terminal. Run the following block in the same window you will use for Claude. Read the complete rules. If the PDF cannot be read, stop and resolve that first. Near-identical files at the root can be old copies.

```text
cd /Users/nsh/Developer/github/context-builder
pwd
pdftotext -layout docs/guide/HARD-RULES.pdf -
git status --short --branch
git branch --show-current
git remote get-url origin
git remote get-url --push origin
git rev-parse HEAD
```

The path must be the owner’s project, the branch `main` and both URLs `https://github.com/once-ere/context-builder.git`. Only after confirming both URLs, run `git ls-remote origin refs/heads/main`. Compare the full commit IDs. Resolve any difference before the next block, then repeat the checks from the top. On the delivered Mac the transfer revision is also recorded in the private ZIP. A later tip can legitimately differ. Inspect its history before proceeding.

```text
git status --porcelain --untracked-files=no
cmp AGENTS.md CLAUDE.md
base=d6ca8864418f4a1faab27072bf6e3907332f65ab
git merge-base --is-ancestor "$base" HEAD && echo "Base present"
source my-venv/bin/activate
make check
make install-hooks
python scripts/handoff_history.py --audit
python scripts/handoff_package.py
```

Expect a blank tracked status, matching instructions, Base present and passing checks. The last two commands require full Git history and the local research inputs respectively. A missing environment is covered on page 5. An existing conflicting hook must be preserved and integrated before any push.

If the IDs differ, fetch with `git fetch --no-tags origin main` and inspect `git log --left-right --oneline HEAD...origin/main`. Only for a clean, confirmed behind-only main use `git merge --ff-only origin/main`. If the histories diverge or the worktree has unexplained changes, preserve them, identify their owner and resolve the difference first. Never erase local files to force a match.

## 03  Select Claude Fable deliberately

**03   /   CLAUDE CODE   /   OWNER CONTROLS ACCESS**

The installed command reported Claude Code 2.1.222 at preparation. Authentication, billing consent and Fable entitlement were not tested. This transfer did not start a model session, change the installed client or send research to Anthropic.

```text
command -v claude
claude --version
claude --help
```

Anthropic lists version 2.1.321 or later for Fable 5.2 and 2.1.257 or later for Fable 5.1. To use the current Fable alias on this older client, update with the approved installation method. For the native updater run the two lines below. If centrally managed, ask the administrator to supply a compatible version.

```text
claude update
claude --version
```

For an eligible current client start an interactive planning session from the verified directory. Review any project trust prompt, configured integrations and account selection. Approve only resources you intend to share. Use the official login flow if required. Keep passwords, keys and tokens out of the conversation.

```text
claude --permission-mode plan --model fable
```

Inside Claude, run `/model` and verify the selected Fable model and version. For the Claude apps gateway choose `/model claude-fable-5-2` explicitly. For other providers use their authorized Fable identifier. If an older Fable is actually intended, select its explicit supported identifier. Do not accept a different family silently. A model alias can change over time.

If Fable is disabled, unavailable, switches model or requires additional credits, pause. Check account access, the usage notice and the active model again. Decide whether to authorize cost yourself. Plan mode is an initial working mode. Review permissions and actual operations separately.

[Anthropic model selection, versions and billing](https://code.claude.com/docs/en/model-config)

[Anthropic CLI reference for model and permission flags](https://code.claude.com/docs/en/cli-reference)

## 04  Give the task and check receipt

**04   /   FIRST SESSION   /   NO RESEARCH EDITS YET**

In the existing session, give the receiving agent the following intake task. The task below is sufficient to begin from the local checkout. Leave private sources out of the initial request.

### Intake task to give Claude

Take custody of Context Builder in the current directory. Begin with the active rules in `docs/guide/HARD-RULES.pdf` and the root agent instructions. If the rules cannot be read, stop and report that fact. Exclude private inputs, .local, private archives, credentials and unrelated files. Name the B4 reviewer. Tell the owner how to locate the assignment and reply in the activity record. Read `docs/guide/claude-handoff.md` and identify the baseline, current main commit and local changes. Inspect the action register and the evidence for the latest result. Keep this first session read-only. Do not publish, start a watcher or ingest unrelated files.

Return a receipt stating the law and preparation that must remain fixed, what is proved, what is open, and a first test that could falsify your proposed next step. Identify the source pages and check IDs. Distinguish a mechanical test from a proof. Wait for my research instruction.

### How to recognize a correct receipt

For students, a box can hold many quanta after it opens. Knowing the opening probability is insufficient to bound the contents. The empty start admits decay of every fixed polynomial excess moment. For a general wave the unresolved range sits between a fixed low threshold and a growing upper threshold. Checks 631-633, 648-650 and 663-666.

For graduate readers, the target uses positive cosmological constant, a fixed regular center, a single undisplaced coherent state and the original positive-inclusion Hamiltonian. The full exponential shape test remains NOT COMPUTED, even at the vacuum. The revised two-reading result and the shrinking time window do not settle it. Checks 585-630, 641-651 and 665-666.

Compare the commit with your Terminal output, record the actual model shown by the client, and require a corrected receipt if either scope or history is wrong. Once satisfied, retain the receipt privately. End the session here if custody alone is the goal.

## 05  Authorize and reproduce work

**05   /   AFTER THE RECEIPT   /   CONFIGURED MAC**

For a new research task, tell Claude the exact objective and what files it may modify. Use the normal interactive mode for edits. Confirm that `claude --help` lists manual before using that flag. You can start a fresh session with `claude --permission-mode manual --model fable` and repeat the intake if necessary. Keep terminal commands and approvals visible.

### Check prerequisites

```text
cd /Users/nsh/Developer/github/context-builder
command -v git gh make timeout python3 cmake clang++ ruby
command -v pdflatex pdftotext pdfinfo pdftoppm shasum
ls /Users/nsh/.cargo/bin/{cargo,rustc}
ls /Applications/Wolfram.app/Contents/MacOS/WolframKernel
ls /Applications/WolframScript.app/Contents/MacOS/wolframscript
```

Use the configured tools. If the environment alone is absent, use `/Users/nsh/.local/bin/uv venv --offline my-venv` once from the project root. The scripts use the standard library. Restore missing licensed tools and the TeX installation with the owner before calculation. Run the following in order. Check each return status before the next step.

```text
source my-venv/bin/activate
make check
make install-hooks
DIRECT_WOLFRAM_KERNEL=1 timeout 300 make verify
git diff -- checks/evidence/run.txt
```

A baseline replay should leave the saved output unchanged. The direct setting runs the installed kernel. Two older launcher probes stalled. No cloud Wolfram service is authorized. The six programs must agree before a revised result is written. For a solver use the owner’s IDA or CVODE requirements in F. The saved excess proof uses no numerical evolution.

### Time and independent review

Limit each process, stage and reviewer to 360 seconds. If one exceeds that limit, stop that process, record the command and why it matters, write a named continuation handoff with provenance, notify the owner and continue unaffected stages. Use a separate terminology reviewer per stage and an independent text-and-ledger reviewer per document. If independent review is unavailable, arrange a separate reviewer before publication. Record and retest genuine corrections under B4.

## 06  Build and publish only authorized work

**06   /   CHECKPOINTS   /   MAIN ONLY**

For students, a passing check says the saved evidence and the files agree. A person still needs to examine the argument. For maintainers, put calculation programs in `checks/`, results in `checks/evidence/`, research editions in `docs/` and diagrams in `docs/figures/`. Register published paths in `scripts/layout.py`. Keep source inputs, chat material, secrets, caches and local copies private.

Edit `scripts/documents.py` for research and `scripts/guide.py` for the main guide. This transfer uses `scripts/handoff.py` and `scripts/handoff_text.py` through that same generator. Preserve the dated snapshot. The active rules require separate owner authorization to change. Keep the three old stop records intact.

```text
python scripts/documents.py --write
python scripts/documents.py --gate
git diff --stat
git diff --check
```

Stop on any failure. Pause here for independent text and ledger review. Resolve any findings and obtain re-review before compiling.

```text
timeout 340 make build
make check
git status --short --branch
git diff
bash scripts/Publish-and-Verify.command --preflight
```

Review source changes before generation. Obtain the independent audits of generated text and ledger before building. Inspect the rendered pages, claims, new files and all revisions. Fix any discrepancy and repeat the affected verification and audit. Preflight assembles a local test tree. It does not publish.

### After an explicit research assignment that includes publication

Stop on any failure. Check the exact file list and permissions before continuing.

```text
gh auth status --hostname github.com &&
make check &&
timeout 340 make publish &&
git rev-parse HEAD origin/main
git ls-remote origin refs/heads/main
bash scripts/Publish-and-Verify.command --check-local
```

Use the one-time publisher. It tests the candidate using a temporary hard-rules/ tag, waits for GitHub’s HARD RULES check and updates main by fast-forward. Confirm identical tips, the successful job on that commit and removal of the temporary tag. If the remote moves or checks fail, preserve local changes, inspect the reason and repeat the checks. Never force publication or disable validation.

## 07  Recover without overwriting work

**07   /   OWNER-ONLY BACKUP   /   OPTIONAL**

Skip this page for the working checkout. If you need recovery, keep the ZIP private and unpack it into a new empty temporary directory. On another Mac, first set the archive variable to the actual saved location. Run each line only after the previous one succeeds. These commands inspect the backup. They do not authorize project edits outside the required path.

```text
cd /Users/nsh/Developer/github/context-builder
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
cat TREE
```

If the checkout is gone, omit the first line and use an absolute path to your saved ZIP. Require both pairs of identifiers to agree. The file list checks consistency. Compare the revision independently with the publication receipt. An offline clone points to the bundle. It does not yet point to GitHub.

Keep the restored checkout separate until you have confirmed the required destination is absent and preserved any previous local work. Only then, from the recovery directory, restore it to the authorized path. The private folder includes a hidden historical rules directory. Copy only into this newly restored checkout.

```text
dest=/Users/nsh/Developer/github/context-builder
test ! -e "$dest" && test ! -L "$dest" &&
mv restored "$dest" &&
cd "$dest" &&
git remote set-url origin https://github.com/once-ere/context-builder.git &&
cp -Rn "$recovery/private/." . &&
git fetch --no-tags origin main
```

Stop immediately if any step fails. Do not repeat the last lines separately. Keep earlier/ and evidence/ in the private recovery folder. They hold alternative Git objects, not extra production branches. Return to page 2. Without a backup, clone the stated remote into an absent destination with `git clone --branch main` followed by the URL and destination. Restore owner inputs separately.

Provenance. Procedure assembled from the active rules, registered publisher, installed CLI help, Anthropic’s model and CLI references on page 3 and the transfer inventory. No Claude login or research execution is implied.
