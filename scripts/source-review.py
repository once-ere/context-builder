"""Reproduce full-page text extraction locally without publishing any source scans.
Use a private output directory. The page texts can contain library cover details.
"""
from pathlib import Path
import hashlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory

def command(*args):
    return subprocess.check_output(args,stderr=subprocess.DEVNULL)
def scan(page):
    return command('tesseract',str(page),'stdout','-l','eng').decode()
def extract(pdf,out):
    text=command('pdftotext','-layout',str(pdf),'-').decode()
    total=int(re.search(r'Pages:\s*(\d+)',command('pdfinfo',str(pdf)).decode())[1])
    if not text.strip():
        with TemporaryDirectory() as folder:
            command('pdftoppm','-gray','-r','180',str(pdf),folder+'/page')
            with ThreadPoolExecutor(max_workers=6) as pool:
                text='\f'.join(pool.map(scan,sorted(Path(folder).glob('*.pgm'))))
    pages=text.strip().split('\f')
    if len(pages)!=total or not all(x.strip() for x in pages):
        raise ValueError('Inspect empty or missing pages in '+str(pdf))
    (out/(pdf.stem+'.txt')).write_text(text)
    print(pdf,total,hashlib.sha256(pdf.read_bytes()).hexdigest())
if __name__=='__main__':
    destination=Path(sys.argv[1])
    destination.mkdir(exist_ok=True,parents=True)
    for path in [Path('docs/guide/HARD-RULES.pdf'),*Path('.').glob('Super-loop*.pdf'),*sorted(Path('NASH').glob('*.pdf'))]:
        extract(path,destination)
