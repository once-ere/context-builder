"""One inventory for the repository checks and the publisher.

Run from the project root. Only the listed paths may be published. Preserve
the upstream license and keep untracked local material out of the checkout.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CALCULATIONS = {
    'checks/program.py', 'checks/c/CMakeLists.txt', 'checks/c/main.c',
    'checks/cpp/main.cpp', 'checks/python/main.py', 'checks/ruby/main.rb',
    'checks/mathematica/main.wls', 'checks/rust/src/main.rs',
    'checks/rust/Cargo.toml', 'checks/rust/Cargo.lock',
    'checks/evidence/run.txt', 'scripts/verify.sh'
}
EDITIONS = ('context-proposed', 'MASTER-provenance')
FIGURES = ('division-table', 'norm-sections', 'bracketings', 'spin-actions', 'polarizations')
ARCHIVE = 'archive/2026-12-24-stop'
FILES = CALCULATIONS | {
    '.gitignore', 'LICENSE', 'Makefile', 'README.md',
    'docs/guide/README.tex', 'docs/guide/README.pdf', 'checks/evidence/claims.json',
    'scripts/layout.py', 'scripts/guide.py', 'scripts/documents.py', 'scripts/source-review.py',
    'scripts/environment.sh', 'scripts/check.sh', 'scripts/build.sh',
    'scripts/push_to_main.sh', 'scripts/auto_push_every_60s.sh',
    *(f'docs/{name}.{ext}' for name in EDITIONS for ext in ('tex', 'md', 'pdf')),
    *(f'docs/figures/{name}.png' for name in FIGURES),
    *(f'{ARCHIVE}/STOP-provenance.{ext}' for ext in ('tex', 'md', 'pdf')),
    *(f'{ARCHIVE}/stop-{name}' for name in ('check.py', 'record.py', 'run.txt', 'claims.json'))
}


def validate():
    """Reject stale tracked paths and broken local references before publishing."""
    errors = []
    if (ROOT / '.git').exists():
        tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
        for path in sorted(set(tracked) - FILES - {''}):
            errors.append(f'Unregistered tracked path: {path}')
    for name in sorted(FILES):
        path = ROOT / name
        if path.resolve() != path or not path.is_file() or path.stat().st_size == 0:
            errors.append(f'Missing, empty or symbolic path: {name}')
            continue
        if path.suffix == '.md':
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if link.startswith(('https://', '#')):
                    continue
                target = (path.parent / link.split('#')[0]).resolve()
                if not target.is_relative_to(ROOT) or target.relative_to(ROOT).as_posix() not in FILES:
                    errors.append(f'Unregistered link in {name}: {link}')
    if errors:
        raise SystemExit('\n'.join(errors))


if __name__ == '__main__':
    validate()
    if sys.argv[1:] == ['--list']:
        print(*sorted(FILES - {'LICENSE'}), sep='\n')
    elif len(sys.argv) == 1:
        print(f'Layout and local links verified for {len(FILES)} registered files.')
    else:
        raise SystemExit('Use --list or no arguments.')
