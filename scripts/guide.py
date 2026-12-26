"""Render the repository guide in Markdown and LaTeX from identical records."""
import re
from layout import FILES

# Titles, paths and commands are navigation, not additional physical results.
# Each statement has a locator in the repository or its previous main tree.
sections = [
    ('Context Builder', 'Repository organization', [
        'A proposed research context on loops, spinors and gravitation for use with OpenAI and Anthropic models. For positive Lambda see pages 85–102 and the cylinder models on pages 268–673. The eight studies below preserve zero-Lambda controls.',
        '[Read the proposal](docs/context-proposed.md)  ·  [Open the PDF](docs/context-proposed.pdf)  ·  [LaTeX source](docs/context-proposed.tex)',
        '[Claude Fable handoff](docs/guide/claude-handoff.md)  ·  [Owner instructions](docs/guide/claude-instructions.pdf)  ·  [Project actions](docs/guide/project-actions.pdf)',
    ]),
    ('A local quantum metric and its limits', 'All components and constraint tests', [
        '[Study](docs/full-metric/full-metric.md)  ·  [PDF](docs/full-metric/full-metric.pdf)  ·  [LaTeX](docs/full-metric/full-metric.tex)  ·  [Provenance](docs/full-metric/cell-provenance.md)  ·  [Record PDF](docs/full-metric/cell-provenance.pdf)  ·  [Record LaTeX](docs/full-metric/cell-provenance.tex)',
    ]),
    ('Spacelike commutativity at fixed mass', 'Wave locality and calculation record', [
        '[Study](docs/wave-locality/wave-locality.md)  ·  [PDF](docs/wave-locality/wave-locality.pdf)  ·  [LaTeX](docs/wave-locality/wave-locality.tex)  ·  [Provenance](docs/wave-locality/wave-provenance.md)  ·  [Record PDF](docs/wave-locality/wave-provenance.pdf)  ·  [Record LaTeX](docs/wave-locality/wave-provenance.tex)',
    ]),
    ('A quantum metric at fixed mass', 'Quantum metric and verification', [
        '[Study](docs/quantum-metric/quantum-metric.md)  ·  [PDF](docs/quantum-metric/quantum-metric.pdf)  ·  [LaTeX](docs/quantum-metric/quantum-metric.tex)  ·  [Provenance](docs/quantum-metric/metric-provenance.md)  ·  [Record PDF](docs/quantum-metric/metric-provenance.pdf)  ·  [Record LaTeX](docs/quantum-metric/metric-provenance.tex)',
    ]),
    ('Quantum correlations and nonlinear gravity', 'Correlated evolution and evidence', [
        '[Study](docs/correlated-gravity/correlated-gravity.md)  ·  [PDF](docs/correlated-gravity/correlated-gravity.pdf)  ·  [LaTeX](docs/correlated-gravity/correlated-gravity.tex)  ·  [Provenance](docs/correlated-gravity/correlation-provenance.md)  ·  [Record PDF](docs/correlated-gravity/correlation-provenance.pdf)  ·  [Record LaTeX](docs/correlated-gravity/correlation-provenance.tex)',
    ]),
    ('Nonspherical stability and modified creation operators', 'Tensor study and calculation record', [
        '[Study](docs/tensor-stability/tensor-stability.md)  ·  [PDF](docs/tensor-stability/tensor-stability.pdf)  ·  [LaTeX](docs/tensor-stability/tensor-stability.tex)  ·  [Provenance](docs/tensor-stability/tensor-provenance.md)  ·  [Record PDF](docs/tensor-stability/tensor-provenance.pdf)  ·  [Record LaTeX](docs/tensor-stability/tensor-provenance.tex)',
    ]),
    ('Neutral collapse and nonlinear radial stability', 'Neutral study and verification record', [
        '[Study](docs/neutral-collapse/neutral-collapse.md)  ·  [PDF](docs/neutral-collapse/neutral-collapse.pdf)  ·  [LaTeX](docs/neutral-collapse/neutral-collapse.tex)  ·  [Provenance](docs/neutral-collapse/neutral-provenance.md)  ·  [Record PDF](docs/neutral-collapse/neutral-provenance.pdf)  ·  [Record LaTeX](docs/neutral-collapse/neutral-provenance.tex)',
    ]),
    ('Elastic matter and charged collapse', 'Elastic study and reproduction record', [
        '[Study](docs/elastic-collapse/elastic-collapse.md)  ·  [PDF](docs/elastic-collapse/elastic-collapse.pdf)  ·  [LaTeX](docs/elastic-collapse/elastic-collapse.tex)  ·  [Provenance](docs/elastic-collapse/elastic-provenance.md)  ·  [Record PDF](docs/elastic-collapse/elastic-provenance.pdf)  ·  [Record LaTeX](docs/elastic-collapse/elastic-provenance.tex)',
    ]),
    ('Schwarzschild and Oppenheimer–Snyder trapping', 'Spherical models and calculation record', [
        '[Study](docs/trapped-surfaces/trapped-surfaces.md)  ·  [PDF](docs/trapped-surfaces/trapped-surfaces.pdf)  ·  [LaTeX](docs/trapped-surfaces/trapped-surfaces.tex)  ·  [Provenance](docs/trapped-surfaces/trapping-provenance.md)  ·  [Record PDF](docs/trapped-surfaces/trapping-provenance.pdf)  ·  [Record LaTeX](docs/trapped-surfaces/trapping-provenance.tex)',
    ]),
    ('Locality and gravitational collapse', 'Local observables, evolution and the trapped surface test', [
        '[Study](docs/locality-and-collapse/locality-and-collapse.md)  ·  [PDF](docs/locality-and-collapse/locality-and-collapse.pdf)  ·  [LaTeX](docs/locality-and-collapse/locality-and-collapse.tex)',
    ]),
    ('Quantum creation and Einstein evolution', 'Spacetime evolution and its limits', [
        '[Study](docs/einstein-evolution.md)  ·  [PDF](docs/einstein-evolution.pdf)  ·  [LaTeX](docs/einstein-evolution.tex)',
    ]),
    ('Preserving the Einstein constraints', 'Classical repair and modified quantum law', [
        '[Study](docs/constraint-repair.md)  ·  [PDF](docs/constraint-repair.pdf)  ·  [LaTeX](docs/constraint-repair.tex)',
    ]),
    ('Quantum dynamics at all energies', 'Preferred-time model and its limitations', [
        '[Study](docs/all-energy-gravity.md)  ·  [PDF](docs/all-energy-gravity.pdf)  ·  [LaTeX](docs/all-energy-gravity.tex)',
    ]),
    ('Quantum gravity at low energy', 'Standalone study and verification handoff', [
        '[Study](docs/quantum-gravity.md)  ·  [PDF](docs/quantum-gravity.pdf)  ·  [LaTeX](docs/quantum-gravity.tex)  ·  [Local verification handoff](docs/kernel-handoff.md)',
    ]),
    ('Reading paths', 'Proposed context, pages 1–673 and master provenance, pages 334–757', [
        '**For Advanced Placement students.** Try the table on page 2, the graphs on page 4 and the two trees on page 5. Follow the square on page 26. For gravity, start with the revised model table on page 85 and the two horizons on page 87. For the quantum cylinder, start on page 268 and compare pages 288, 305, 324, 346, 362, 380, 399, 419, 439, 464, 487, 509, 534, 566, 592, 621 and 647.',
        '**For graduate students.** Pages 3–24 cover loops, translations and the no-go results. Pages 25–58 develop Loom and pages 59–84 give field calculations and corrections. Compare the eight positive-Lambda studies on pages 85–102 with their zero-Lambda controls on pages 103–267. The cylinder sequence covers fixed resolution (268–287), the sharp limit (288–304), the field Hamiltonian (305–323), finite-time evolution (324–345), a lower bound (346–361), prescribed binding (362–379), a moving canonical frame (380–398), tests of representation and ordering (399–418), unitary evolution between Hilbert spaces (419–438), selected trajectories and a counterexample (439–463), convergence from initial data alone (464–486), two spatial limits at fixed Planck scale (487–508), trajectory recovery with one random initial displacement under a Hessian condition (509–533), undisplaced recovery for explicit two-polarization waves on a short interval (534–565), a revised quantization for every regular center (566–591), the unchanged law with a finite-mode theorem, a full vacuum result and a conditional extension to regular centers (592–620), moment estimates for that law (621–646) and excess occupations (647–673). The last chapter proves polynomial excess decay at the vacuum and a moving outer threshold for general centers. The intermediate range for general centers remains open. The master records the revisions on pages 334–757.',
        '[Master provenance](docs/MASTER-provenance.md)  ·  [PDF](docs/MASTER-provenance.pdf)  ·  [LaTeX source](docs/MASTER-provenance.tex)  ·  [Claims ledger](checks/evidence/claims.json)  ·  [Recorded results](checks/evidence/run.txt)',
    ]),
    ('Reproduce the work', 'Makefile, command targets, scripts/environment.sh and scripts/Publish-and-Verify.command', [
        'Test staging locally with `scripts/Publish-and-Verify.command --preflight`. On the networked Mac, run `scripts/Publish-and-Verify.command` to publish and check the remote commit, contents and GitHub result. Run commands from the project root. The checks use a local Python environment. The document build uses TeX Live and Poppler. The calculation uses Rust with Cargo, C with CMake, C++, Python, Ruby and a local Wolfram kernel outside the sandbox.',
        'make install-hooks|Enable the Git check before a push in this checkout.',
        'make check|Validate registered paths, links, text and evidence without rebuilding.',
        'make verify|Run all six implementations and compare their results.',
        'make build|Compile the current editions, guide and figures.',
        'make archive|Reproduce the historical stop record separately.',
        'make publish|Check and publish registered files once to main.',
        'make watch|Publish immediately and repeat every 60 seconds.',
    ]),
    ('Mandatory repository framework', 'Owner authorization for required checks, K1–K8, scripts/layout.py, .github/workflows/hard-rules.yml, scripts/push_to_main.sh and scripts/validate-commit.sh', [
        'Read the [hard rules](docs/guide/HARD-RULES.pdf) before editing. [Section K](docs/guide/agent-instructions.pdf) is mandatory. The root files [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) carry identical instructions. Rule K5 requires GitHub to validate the exact commit before updating main. The publisher uses a temporary tag and waits for the result on the exact commit. The local hook is additional.',
        '**.github/workflows/** is reserved for validation. **docs/** holds the current editions, illustrations and printable guide. **checks/** contains the calculation programs and their evidence. **scripts/** contains the build, review and publication tools. **archive/** holds the [earlier stop record](archive/2026-12-24-stop/STOP-provenance.md) and its supporting files.',
        'Register new published paths in [the file inventory](scripts/layout.py). Edit the document sources in [the edition generator](scripts/documents.py) or [the guide generator](scripts/guide.py). After review, activate the project environment and run \x60python scripts/documents.py --write\x60, then \x60make build\x60 and \x60make check\x60. Keep private inputs, local environments and temporary files outside the published inventory.',
    ]),
    ('Organization history', 'Main tree at 7f9f3e4e07504f7d03da28f30711e77e148bcfbe, current scripts/layout.py inventory and scripts/push_to_main.sh publication procedure', [
        'The reorganization preserves the research from commit \x607f9f3e4\x60. It separates current work from the archived decision and uses one file inventory for validation and publication.',
    ])
]


def typeset(text):
    """Use clickable repository links and preserve command-line hyphens."""
    def link(m):
        label, path = m.groups()
        if path not in FILES:
            raise ValueError(f'Unregistered guide link: {path}')
        return r'\href{https://github.com/once-ere/context-builder/blob/main/'+path+r'}{\textbf{\color{sea}'+label+'}}'
    text = re.sub(r'\[([^]]+)\]\(([^)]+)\)', link, text)
    text = re.sub(r'\*\*(.*?)\*\*', r'\\textbf{\1}', text)
    text = re.sub(r'\x60([^\x60]+)\x60', lambda m:r'\texttt{'+m[1].replace('--','-{}-')+'}', text)
    return text.replace('·', r'\textperiodcentered{}').replace('–','--')


def render_guide(preamble):
    """Include each paragraph and command in the same ledger as the editions."""
    md, records = [], []
    tex = [preamble, r'\newcommand{\edition}{Repository guide}',
           r'\hypersetup{pdftitle={Context Builder},pdfauthor={Context Builder}}',
           r'\begin{document}', r'\setlength{\parskip}{3pt}', r'\fontsize{11pt}{13pt}\selectfont']
    page=1
    for i, (heading, locator, rows) in enumerate(sections):
        if heading=='Reading paths':
            page=2
            tex.append(r'\clearpage')
        md.append(('# ' if i == 0 else '## ')+heading+'\n')
        tex.append(r'{\sffamily\bfseries\color{ink}\LARGE '+heading+r'\par}' if i == 0 else r'\level{'+heading+'}')
        for line in rows:
            records.append(dict(status='cited', reference='Context Builder repository',
                                source_page=locator, section=heading, page=page, text=line))
            if '|' in line:
                cmd, description = line.split('|')
                if cmd == 'make install-hooks':
                    md.extend(['| Command | Purpose |', '|---|---|'])
                    tex.append(r'\smallskip{\small\renewcommand{\arraystretch}{1.14}\begin{tabular}{@{}p{.27\linewidth}p{.69\linewidth}@{}}\toprule\textbf{Command}&\textbf{Purpose}\\\midrule')
                md.append('| \x60'+cmd+'\x60 | '+description+' |')
                tex.append(r'\texttt{'+cmd+'} & '+typeset(description)+r'\\')
                if cmd == 'make watch':
                    md.append('')
                    tex.append(r'\bottomrule\end{tabular}\par}')
            else:
                md.extend([line, ''])
                tex.append(typeset(line)+r'\par')
    tex.append(r'\end{document}')
    return {'README.md':'\n'.join(md), 'docs/guide/README.tex':'\n'.join(tex)+'\n'}, records
