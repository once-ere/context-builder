"""Render the repository guide in Markdown and LaTeX from identical records."""
import re
from layout import FILES

# Titles, paths and commands are navigation, not additional physical results.
# Each statement has a locator in the repository or its previous main tree.
sections = [
    ('Context Builder', 'Repository organization', [
        'A proposed research context on loops, spinors and gravitation for use with OpenAI and Anthropic models. The definitions, assumptions and tested results are labeled separately.',
        '[Read the proposal](docs/context-proposed.md)  ·  [Open the PDF](docs/context-proposed.pdf)  ·  [LaTeX source](docs/context-proposed.tex)',
    ]),
    ('Reading paths', 'Proposed context, pages 1–40', [
        '**For Advanced Placement students.** Start with the multiplication table on page 2. The graphs on page 4 illustrate the norm condition. The two trees on page 5 show where parentheses enter a product.',
        '**For graduate students.** Pages 3–7 give the algebra and the Lorentz action. Pages 8–18 examine the no-go theorems and prove the result about maps to groups. Pages 19–29 develop the field calculations. Pages 30–40 record corrections and verification.',
        '[Master provenance](docs/MASTER-provenance.md)  ·  [PDF](docs/MASTER-provenance.pdf)  ·  [LaTeX source](docs/MASTER-provenance.tex)  ·  [Claims ledger](checks/evidence/claims.json)  ·  [Recorded results](checks/evidence/run.txt)',
    ]),
    ('Reproduce the work', 'Makefile, command targets and scripts/environment.sh', [
        'Run commands from the repository root on the configured Mac. The checks use a local Python environment. The document build uses TeX Live and Poppler. The calculation uses Rust with Cargo, C with CMake, C++, Python, Ruby and a local Wolfram kernel outside the sandbox.',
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
           r'\begin{document}', r'\setlength{\parskip}{4pt}']
    for i, (heading, locator, rows) in enumerate(sections):
        md.append(('# ' if i == 0 else '## ')+heading+'\n')
        tex.append(r'{\sffamily\bfseries\color{ink}\LARGE '+heading+r'\par}' if i == 0 else r'\level{'+heading+'}')
        for line in rows:
            records.append(dict(status='cited', reference='Context Builder repository',
                                source_page=locator, section=heading, page=1, text=line))
            if '|' in line:
                cmd, description = line.split('|')
                if cmd == 'make install-hooks':
                    md.extend(['| Command | Purpose |', '|---|---|'])
                    tex.append(r'\smallskip{\small\renewcommand{\arraystretch}{1.22}\begin{tabular}{@{}p{.27\linewidth}p{.69\linewidth}@{}}\toprule\textbf{Command}&\textbf{Purpose}\\\midrule')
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
