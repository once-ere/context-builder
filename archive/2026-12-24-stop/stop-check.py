"""Create finite-rotation evidence only for the mandatory stop record.
Run with the activated project Python from the root, outside the sandbox for Wolfram.
All temporary additions live in a private directory. The earlier checks stay unchanged.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib, os, shutil, subprocess
base=Path(__file__).resolve().parent
root=base.parents[1]
# The signs of the two eigenvalues determine the stretched and contracted axes.
# A positive rotation with equal positive sine and cosine is 45 degrees.
# S is that rotation multiplied by sqrt(2), so all comparisons are integral.
extra=r'''
S=[[input_value(1),input_value(-1)],[input_value(1),input_value(1)]]
plus=diag([1,-1])
cross=[[0,1],[1,0]]
check(41,mul(S,transpose(S)),diag([2,2]))
check(41,mul(S,plus,transpose(S)),scale(2,cross))
for j in [0,1]:
    axis=vector(2,j,input_value(1))
    check(41,evaluate(plus,axis),[x*(1-2*j) for x in axis])
    check(41,evaluate(cross,column(S,j)),[x*(1-2*j) for x in column(S,j)])
check(41,mul(S,S),[[0,-2],[2,0]])
check(41,[input_value(45)*2,input_value(45)*4],[90,180])
'''
# Independently evaluate the actual angle and both principal axes symbolically.
wolfram=r'''
rotation[angle_]:={{Cos[angle],-Sin[angle]},{Sin[angle],Cos[angle]}};
plus=DiagonalMatrix[{1,-1}]; cross={{0,1},{1,0}};
require[FullSimplify[rotation[angle].plus.Transpose[rotation[angle]]==
  Cos[2 angle] plus+Sin[2 angle] cross]];
require[FullSimplify[rotation[45 Degree].plus.Transpose[rotation[45 Degree]]==cross]];
require[FullSimplify[rotation[90 Degree/4].plus.Transpose[rotation[90 Degree/4]]!=cross]];
require[FullSimplify[cross.rotation[Pi/4]==rotation[Pi/4].plus]];
require[Pi/4==45 Degree && Pi/4==2 (Pi/8)];
'''
with TemporaryDirectory() as tmp:
    work=Path(tmp)
    shutil.copytree(root/'checks',work/'checks',ignore=shutil.ignore_patterns('target','__pycache__'))
    (work/'scripts').mkdir()
    for name in ('verify.sh','environment.sh'):
        shutil.copy(root/'scripts'/name,work/'scripts'/name)
    (work/'my-venv').symlink_to(root/'my-venv',target_is_directory=True)
    generator=work/'checks/program.py'
    if "check(41," not in generator.read_text(): generator.write_text(generator.read_text().replace('stream.close()',extra+'\nstream.close()'))
    kernel=work/'checks/mathematica/main.wls'
    if "45 Degree" not in kernel.read_text(): kernel.write_text(kernel.read_text().replace('verify[Last',wolfram+'\nverify[Last'))
    subprocess.run(['bash','scripts/verify.sh'],cwd=work,check=True,timeout=150)
    rows=(work/'checks/evidence/run.txt').read_text().splitlines()
    assert rows.count('41 22')==6
    record=[line for line in rows if line.isalpha() or line.startswith(('23 ','41 '))]
    (base/'stop-run.txt').write_text('\n'.join(record)+'\n')
original=root/'info.tex'
if original.exists():
    assert hashlib.sha256(original.read_bytes()).hexdigest()=='ff2ad6c06e7e1fb3d60b72c8b8435be60441bd302713ca88ce1a4f04c0010247'
