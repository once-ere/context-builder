"""One inventory for the repository checks and the publisher.

Run from the project root. Only the listed paths may be published. Preserve
the upstream license and keep untracked local material out of the checkout.
"""
import hashlib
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
EDITIONS = ('context-proposed', 'MASTER-provenance', 'quantum-gravity', 'kernel-handoff', 'all-energy-gravity', 'constraint-repair', 'einstein-evolution', 'locality-and-collapse', 'trapped-surfaces', 'trapping-provenance', 'elastic-collapse', 'elastic-provenance', 'neutral-collapse', 'neutral-provenance', 'tensor-stability', 'tensor-provenance', 'correlated-gravity', 'correlation-provenance', 'quantum-metric', 'metric-provenance', 'wave-locality', 'wave-provenance', 'full-metric', 'cell-provenance')
FIGURES = ('division-table', 'norm-sections', 'bracketings', 'spin-actions', 'energy-reflection',
           'loom-lift', 'loom-curvature', 'loom-detector', 'loom-exchange', 'loom-range', 'loom-seam',
           'loom-norm', 'loom-warp', 'loom-physical-form', 'loom-array', 'loom-pulse',
           'loom-coupling', 'loom-sphere', 'loom-sidebands', 'loom-magnet', 'polarizations')
GRAVITY_FIGURES = ('gravity-angles', 'gravity-test')
ENERGY_FIGURES = ('energy-spectrum', 'energy-constraint', 'energy-response')
CONSTRAINT_FIGURES = ('constraint-flat', 'constraint-wave', 'constraint-clock')
FLOW_FIGURES = ('flow-kasner', 'flow-source', 'flow-tide')
COLLAPSE_FIGURES = ('collapse-pairs', 'collapse-rays', 'collapse-bound')
TRAPPING_FIGURES = ('trap-branches', 'trap-response', 'trap-phase')
TRAPPING_DIR = 'docs/trapped-surfaces'
ELASTIC_FIGURES = ('elastic-orbit', 'elastic-waves', 'elastic-scale')
ELASTIC_DIR = 'docs/elastic-collapse'
NEUTRAL_FIGURES = ('neutral-pulse', 'neutral-spacing', 'neutral-noise')
NEUTRAL_DIR = 'docs/neutral-collapse'
TENSOR_FIGURES = ('tensor-decay', 'tensor-slice', 'tensor-mixture')
TENSOR_DIR = 'docs/tensor-stability'
CORRELATION_FIGURES = ('correlation-wave', 'correlation-moments', 'correlation-bell')
CORRELATION_DIR = 'docs/correlated-gravity'
METRIC_FIGURES = ('metric-mass', 'metric-budget', 'metric-locality')
METRIC_DIR = 'docs/quantum-metric'
WAVE_FIGURES = ('wave-clock', 'wave-cone', 'wave-support', 'wave-stability')
WAVE_DIR = 'docs/wave-locality'
CELL_FIGURES = ('cell-domain', 'cell-delay', 'cell-energy', 'cell-residual')
CELL_DIR = 'docs/full-metric'
LAMBDA_FIGURES = ('lambda-horizons', 'lambda-core', 'lambda-charge', 'lambda-signals', 'lambda-laboratory')
CYLINDER_FIGURES = ('cylinder-flow', 'cylinder-response', 'cylinder-limits', 'cylinder-open')
SHARP_FIGURES = ('sharp-overlap', 'sharp-tests', 'sharp-choice')
FIELD_FIGURES = ('field-order', 'field-corners', 'field-phase')
FINITE_FIGURES = ('finite-state', 'finite-rings', 'finite-sine', 'finite-pulse')
FLOOR_FIGURES = ('floor-law', 'floor-shift', 'floor-classical', 'floor-mixing')
GROUND_FIGURES = ('ground-packets', 'ground-gap', 'ground-cost', 'ground-root')
FRAME_FIGURES = ('frame-balance', 'frame-response', 'frame-soft')
QUANT_FIGURES = ('quant-frozen', 'quant-turn', 'quant-orders')
FIBER_FIGURES = ('fiber-square', 'fiber-excess', 'fiber-balance')
PATH_FIGURES = ('path-windows', 'path-separate', 'path-sectors', 'path-contrast')
SLICE_FIGURES = ('slice-rings', 'slice-adjoint', 'slice-noise', 'slice-decay')
FIXED_FIGURES = ('fixed-volume', 'fixed-slots', 'fixed-reversal', 'fixed-phases')
LAUNCH_FIGURES = ('launch-ball', 'launch-grid', 'launch-tail', 'launch-rates')
SINGLE_FIGURES = ('single-bond', 'single-saddle', 'single-split', 'single-powers')
REGULAR_FIGURES = ('regular-slope', 'regular-law', 'regular-scale', 'regular-errors')
BARE_FIGURES = ('bare-tail', 'bare-weights', 'bare-disk', 'bare-log', 'bare-turn')
MOMENT_FIGURES = ('moment-window', 'moment-count', 'moment-buffer', 'moment-powers', 'moment-slope')
EXCESS_FIGURES = ('excess-bands', 'excess-orders', 'excess-energy', 'excess-defect', 'excess-rare')
FIGURES += EXCESS_FIGURES + MOMENT_FIGURES + BARE_FIGURES + REGULAR_FIGURES + SINGLE_FIGURES + LAUNCH_FIGURES + FIXED_FIGURES + SLICE_FIGURES + PATH_FIGURES + FIBER_FIGURES + QUANT_FIGURES + FRAME_FIGURES + GROUND_FIGURES + FLOOR_FIGURES + FINITE_FIGURES + FIELD_FIGURES + SHARP_FIGURES + CYLINDER_FIGURES + LAMBDA_FIGURES + CELL_FIGURES + WAVE_FIGURES + METRIC_FIGURES + CORRELATION_FIGURES + TENSOR_FIGURES + NEUTRAL_FIGURES + ELASTIC_FIGURES + TRAPPING_FIGURES + GRAVITY_FIGURES + ENERGY_FIGURES + CONSTRAINT_FIGURES + FLOW_FIGURES + COLLAPSE_FIGURES
# The owner requested one folder for the collapse study and its assets.
COLLAPSE_DIR = 'docs/locality-and-collapse'
# Frozen distribution of the 118 registered files prior to packaging.
# git archive --format=zip --prefix=context-builder/ e884a5677b0b9fab0882b5c881e27f86930be36e
SNAPSHOT = f'{COLLAPSE_DIR}/context-builder-main-e884a5677b0b.zip'
SNAPSHOT_SHA256 = '3e2e17afb20ee8d6b47cfbe72cffb63fd542b20241dda319a706dc97f5f7db6f'
def edition_path(name):
    if name in ('full-metric','cell-provenance'):
        return f'{CELL_DIR}/{name}'
    if name in ('wave-locality','wave-provenance'):
        return f'{WAVE_DIR}/{name}'
    if name in ('quantum-metric','metric-provenance'):
        return f'{METRIC_DIR}/{name}'
    if name in ('correlated-gravity','correlation-provenance'):
        return f'{CORRELATION_DIR}/{name}'
    if name in ('tensor-stability','tensor-provenance'):
        return f'{TENSOR_DIR}/{name}'
    if name in ('neutral-collapse','neutral-provenance'):
        return f'{NEUTRAL_DIR}/{name}'
    if name in ('elastic-collapse','elastic-provenance'):
        return f'{ELASTIC_DIR}/{name}'
    if name in ('trapped-surfaces','trapping-provenance'):
        return f'{TRAPPING_DIR}/{name}'
    return f'{COLLAPSE_DIR}/{name}' if name=='locality-and-collapse' else f'docs/{name}'
def figure_path(name):
    folder = COLLAPSE_DIR if name in COLLAPSE_FIGURES else 'docs'
    return f'{folder}/figures/{name}.png'

ARCHIVE = 'archive/2026-12-24-stop'
# K2 and K3 constrain even paths deliberately added to the inventory.
ROOT_FILES = {'.gitignore', 'LICENSE', 'Makefile', 'README.md', 'AGENTS.md', 'CLAUDE.md'}
DIRECTORIES = {'docs', 'checks', 'scripts', 'archive'}
WORKFLOW = '.github/workflows/hard-rules.yml'
HANDOFF = ('claude-handoff','claude-instructions','project-actions')
FILES = CALCULATIONS | ROOT_FILES | {
    *(f'docs/guide/{name}.{ext}' for name in HANDOFF for ext in ('md','tex','pdf')),
    'scripts/handoff.py', 'scripts/handoff_text.py', 'scripts/handoff_history.py',
    'scripts/handoff_package.py', 'checks/evidence/handoff-history.json',
    WORKFLOW, 'scripts/validate-commit.sh', 'scripts/Publish-and-Verify.command', SNAPSHOT,
    'scripts/policy.py', 'scripts/hooks/pre-push', 'scripts/install-hooks.sh',
    'docs/guide/HARD-RULES.md', 'docs/guide/HARD-RULES.tex', 'docs/guide/HARD-RULES.pdf',
    'docs/guide/agent-instructions.tex', 'docs/guide/agent-instructions.pdf',
    'checks/evidence/rules.sha256',
    'docs/guide/README.tex', 'docs/guide/README.pdf', 'checks/evidence/claims.json',
    'scripts/layout.py', 'scripts/guide.py', 'scripts/documents.py', 'scripts/source-review.py',
    'scripts/environment.sh', 'scripts/check.sh', 'scripts/build.sh',
    'scripts/push_to_main.sh', 'scripts/auto_push_every_60s.sh',
    *(f'{edition_path(name)}.{ext}' for name in EDITIONS for ext in ('tex', 'md', 'pdf')),
    *(figure_path(name) for name in FIGURES),
    f'{COLLAPSE_DIR}/provenance.json', f'{TRAPPING_DIR}/checks.json', f'{ELASTIC_DIR}/checks.json', f'{NEUTRAL_DIR}/checks.json', f'{TENSOR_DIR}/checks.json', f'{CORRELATION_DIR}/checks.json', f'{METRIC_DIR}/checks.json', f'{WAVE_DIR}/checks.json', f'{CELL_DIR}/checks.json',
    *(f'archive/2026-12-24-{event}-stop/{name}' for event in ('amplitude','translation') for name in
      ('STOP-provenance.md','STOP-provenance.tex','STOP-provenance.pdf','stop-claims.json','stop-record.py')),
    *(f'{ARCHIVE}/STOP-provenance.{ext}' for ext in ('tex', 'md', 'pdf')),
    *(f'{ARCHIVE}/stop-{name}' for name in ('check.py', 'record.py', 'run.txt', 'claims.json'))
}


def validate():
    """Reject stale tracked paths and broken local references before publishing."""
    errors = []
    for name in FILES:
        parts = Path(name).parts
        if (not parts or '..' in parts or str(Path(name)) != name or
            (name != WORKFLOW and name not in ROOT_FILES and (len(parts) < 2 or parts[0] not in DIRECTORIES))):
            errors.append(f'Path violates K2 or K3: {name}')
        if len(parts)>1 and parts[-1] in ('AGENTS.md','CLAUDE.md','AGENTS.override.md','CLAUDE.local.md'):
            errors.append(f'Nested agent instructions are forbidden: {name}')
    if not (ROOT / 'scripts/hooks/pre-push').stat().st_mode & 0o111:
        errors.append('The Git pre-push hook must be executable.')
    if (ROOT / '.git').exists():
        tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
        for path in sorted(set(tracked) - FILES - {''}):
            errors.append(f'Unregistered tracked path: {path}')
    for name in sorted(FILES):
        path = ROOT / name
        if path.resolve() != path or not path.is_file() or path.stat().st_size == 0:
            errors.append(f'Missing, empty or symbolic path: {name}')
            continue
        if name == SNAPSHOT and hashlib.sha256(path.read_bytes()).hexdigest() != SNAPSHOT_SHA256:
            errors.append(f'The verified distribution changed: {name}')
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
    if len(sys.argv) == 3 and sys.argv[1] == '--tree':
        tree = subprocess.check_output(['git','ls-tree','-rz',sys.argv[2]], cwd=ROOT)
        paths = set()
        for row in tree.split(b'\0'):
            if not row:
                continue
            meta, path = row.decode().split('\t', 1)
            if meta.split()[0] not in ('100644','100755'):
                raise SystemExit(f'Nonregular file in push: {path}')
            paths.add(path)
        if paths != FILES:
            raise SystemExit('Pushed tree differs from inventory: '+', '.join(sorted(paths ^ FILES)))
    elif sys.argv[1:] == ['--list']:
        print(*sorted(FILES - {'LICENSE'}), sep='\n')
    elif len(sys.argv) == 1:
        print(f'Layout and local links verified for {len(FILES)} registered files.')
    else:
        raise SystemExit('Use --tree COMMIT, --list or no arguments.')
