"""Render only the required stop record. Verify the ledger before each LaTeX pass."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json, subprocess, sys, re, os
os.environ.update(SOURCE_DATE_EPOCH='1798070400', FORCE_SOURCE_DATE='1')
base=Path(__file__).resolve().parent
stem="STOP-provenance"
title="Why the no-go analysis was withheld"
def versions():
    ledger=json.loads((base/'stop-claims.json').read_text())
    md=['# '+title,'24 December 2026 · Rule B4 · Project stopped']
    tex=[r'''\documentclass[11pt,a4paper]{article}
\ifdefined\pdftrailerid\pdftrailerid{}\fi
\usepackage[T1]{fontenc}
\usepackage{amsmath,newtxtext,newtxmath}
\usepackage[scale=.94]{sourcesanspro}
\usepackage{microtype,xcolor}
\usepackage[margin=22mm]{geometry}
\definecolor{ink}{HTML}{162C44}
\definecolor{sea}{HTML}{00695B}
\raggedright\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\setlength{\abovedisplayskip}{4pt}
\setlength{\belowdisplayskip}{4pt}
\pagestyle{empty}
\begin{document}
{\color{sea}\bfseries\sffamily CONTEXT BUILDER\hfill 24 December 2026\quad /\quad Rule B4}\par
{\color{ink}\sffamily\bfseries\fontsize{23}{26}\selectfont '''+title+r'''\par}
{\color{sea}\hrule height 1.1pt}\smallskip''']
    for row in ledger:
        assert row['status']=='cited' and row['reference'] and row['page'] and row['text']
        md.append('## '+row['heading'])
        tex.append(r'\par\smallskip{\color{sea}\sffamily\bfseries\large '+row['heading']+r'\par}\nopagebreak')
        if row['heading']=='Where to verify the finding': tex.append(r'\small')
        for field in ['text','equation','after','result','conclusion']:
            if field not in row: continue
            s=row[field]
            if field in ('equation','result'):
                md.append('$$\n'+s+'\n$$')
                tex.append(r'\['+s+r'\]')
            else:
                md.append(re.sub(r'\\textbf\{([^}]+)\}',r'**\1**',re.sub(r'\\texttt\{([^}]+)\}',lambda m:chr(96)+m[1]+chr(96),s)).replace(r'\(','$').replace(r'\)','$'))
                tex.append(s.replace('“',r'\textquotedblleft{}').replace('”',r'\textquotedblright{}')+r'\par')
    return {'.tex':'\n'.join(tex+[r'\end{document}'])+'\n','.md':'\n\n'.join(md)+'\n'}
if sys.argv[1:]==['--write']:
    for ext,text in versions().items(): (base/(stem+ext)).write_text(text)
with TemporaryDirectory() as tmp:
    for _ in range(2):
        # No unregistered statement or manual change to the rendered files is allowed.
        for ext,text in versions().items():
            if (base/(stem+ext)).read_text()!=text: raise SystemExit('Unregistered statement or source edit')
        if sys.argv[1:]==['--gate']:
            print('Archived stop record and ledger agree.')
            sys.exit(0)
        subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode',
                        '-output-directory='+tmp,stem+'.tex'],cwd=base,check=True,stdout=subprocess.DEVNULL)
    log=(Path(tmp)/(stem+'.log')).read_text()
    if re.search(r'Overfull|Missing character',log): raise SystemExit([line for line in log.splitlines() if 'Overfull' in line or 'Missing character' in line])
    (base/(stem+'.pdf')).write_bytes((Path(tmp)/(stem+'.pdf')).read_bytes())
