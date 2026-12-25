"""Render the independent, self-contained editions from reviewed claim blocks.
Only --write creates a ledger. The build uses --gate, which cannot bless edited text.
"""
from pathlib import Path
from layout import CALCULATIONS, EDITIONS, FIGURES, CYLINDER_FIGURES, LAMBDA_FIGURES, GRAVITY_FIGURES, ENERGY_FIGURES, CONSTRAINT_FIGURES, FLOW_FIGURES, COLLAPSE_FIGURES, COLLAPSE_DIR, TRAPPING_FIGURES, TRAPPING_DIR, ELASTIC_FIGURES, ELASTIC_DIR, NEUTRAL_FIGURES, NEUTRAL_DIR, TENSOR_DIR, TENSOR_FIGURES, CORRELATION_DIR, CORRELATION_FIGURES, METRIC_DIR, METRIC_FIGURES, WAVE_DIR, WAVE_FIGURES, CELL_DIR, CELL_FIGURES, edition_path
from guide import render_guide
from policy import render_policy, RULEBOOK
import re, sys, json, hashlib

commit='4a732facdc5c5d1ca1e042735cbffffc63f28afa'
gravity_commit='90148500ae280bf4e0889bf2049d4208bb236482'
energy_commit='b4c3d1879e52a7665f29010ff3ecd8391e7b2cde'
constraint_commit='2a7e2c053ffea659e58e527f996abf3b7bc9061e'
flow_commit='597a3a92d2d02d6682543d18ddd980cb097d0e31'
collapse_commit='befed231ed438c2431bc1499866d33d3e55d126f'
trapping_commit='d692acc775b4734aefef4c8de2c48d3bed663a75'
elastic_commit='f4d31843294526f5d5640d5c55390726ffc54197'
neutral_commit='651a4cb163b8a28082b92c9143810f513429c526'
tensor_commit='ac07041c1b38d58e3dc6e517a49bfc08986dd5fd'
correlation_commit='c899bee0f4b79ee64076c0db518f4649b4542811'
metric_commit='8359424bb8821ba1804c2e857ebec430c5b7ea2f'
wave_commit='973b290d7c155778f828192827a6beab31b5a3e8'
cell_commit='247ee8c5f7e09d2df9323ab5a2bbc318a4a43a05'
lambda_commit='f04ec9062d6c01727ce349569735bf3af5dda4df'
cylinder_commit='14550ba6acebe2b0fee691e69f0f92a0b8680ef4'
names=EDITIONS
evidence=Path('checks/evidence/run.txt').read_text().splitlines()
counts={}
for line in evidence:
    if line.isalpha(): engine=line; counts[engine]={}
    else:
        number,count=map(int,line.split())
        counts[engine][number]=count
assert set(counts)=={'rust','c','cpp','python','ruby','mathematica'}
assert all(r==counts['rust'] and set(r)==set(range(1,317)) and min(r.values())>0 for r in counts.values())
# Only a short fixed set of markup commands is needed in the shared prose.
def markdown(s):
    s=re.sub(r'\\hyperlink\{page\.(\d+)\}\{([^{}]+)\}',r'[\2](#gravity-\1)',s)
    s=s.replace('~',' ') if r'\href{' not in s else re.sub(r'(?<!/)~',' ',s)
    s=re.sub(r'\\href\{([^{}]+)\}\{([^{}]+)\}',lambda m:'['+m[2]+']('+m[1].replace(r'\%','%').replace('(','%28').replace(')','%29')+')',s)
    s=re.sub(r'\\textbf\{([^{}]+)\}',r'**\1**',s)
    s=re.sub(r'\\emph\{([^{}]+)\}',r'*\1*',s)
    s=re.sub(r'(?<=[a-zA-Z0-9])--(?=[a-zA-Z0-9])','–',s)
    s=re.sub(r'\\texttt\{([^{}]+)\}',lambda m:'`'+m[1].replace(r'\_','_')+'`',s)
    s=re.sub(r'\\\[\s*',lambda _:r'\[',s)
    s=re.sub(r'\s*\\\]',lambda _:r'\]',s)
    return s.replace(r'\newline ', '<br>').replace(r'\par ', '\n\n').replace(r'\_', '_').replace(r'\$', '$').replace(r'\[','\n\n$$\n').replace(r'\]','\n$$\n\n').replace(r'\(','$').replace(r'\)','$').replace(r'\&','&')
def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
preamble=r'''\documentclass[11pt,a4paper]{article}
% Keep the build directory out of the PDF identifier.
\ifdefined\pdftrailerid\pdftrailerid{}\fi
\usepackage[T1]{fontenc}
\usepackage{upquote}
\usepackage{amsmath,amssymb,newtxtext,newtxmath}
\usepackage[scale=.92]{sourcesanspro}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,calc}
\definecolor{rust}{HTML}{A33C14}
\definecolor{mist}{HTML}{E6F4F2}
\definecolor{sand}{HTML}{FCEDE3}
\usepackage{microtype,xcolor,fancyhdr,booktabs,array}
\usepackage[left=22mm,right=22mm,top=23mm,bottom=22mm,headheight=15pt]{geometry}
\usepackage[hidelinks]{hyperref}
\definecolor{ink}{HTML}{142C41}
\definecolor{sea}{HTML}{00665F}
\definecolor{slate}{HTML}{405567}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\small\bfseries\color{sea}CONTEXT BUILDER}
\fancyhead[R]{\sffamily\small\color{slate}\edition}
\fancyfoot[L]{\sffamily\footnotesize\color{slate}Research proposal for review\quad /\quad Algebra and gravitation}
\fancyfoot[R]{\sffamily\bfseries\color{sea}\thepage}
\renewcommand{\headrulewidth}{.35pt}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
\setlength{\abovedisplayskip}{5pt}\setlength{\belowdisplayskip}{5pt}
\setlength{\emergencystretch}{1.5em}
\newcommand{\topic}[2]{\phantomsection\pdfbookmark[1]{#2}{page#1}{\color{sea}\sffamily\bfseries #1\quad}{\sffamily\bfseries\color{ink}\fontsize{20}{23}\selectfont #2\par}\vspace{3pt}}
\newcommand{\level}[1]{\par\smallskip{\sffamily\bfseries\large\color{sea}#1\par}\nopagebreak}
\newcommand{\evidence}[1]{{\sffamily\footnotesize\bfseries\color{sea}#1}\enspace}
\newcommand{\entry}[2]{\par\evidence{#1}#2\par}
'''
def render(name,blocks):
    master=name==names[1]
    edition='Master provenance' if master else 'Proposed research context'
    if name=='quantum-gravity': edition='Quantum gravity at low energy'
    if name=='all-energy-gravity': edition='Quantum dynamics at all energies'
    if name=='constraint-repair': edition='Preserving the Einstein constraints'
    if name=='einstein-evolution': edition='Quantum creation and Einstein evolution'
    if name=='locality-and-collapse': edition='Locality and gravitational collapse'
    if name=='trapped-surfaces': edition='Schwarzschild and stellar collapse'
    if name=='trapping-provenance': edition='Provenance of the trapping tests'
    if name=='elastic-collapse': edition='Elastic matter and charged collapse'
    if name=='elastic-provenance': edition='Provenance of the elastic model'
    if name=='neutral-collapse': edition='Neutral collapse and radial stability'
    if name=='neutral-provenance': edition='Provenance of the neutral model'
    if name=='tensor-stability': edition='Nonspherical stability and creation operators'
    if name=='tensor-provenance': edition='Provenance of the tensor model'
    if name=='correlated-gravity': edition='Quantum correlations and nonlinear gravity'
    if name=='correlation-provenance': edition='Provenance of the correlation model'
    if name=='quantum-metric': edition='A quantum metric at fixed mass'
    if name=='metric-provenance': edition='Provenance of the metric model'
    if name=='wave-locality': edition='Spacelike commutativity at fixed mass'
    if name=='wave-provenance': edition='Provenance of the wave calculation'
    if name=='full-metric': edition='A local quantum metric and its limits'
    if name=='cell-provenance': edition='Provenance of the local metric'
    if name=='kernel-handoff': edition='Local verification handoff'
    tex=[preamble,r'\newcommand{\edition}{'+edition+'}',r'\hypersetup{pdftitle={'+edition+r'},pdfauthor={Context Builder}}',r'\begin{document}']
    md=['# '+edition+' — Loops, spinors and gravitation']
    if name in names[2:]:
        md=['# '+edition]
        tex[0]=tex[0].replace('Research proposal for review'+r'\quad /\quad Algebra and gravitation',
                               'Context Builder'+r'\quad /\quad '+edition)
    records=[]
    page=0
    boundaries=volume_headings(name)
    for item in blocks:
        if item[0]=='page':
            page+=1
            if page>1: tex.append(r'\clearpage')
            if page in boundaries:
                title=boundaries[page]
                tex.append(r'\pdfbookmark[0]{'+title+r'}{part'+str(page)+'}')
                if page>1:
                    tex.append(r'\renewcommand{\edition}{'+title+'}')
                    md.append(f'<a id="gravity-{page}"></a>\n\n**{title}**')
            if (name,page) in ((names[0],85),(names[1],334),(names[0],268),(names[1],352)):
                tex.append(r'\linespread{1.13}\selectfont\setlength{\parskip}{7pt}')
            if name==names[0] and page==85+extra_pages:
                tex.append(r'\linespread{1}\selectfont\setlength{\parskip}{5pt}')
            if name==names[0] and page==87+extra_pages:
                tex.append(r'\linespread{1.13}\selectfont\setlength{\parskip}{7pt}')
            if (name,page) in ((names[0],247+extra_pages),(names[1],329)):
                tex.append(r'\linespread{1}\selectfont\setlength{\parskip}{5pt}')
            if item[1]=='Can the order of creation affect gravity?' or (name in ('locality-and-collapse','trapped-surfaces','trapping-provenance','elastic-collapse','elastic-provenance','neutral-collapse','neutral-provenance','tensor-stability','tensor-provenance','correlated-gravity','correlation-provenance','quantum-metric','metric-provenance','wave-locality','wave-provenance','full-metric','cell-provenance') and page==1):
                tex.append(r'\linespread{1.13}\selectfont\setlength{\parskip}{7pt}')
            tex.append(r'\topic{%02d}{%s}'%(page,item[1]))
            md.append('## %02d  %s'%(page,item[1]))
        elif item[0]=='heading':
            tex.append(r'\level{'+item[1]+'}')
            md.append('### '+item[1])
        elif item[0]=='figure':
            _,key,art,caption,meta=item
            records.append(dict(page=page,text=caption,figure=key,tikz=art,**meta))
            tex.extend([r'\begin{center}',art,r'\end{center}',r'{\small\sffamily\color{slate}'+caption+r'\par}'])
            figure_folder='locality-and-collapse/figures/' if master and key in COLLAPSE_FIGURES else 'figures/'
            if key in TRAPPING_FIGURES+ELASTIC_FIGURES+NEUTRAL_FIGURES+TENSOR_FIGURES+CORRELATION_FIGURES+METRIC_FIGURES+WAVE_FIGURES+CELL_FIGURES and name not in names[:2]:
                figure_folder='../figures/'
            md.append('!['+key.replace('-',' ')+']('+figure_folder+key+'.png)\n\n'+markdown(caption))
        elif item[0]=='table':
            rows=item[1]
            tex.append(r'{\small\sffamily\renewcommand{\arraystretch}{1.12}\begin{tabular}{@{}p{.115\linewidth}p{.545\linewidth}p{.27\linewidth}@{}}\toprule')
            mdrows=[]
            for i,row in enumerate(rows):
                tex.append(' & '.join(row)+r'\\'+(r'\midrule' if i==0 else ''))
                mdrows.append('| '+' | '.join(map(markdown,row))+' |')
                if i==0: mdrows.append('|---|---|---|')
                if i:
                    records.append(dict(page=page,text=' / '.join(row),**item[2][i-1]))
            tex.append(r'\bottomrule\end{tabular}\par}')
            md.append('\n'.join(mdrows))
        else:
            label,statement,meta=item
            records.append(dict(page=page,text=statement,**meta))
            # Preserve literal command-line options when TeX would form an en dash.
            typeset=re.sub(r'\\texttt\{[^{}]*\}',lambda m:m[0].replace('--','-{}-'),statement)
            tex.append(r'\entry{'+label+'}{'+typeset+'}')
            md.append('**'+label+'**  '+markdown(statement))
    tex.append(r'\end{document}')
    return '\n'.join(tex)+'\n','\n\n'.join(md)+'\n',records

def checked_revision(numbers):
    if max(numbers)>=293: return cylinder_commit
    if max(numbers)>=277: return lambda_commit
    if max(numbers)>=263: return cell_commit
    if max(numbers)>=249: return wave_commit
    if max(numbers)>=235: return metric_commit
    if max(numbers)>=220: return correlation_commit
    if max(numbers)>=207: return tensor_commit
    if max(numbers)>=192: return neutral_commit
    if max(numbers)>=182: return elastic_commit
    if max(numbers)>=167: return trapping_commit
    if max(numbers)>=153: return collapse_commit
    if max(numbers)>=135: return flow_commit
    if max(numbers)>=123: return constraint_commit
    if max(numbers)>=113: return energy_commit
    if max(numbers)>=106: return gravity_commit
    return commit
def computed(numbers):
    return dict(status='computed',checks=numbers,commit=checked_revision(numbers))
def assumption(): return dict(status='assumed')
def citation(source,page): return dict(status='cited',reference=source,source_page=page)
def figure(key,ids,caption,art):
    body.append(('figure',key,art.strip(),caption,computed(list(map(int,ids.split())))))
def section(title): body.append(('page',title))
def level(title): body.append(('heading',title))
def school(): level('For Advanced Placement students')
def graduate(): level('For first-year graduate students')
def tested(numbers,s):
    ids=[int(n) for n in numbers.split()]
    body.append(('Checks '+', '.join(map(str,ids)) if len(ids)>1 else 'Check '+str(ids[0]),s.strip(),computed(ids)))
def assume(s): body.append(('Assumption',s.strip(),assumption()))
def define(s): body.append(('Definition',s.strip(),dict(status='assumed',kind='definition')))
# Attach both the historical locator and the experiment to a correction that
# reports a computation. A cited statement alone carries no computed status.
support={
    '58--178':[1,5,32,42,43,44,56], '179--280':[7,31,45,46,47,48],
    '433--597':[8,13], '598--755':[2,3,10,32], '879--990':[12,15,16,51],
    '1039--1146':[17,34,36], '1147--1196':[25,33,37], '1197--1249':[21,22,23,24,26],
    'Nash, Identities satisfied by the generators of the Dirac algebra':[10],
    'Nash, Second gravity':[2], 'Lord, General relativity from gauge invariance':[13,14],
    'Nash, A new spin-half wave equation':[18,19]
}
def historical(label,key,s,location):
    if key in support:
        ids=support[key]
        location.update(computed(ids))
        label+=' / Checks '+', '.join(map(str,ids))
    body.append((label,s.strip(),location))
def source(ref,p,s):
    if ref.startswith(('Super-loop','Nash,','Brown and Gray,','Lord,','Dirac,','Harvey and Lawson,','Bryant,')):
        s=r'\emph{'+ref+'} (pages '+p+'). '+s
    historical('Source',ref,s,citation(ref,p))
def original(lines,s):
    # Each locator records the source line span and the corresponding printed pages.
    boundaries=[1,86,210,326,442,564,679,785,914,1043,1162,1256,1407,1537]
    first,last=[int(k) for k in (lines.split('--')[0],lines.split('--')[-1])]
    start=max(1,sum(first>=n for n in boundaries)-1)
    end=min(14,sum(last>=n for n in boundaries)+1)
    historical('Lines '+lines,lines,s,citation('info.tex, lines '+lines,str(start)+'-'+str(end)))
def table(rows,meta): body.append(('table',rows,meta))

# Identify the exact private input versions without redistributing the papers.
inputs={
    ".local/original-rules/HARD-RULES.pdf": {
        "pages": 5,
        "sha256": "3c6c89a6f5955fc54576ecf143c1c1723c74ee1fb790819ec0ac31cde1f66d0b"
    },
    "Super-loop avoids No-Go Theorems in High-Energy Physics.pdf": {
        "pages": 6,
        "sha256": "4c15c43b7527bb11e371018fde0c3c85d206d9e52020a221ba3823b1a0fbc1ce"
    },
    "NASH/6dim dirac.pdf": {
        "pages": 14,
        "sha256": "8d2a2c77c7d0fa0a864e9254d465771b6164355b863f969e561eb0677cfcdc90"
    },
    "NASH/A Remarkable Representation.pdf": {
        "pages": 10,
        "sha256": "56e95fadec54e9b72e63f9beb0ddf6e424796622a64e7039a21b7ec98fc8fb3f"
    },
    "NASH/A new spin-half.pdf": {
        "pages": 5,
        "sha256": "8eddd3a6a63d38531d881e12be56e350cd3f14846c112b53c59f7099ee6a86f1"
    },
    "NASH/Bryant-octon-17-2-185-txt.pdf": {
        "pages": 48,
        "sha256": "85a8fe5049e60b5b8a65bc531110bc371f96749360c120716b00c0daaebcc0cf"
    },
    "NASH/Calibrated geometries.pdf": {
        "pages": 111,
        "sha256": "af0befdd8949c78ca55f3c4aac8fb4f741083df9f23415cbd48c875160df64e3"
    },
    "NASH/General relativity from gauge invariance.pdf": {
        "pages": 20,
        "sha256": "c928b11e5721bb37093f9b19b19e8e9d4a743fcd3f8f4779e804845fcaff2275"
    },
    "NASH/Identities satisfied.pdf": {
        "pages": 6,
        "sha256": "197d18bfe18917375b11703bbf0b2fe022d97afb41278024841cd0d0ead64d22"
    },
    "NASH/On the structure of the split octonion algebra.pdf": {
        "pages": 11,
        "sha256": "27fbbfb90522fecb4f23ec77a23ea621a87b0c9a3ad5d8b29f97dff2cd18d0bc"
    },
    "NASH/Second gravity.pdf": {
        "pages": 27,
        "sha256": "7be828aad7e05b1753f9b81fdb57f65983a8b38536b49f3bdafeaa16242fc36a"
    },
    "NASH/Vector cross products.pdf": {
        "pages": 15,
        "sha256": "a436b29fd6b0e0d8ee9819398389619f4427b5384207bd404565ea569dde36c6"
    },
    "info.tex": {
        "lines": 1602,
        "sha256": "ff2ad6c06e7e1fb3d60b72c8b8435be60441bd302713ca88ce1a4f04c0010247"
    }
}
def validate_definitions(records):
    """Detect missing defining data even when regenerating the ledger."""
    text='\n'.join(r['text'] for r in records)
    essentials=[r'A \textbf{loop}',r'nonempty set \(D\)',r'D\times D\to D',
        r'e\cdot a=a\cdot e=a',r'For every choice of \(a,b\in D\)',
        r'a\cdot x=b',r'y\cdot a=b','must have exactly one solution',
        r'\textbf{Lorentz super-loop}',r'xy=(ac-\bar d b,\ da+b\bar c)',
        r'Q(x)=\sum_{j=0}^{7} x_j^2',r'\bar x=(\bar a,-b)',
        r'\mathcal L=\{x\in\mathbb O_{\mathbb C}\mid Q(x)=1\}',
        r'\mathbf 1=(1,0)',r'Q(x)Q(y)',r'w\backslash y=\bar w y',r'y/w=y\bar w',
        r'(zx)(yz)=(z(xy))z',r'Keep \(x\) and \(-x\) distinct',
        'three elements of norm one','rotated by 45 degrees']
    for statement in essentials:
        if statement not in text: raise SystemExit('Missing definition or correction: '+statement)
    for phrase,check in [(r'|za|^2=|z|^2|a|^2',65),(r'(ia)^2=-a^2',65),
                         (r'Every such map is trivial',58),('pairs opposite signs',67),
                         (r'G=\mathrm{SO}(8,\mathbb C)',69),
                         (r'CTC^{-1}=',74),('real simple',70),
                         (r'n=2,\qquad f(t)=\tfrac12\sin t',75),
                         (r'g_{\mathrm{Loom}}=dt^2-dx^2-dy^2-\theta^2',76),
                         (r'R=\tfrac12(n^2-f',77),
                         (r'S=e^{-i\pi F/4}=(I-iF)/\sqrt2',87),
                         (r'2d(26-D)',88),('Loom does not establish all twelve evasions.',63),
                         (r'\bigwedge_{j=1}^{12} W_j(\mathcal T)\ \text{is false}',89),
                         (r'B_o^\sharp B_o=-|1\rangle\langle1|',89),
                         (r'0\le H_{\rm array}(t)\le(16\omega+32)I',91),
                         (r'\tfrac12\sin^2(\Phi(t)/2)',92),
                         (r'\operatorname{tr}(\rho_+^2)=1-p_\delta(t)',92),
                         (r'\{Q_{\rm a},Q_{\rm a}^\dagger\}=N',93),
                         (r'W_{\rm a}Y_{\rm a}W_{\rm a}^{-1}=-Y_{\rm a}',94),
                         ('Incompatible target',89),
                         (r'\operatorname{Ric}_5=\phi^*B-U G_5',97),
                         (r'S_L=e^{-i\pi V}',98),
                         (r'\{A,B\}=M_X',100),
                         (r'0.777<p_{\rm out}<0.778',105),
                         (r'\lim_{|r|\to\infty}\lim_{L\to\infty}G_L(r)=\rho_*>0',103),
                         (r'\tfrac14|1+e^{-i\pi C/(1+C)}|^2',98),
                         (r'(u^0m)^2+[(u^0)^2-|\mathbf u|^2]|\mathbf p|^2>0',105),
                         ('All eleven witnesses occur in one coupled probe theory',105)]:
        if not any(phrase in r['text'] and check in r.get('checks',[]) for r in records):
            raise SystemExit('Missing checked result: '+phrase)
    if re.search(r'squared (?:quantum )?probability amplitude',text,re.I):
        raise SystemExit('Distinguish a complex square from a squared modulus')
    if re.search(r'22\.5 degrees|unit elements',text,re.I): raise SystemExit('Superseded wording')
    comparisons=[r for r in records if r.get('kind')=='Loom comparison']
    questions=[r for r in records if r.get('kind')=='question']
    single=[r for r in records if r.get('kind')=='Single theory comparison']
    assert len(comparisons)==len(single)==len(questions)==12
    for rows in (comparisons,single):
        for row,question in zip(rows,questions):
            assert all(row[k]==question[k] for k in ('reference','source_page'))
    assert 'Incompatible target' in single[10]['text'] and 89 in single[10]['checks']
    eleven=[r for r in records if r.get('kind')=='Eleven outcomes']
    if [r['case'] for r in eleven] != [*range(1,11),12]:
        raise SystemExit('Incorrect eleven-case inventory')
    for row in eleven:
        question=questions[row['case']-1]
        assert all(row[k]==question[k] for k in ('reference','source_page'))
        assert 98 in row['checks']
    assert {r['figure'] for r in records if 'figure' in r}==set(FIGURES)-set(CYLINDER_FIGURES)-set(LAMBDA_FIGURES)-set(GRAVITY_FIGURES)-set(ENERGY_FIGURES)-set(CONSTRAINT_FIGURES)-set(FLOW_FIGURES)-set(COLLAPSE_FIGURES)-set(TRAPPING_FIGURES)-set(ELASTIC_FIGURES)-set(NEUTRAL_FIGURES)-set(TENSOR_FIGURES)-set(CORRELATION_FIGURES)-set(METRIC_FIGURES)-set(WAVE_FIGURES)-set(CELL_FIGURES)
    assert set(range(1,106))=={k for r in records for k in r.get('checks',[])}

def calculation_revision(paths):
    """Reproduce the local calculation commit ID from a fresh checkout.

    Serialize the Git objects for the exact registered paths in memory.
    No private Git directory, branch, index or clock is needed for this
    test. SHA-256 file digests are separately present in the ledger.
    """
    def object_id(kind, data):
        header=f'{kind} {len(data)}'.encode()+bytes([0])
        return hashlib.sha1(header+data).digest()
    def tree(items):
        entries=[]
        for name,child in items.items():
            if isinstance(child,dict):
                mode,oid,sort_key='40000',tree(child),name+'/'
            else:
                mode='100755' if child.stat().st_mode & 0o111 else '100644'
                oid,sort_key=object_id('blob',child.read_bytes()),name
            entries.append((sort_key,(mode+' '+name).encode()+bytes([0])+oid))
        return object_id('tree',b''.join(row for _,row in sorted(entries)))
    root={}
    for name in paths:
        path=Path(name)
        parent=root
        for part in path.parts[:-1]:
            parent=parent.setdefault(part,{})
        parent[path.name]=path
    identity='Context Builder <evidence@localhost> 1798070400 +0000'
    payload=(f'tree {tree(root).hex()}\nauthor {identity}\ncommitter {identity}\n\n'
             'Exact calculation inputs and results for checks 1-316\n')
    return object_id('commit',payload.encode()).hex()

def finish(versions):
    paths=CALCULATIONS
    if calculation_revision(paths)!=cylinder_commit:
        raise SystemExit("Calculation snapshot mismatch. Verify and review the calculation revision.")
    for path,record in inputs.items():
        if Path(path).exists() and digest(path)!=record['sha256']:
            raise SystemExit('Input version changed. Review the comparison with '+path)
    ledger=dict(inputs=inputs,calculation_commit=cylinder_commit,lambda_calculation_commit=lambda_commit,cell_calculation_commit=cell_commit,wave_calculation_commit=wave_commit,metric_calculation_commit=metric_commit,correlation_calculation_commit=correlation_commit,tensor_calculation_commit=tensor_commit,neutral_calculation_commit=neutral_commit,elastic_calculation_commit=elastic_commit,trapping_calculation_commit=trapping_commit,collapse_calculation_commit=collapse_commit,flow_calculation_commit=flow_commit,constraint_calculation_commit=constraint_commit,energy_calculation_commit=energy_commit,gravity_calculation_commit=gravity_commit,prior_calculation_commit=commit,sources={p:digest(p) for p in sorted(paths)},results=counts['rust'],documents={})
    outputs={}
    for name,blocks in zip(names,versions,strict=True):
        tex,md,records=render(name,blocks)
        outputs[edition_path(name)+'.tex']=tex
        outputs[edition_path(name)+'.md']=re.sub(r'\n{3,}','\n\n',md)
        for r in records:
            assert r['text'] and r['status'] in ('computed','cited','assumed')
            if r['status']=='computed':
                assert r['checks'] and all(n in counts['rust'] for n in r['checks']) and r['commit']==checked_revision(r['checks'])
            elif r['status']=='cited': assert r['reference'] and r['source_page']
        # Validate every edition against its exact scope, including the
        # independent low-energy study and its record in the master.
        if name in names[:2]:
            validate_definitions([r for r in records if r['page']<=84])
        if name in ('MASTER-provenance','quantum-gravity'):
            study=[r for r in records if (84<r['page']<=94 if name==names[1] else True)]
            assert {n for r in study for n in r.get('checks',[]) if n>=106}==set(range(106,113))
            assert {r['figure'] for r in study if 'figure' in r}==set(GRAVITY_FIGURES)
            for phrase,number in [(r'\frac{4}{25}',110),(r'B_s^2+1/5',111),(r'19/7',112)]:
                assert any(phrase in r['text'] and number in r.get('checks',[]) for r in study)
        if name in ('MASTER-provenance','all-energy-gravity'):
            energy_rows=[r for r in records if name!='MASTER-provenance' or 95<r['page']<=111]
            assert {n for r in energy_rows for n in r.get('checks',[])}==set(range(113,123))
            assert {r['figure'] for r in energy_rows if 'figure' in r}==set(ENERGY_FIGURES)
            for phrase,number in [(r'-1/125',115),(r'\widehat H',118),
                                  (r'\sqrt{\hbar}',119),(r'1-d',121),(r'k_j^{3/2}',122)]:
                assert any(phrase in r['text'] and number in r.get('checks',[]) for r in energy_rows), (phrase,number)
        if name in ('MASTER-provenance','constraint-repair'):
            fixed=[r for r in records if name!='MASTER-provenance' or 111<r['page']<=128]
            assert {n for r in fixed for n in r.get('checks',[])}==set(range(123,135))
            assert {r['figure'] for r in fixed if 'figure' in r}==set(CONSTRAINT_FIGURES)
            for text,number in [('H[N]',123),('A_0',126),('s^6',128),('M_z',129),
                                ('h_t',131),('operator',133),('p_1^2',134)]:
                assert any(text in r['text'] and number in r.get('checks',[]) for r in fixed), (text,number)
        if name=='einstein-evolution':
            # A row spacing command can resemble a display opener in Markdown.
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
        if name in ('MASTER-provenance','einstein-evolution'):
            flow=[r for r in records if name!='MASTER-provenance' or 128<r['page']<=151]
            assert {n for r in flow for n in r.get('checks',[])}==set(range(135,153)) | {123,124}
            assert {r['figure'] for r in flow if 'figure' in r}==set(FLOW_FIGURES)
            for text,number in [('K_{ij}',135),('G',139),('2G^2',140),
                                ('Jordan',141),('32',143),('Kasner',144),('clock',145),
                                ('9/25',149),('21/650',150),('transition',151)]:
                assert any(text in r['text'] and number in r.get('checks',[]) for r in flow), (text,number)
        if name=='locality-and-collapse':
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
        if name in ('MASTER-provenance','locality-and-collapse'):
            collapse=[r for r in records if name!='MASTER-provenance' or 151<r['page']<=168]
            assert {n for r in collapse for n in r.get('checks',[])}==set(range(153,167))
            assert {r['figure'] for r in collapse if 'figure' in r}==set(COLLAPSE_FIGURES)
            for text,number in [('spacelike',153),('pair',154),('Bianchi',157),('dust',158),
                                ('trapped',159),('85',160),('pressure',162),('minimum',163),
                                ('256',164),('retarded',165)]:
                assert any(text in r['text'] and number in r.get('checks',[]) for r in collapse), (text,number)
        if name in ('trapped-surfaces','trapping-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {n for r in records for n in r.get('checks',[])}==set(range(167,182))
        if name=='trapped-surfaces':
            assert {r['figure'] for r in records if 'figure' in r}==set(TRAPPING_FIGURES)
            for term,number in [('Schwarzschild',167),('dust',168),('ladder',169),
                               ('pressure',170),('mean',171),('stress',172),('peak',173),
                               ('constraint',174),('normal',175),('bounce',176),
                               ('outgoing',177),('Hessian',178),('minimum',179),
                               ('mass',180),('unstable',181)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name in ('elastic-collapse','elastic-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {n for r in records for n in r.get('checks',[])}==set(range(182,192)) | ({167,168} if name=='elastic-collapse' else set())
            assert all(r['commit']==elastic_commit for r in records if r['status']=='computed')
        if name=='elastic-collapse':
            assert {r['figure'] for r in records if 'figure' in r}==set(ELASTIC_FIGURES)
            for term,number in [('ladder',182),('pressure',183),('Maxwell',184),
                               ('constraint',185),('normal',186),('bounce',187),
                               ('shear',188),('speed',189),('mass',190),('minimum',191)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name in ('neutral-collapse','neutral-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {n for r in records for n in r.get('checks',[])}==set(range(192,207))
            assert all(r['commit']==neutral_commit for r in records if r['status']=='computed')
        # Reserve bare m for the total mass in the current collapse studies.
        if name in ('neutral-collapse','neutral-provenance','trapped-surfaces','trapping-provenance','elastic-collapse','elastic-provenance'):
            assert all(term not in tex for term in (r'm(r)',r'm(R)',r'm(x)',r'm(1)')), name
        if name in ('neutral-collapse','neutral-provenance'):
            assert r'M=Gm' in tex and r'M\xi' in tex and r'M\xi'+"'" in tex
        if name=='neutral-collapse':
            assert {r['figure'] for r in records if 'figure' in r}==set(NEUTRAL_FIGURES)
            for term,number in [('phase',192),('constraint',193),('angular',194),
                               ('clock',195),('bound',196),('density',197),('exterior',198),
                               ('mass',199),('minimum',200),('commutator',201),('noise',202),
                               ('Schwarzschild',203),('pulse',204),('constant',205),('dust',206)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name in ('tensor-stability','tensor-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {i for r in records for i in r.get('checks',[])}==set(range(207,220))
            assert all(r['commit']==tensor_commit for r in records if r['status']=='computed')
            assert r'M=Gm' in tex and r'm(r)' not in tex
        if name=='tensor-stability':
            assert {r['figure'] for r in records if 'figure' in r}==set(TENSOR_FIGURES)
            for term,number in [('word',207),('contraction',208),('isometry',209),
                                ('prepare',210),('mass',211),('minimum',212),('trace',213),
                                ('metric',214),('constraint',215),('stability',216),
                                ('mixture',217),('energy',218),('velocity',219)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name in ('correlated-gravity','correlation-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {i for r in records for i in r.get('checks',[])}==set(range(220,235))
            assert all(r['commit']==correlation_commit for r in records if r['status']=='computed')
            assert r'M=Gm' in tex and r'm(r)' not in tex
        if name=='correlated-gravity':
            assert {r['figure'] for r in records if 'figure' in r}==set(CORRELATION_FIGURES)
            for term,number in [('letter',220),('isometry',221),('constraint',222),
                                ('Bell',223),('mass',224),('wave',225),('weighted',226),
                                ('metric',227),('energy',228),('clock',229),('minimum',230),
                                ('frequency',231),('energy',232),('moment',233),('spectrum',234)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name in ('quantum-metric','metric-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {i for r in records for i in r.get('checks',[])}==set(range(235,249))
            assert all(r['commit']==metric_commit for r in records if r['status']=='computed')
            assert r'M=Gm' in tex and r'm(r)' not in tex
        if name=='quantum-metric':
            assert {r['figure'] for r in records if 'figure' in r}==set(METRIC_FIGURES)
            for term,number in [('Einstein',235),('wave',236),('mass',237),('creation',238),
                                ('bound',239),('energy',240),('vacuum',241),('stability',242),
                                ('soft',243),('spacelike',244),('trapped',245),('analytic',246),
                                ('order',247),('matter',248)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name in ('wave-locality','wave-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {i for r in records for i in r.get('checks',[])}==set(range(249,263))
            assert all(r['commit']==wave_commit for r in records if r['status']=='computed')
            assert r'M=Gm' in tex and r'm(r)' not in tex
        if name=='wave-locality':
            assert {r['figure'] for r in records if 'figure' in r}==set(WAVE_FIGURES)
            for term,number in [('clock',249),('creation',250),('angular',251),('bound',252),
                                ('paired',253),('wave',254),('constraint',255),('exterior',256),
                                ('relative',257),('exponential',258),('stability',259),
                                ('classical',260),('mass',261),('spacelike',262)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name in ('full-metric','cell-provenance'):
            assert md.count('$$')==2*tex.count(r'\[')==2*tex.count(r'\]')
            assert {i for r in records for i in r.get('checks',[])}==set(range(263,277))
            assert all(r['commit']==cell_commit for r in records if r['status']=='computed')
            assert r'M=Gm' in tex and r'm(r)' not in tex
        if name=='full-metric':
            assert {r['figure'] for r in records if 'figure' in r}==set(CELL_FIGURES)
            for term,number in [('mass',263),('profile',264),('metric',265),('inverse',266),
                                ('optical',267),('spacelike',268),('vacuum',269),('generator',270),
                                ('boundary',271),('energy',272),('constraint',273),('derivative',274),
                                ('stability',275),('trace',276)]:
                assert any(term in r['text'] and number in r.get('checks',[]) for r in records), (term,number)
        if name=='kernel-handoff':
            assert records and all(r['status']=='cited' for r in records)
            assert any('360-second' in r['text'] for r in records)
        ledger['documents'][name]=records
    # The first 84 pages of either volume retain their original tests.
    # Require the complete proofs AND all eight complete provenance records.
    # Every claim, locator, check, status and original figure must match.
    proposal_rows=ledger['documents'][names[0]]
    master_rows=ledger['documents'][names[1]]
    def at(rows,a,b):
        return [r for r in rows if a<=r['page']<b]
    def shifted(rows,offset):
        return [dict(row,page=row['page']+offset) for row in rows]
    cursor=84
    for extra in names[2:]:
        rows=ledger['documents'][extra]
        last=cursor+rows[-1]['page']
        if at(master_rows,cursor+1,last+1)!=shifted(rows,cursor):
            raise SystemExit('Incomplete study in master: '+extra)
        cursor=last
    pages=cursor  # Original final study, before the additional review pages.
    assert pages==328 and master_rows[-1]['page']==333+extra_pages+cylinder_pages and proposal_rows[-1]['page']==249+extra_pages+cylinder_pages
    assert {r['figure'] for r in master_rows if 'figure' in r}==set(FIGURES)
    assert {k for r in master_rows for k in r.get('checks',[])}==set(counts['rust'])
    def sections(tex):
        return [(n,s.split(r'\clearpage',1)[0].split(r'\end{document}',1)[0])
                for n,s in re.findall(r'\\topic\{(\d+)\}(.*?)(?=\\topic\{|\Z)',tex,re.S)]
    printed={v:sections(outputs[edition_path(v)+'.tex']) for v in names[:2]}
    manifest=[]
    for idx,part in enumerate(names[8:]):
        study_id=idx//2+1
        start,record,after=volume_pages[names[0]][study_id]
        left,right=(record,after) if idx%2 else (start,record)
        master_left=volume_pages[names[1]][study_id][idx%2]
        original=ledger['documents'][part]
        if at(proposal_rows,left,right)!=shifted(original,left-1):
            raise SystemExit('Incomplete gravity edition in proposed context: '+part)
        # Include headings as well as paragraphs. A missing instructional
        # label would not otherwise change the row-level comparison.
        raw=outputs[edition_path(part)+'.tex']
        expected=[s for _,s in sections(raw)]
        for vol,index in [(names[0],left),(names[1],master_left)]:
            if expected!=[s for _,s in printed[vol][index-1:index-1+right-left]]:
                raise SystemExit('Study text differs in '+vol+': '+part)
        manifest.append(dict(edition=part,source=edition_path(part)+'.tex',
                             sha256=hashlib.sha256(raw.encode()).hexdigest(),
                             proposal_pages=[left,right-1],
                             master_pages=[master_left,master_left+right-left-1],
                             claims=len(original)))
    n=extra_pages
    updated=at(proposal_rows,85,85+n)
    if shifted(updated,249)!=at(master_rows,334,334+n):
        raise SystemExit('Inconsistent positive Lambda chapters')
    if [s for _,s in printed[names[0]][84:84+n]]!=[s for _,s in printed[names[1]][333:333+n]]:
        raise SystemExit('Inconsistent positive Lambda headings or text')
    assert {r['figure'] for r in updated if 'figure' in r}==set(LAMBDA_FIGURES)
    assert {i for r in updated for i in r.get('checks',[]) if i>=277}==set(range(277,293))
    for phrase,number in [(r'f=1-\frac{2M}{r}+\frac{Q^2}{r^2}-H^2r^2',277),
                          ('27d=9',278),(r'\frac{399}{625}',281),('27/32',283),
                          (r'-\Box_h W/W',287),(r'6d\epsilon(1-\epsilon)-24\epsilon',292)]:
        if not any(phrase in r['text'] and number in r.get('checks',[]) for r in updated):
            raise SystemExit('Missing positive Lambda result: '+phrase)
    ledger['positive_lambda']=dict(controls_at=gravity_source,calculation_commit=lambda_commit,reverified_in=cylinder_commit,
        proposal_pages=[85,84+n],master_pages=[334,333+n],
        checks={str(i):counts['rust'][i] for i in range(277,293)})
    # The final chapter is the same publication in both volumes.
    # Require each calculation, every illustration and the negative limit.
    first,record=250+n,334+n
    new=at(proposal_rows,first,first+cylinder_pages)
    if shifted(new,record-first)!=at(master_rows,record,record+cylinder_pages):
        raise SystemExit('Nonlinear cylinder records differ across volumes')
    if [s for _,s in printed[names[0]][first-1:]]!=[s for _,s in printed[names[1]][record-1:]]:
        raise SystemExit('Nonlinear cylinder chapter differs across volumes')
    assert {r['figure'] for r in new if 'figure' in r}==set(CYLINDER_FIGURES)
    assert {i for r in new for i in r.get('checks',[]) if i>=293}==set(range(293,317))
    for term,number in [(r'p_W=-4HB-j/a^2',296),(r'y(r)=e^{-I(r)}',297),
        (r'N=e^{\phi/2+I(r)-I(1)}',298),(r'K_t=2a[1-y(1)]+2H',299),
        (r'r^5 e^{2x(1-r^2)}',301),(r'k>4a/H',302),
        ('the generator tends strongly to zero',308),
        (r'[X_j,P_k]=ih\delta_{jk}I',310),
        ('A finite-time semiclassical convergence theorem',311),
        (r'K_t^\infty=2a(1-y_\infty)+2H',314),
        (r'\frac{a z_0^2}{20}e^{-3z_0^2/70}',315),('strongly by the same domination',316)]:
        if not any(term in row['text'] and number in row.get('checks',[]) for row in new):
            raise SystemExit('Missing nonlinear cylinder result: '+term)
    ledger['nonlinear_cylinder']=dict(parent=cylinder_parent,calculation_commit=cylinder_commit,
         proposal_pages=[first,first+cylinder_pages-1],master_pages=[record,record+cylinder_pages-1],
         checks={str(i):counts['rust'][i] for i in range(293,317)})
    if at(master_rows,331,334)!=shifted(at(proposal_rows,247+n,250+n),84-n):
        raise SystemExit('Gravity comparison record differs across volumes')
    for vol,rows in [(names[0],proposal_rows),(names[1],master_rows)]:
        assert [r['study'] for r in rows if r.get('kind')=='gravity index']==list(range(1,9))
        assert len([r for r in rows if r.get('kind')=='gravity check register'])==8
        assert [int(n) for n,_ in printed[vol]]==list(range(1,rows[-1]['page']+1))
        comparison_rows=(at(rows,85+n,87+n)+at(rows,247+n,250+n) if vol==names[0]
                         else at(rows,329,334))
        for phrase,number in [(r'C_{\rm pk}^3=',180),(r'R_x/L\ge13/16',196),
                              (r'\mathbb E D(A)-D(\bar A)=\mathbb E D(B)',222),
                              (r'p=E-H',249),(r'M^2{\cal C}=-384/35',273)]:
            if not any(phrase in r['text'] and number in r.get('checks',[])
                       for r in comparison_rows):
                raise SystemExit('Missing gravity comparison: '+phrase)
    paired=at(proposal_rows,87+n,247+n)
    assert {n for row in paired for n in row.get('checks',[])}==set(range(167,277))
    assert len([row for row in paired if 'figure' in row])==26
    ledger['gravity_integration']=dict(source_commit=gravity_source,verified_in=cylinder_commit,
                comparisons_per_language=sum(counts['rust'][i] for i in range(167,277)),
                editions=manifest)
    guide, ledger['documents']['README'] = render_guide(preamble)
    outputs.update(guide)
    policy, rules = render_policy(preamble, commit)
    outputs.update(policy)
    ledger['sources'][str(RULEBOOK)] = digest(RULEBOOK)
    ledger['documents']['HARD-RULES'] = rules
    ledger['documents']['agent-instructions'] = [row for row in rules if row['rule'].startswith('K')]
    # Keep the local study reproducible without duplicating the full project ledger.
    portable = dict(edition='locality-and-collapse',
                    calculation_commit=collapse_commit, reverified_in=cylinder_commit, programs=sorted(paths),
                    checks={str(i):counts['rust'][i] for i in range(153,167)},
                    sha256={name:ledger['sources'][name] for name in sorted(paths)},
                    pages_in_master=[152,151+ledger['documents']['locality-and-collapse'][-1]['page']],
                    claims=ledger['documents']['locality-and-collapse'])
    outputs[COLLAPSE_DIR+'/provenance.json']=json.dumps(portable,indent=2,ensure_ascii=False)+'\n'
    detailed=dict(edition='trapped-surfaces',calculation_commit=trapping_commit,reverified_in=cylinder_commit,
                  checks={str(i):counts['rust'][i] for i in range(167,182)},
                  sha256={n:ledger['sources'][n] for n in sorted(paths)},
                  master_pages=[169,187],claims=ledger['documents']['trapped-surfaces'],
                  provenance=ledger['documents']['trapping-provenance'])
    outputs[TRAPPING_DIR+'/checks.json']=json.dumps(detailed,indent=2,ensure_ascii=False)+'\n'
    elastic=dict(edition='elastic-collapse',calculation_commit=elastic_commit,reverified_in=cylinder_commit,
                 checks={str(i):counts['rust'][i] for i in [167,168,*range(182,192)]},
                 sha256={n:ledger['sources'][n] for n in sorted(paths)},
                 master_pages=[188,204],claims=ledger['documents']['elastic-collapse'],
                 provenance=ledger['documents']['elastic-provenance'])
    outputs[ELASTIC_DIR+'/checks.json']=json.dumps(elastic,indent=2,ensure_ascii=False)+'\n'
    neutral=dict(edition='neutral-collapse',calculation_commit=neutral_commit,reverified_in=cylinder_commit,
                 checks={str(i):counts['rust'][i] for i in range(192,207)},
                 sha256={n:ledger['sources'][n] for n in sorted(paths)},
                 master_pages=[205,224],claims=ledger['documents']['neutral-collapse'],
                 provenance=ledger['documents']['neutral-provenance'])
    outputs[NEUTRAL_DIR+'/checks.json']=json.dumps(neutral,indent=2,ensure_ascii=False)+'\n'
    tensor=dict(edition='tensor-stability',calculation_commit=tensor_commit,reverified_in=cylinder_commit,
                checks={str(i):counts['rust'][i] for i in range(207,220)},
                sha256={n:ledger['sources'][n] for n in sorted(paths)},
                master_pages=[225,245],claims=ledger['documents']['tensor-stability'],
                provenance=ledger['documents']['tensor-provenance'])
    outputs[TENSOR_DIR+'/checks.json']=json.dumps(tensor,indent=2,ensure_ascii=False)+'\n'
    correlation=dict(edition='correlated-gravity',calculation_commit=correlation_commit,reverified_in=cylinder_commit,
                checks={str(i):counts['rust'][i] for i in range(220,235)},
                sha256={n:ledger['sources'][n] for n in sorted(paths)},
                master_pages=[246,268],claims=ledger['documents']['correlated-gravity'],
                provenance=ledger['documents']['correlation-provenance'])
    outputs[CORRELATION_DIR+'/checks.json']=json.dumps(correlation,indent=2,ensure_ascii=False)+'\n'
    metric=dict(edition='quantum-metric',calculation_commit=metric_commit,reverified_in=cylinder_commit,
                checks={str(i):counts['rust'][i] for i in range(235,249)},
                sha256={n:ledger['sources'][n] for n in sorted(paths)},
                master_pages=[269,288],claims=ledger['documents']['quantum-metric'],
                provenance=ledger['documents']['metric-provenance'])
    outputs[METRIC_DIR+'/checks.json']=json.dumps(metric,indent=2,ensure_ascii=False)+'\n'
    wave=dict(edition='wave-locality',calculation_commit=wave_commit,reverified_in=cylinder_commit,
              checks={str(i):counts['rust'][i] for i in range(249,263)},
              sha256={n:ledger['sources'][n] for n in sorted(paths)},
              master_pages=[289,308],claims=ledger['documents']['wave-locality'],
              provenance=ledger['documents']['wave-provenance'])
    outputs[WAVE_DIR+'/checks.json']=json.dumps(wave,indent=2,ensure_ascii=False)+'\n'
    cell=dict(edition='full-metric',calculation_commit=cell_commit,reverified_in=cylinder_commit,
              checks={str(i):counts['rust'][i] for i in range(263,277)},
              sha256={n:ledger['sources'][n] for n in sorted(paths)},
              master_pages=[309,pages],claims=ledger['documents']['full-metric'],
              provenance=ledger['documents']['cell-provenance'])
    outputs[CELL_DIR+'/checks.json']=json.dumps(cell,indent=2,ensure_ascii=False)+'\n'
    serialized=json.dumps(ledger,indent=2,ensure_ascii=False)+'\n'
    if sys.argv[1:]==['--write']:
        for path,s in outputs.items(): Path(path).write_text(s)
        Path('checks/evidence/claims.json').write_text(serialized)
    elif sys.argv[1:]==['--gate'] or sys.argv[1:2]==['--art']:
        if Path('checks/evidence/claims.json').read_text()!=serialized: raise SystemExit('Ledger mismatch. Review claims, check sources and results.')
        for path,s in outputs.items():
            if Path(path).read_bytes()!=s.encode(): raise SystemExit('Unregistered change in '+path)
        if sys.argv[1]=='--art':
            # Export the same audited TikZ code for the Markdown illustrations.
            folder=Path(sys.argv[2])
            for row in ledger['documents']['MASTER-provenance']:
                if 'figure' in row:
                    head=preamble.split(r'\usepackage[left=')[0].replace('11pt,a4paper]{article}','11pt,border=5pt]{standalone}')
                    head+=preamble[preamble.index(r'\definecolor{ink}'):preamble.index(r'\pagestyle')]
                    (folder/(row['figure']+'.tex')).write_text(head+r'\begin{document}'+'\n'+row['tikz']+'\n'+r'\end{document}')
        print('Guide, editions, ledger and calculation sources agree.')
    else: raise SystemExit('Use --gate or --write')

body=[]

# The matrix identities are computed. The labeled deductions supply the
# global arguments. Store the exact premises in the same ledger entries.
def consequence(numbers,statement,ref=None,pages=None):
    ids=list(map(int,numbers.split()))
    meta=dict(computed(ids),kind='deduction from checked identities')
    if ref:
        meta.update(reference=ref,source_page=pages)
    body.append(('Deduction / '+('Check ' if len(ids)==1 else 'Checks ')+', '.join(map(str,ids)),
                 statement.strip(),meta))

section('What the construction establishes')
assume(r"""For OpenAI and Anthropic models, keep every result with its assumptions. Check numbers identify tests, definitions fix conventions, and sources record prior claims. \textbf{NOT COMPUTED} marks open questions. Line numbers locate the original 1,602-line input.""")
school()
tested('4 31',r"""Try three elements of norm one. Grouping the first pair gives a vector. Grouping the last pair gives its negative. Composing transformations gives the same answer either way. A rule preserving every product must therefore lose a sign.""")
tested('23 33 37 41',r"""In the flat vacuum below, a classical wave along the third axis has two independent patterns after coordinate changes are removed. One stretches the transverse axes in opposite ways. The axes of the second pattern are rotated by 45 degrees.""")
graduate()
tested('4 31 57 58 64',r"""Every multiplicative map from the entire Lorentz super-loop to any group is trivial. The sign calculation is the first step. Seven quadratic curves, a full-rank differential and connectedness prove the stronger result without assuming continuity of the map. In particular, the spinor representation of the quaternion subgroup cannot extend to such a map.""")
consequence('68 69 70 71 72 73 74',r"""The group generated by loop translations is \(\mathrm{SO}(8,\mathbb C)\). It cannot evade Coleman and Mandula under the stated assumptions. It contains a Poincaré subgroup for a different Lorentz action, but the full group reverses its time generator by conjugation. A nontrivial strongly continuous ordinary unitary representation of the full group with nonnegative energy for this subgroup is impossible.""",'Coleman and Mandula, Physical Review 159 (1967)','1252 and 1256')
tested('17 25 36 37 40',r"""At the flat reference vacuum on the oriented, invertible, torsion-free branch with zero total volume coefficient and nonzero curvature coefficient, use the nonzero null covector \(k=(1,0,0,-1)\). For this covector the linearized Ricci equation modulo coordinate displacements has two tensor polarizations. The quadratic kinetic energy in this sector has the positive sign for a negative curvature coefficient in the conventions below.""")
level('A spacetime built from the associator')
consequence('75 76 77 78 79 81 91',r'''Loom spacetime has three spatial directions, one time direction and complete geodesics. A square of area one quarter shifts a circle coordinate by one half. A transport model on this geometry gives a detector that stays dark and then fires. Its energy is unbounded below. A separate driven model below has nonnegative instantaneous energy.''')
consequence('63 65 88 89 91 92 95',r'''The Loom detector array combines a delayed internal response with sharp site projections in one system. A joint realization of all twelve outcomes is impossible with positive physical norms. The eleventh test explicitly asks for a negative physical squared norm. ''')
consequence('63 96 97 98 99 100 101 102 103 104 105',r'''For cases 1--10 and 12, the Loom grating model supplies eleven outcomes in one nonlocal, driven probe theory, using invariant sectors and controlled limits. Compactification occurs on a defect. No local relativistic completion is asserted.''')
source('Integration of the gravity studies','Positive Lambda, proposal 85–102 and master 334–351. Nonlinear cylinder, proposal 268–287 and master 352–371',r"""\textbf{Eight gravity studies.} Use “Positive Lambda” for the revision and “Nonlinear cylinder” for the quantum model. “Zero Lambda” marks controls.""")
level('How to use the evidence')
assume(r"""Specify the field, dimension, metric signs, index order, transformations and varied quantities. Distinguish definitions from equations of motion. The loop name confers no supersymmetry.""")
original('12--18',r"""\textbf{The original loop alone establishes no physical evasion.} The abstract overstates the result. A physical exception from the original loop alone is \textbf{NOT COMPUTED}.""")


section('What makes a product a loop?')
school()
define(r"""A \textbf{loop} consists of the following data. Choose a nonempty set \(D\) and one multiplication rule \(D\times D\to D\), written \(a\cdot b\). Every pair must give exactly one result in the set. There must be a single identity \(e\) with \(e\cdot a=a\cdot e=a\) for every \(a\). For every choice of \(a,b\in D\), each of the two equations
\[
   a\cdot x=b,\qquad y\cdot a=b
\]
must have exactly one solution in \(D\). The solutions can differ. These requirements together are necessary and sufficient.""")
tested('42 56',r"""In a finite table, fix the left factor by choosing a row. Find the target in that row and read the column heading. For a fixed right factor, search its column and read the row heading. Try the target \(u_3\) with fixed factor \(u_1\) in the signed quaternion example. Here \(1\) is the identity, \(u_j^2=-1\) for \(j=1,2,3\), and \(u_1u_2=u_3,\ u_2u_3=u_1,\ u_3u_1=u_2\). For distinct indices \(j,k\in\{1,2,3\}\), \(u_j u_k=-u_k u_j\). Signs multiply as usual.""")
# The rows are explicit data for the diagram. Assert the agreement of every
# entry with the Cayley table test, including negative factors.
glyphs=['1','u_1','u_2','u_3','-1','-u_1','-u_2','-u_3']
qrows=[[0,1,2,3],[1,4,3,6],[2,7,4,1],[3,2,5,4]]
for row in range(8):
    for col in range(8):
        i,j=row%4,col%4
        if i*j==0: m,neg=i+j,False
        elif i==j: m,neg=0,True
        else: m,neg=6-i-j,(j-i)%3==2
        expected=m+4*int(neg^(row>=4)^(col>=4))
        assert (qrows[i][j]+4*(row//4+col//4))%8==expected
entries=[]
for i in range(8):
    for j in range(8):
        k=(qrows[i%4][j%4]+4*(i//4+j//4))%8
        color='white' if (i,j) in [(1,2),(6,1)] else 'ink'
        entries.append(r'\node[text='+color+'] at (%d,%d) {$%s$};'%(j+1,-i-1,glyphs[k]))
    entries.append(r'\node[text=sea] at (0,%d) {$%s$};'%(-i-1,glyphs[i]))
    entries.append(r'\node[text=sea] at (%d,0) {$%s$};'%(i+1,glyphs[i]))
figure('division-table','42',r"""\textbf{Figure 1. Check 42.} Each symbol occurs once per row and once per column. Green marks \(u_1 u_2=u_3\). Orange marks \((-u_2)u_1=u_3\).""",r"""
\begin{tikzpicture}[x=8.8mm,y=5.45mm,every node/.style={font=\small\sffamily,text=ink}]
\fill[slate!6] (-.5,.5) rectangle (8.5,-.5);
\fill[slate!6] (-.5,-.5) rectangle (.5,-8.5);
\fill[mist] (.5,-1.5) rectangle (8.5,-2.5);
\fill[sand] (1.5,-.5) rectangle (2.5,-8.5);
\fill[sea] (2.5,-1.5) rectangle (3.5,-2.5);
\fill[rust] (1.5,-6.5) rectangle (2.5,-7.5);
\draw[slate!35] (.5,.5)--(.5,-8.5) (-.5,-.5)--(8.5,-.5);
\node at (0,0) {$\cdot$};
"""+'\n'.join(entries)+r"""
\draw[sea,thick,-{Stealth}] (8.55,-2)--(9.3,-2);
\node[anchor=west,text=sea,font=\bfseries\sffamily\small] at (9.5,-1.15) {Fix the left factor};
\node[anchor=west] at (9.5,-2.2) {$u_1 x=u_3\quad\Rightarrow\quad x=u_2$};
\node[anchor=west] at (9.5,-3.25) {Read the column heading.};
\draw[rust,thick,-{Stealth}] (2,-8.6)--(2,-9.1)--(9.15,-9.1)--(9.15,-6.5)--(9.45,-6.5);
\node[anchor=west,text=rust,font=\bfseries\sffamily\small] at (9.5,-5.45) {Fix the right factor};
\node[anchor=west] at (9.5,-6.5) {$y u_1=u_3\quad\Rightarrow\quad y=-u_2$};
\node[anchor=west] at (9.5,-7.55) {Read the row heading.};
\end{tikzpicture}""")
graduate()
define(r"""Equivalently, for each \(a\in D\) the translations \(L_a(x)=a\cdot x\) and \(R_a(x)=x\cdot a\) are bijections and a common two-sided identity exists. Surjectivity gives existence, injectivity uniqueness. Define left division \(a\backslash b=L_a^{-1}(b)\) and right division \(b/a=R_a^{-1}(b)\). Two identities would satisfy \(e=e\cdot e'=e'\). Neither associativity nor a common left and right inverse is required as an axiom. An associative loop is a group. A Moufang loop additionally satisfies \((zx)(yz)=(z(xy))z\) for every triple. Juxtaposition denotes the stated product.""")

section('Defining the Lorentz super-loop')
school()
define(r"""Use the real numbers \(\mathbb R\) and the complex numbers \(\mathbb C\), with \(i^2=-1\). A complex quaternion is \(a=\sum_{j=0}^3a_j u_j\), with \(u_0=1\) and \(a_j\in\mathbb C\). The scalar \(i\) commutes with all four basis elements. Extend the table by distributivity and complex linearity in each factor. Define \(\bar a=a_0-\sum_{j=1}^3a_j u_j\). This bar keeps all scalar coefficients, including \(i\), unchanged.""")
define(r"""Take two complex quaternions \(a,b\). Write \((a,b)=a+b u_4\) with \(u_4=(0,1)\) and \(u_{4+j}=u_j u_4\) for \(j=1,2,3\). Write \(x=\sum_{j=0}^7x_j u_j\). These eight complex coordinates specify an element of the complexified octonion algebra \(\mathbb O_{\mathbb C}\). For \(x=(a,b)\) and \(y=(c,d)\) prescribe the Cayley--Dickson product, conjugate and quadratic norm
\[
 xy=(ac-\bar d b,\ da+b\bar c),\qquad
 \bar x=(\bar a,-b),\qquad Q(x)=\sum_{j=0}^{7} x_j^2 .
\]
The component order and the two bars in the product matter. Ordinary complex conjugation of the coefficients is written \(x^*\).""")
level('The object to use in future work')
define(r"""\textbf{Lorentz super-loop} is the project name for the following set with the preceding multiplication restricted to it.
\[
 \mathcal L=\{x\in\mathbb O_{\mathbb C}\mid Q(x)=1\},\qquad \mathbf 1=(1,0).
\]
Keep \(x\) and \(-x\) distinct. Use the full complex level set, with its induced smooth structure. In this definition there are no anticommuting scalar coordinates. An application to physical supersymmetry is \textbf{NOT COMPUTED}.""")
graduate()
tested('1 32 43',r"""Write \(I_n\) for the \(n\) by \(n\) identity and \(\mathsf T\) for transpose. With complex-linear translations on the ambient algebra,
\[
\begin{aligned}
 L_x^{\mathsf T}&=L_{\bar x},& R_x^{\mathsf T}&=R_{\bar x},\\
 L_{\bar x}L_x=L_xL_{\bar x}&=Q(x)I_8,&
 R_{\bar x}R_x=R_xR_{\bar x}&=Q(x)I_8 .
\end{aligned}
\]
The tests evaluate both orders on basis inputs and their polarized cross terms. These are quadratic polynomial identities over \(\mathbb C\). Hence \(Q(xy)=y^{\mathsf T}L_x^{\mathsf T}L_x y=Q(x)Q(y)\), proving closure. Direct substitution gives \(\mathbf1 x=x\mathbf1=x\) and \(x\bar x=\bar x x=Q(x)\mathbf1\).""")
tested('32 43',r"""For \(w,y\in\mathcal L\), \(Q(\bar w)=1\). Applying both inverse operators gives
\[
 w\backslash y=\bar w y,\qquad y/w=y\bar w,\qquad w^{-1}=\bar w .
\]
Each candidate belongs to the set by closure. In particular \(w(\bar w y)=y\) and \((y\bar w)w=y\). Both operator orders give the identity, so each division has exactly one solution. This proves all the loop axioms without moving parentheses.""")

section('What the norm constraint selects')
school()
tested('44',r"""The quadratic norm here uses squares of coefficients. Consider two ways to use just two of the eight complex coordinates. For real \(s,t\), take \(x=s+t u_4\) on the left and \(x=s+i t u_4\) on the right. In the second case \((i t)^2=-t^2\). The same equation \(Q(x)=1\) gives two different curves.""")
figure('norm-sections','44 47',r"""\textbf{Figure 2. Checks 44 and 47.} Two real plane sections. The marked points are \((3/5,4/5)\) and \((5/4,3/4)\). Each panel shows only its indicated plane. The full loop has additional directions.""",r"""
\begin{tikzpicture}[x=1.35cm,y=1.35cm,every node/.style={font=\small\sffamily,text=ink}]
\foreach \origin in {0,5.75}{
\begin{scope}[shift={(\origin,0)}]
\draw[slate!15,step=1] (-2,-1.75) grid (2,1.75);
\draw[slate,-{Stealth}] (-2.15,0)--(2.28,0) node[right] {$s$};
\draw[slate,-{Stealth}] (0,-1.85)--(0,1.95) node[right] {$t$};
\foreach \tick in {-2,2} \node[below,font=\scriptsize,inner sep=1.5pt] at (\tick,-.055) {$\tick$};
\node[below,font=\scriptsize] at (.80,-.02) {$1$};
\node[below,font=\scriptsize] at (-.78,-.02) {$-1$};
\node[left,font=\scriptsize] at (-.04,1.17) {$1$};
\node[left,font=\scriptsize] at (-.04,-1.17) {$-1$};
\fill[ink] (1,0) circle (1.6pt);
\end{scope}}
\node[text=sea,font=\sffamily\bfseries] at (0,2.32) {Real coefficient\quad $s^2+t^2=1$};
\draw[sea,line width=1.35pt] (0,0) circle (1);
\draw[sea,dashed] (.6,0)--(.6,.8)--(0,.8);
\fill[sea] (.6,.8) circle (2.5pt);
\draw[sea] (.6,.8)--(1,1.36) node[right] {$(\frac35,\frac45)$};
\begin{scope}[shift={(5.75,0)}]
\node[text=rust,font=\sffamily\bfseries] at (0,2.32) {Imaginary coefficient\quad $s^2-t^2=1$};
\foreach \branch in {-1,1}{
\draw[rust,line width=1.35pt,domain=-1.75:1.75,samples=100,smooth,variable=\t] plot ({\branch*sqrt(1+\t*\t)},\t);}
\draw[rust,dashed] (1.25,0)--(1.25,.75)--(0,.75);
\fill[rust] (1.25,.75) circle (2.5pt);
\draw[rust] (1.25,.75)--(.81,1.43) node[above] {$(\frac54,\frac34)$};
\end{scope}
\end{tikzpicture}""")
tested('44',r"""For \(x=5/4+(3i/4)u_4\), \(Q(x)=(25-9)/16=1\). The sum of squared absolute values is instead \((25+9)/16=17/8\). Using a Hermitian norm would discard this valid element. The unbounded branches also rule out a real unit sphere as a picture of the whole loop.""")
graduate()
tested('43 47',r"""The differential \(dQ_x(v)=2\sum_{j=0}^7 x_jv_j\) satisfies \(dQ_x(x)=2\) throughout the level set. The complex implicit function theorem gives a smooth complex hypersurface of dimension seven, hence real dimension fourteen. Multiplication and both divisions are polynomial restrictions in the two inputs, so the loop is smooth. A tangent vector at \(\mathbf1\) has \(v_0=0\). Thus
\[
T_{\mathbf1}\mathcal L=
\operatorname{span}_{\mathbb C}(u_1,u_2,u_3)
\ \oplus\ \operatorname{span}_{\mathbb C}(u_4,u_5,u_6,u_7).
\]
Each basis direction has an explicit curve through the identity. For \(1\le j\le7\), \(((1-t^2)\mathbf1+2t u_j)/(1+t^2)\) has norm one near \(t=0\) and derivative \(2u_j\).""")


section('Why the parentheses matter')
school()
tested('4 31 49',r"""Take \(u_1,u_2,u_4\), three elements of norm one. The multiplication rule says \(u_1u_2=u_3\), so \((u_1u_2)u_4=u_7\). If we multiply \(u_2u_4\) first we get \(u_6=(0,u_2)\). Multiplication on its left by \((u_1,0)\) gives second component \(u_2u_1=-u_3\). The reversal happens inside the quaternion product in that component.""")
figure('bracketings','4 31 49',r"""\textbf{Figure 3. Checks 4, 31 and 49.} Read from the three inputs downward. Each junction multiplies its left input by its right input. The two possible orders yield opposite outputs.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,every node/.style={font=\sffamily,text=ink},
factor/.style={circle,draw=slate!45,fill=white,minimum size=8mm},
edge/.style={-{Stealth[length=2mm]},line width=.85pt,draw=slate},
final/.style={minimum width=23mm,minimum height=9mm,rounded corners=3pt,text=white}]
\draw[slate!25] (7.5,.8)--(7.5,-3.55);
\foreach \off/\col in {0/sea,7.6/rust}{
\begin{scope}[shift={(\off,0)}]
\foreach \x/\j in {1.25/1,3.7/2,6.15/4} \node[factor] (n\j) at (\x,0) {$u_{\j}$};

\end{scope}}
\node[font=\bfseries\sffamily,text=sea] at (3.7,.93) {First multiply the left pair};
\node[font=\bfseries\sffamily,text=rust] at (11.3,.93) {First multiply the right pair};
\node[factor,draw=sea,fill=mist] (l) at (2.475,-1.45) {$u_3$};
\node[factor,draw=rust,fill=sand] (r) at (12.525,-1.45) {$u_6$};
\node[final,fill=sea] (a) at (3.7,-2.97) {$+u_7$};
\node[final,fill=rust] (b) at (11.3,-2.97) {$-u_7$};
\draw[edge] (1.53,-.32)--(l); \draw[edge] (3.42,-.32)--(l);
\draw[edge] (11.58,-.32)--(r); \draw[edge] (13.47,-.32)--(r);
\draw[edge] (l)--(a); \draw[edge] (5.93,-.36)--(a);
\draw[edge] (r)--(b); \draw[edge] (9.07,-.36)--(b);
\node at (3.7,-3.9) {$(u_1u_2)u_4$};
\node at (11.3,-3.9) {$u_1(u_2u_4)$};
\end{tikzpicture}""")
graduate()
tested('5 43 49',r"""Failure of associativity excludes a group law on this set with this product. The product is alternative, meaning \(x(xy)=(xx)y\) and \((yx)x=y(xx)\), and satisfies the Moufang identity
\[
 (zx)(yz)=(z(xy))z.
\]
The difference of these last two expressions is linear in \(x,y\) and quadratic in \(z\). Test all basis pairs for \(x,y\) and each basis vector and pairwise sum for \(z\). Subtracting the single-vector values isolates the mixed coefficients. This proves the polynomial identity on the whole complex algebra. Testing only repeated basis vectors would miss those coefficients.""")
tested('4 31',r"""Let \(f:\mathcal L\to H\) preserve multiplication into a group \(H\) with identity \(1_H\). Associativity in \(H\) gives
\[
 f(u_7)=f(u_1)f(u_2)f(u_4)=f(-u_7)=f(-1)f(u_7).
\]
Right cancellation forces \(f(-1)=1_H=f(1)\). Thus an injective multiplicative representation by ordinary invertible operators is impossible. This argument concerns a map on the entire loop. It places no such demand on maps defined only on an associative subgroup.""")

section('Where the Lorentz action enters')
school()
tested('7 45',r"""Restrict to pairs \((a,0)\) of norm one. Their multiplication is quaternion multiplication. In a two by two complex matrix description this gives the determinant-one group \(\mathrm{SL}(2,\mathbb C)\). A column with two complex entries can transform by that matrix. An event is represented by a different object, a Hermitian matrix \(X=X^\dagger\), where dagger means conjugate transpose.""")
figure('spin-actions','7 31 45 46 48',r"""\textbf{Figure 4. Checks 7, 31, 45, 46 and 48.} The subgroup acts on three different kinds of input. The signs give the effect of its central element \(-I_2\). A positive sign means the input is unchanged.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,every node/.style={font=\small\sffamily,text=ink},
box/.style={rounded corners=3pt,fill=mist,minimum width=4.15cm,minimum height=1.48cm,align=center},
arr/.style={-{Stealth[length=2mm]},draw=slate,semithick}]
\node[fill=ink,text=white,minimum width=6.3cm,minimum height=.87cm,rounded corners=3pt] (g) at (0,0) {Norm-one complex quaternion\quad $A\in\mathrm{SL}(2,\mathbb C)$};
\node[box] (v) at (-5,-2.02) {\textbf{Spinor column}\\[2pt]$v\longmapsto Av$};
\node[box,fill=sand] (x) at (0,-2.02) {\textbf{Event matrix}\\[2pt]$X\longmapsto AXA^\dagger$};
\node[box] (b) at (5,-2.02) {\textbf{Dual spinor row}\\[2pt]$r\longmapsto rA^{-1}$};
\draw[arr] (g.south)--(x.north);
\draw[arr] (g.west)-|(v.north);
\draw[arr] (g.east)-|(b.north);
\node[text=sea] at (-5,-3.15) {$-v$};
\node[text=rust] at (0,-3.15) {$+X$};
\node[text=sea] at (5,-3.15) {$-r$};
\end{tikzpicture}""")
graduate()
tested('7 45 48',r"""Write \(M\) for the complex-linear map \(u_0\mapsto I_2\), \(u_j\mapsto-i\sigma_j\) for \(1\le j\le3\). Define the Pauli matrices \(\sigma_j\) by the respective coefficients of \(x,y,z\) in
\[
 X=tI_2+x\sigma_1+y\sigma_2+z\sigma_3=
 \begin{pmatrix}t+z&x-iy\\x+iy&t-z\end{pmatrix}.
\]
The four images form a complex basis and their products reproduce the quaternion table. For \(a=\sum_{j=0}^3a_j u_j\), \(\det M(a)=\sum_{j=0}^3 a_j^2\). The subgroup \(A=M(a)\) with determinant one preserves \(\det X=t^2-x^2-y^2-z^2\) by \(X\mapsto AXA^\dagger\). Use real event coordinates and light speed one.""")
tested('7 45 48',r"""The kernel fixes \(I_2\), so \(A^\dagger=A^{-1}\). Commutation with all three Pauli matrices makes \(A\) scalar, hence \(A=\pm I_2\). The differential has rank six from the three Pauli matrices and their multiples by \(i\). This is the full Lorentz Lie algebra dimension, one generator for each of six index pairs. \emph{Global deduction from this rank.} Polar decomposition connects every such \(A\) to the identity through determinant-one matrices. The image lies in the identity component. Full rank makes the image open by the inverse function theorem. Its cosets are also open, so connectedness gives surjectivity onto that component. Thus the subgroup realizes \(\mathrm{Spin}_0(3,1)\), the double cover of \(\mathrm{SO}_0(3,1)\). A subscript zero selects the identity component. Replacing the event metric by its negative gives three positive and one negative square without changing the isometries.""")

section('The extra spinor directions')
school()
tested('5 7 31 45 46 47 48',r"""The name Lorentz super-loop refers here to a particular smooth Moufang loop with a Lorentz spin subgroup and additional directions transforming as spinors. The word \emph{super} in this project name does not supply a law for anticommuting physical charges. The event space uses unrestricted Hermitian matrices. For example, the event \((5,1,2,2)\) has determinant \(16\).""")
tested('7 46',r"""For \(A=\operatorname{diag}(2,1/2)\), the event action sends \(I_2\) to \(\operatorname{diag}(4,1/4)\). Ordinary conjugation \(I_2\mapsto A I_2 A^{-1}\) fixes it. Thus the action on events cannot be substituted for the first part of the multiplication-preserving map below.""")
graduate()
tested('43 45 46 47',r"""For a complex quaternion \(g\) of quadratic norm one let \(A=M(g)\), so \(\bar g=g^{-1}\). Define
\[
 \alpha_g(a,b)=(g a\bar g,\ b\bar g).
\]
The bar reverses product order. In the product \(\alpha_g(a,b)\alpha_g(c,d)\), quaternion associativity and \(\bar g g=1\) give
\[
\begin{aligned}
 (ga\bar g)(gc\bar g)-\overline{d\bar g}\,(b\bar g)
   &=g(ac-\bar d b)\bar g,\\
 (d\bar g)(ga\bar g)+(b\bar g)\overline{gc\bar g}
   &=(da+b\bar c)\bar g.
\end{aligned}
\]
Thus \(\alpha_g\) preserves multiplication and the norm. It fixes the identity and \(\alpha_g\alpha_h=\alpha_{gh}\) for a second such quaternion \(h\), so \(\alpha_{\bar g}\) is its inverse. These are automorphisms. A translation by \(w\ne\mathbf 1\) sends the identity to \(w\), so it cannot be an automorphism.""")
tested('45 46 47',r"""At the identity the derivative is this same linear map on the tangent space. The first three complex directions transform by conjugation. On the last four, \(M(b)\mapsto M(b)A^{-1}\). Each of its two rows \(r\) transforms as a dual spinor because \((rA^{-1})(Av)=rv\) for every column \(v\). At \(g=-1\) this negates both rows and fixes the first component. This action of a subgroup on the loop is compatible with the sign obstruction proved for maps out of the entire loop.""")
level('A distinction to retain')
tested('6 31 32',r"""The Euclidean quaternion action \(c\mapsto a c\bar b\) uses independent real quaternions \(a,b\) of norm one. The six imaginary left and right multiplications have trace inner product matrix \(4I_6\), so their spans intersect in the zero matrix. Left maps commute with right maps on quaternions. The triple \(u_1,u_2,u_4\) shows why this commutation fails in general on octonions.""")


# Cite imported results as premises, never as successes of an algebra test.
# The text, page reference and persistent identifier travel with both editions.
def paper(ref,p,identifier,statement):
    link=('https://arxiv.org/abs/'+identifier[6:] if identifier.startswith('arXiv:')
          else 'https://doi.org/'+identifier)
    body.append(('Cited theorem',r'\emph{'+ref+'}, '+p+r'. \href{'+link+'}{'+identifier+r'}.\par '+statement.strip(),citation(ref+' '+link,p)))

# Each assessment compares a cited theorem with the given model. The
# linked program tests concern stated algebra only, never a missing model.
def application(numbers,statement):
    ref=next(item[2] for item in reversed(body) if item[0]=='Cited theorem')
    ids=list(map(int,numbers.split()))
    assert all(n in counts['rust'] for n in ids)
    assert r'\textbf{NOT COMPUTED}' in statement
    meta=dict(ref,kind='application',related_checks=ids,commit=commit)
    label='Application'
    if ids: label+=' / '+('Check ' if len(ids)==1 else 'Checks ')+', '.join(map(str,ids))
    body.append((label,statement.strip(),meta))

section('Which no-go theorems are avoided?')
school()
original('12--18',r"""The abstract suggests an exception. \textbf{The loop alone establishes no physical evasion for any of the results examined here.} A physical example that achieves an excluded outcome is \textbf{NOT COMPUTED}. The distinction matters even if one can prove that a hypothesis fails.""")
tested('4 31 57 58 64',r"""Think of instructions for moving a state. If each instruction is a reversible transformation, the order matters but regrouping the same sequence has no effect. Regrouping a product in the loop can change it. In fact, if every loop product must mean composition, every instruction must leave every state unchanged. This rules out one proposed way of mixing symmetries.""")
source('Super-loop avoids No-Go Theorems in High-Energy Physics','4--6',r"""The scope is the ten entries in the body of the guide. We separate the three results grouped under Coleman. This gives twelve named results, counting Weinberg and Witten once and analyzing both of its clauses. It makes no universal assertion about every theorem in physics.""")
graduate()
define(r"""Let \(P\) mean the conjunction of a particular theorem's hypotheses, \(C\) its conclusion and \(W\) a demonstrated physical realization of the desired outcome. For instance, an interacting scattering theory with genuine mixing would require actual particle states and scattering amplitudes.""")
tested('63',r"""For truth values zero and one, a counterexample requires \(P(1-C)=1\). A constructive evasion requires \((1-P)W=1\). At \(P=0\) the second expression can still be zero. The eight assignments check the logic only. Missing evidence for a hypothesis leaves it undecided. It cannot be counted as a failed hypothesis.""")
level('What each comparison establishes')
tested('57 58 59 60 61 64',r"""Two direct identifications fail algebraically. The loop cannot act nontrivially by a product-preserving map to a group. Its proposed tangent operations also fail the tests for a Lie superalgebra of spacetime symmetries. These are obstructions to the proposals themselves.""")
assume(r"""Take the published results as cited premises. A check beside an application concerns only the indicated calculation. Independent derivations of the imported theorems in full generality and physical realizations of the proposed exceptions are \textbf{NOT COMPUTED}. A missing construction is an evidentiary limit, never a proof that every completion is impossible. The proofs below concern the stated loop and the indicated operations.""")
assume(r"""Write \(\mathrm{SL}(n,K)\) for determinant-one matrices over a field \(K\), \(\mathrm{SU}(n)\) for the unitary subgroup over \(\mathbb C\) and \(\mathrm{SO}(p,q)\) for determinant-one real isometries in signature \((p,q)\). Use the spin cover of the identity component for spinors.""")

section('Why every group image is trivial')
school()
tested('31 57',r"""Suppose a machine assigns a reversible operation to every loop element. It respects multiplication exactly. Feed it the two products made by moving one pair of parentheses. The machine must give the same operation both times. Now perform one operation and the inverse of the other. The result does nothing. Which loop elements have just been made invisible?""")
tested('57',r"""The first example identified two opposite signs. Now vary one input continuously. For real coefficients the invisible elements trace a whole circle through the identity in each of seven planes. Complex coefficients give the corresponding quadratic curves. The next step will combine all seven choices.""")
graduate()
define(r"""Fix any group \(H\) with identity \(1_H\). Let \(f:\mathcal L\to H\) satisfy \(f(xy)=f(x)f(y)\) for every pair. Define its kernel \(K_f=\{x:f(x)=1_H\}\). Impose no continuity, smoothness or injectivity condition on \(f\).""")
tested('32 43 57',r"""Cancellation gives \(f(\mathbf1)=1_H\) and \(f(\bar x)=f(x)^{-1}\). For \(j=1,\ldots,7\), put \(a=u_j,\ y=u_b,\ z=u_c\). Choose the ordered pair of indices by
\[
 (b,c)=\begin{cases}(2,4)&j=1,\\(1,4)&j=2,3,\\(1,2)&j=4,5,6,7.\end{cases}
\]
With \(d=yz,\ h=(ay)z\) the table gives \(a(yz)=-h,\ dh=-a\). For \(x=s\mathbf1+ta,\ s^2+t^2=1\), bilinearity gives
\[
 A=(xy)z=sd+th,\qquad B=x(yz)=sd-th.
\]
Associativity in the target gives \(f(A)=f(B)\). Thus \(A\bar B\in K_f\). Check 57 verifies the coefficients of \(s^2,st,t^2\) separately in all seven identities
\[
             A\bar B=(s^2-t^2)\mathbf1-2st\,a .
\]""")
level('Why the entire complex curve is obtained')
tested('57 66',r"""Let \(p,q\in\mathbb C\) satisfy \(p^2+q^2=1\). Then \(p+iq\) has inverse \(p-iq\). Choose a complex square root \(\lambda\) of \(p+iq\). Set
\[
 s=(\lambda+\lambda^{-1})/2,\qquad t=(\lambda^{-1}-\lambda)/(2i).
\]
Indeed \(s-it=\lambda,\ s+it=\lambda^{-1}\). Multiplication gives \(s^2+t^2=1\). Squaring both equalities and adding and subtracting gives \(s^2-t^2=p,\ -2st=q\). Hence every \(p\mathbf1+qu_j\) on each curve belongs to the kernel. Check 66 compares the coefficients of \(X^2,XY,Y^2\) for \(2s=X+Y,\ 2t=i(X-Y)\) before setting \(X=\lambda,\ Y=\lambda^{-1}\).""")

section('From seven curves to the full loop')
school()
tested('47 58 64',r"""Near the identity each curve lets us move independently in a new direction. Combining them reaches a whole neighborhood. Multiplying this neighborhood on the left by any fixed element produces a neighborhood of that element with a single assigned operation. A path can never pass from one such value to another if every point has a neighborhood of constant value.""")
graduate()
tested('43 47 58',r"""For complex parameters near zero define
\[
 c_j(v)=\frac{(1-v^2)\mathbf1+2v u_j}{1+v^2},\qquad
 F(v_1,\ldots,v_7)=((c_1(v_1)c_2(v_2))\cdots)c_7(v_7)
\]
with all products associated to the left. The numerator has norm \((1+v^2)^2\), so each factor lies on one of the curves. Closure under multiplication puts the image in \(K_f\). At the identity \(dQ(w)=2w_0\), hence \(T_{\mathbf1}\mathcal L\) has complex basis \(u_1,\ldots,u_7\). Differentiating one factor at a time gives \(dF_0(e_j)=2u_j\) for the coordinate vectors \(e_j\).""")
tested('47 58',r"""The complex inverse function theorem gives an open neighborhood \(U\) of \(\mathbf1\) inside \(K_f\). Indeed, the displayed rational functions are holomorphic there, the target is smooth by \(dQ\ne0\), and the derivative matrix in those coordinates is \(2I_7\). This step uses the regularity of \(F\) alone.""")
level('Connectedness and conclusion')
tested('44 64',r"""Write \(x=u+iv\) with real eight-vectors \(u,v\). The norm equation gives \(|u|^2=1+|v|^2,\ u\cdot v=0\) for the Euclidean length and dot product. The path
\[
 x_t=\sqrt{\frac{1+t^2|v|^2}{1+|v|^2}}\,u+i t v,\qquad 0\le t\le1
\]
joins a point of the real unit sphere to \(x\). Orthogonality keeps the imaginary part of \(Q\) zero. Check 64 compares the coefficients after clearing the real denominator in \(Q(x_t)=1\). The real sphere is path connected by circular arcs, using an intermediate point for antipodes. Thus the whole loop is connected.""")
tested('32 43 57 58 64',r"""Left multiplication by \(w\) is a homeomorphism with inverse left multiplication by \(\bar w\). Therefore \(wU\) is open and has constant image \(f(w)\). Each fiber is open, as is its complement, a union of other fibers. Connectedness leaves just one nonempty fiber. \textbf{Every such map is trivial}, \(f(x)=1_H\) for all \(x\). The topological reasoning completes the proof beyond the coefficient checks.""")
section('Coleman and Mandula')
school()
tested('31 46 57 58 64',r"""A scattering experiment compares particles before and after a collision. A symmetry would have to act on the possible states and preserve the scattering rule. The full loop cannot give such a nontrivial action by ordinary composition. Its quaternion subgroup does act on the loop. These two statements concern maps with different domains.""")
graduate()
paper('Coleman and Mandula, Physical Review 159 (1967)','pages 1251--1253, hypotheses 1--5','10.1103/PhysRev.159.1251',r"""In four spacetime dimensions take a connected group of unitary operators commuting with the scattering operator \(S\), the map from incoming to outgoing states. They preserve one-particle states and act by tensor products on several particles. Require a subgroup locally isomorphic to the Poincaré group, positive-energy one-particle representations, finitely many particle types below each mass bound, analytic elastic amplitudes near the physical region away from thresholds as functions of squared center-of-mass energy and invariant momentum transfer, scattering of each pair except at isolated energies, and infinitesimal generators with distribution kernels in momentum space. Near the identity each group element must belong to a one-parameter subgroup with generator matrix elements continuous on test states. The group is locally a direct product of spacetime and internal symmetries. This is a local statement about the Lie algebra. The global topology may identify central elements.""")
level('Three ways to propose an action')
tested('4 31 57 58 64',r"""\textbf{Direct action.} For a space of states \(\mathscr H\), a law \(U(xy)=U(x)U(y)\) with unitary operators would give a map to a group. The preceding proof makes \(U\) trivial. Even a law up to scalar phases gives a multiplicative map to the projective unitary group, the quotient by those phases. It acts trivially on rays. Likewise, a multiplicative group image of the loop modulo signs would pull back to a trivial map on the full loop.""")
tested('4 32 46',r"""\textbf{Translations.} Write \(L_x(z)=xz\). Then \(L_{u_1}L_{u_2}(u_4)=-u_7\) but \(L_{u_1u_2}(u_4)=u_7\). The group generated by translations consists of permutations under composition. Its multiplication differs from that of the loop.""")
tested('7 45 46 48',r"""\textbf{Automorphisms.} The map \(g\mapsto\alpha_g\) goes from a group into transformations of the loop. The same subgroup acts on event matrices by a separate action that covers the proper orthochronous Lorentz group. A Poincaré action would also require translations of spacetime. Left multiplication on the loop has a different definition.""")
application('4 57 58 64 68 69 70 71 72 73 74',r"""\textbf{Verdict.} The loop itself fails the group hypothesis. Its multiplication group is an ordinary connected group. Under the stated hypotheses every continuous homomorphism from that full group into a connected Lie group of scattering symmetries is trivial, as proved below. A physical model achieving mixing outside these hypotheses is \textbf{NOT COMPUTED}.""")

section('The group generated by translations')
school()
tested('4 32 43 69',r"""Fix a loop element \(x\). The instructions “multiply on the left by \(x\)” and “multiply on the right by \(x\)” each have an undo operation. Allow any finite sequence of the instructions. Joining sequences gives an associative product of transformations, even though multiplying their labels can depend on parentheses. We will identify every transformation obtainable in this way.""")
graduate()
define(r"""Write \(V=\mathbb O_{\mathbb C}=\mathbb C^8\), \(e=u_0=\mathbf1\) and \(v\cdot w=v^{\mathsf T}w\). On \(\mathcal L=\{v:Q(v)=v\cdot v=1\}\) put \(L_xv=xv,\ R_xv=vx\). Their \textbf{multiplication group} is
\[
 G=\langle L_x,R_x:x\in\mathcal L\rangle\subseteq\operatorname{Sym}(\mathcal L),
\]
where \(\operatorname{Sym}\) denotes bijections under composition, with the rightmost map applied first. We use the topology of the corresponding matrices.""")
consequence('32 43 64',r"""Every generator extends linearly to \(V\) and preserves \(Q\). By polarization its matrix \(A\) satisfies \(A^{\mathsf T}A=I_8\). Its determinant lies in \(\{1,-1\}\) and varies continuously with \(x\). The path to the real sphere and then to \(e\) gives determinant one. The eight basis vectors belong to the loop, so restrictions determine the matrices uniquely. Hence \(G\) embeds in \(\mathrm{SO}(8,\mathbb C)\). The matrix \(-I_8=L_{-e}\) acts nontrivially.""")
level('Every even product of reflections occurs')
tested('69',r"""For \(Q(v)=1\), the reflection \(S_v=I_8-2vv^{\mathsf T}\) fixes \(v^\perp\) and negates \(v\). The following quadratic identity holds even for unrestricted \(v\) when \(L_v,R_v\) denote ambient linear maps.
\[
 L_v R_v=(Q(v)I_8-2vv^{\mathsf T})S_e .
\]
Check 69 compares all square and mixed coefficients. Thus for norm-one \(v,w\), \(S_v S_w=(L_vR_v)(L_wR_w)^{-1}\).""")
consequence('43 69',r"""To reduce an isometry, let \(a\) be a coordinate vector and \(b\) its image. If \(Q(b-a)\ne0\), reflection normal to \(b-a\) sends \(b\) to \(a\). Otherwise \(Q(b+a)=4\), and reflection normal to \(b+a\) sends \(b\) to \(-a\). Follow it by \(S_a\). Normalize each nonisotropic normal by a complex square root of its norm. Repeat in the orthogonal complement of the fixed coordinates. This expresses every isometry as reflections. Determinant one requires an even number. Pairing them proves
\[
                    \boxed{G=\mathrm{SO}(8,\mathbb C)} .
\]
This is equality for finite products, without taking a closure. Paths for the factors also make \(G\) connected.""")

section('What either side generates')
school()
tested('68',r"""Surprisingly, allowing only left multiplications already gives every transformation in the group. The same holds for right multiplications alone. Each family initially gives seven independent directions. Performing one motion, then a second, then undoing the first changes the direction of the second motion. This gives 21 additional directions.""")
graduate()
tested('43 68',r"""Use one family throughout, either \(A_j=L_{u_j}\) or \(A_j=R_{u_j}\), \(1\le j\le7\). The matrices satisfy \(A_j^{\mathsf T}=-A_j,\ A_j^2=-I_8\) and \(A_jA_k=-A_kA_j\) for \(j\ne k\). For complex \(t\),
\[
 \exp(tA_j)=\cos(t)I_8+\sin(t)A_j
\]
is the corresponding translation by \(\cos(t)e+\sin(t)u_j\). For \(j<k\), conjugating \(A_k\) by \(\exp(\pi A_j/4)\) gives
\[
 (I_8+A_j)A_k(I_8-A_j)/2=A_jA_k.
\]
Conjugation of the entire exponential therefore gives the one-parameter family generated by \(A_jA_k\).""")
consequence('68 69',r"""For the seven \(A_j\) and 21 products \(A_jA_k\) let \(B_1,\ldots,B_{28}\) be their ordered list. Check 68 gives \(\operatorname{tr}(B_r^{\mathsf T}B_s)=8\delta_{rs}\) in both constructions. They form a complex basis of the skew matrices, the tangent space obtained by differentiating \(A^{\mathsf T}A=I_8\). Conversely, exponentials of skew matrices are orthogonal of determinant one. Near \(I_8\) the matrix logarithm is skew since \(\log A^{\mathsf T}=\log A^{-1}=-\log A\). These are local coordinates.""")
consequence('64 68 69',r"""The derivative at zero of \(\prod_{r=1}^{28}\exp(t_r B_r)\), taken in increasing order, has these basis columns. The inverse function theorem puts a neighborhood of \(I_8\) in the subgroup generated by the chosen side. It is open, and all its cosets are open. Connectedness gives the full group. The dimension is 28 over \(\mathbb C\), or 56 over \(\mathbb R\).""")
level('Relation to the literature')
source('Nagy and Vojtěchovský, Octonions, simple Moufang loops and triality, arXiv:math/0701707','preprint pages 11 and 15, Theorem 4.6 and Corollary 4.7',r"""Nagy and Vojtěchovský, \href{https://arxiv.org/abs/math/0701707}{arXiv:math/0701707}, pages 11 and 15, Theorem 4.6 and Corollary 4.7, distinguish the multiplication group for the norm-one loop over a split octonion algebra from that of its quotient by central signs. Here the direct matrix proof fixes the complex field, the product convention and the retained signs. No quotient by the center is taken.""")

section('Which Lorentz action is meant?')
school()
tested('7 46 61 72',r"""One four-vector represents a clock at rest for one unit of time. Rotating the spatial axes leaves this vector alone. A boost, which changes the observer's velocity, changes the vector. A candidate for the generator of time translations must transform in the same way. The particular spin action on octonions fails this test even when we search all 56 real directions of the multiplication group.""")
graduate()
define(r"""Write \(\mathfrak g=\mathfrak{so}(8,\mathbb C)\) for the skew complex matrices, now regarded as a real Lie algebra, with bracket \([X,Y]=XY-YX\). Conjugation acts by \(\operatorname{Ad}_A X=AXA^{-1}\). The real event space \(W\) consists of Hermitian two by two matrices with basis \(I_2,\sigma_1,\sigma_2,\sigma_3\). Spacetime translations add elements of \(W\) to events. Their Lie algebra is abelian and transforms as \(W\) under Lorentz transformations.""")
consequence('45 46 48 69',r"""The project uses \(\alpha_g(a,b)=(ga\bar g,b\bar g)\) for complex quaternions of norm one, with \(M(g)\in\mathrm{SL}(2,\mathbb C)\). These orthogonal maps have determinant one by connectedness of the spin group. Hence \(\alpha_g\in G\). The corresponding event action is \(X\mapsto M(g)XM(g)^\dagger\). Its use of a conjugate transpose is crucial.""")
tested('45 46 72',r"""At the identity take \(u_j/2\) for a rotation and \(iu_j/2\) for its boost. Since \(M(u_j)=-i\sigma_j\), the event derivatives are
\[
 \mathcal J_j X=-i[\sigma_j,X]/2,\qquad
 \mathcal K_j X=(\sigma_j X+X\sigma_j)/2 .
\]
Thus \(\mathcal J_j I_2=0,\ \mathcal K_j I_2=\sigma_j,\ \mathcal K_j\sigma_j=I_2\). On octonions the rotation derivative is
\[
 J_j(a,b)=\tfrac12(u_ja-au_j,-bu_j).
\]
Here the bar is complex linear, so the boost derivative is \(K_j=iJ_j\).""")
level('An obstruction in the full Lie algebra')
consequence('61 72',r"""Suppose a real-linear map \(P:W\to\mathfrak g\) intertwines these actions. Put \(T=P(I_2)\). Equivariance gives \([J_j,T]=0\) and consequently
\[
 P(\sigma_j)=[K_j,T]=i[J_j,T]=0,\qquad
 T=P(\mathcal K_j\sigma_j)=[K_j,P(\sigma_j)]=0.
\]
Thus \(P=0\). No spacetime translation subalgebra can extend this particular \(\alpha\) to a Poincaré subalgebra with that Lorentz part. Check 61 concerned the tangent space of the loop. Check 72 concerns the larger space of matrices.""")

section('A Poincaré subgroup does exist')
school()
tested('73',r"""Ordinary translations add a fixed vector. Linear maps always send zero to zero. How can an orthogonal matrix represent a translation? Give a point extra coordinates, including one fixed at one. A matrix can add any multiple of that coordinate. A second extra coordinate keeps the quadratic form unchanged.""")
graduate()
define(r"""Use the real coordinates \(w=(t,x,y,z)^{\mathsf T}\) of \(W\), set \(\eta=\operatorname{diag}(1,-1,-1,-1)\), and take real columns \(v\in W\). In coordinates \((r,w,s)\) use the six-dimensional form \(2rs+w^{\mathsf T}\eta w\). Add two unchanged coordinates with positive squares. This form is equivalent over \(\mathbb C\) to \(Q\). Explicitly use the ordered basis
\[
 (u_0+iu_1)/\sqrt2,\quad u_2,\quad iu_3,\quad iu_4,\quad iu_5,\quad
 (u_0-iu_1)/\sqrt2,\quad u_6,\quad u_7.
\]
The first and sixth vectors are null and have mutual product one under the bilinear form.""")
tested('73',r"""On the six displayed coordinates set
\[
 N(v)=\begin{pmatrix}0&-v^{\mathsf T}\eta&0\\0&0&v\\0&0&0\end{pmatrix},
 \qquad
 D(v)=\exp N(v)=
 \begin{pmatrix}
 1&-v^{\mathsf T}\eta&-v^{\mathsf T}\eta v/2\\
 0&I_4&v\\0&0&1
 \end{pmatrix}.
\]
Each \(N(v)\) is skew for the six-dimensional form. Only the upper right entry of \(N(v)N(w)\) can be nonzero, and it is \(-v^{\mathsf T}\eta w\). Thus the generators commute, triple products vanish and \(D(v)D(w)=D(v+w)\). These matrices preserve the form and have determinant one.""")
consequence('7 73',r"""For \(\Lambda\) a proper orthochronous Lorentz matrix, put \(B(\Lambda)=\operatorname{diag}(1,\Lambda,1)\) on this block. Since \(\Lambda^{\mathsf T}\eta\Lambda=\eta\),
\[
 B(\Lambda)D(v)B(\Lambda)^{-1}=D(\Lambda v).
\]
Thus \((v,\Lambda)\mapsto D(v)B(\Lambda)\), extended by \(I_2\), embeds the connected Poincaré group \(W\rtimes\mathrm{SO}_0(1,3)\) in \(G\). Indeed multiplication sends two pairs to \((v+\Lambda w,\Lambda\Lambda')\), and one recovers \(v,\Lambda\) from the last column of the six-dimensional block and its middle block.""")
level('Where addition is visible')
consequence('72 73',r"""Represent an event \(w\) by \((-w^{\mathsf T}\eta w/2,w,1)\) with the last two extra coordinates zero. Its image represents \(\Lambda w+v\). These representatives lie on the null cone, outside \(Q=1\). This realizes spacetime translations using the ambient matrices. It uses a different Lorentz action from \(\alpha\).""")

section('Why positive energy blocks an extension')
school()
tested('73 74',r"""Inside the full group there is a transformation that changes a forward time translation into the corresponding backward one. If this transformation acts unitarily on states, it pairs the energy operator with its negative. A nonnegative energy operator whose negative is also nonnegative must be zero.""")
figure('energy-reflection','73 74',r"""\textbf{Figure 5. Checks 73 and 74.} The group operation reflects the energy spectrum in zero. Only zero lies in both allowed half-lines. This is a conditional argument about spectra, with no measured energy scale.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,every node/.style={font=\small\sffamily,text=ink}]
\fill[mist,rounded corners=3pt] (0,.42) rectangle (6.2,1.20);
\fill[sand,rounded corners=3pt] (-6.2,-1.20) rectangle (0,-.42);
\draw[slate,thin,{Stealth}-{Stealth}] (-6.45,0)--(6.45,0) node[right] {$E$};
\draw[sea,line width=1.5pt,-{Stealth}] (0,.42)--(6.2,.42);
\draw[rust,line width=1.5pt,-{Stealth}] (0,-.42)--(-6.2,-.42);
\draw[slate,dashed] (0,1.22)--(0,-1.22);
\fill[ink] (0,0) circle (2pt);
\node[anchor=south east] at (-.04,0) {$0$};
\node[text=sea] at (3.1,.84) {Nonnegative energy\quad $E\geq0$};
\node[text=rust] at (-3.1,-.84) {Reflected spectrum\quad $E\leq0$};
\node[text=slate] at (-3.1,.77) {Unitary conjugation};
\node[text=slate] at (3.1,-.77) {Common value\quad $E=0$};
\end{tikzpicture}""")
graduate()
assume(r"""Take \emph{any} embedding of the real Poincaré Lie algebra in \(\mathfrak g\). Write \(T\) for its time translation, \(P_1\) for one spatial translation, and \(K\) for a boost normalized so that \([K,T]=P_1,\ [K,P_1]=T\). Assume a strongly continuous ordinary unitary representation \(U\) of all of \(G\), with \(U(\exp(tT))=e^{itH}\) and self-adjoint \(H\ge0\). This last condition is the positive-energy assumption. The generator \(T\) is a matrix in the symmetry algebra. The energy \(H\) acts on the Hilbert space.""")
consequence('72 73 74',r"""Put \(\operatorname{ad}_K Z=[K,Z]\). Then \((\operatorname{ad}_K)^2T=T\). Although the embedding need only be real, \(iK\) belongs to \(\mathfrak g\) and its bracket is \(i\operatorname{ad}_K\). Thus \(C=\exp(\pi i K)\in G\) satisfies
\[
 CTC^{-1}=\exp(i\pi\operatorname{ad}_K)T
 =\cos(\pi)T+i\sin(\pi)P_1=-T.
\]
The first equality follows by differentiating conjugation along the exponential. Check 74 verifies the two-generator calculation and all three boost choices in the explicit embedding. No complex continuation of \(U\) is required.""")
consequence('70 74',r"""Conjugating the unitary time evolution gives \(U(C)e^{itH}U(C)^{-1}=e^{-itH}\). Equality of the strong derivatives at zero, including their domains, gives \(U(C)HU(C)^{-1}=-H\). Positivity on both sides forces \(H=0\). All time translations act trivially. The next argument shows why a nonzero Lie algebra direction in this kernel forces triviality of the whole representation. The sign change is implemented here by a unitary group element. Antiunitary time reversal would require a different argument.""")

section('The obstruction inside a larger group')
school()
tested('68 70 71',r"""Could spacetime translations be supplied separately while the new group acts on particle types? The multiplication group has 56 independent real directions. Its brackets link them so tightly that losing even one direction in a representation forces the loss of them all. We use this fact twice.""")
graduate()
define(r"""An ideal is a real vector subspace stable under brackets with every element of the Lie algebra. A nonabelian Lie algebra with no proper nonzero ideal is simple. Put \(F_{ab}=E_{ab}-E_{ba}\) for the eight coordinate axes numbered from zero, with \(E_{ab}\) the matrix unit in row \(a\), column \(b\).""")
consequence('68 70',r"""\textbf{Real simplicity.} A real ideal is invariant under exponentials of brackets, hence under conjugation by any even diagonal sign change \(D_s=\operatorname{diag}(s_0,\ldots,s_7)\), since a pair of flips is a rotation by \(\pi\). A coefficient \(z_{ab}\) of \(F_{ab}\) acquires the sign \(s_as_b\). For an ideal element \(Z=\sum_{a<b}z_{ab}F_{ab}\), check 70 gives the projection
\[
 \frac1{128}\sum_{\prod_j s_j=1} s_as_b D_s Z D_s^{-1}=z_{ab}F_{ab},
 \qquad s_j\in\{-1,1\}.
\]
For a nonzero coefficient, bracketing with \(F_{bc}\) and \(iF_{bc}\) for distinct indices gives \(z_{ab}F_{ac}\) and \(iz_{ab}F_{ac}\). These span the whole complex line over the reals. The relation \([F_{ab},F_{bc}]=F_{ac}\) then reaches every pair. Thus \(\mathfrak g\) is real simple. If a representation sends every \(\exp(tT)\) to the identity, it also sends \(\exp(tATA^{-1})\) to the same identity for every \(A\in G\). The real span of the conjugates \(ATA^{-1}\) is an ideal by differentiation, hence full for \(T\ne0\). Products of the flows of a basis contain an open neighborhood, so connectedness proves triviality.""")
level('Apply the local product conclusion')
source('Coleman and Mandula, Physical Review 159 (1967), doi:10.1103/PhysRev.159.1251','1252 and 1256',r"""Under all five hypotheses, the symmetry algebra splits into Poincaré and internal parts. The internal generators act within finite particle multiplicities at fixed momentum and spin. Their compact Lie algebra structure is discussed on page 1256.""")
consequence('68 70 71',r"""For a continuous group homomorphism into this connected Lie symmetry group, the differential projects into the Poincaré algebra of dimension ten, with six Lorentz generators and four translations. Its kernel is an ideal. Injectivity is impossible by dimension, so this projection is zero. On the internal part use a positive invariant inner product, for example minus the trace of products on skew-Hermitian matrix blocks. In \(\mathfrak g\) take \(X=iF_{01}\), \(Y=F_{02}-iF_{12}\). Check 71 gives \([X,Y]=Y\ne0\). For images \(A,B\), invariance gives \(\langle B,B\rangle=\langle[A,B],B\rangle=0\). Thus the differential sends \(Y\) to zero, forcing the entire differential to vanish. Connectedness gives triviality. This excludes a nontrivial image even when the physical Poincaré group is external.""",'Coleman and Mandula, Physical Review 159 (1967)','1252 and 1256')

section('Haag, Łopuszański and Sohnius')
school()
tested('59 60 61',r"""A spinor describes how a quantity transforms. Supersymmetry also prescribes how two transformations combine. With the proposed multiplication, exchanging two different candidate odd generators reverses the sign of their commutator. A bracket of two odd generators in a Lie superalgebra must be symmetric. Trying the symmetric product instead produces a scalar on the diagonal.""")
graduate()
paper('Haag, Łopuszański and Sohnius, Nuclear Physics B 88 (1975)','pages 257--260, equations (1.1)--(1.5)','10.1016/0550-3213(75)90279-5',r"""Use their massive scattering setting without long-range forces, vacuum degeneracy or infrared singularities. Assume finitely many particle types at each mass, distributional generators, nontrivial scattering and the regularity of amplitudes used in the massive classification. The generators form a Lie superalgebra. The even part includes the Poincaré generators and scalar internal charges. Odd generators are spinors commuting with translations. Mixed spinor and conjugate spinor anticommutators give translations, with central charges allowed in the other relations. The authors treat a restricted massless case separately in Section 5.""")
tested('59 60',r"""In a Lie superalgebra the bracket of two odd elements is symmetric, all brackets close, and the graded Jacobi identity holds. At the identity try the octonion commutator \([x,y]=xy-yx\). Give \(u_1,u_2,u_3\) even parity and \(u_4,\ldots,u_7\) odd parity. On \(u_1,u_2,u_4\) the three signs in the graded Jacobi identity are the ordinary signs. Each cyclic summand equals \(4u_7\), so
\[
 [[u_1,u_2],u_4]+[[u_2,u_4],u_1]+[[u_4,u_1],u_2]=12u_7.
\]
Moreover \([u_4,u_5]=2u_1=-[u_5,u_4]\). The graded commutator \(xy-(-1)^{mn}yx\), with parities \(m,n\) equal to zero for even and one for odd, leaves this Jacobi test unchanged and gives \(u_j u_k+u_k u_j=-2\delta_{jk}\mathbf1\) for \(4\le j,k\le7\). Here \(\delta_{jk}\) is one for equal indices and zero otherwise. The scalar lies outside the tangent space when \(j=k\). Projecting it away loses the entire odd pair bracket.""")
level('Could the tangent space itself contain translations?')
tested('7 46 47 61',r"""For \(g=-1,u_1,u_2\), let \(D_g=\alpha_g-I_8\) on the ambient algebra. Their matrices are real and
\[
 \sum_g D_g^{\mathsf T}D_g=\operatorname{diag}(0,4,4,8,8,8,8,8).
\]
The quadratic form of this sum on a complex column is the sum of squared Euclidean lengths of its images under \(D_g\), using conjugate transpose on the column. Hence the common fixed space is the scalar line. Its intersection with the tangent space is zero. All three event actions fix the nonzero time vector \(I_2\). An equivariant embedding of the real four-vector representation would have to send it to a nonzero common fixed tangent vector. This proves impossibility for the specified action.""")
application('59 60 61',r"""\textbf{Verdict.} The tested operations fail before one can apply the classification. A different bracket, additional translation generators and a graded symmetry on scattering states are \textbf{NOT COMPUTED}. The name of the loop cannot settle the massless case.""")

section('Weinberg and Witten')
school()
tested('23 37 41 62',r"""A wave can have two independent distortion patterns. A particle carrying charge or energy requires a second calculation. One must measure how a current or a stress tensor connects particle states. The number of classical wave patterns does not specify these measurements.""")
graduate()
paper('Weinberg and Witten, Physics Letters B 96 (1980)','pages 59--60, Theorems 1 and 2','10.1016/0370-2693(80)90212-9',r"""Let \(h\) be helicity, the angular momentum along the momentum direction in units of reduced Planck's constant. In the relativistic massless particle setting, the two results use different operators and apply to elementary and composite particles alike.""")
source('Weinberg and Witten, Limits on massless particles, Theorem 1','59--60',r"""\textbf{Current.} For a conserved Lorentz four-vector current \(J^\mu\), a particle with \(|h|>1/2\) cannot carry a nonzero value of the charge \(\int J^0\,d^3x\).""")
source('Weinberg and Witten, Limits on massless particles, Theorem 2','60',r"""\textbf{Energy and momentum.} For a conserved Lorentz tensor \(T^{\mu\nu}\) with \(\int T^{0\nu}\,d^3x\) equal to four-momentum, a massless particle with \(|h|>1\) is excluded. In each argument the physical matrix elements must transform covariantly. Charge and momentum are defined by the limit from spacelike momentum transfer. A prescribed value only at zero transfer would be insufficient.""")
level('The rotation test')
tested('62',r"""A rotation through angle \(\theta\) acts on a component of weight \(m\) by \(e^{im\theta}\). The vector weights are \(0,0,1,-1\). Rank-two tensor weights add two vector weights. For rank \(r=1,2\), the polynomial
\[
     R_r(w)=\prod_{k=-r}^{r}(w-k)
\]
vanishes on every listed weight \(w\). Check 62 enumerates both lists. It gives \(R_1(2)=6,\ R_2(4)=720\). The product has no root outside \([-r,r]\).""")
source('Weinberg and Witten, rotation and forward matrix elements','60, equations (1)--(7)',r"""For two noncollinear future null momenta the sum is timelike. In its rest frame the spatial momenta are opposite. Equal helicities give opposite rotation phases about their common axis. The matrix element needs weight of magnitude \(2|h|\). If this exceeds \(r\), covariance forces every component to vanish there and in every boosted frame. Taking the forward limit conflicts with a nonzero charge or the particle's four-momentum.""")
tested('20 23 25 33 37 40 41 62',r"""The calculated objects are classical metric perturbations, their linear equations and a quadratic energy in a specified sector. The rotation test explains the selection rule. It supplies neither a particle state nor a quantum stress tensor.""")
application('37 62',r"""\textbf{Verdict.} The charged particle, the massless spin-two particle, the two covariant matrix elements and their forward limits are all \textbf{NOT COMPUTED}. Neither clause has a demonstrated evasion.""")

section('Three results on continuous symmetry')
school()
tested('7 45 47 48',r"""Imagine drawing an arrow at every point of a sheet. Two coordinates tell you where the arrow is drawn. Other numbers tell you how it points. In this problem an event has one time and three space coordinates. The loop has seven complex tangent directions, or fourteen real ones. Counting possible values of a field tells us neither how many space coordinates there are nor whether distant arrows tend to align.""")
source('Super-loop avoids No-Go Theorems in High-Energy Physics','5--6',r"""One heading joins a question about the vacuum of a relativistic theory to two questions about thermal equilibrium. In the thermal problems a temperature and a specific many-particle model are essential.""")
graduate()
paper('S. Coleman (1973), Communications in Mathematical Physics, volume 31','pages 259--264','10.1007/BF01646487',r"""\textbf{Relativistic vacuum.} In a local relativistic quantum field theory in one space and one time dimension under the current and vacuum assumptions of the theorem, the usual Goldstone mechanism for spontaneous breaking of a continuous internal symmetry is excluded. The diagnostic is a nonzero vacuum expectation of the symmetry variation of a local field. A Goldstone boson would be the associated massless excitation.""")
application('7 48',r"""\textbf{Coleman verdict.} The four-coordinate event model fails this dimension requirement. A reduction to two spacetime dimensions with a conserved current and a nonzero vacuum order parameter is \textbf{NOT COMPUTED}. Merely restricting some coordinates would still require specifying the reduced quantum theory.""")
paper('Mermin and Wagner, Physical Review Letters 17 (1966)','page 1133, erratum page 1307','10.1103/PhysRevLett.17.1133',r"""\textbf{Magnetic order.} At positive temperature a one- or two-dimensional isotropic Heisenberg spin system with finite-range exchange has neither ferromagnetic nor antiferromagnetic order of the type tested there. The two order parameters measure uniform or alternating magnetization in the infinite-system limit.""")
application('',r"""\textbf{Mermin and Wagner verdict.} An internal rotation of the loop is insufficient to specify exchange energies. A spin Hamiltonian, equilibrium state and nonzero limiting magnetization of either kind are \textbf{NOT COMPUTED}.""")
paper('Hohenberg, Physical Review 158 (1967)','pages 383--386','10.1103/PhysRev.158.383',r"""\textbf{Fluid order.} In the one- and two-dimensional Bose and Fermi systems treated there at positive temperature, the inequality excludes the specified long-range order. Here one asks whether a correlation of the relevant field or pair field can retain a nonzero ordered part at arbitrarily large separation.""")
application('',r"""\textbf{Hohenberg verdict.} A multiplication rule for field values supplies no equilibrium correlation function. A thermal state, a density and the required long-distance limit are \textbf{NOT COMPUTED}. None of these three questions is answered by counting internal components.""")

section('Fields, time evolution and localization')
school()
tested('7 32 45 63',r"""A reversible operation on a table, a rule for evolving a quantum state in time and a test for detecting a particle in a region serve different purposes. In particular, the equation \(wx=y\) solves for a factor. Its solution has no time or detector argument. It cannot by itself predict where a particle is observed.""")
graduate()
paper('Haag, scalar-field version stated by Klaczyński','page 49, Theorem 11.7','arXiv:1602.00662',r"""\textbf{Equivalent fields.} Take two Hermitian scalar fields of the same mass in the Wightman setting, with a positive Hilbert space, covariant local fields, positive energy and vacuum. Suppose their restrictions to one time exist, act irreducibly and are related by a unitary operator for every spatial test function. With one field free, the other must be free as well. Irreducibility means there is no proper nonzero closed invariant subspace.""")
application('46',r"""\textbf{Haag verdict.} An automorphism of an algebra of coefficients does not specify a unitary equivalence of fields on two Hilbert spaces. The proposed interacting field, both representations and the equal-time equivalence are \textbf{NOT COMPUTED}.""")
paper('Hegerfeldt, positive-operator version','pages 2--3, equations (1)--(4)','arXiv:quant-ph/9806036',r"""\textbf{Time dependence.} Take a self-adjoint Hamiltonian \(H\) bounded below, a state \(\psi_t=e^{-itH}\psi_0\) and a bounded positive observable \(A\), in units with reduced Planck's constant one. Then \(\langle\psi_t,A\psi_t\rangle\) is identically zero or positive on a dense open set of full measure. This follows from analytic continuation using the lower energy bound.""")
application('',r"""\textbf{Hegerfeldt verdict.} An observable for detection outside a region would test whether an interval of zero probability precedes a later positive value. Such an evolution and probability are \textbf{NOT COMPUTED}. A claim about sending messages would additionally require a controlled intervention.""")
paper('Malament, formulation by Halvorson and Clifton','pages 3--5, Theorem (Malament)','arXiv:quant-ph/0103041',r"""\textbf{Sharp localization.} In Minkowski spacetime assign projections to bounded spatial regions. Require orthogonality for disjoint equal-time regions, covariance under continuous unitary translations, lower energy bounds along future timelike directions and local commutativity for spacelike separation. Then every such bounded-region projection is zero.""")
application('32',r"""\textbf{Malament verdict.} Loop translations act on elements of the loop. A translation representation on quantum states and a nonzero family of localization projections meeting these requirements are \textbf{NOT COMPUTED}. This theorem concerns a particular sharp localization rule. It does not decide every detector model.""")

section('Lattice fermions and string states')
school()
tested('45 46 67',r"""A spinor has a rule for how its components change with a frame at a point. A lattice model also needs a rule for how disturbances travel between sites. In the example below that rule produces four crossings of each handedness.""")
tested('65',r"""A different question concerns length. Multiplying a complex amplitude by \(i\) rotates its point in the complex plane by a quarter turn. The \textbf{squared modulus} stays the same. For \(a=3+4i\) one has \(|a|^2=|ia|^2=25\), while \(a^2=-7+24i\) and \((ia)^2=7-24i\).""")
graduate()
paper('Nielsen and Ninomiya, Physics Letters B 105 (1981)','pages 219--223, especially Section 3','10.1016/0370-2693(81)91026-1',r"""\textbf{Lattice chirality.} Consider their lattice setting, in particular a periodic translation-invariant local Hermitian system with finitely many components per cell and isolated Weyl crossings, keeping the specified exact charge sector. A Weyl crossing is an isolated linear meeting of energy bands. Its chirality is the sign of the orientation of the linearized momentum map. The total signed count is zero under the pairing hypotheses.""")
assume(r"""For a proof in a special case with lattice spacing set to one, take a smooth periodic two-band Hamiltonian \(H(k)=\sum_{j=1}^3 d_j(k)\sigma_j\) with real \(d_j\) and only simple zeros of \(d=(d_1,d_2,d_3)\) on the momentum torus. A simple zero has invertible derivative.""")
body.append(('Deduction',r"""Excise a small ball around each zero. Normalize the coefficient vector to a map into the unit sphere on the remainder. The pullback of the sphere area form is closed. Stokes' theorem makes the total boundary integral zero. Each small sphere contributes its orientation sign times the sphere area, with a common boundary orientation convention. This proves cancellation for this Hamiltonian class. The argument uses the local degree and Stokes' theorem as in Mathai and Thiang, \href{https://arxiv.org/abs/1611.08961}{arXiv:1611.08961}, pages 9--10.""",
    dict(citation('Mathai and Thiang, Differential topology of semimetals, arXiv:1611.08961','9--10, equation (2.3) and the Stokes argument'),kind='analytic deduction')))
tested('67',r"""Take \(d_j(k)=\sin k_j\), with \(k_j\) modulo \(2\pi\). Each zero has \(k_j=0\) or \(\pi\). The Jacobian is diagonal with entries \(\cos k_j\). All eight determinants are nonzero. Changing the first coordinate by \(\pi\) pairs opposite signs, so four are positive and four negative. The sum is zero. This example illustrates pairing independently of the loop.""")
application('67',r"""\textbf{Nielsen and Ninomiya verdict.} For a model derived from the loop, the Hamiltonian, its exact charge sectors and a nonzero net chirality in one such sector are \textbf{NOT COMPUTED}. Continuum spinor components alone do not count crossings.""")
paper('Goddard and Thorn, Physics Letters B 40 (1972)','pages 235--238, abstract on page 235','10.1016/0370-2693(72)90420-0',r"""\textbf{Absence of negative norms.} This is a positivity result for constrained states in specific dual resonance models. Their counting yields absence of negative-norm physical states in the Veneziano case for spacetime dimension at most 26 and the Neveu--Schwarz case at most 10 under the respective model assumptions. Those bounds alone do not determine every condition for a consistent string theory.""")
tested('43 65',r"""With \(a^*\) denoting ordinary complex conjugation, \(|a|^2=a^*a\) gives \(|za|^2=|z|^2|a|^2\). Every phase \(z\) with \(|z|=1\) preserves this quantity. In contrast, \((ia)^2=-a^2\) term by term gives \(Q(ix)=-Q(x)\). For \(x=\mathbf1\) the two values are \(-1\) and \(1\). Thus \(Q\) cannot be a Hermitian squared norm.""")
application('65',r"""\textbf{Goddard and Thorn verdict.} The norm constraint on the loop alone does not specify the physical-state constraints on string oscillators. A string state space derived from the loop alone, its constraints, the quotient by null states and a test of positivity there are \textbf{NOT COMPUTED}.""")

section('Maldacena and Núñez')
school()
tested('7 17 34 47 55',r"""A field can have several components at one event. Extra dimensions in a theory of gravity mean extra places at which fields can be evaluated. Adding components to a field does not add places. The calculation in this proposal uses a four-dimensional metric. To derive it from a higher-dimensional geometry would require another construction.""")
graduate()
paper('Maldacena and Núñez, Section 6','printed pages 22--25, equations (33)--(39)','arXiv:hep-th/0007018',r"""Consider the smooth compact case of their result. Start with higher-dimensional Einstein gravity without higher-curvature corrections, nonpositive scalar potential and massless fields with positive kinetic terms and field strengths of degree \(1\le n<D\), where \(D\) is the total dimension. Require finite lower-dimensional Newton constant. Take a positive smooth warp factor and a compact internal Riemannian manifold without boundary. Require the matter fields to respect the external spacetime symmetries. This comparison uses the smooth compact case only.""")
source('Maldacena and Núñez, arXiv:hep-th/0007018, Section 6.2','24--25, equations (38)--(39)',r"""Write \(D>2\) for total dimension, \(2\le d<D\) for external dimension, and \(\Omega\) for the factor multiplying lengths in the conformally rescaled product metric. Put \(F=\Omega^{D-2}\). For Minkowski or de Sitter external geometry, the traced Einstein equation and matter signs give \(F\widehat\Delta F\ge0\). The hat denotes the internal metric, with Laplacian equal to divergence of gradient. Positive external de Sitter curvature makes equality impossible.""")
source('Maldacena and Núñez, arXiv:hep-th/0007018, integrated inequality','24--25, equation (38) and subsequent compact case',r"""With internal volume element \(dV\), integration by parts gives
\[
 0\le\int F\widehat\Delta F\,dV
     =-\int|\widehat\nabla F|^2\,dV\le0.
\]
There is no boundary term. Smoothness gives a constant warp factor on each connected component. This excludes de Sitter in this class and leaves only constant warping for Minkowski space. The sign argument is specific to the external curvature and the source assumptions.""")
level('What the reduced equation can decide')
tested('17 34 36 55',r"""The reduced field equation relates four-dimensional curvature to a four-dimensional volume coefficient. Varying that coefficient changes the reduced equation. This calculation gives no integral of an internal warp factor. The indices of a coframe or an algebra do not supply integration coordinates.""")
application('17 55',r"""\textbf{Verdict.} A higher-dimensional solution, its matter signs, its internal geometry and its effective Newton constant are \textbf{NOT COMPUTED}. A de Sitter interpretation of a four-dimensional solution alone would leave the required higher-dimensional construction unverified.""")
tested('63',r"""For all twelve comparisons the same logical distinction applies. An algebraic obstruction can decide a proposed identification. A missing physical witness cannot establish an evasion. The cited theorems remain conditional premises in this analysis.""")

# Each summary entry inherits the exact published reference and page locator
# from its own theorem statement. Do not call a cited premise a computed result.
section('What would count as an exception?')
school()
tested('57 58 59 60 61 63 64',r"""There are two questions. Does a proposed rule satisfy a theorem's assumptions? Can it actually do what the theorem would forbid under those assumptions? Here the direct group action and the proposed brackets fail explicit mathematical tests. Neither failure gives an example of the desired particle physics.""")
assume(r"""\textbf{Result for the Lorentz super-loop.} Across the twelve comparisons below, a physical example realizing the proposed exception is \textbf{NOT COMPUTED}. Every case needs its own physical assumptions. A claim about a charged particle, for example, requires evidence of its charge.""")
graduate()
level('Evidence needed to change the conclusion')
catalog=[
    ('Coleman and Mandula','Mixed spacetime and internal scattering symmetries'),
    ('Haag, Łopuszański and Sohnius','A graded scattering symmetry outside the classified family'),
    ('Weinberg and Witten',r'Nonzero charge for \(\lvert h\rvert>1/2\) or four-momentum for \(\lvert h\rvert>1\) in a massless state'),
    ('S. Coleman (1973)','A broken continuous symmetry in the specified two-dimensional vacuum'),
    ('Mermin and Wagner','Thermal magnetic order in the specified spin model'),
    ('Hohenberg','The long-distance order parameter in the fluid'),
    ('Haag','A free and an interacting field related at one time by the required unitary map'),
    ('Hegerfeldt','A probability zero on an interval and positive later'),
    ('Malament','Nonzero sharp localization projections'),
    ('Nielsen and Ninomiya','Net chirality in a specified exact charge sector'),
    ('Goddard and Thorn','A negative-norm physical state after the constraints'),
    ('Maldacena and Núñez','A compactification to de Sitter space or a nonconstant warp factor for Minkowski space')]
applications=[item[2] for item in body if item[0].startswith('Application')]
assert len(applications)==len(catalog)==12
rows=[('Case','Theorem and question to test','Related checks')]
for i,((author,question),record) in enumerate(zip(catalog,applications),1):
    assert record['reference'].startswith(author+',')
    ids=', '.join(map(str,record['related_checks']))
    rows.append((str(i),r'\textbf{'+author+'}'+r'\newline '+question,ids or 'None'))
table(rows,[dict(record,kind='question') for record in applications])
tested('63',r"""The last column identifies related calculations. “None” means that no such calculation accompanies the cited result. A result satisfying all the hypotheses while violating the conclusion would challenge a theorem. A physical realization outside the hypotheses would establish what a different model can achieve. For the positivity result of Goddard and Thorn, finding a negative norm inside the stated class would challenge positivity itself.""")
assume(r"""For any proposed extension, specify the states, their transformations, the observable and the physical regime. Identify exactly which hypothesis changes. Derive the observable in that model before claiming a physical evasion.""")

# A new construction. Keep this scope distinct from the original manuscript.
# The symbols here name objects on a manifold, not elements of the loop.
section('Loom spacetime')
school()
tested('75 76 79',r"""Imagine a square map with opposite edges joined. Attach a small clock face to each point of the map. Its hand marks a third spatial coordinate, not the time. Carry the hand around a square of side one half using the transport rule below. It ends up pointing in the opposite direction. Repeating the trip brings it back. The amount of turning comes from the difference between two ways of multiplying three octonions.""")
define(r"""Call the construction \textbf{Loom spacetime}. The name refers to the way the circles fit together. Use units in which the base coordinates and the circle fiber have unit periods and the local speed of light is one. Time \(t\) runs along the entire real line. The four coordinates on the covering space are \(t,x,y,z\).""")
graduate()
define(r"""Take the real octonions in the basis \(u_0,\ldots,u_7\) with Euclidean coefficient pairing \(\langle\, ,\,\rangle\). Use the additive associator \([a,b,c]=(ab)c-a(bc)\). Rotate the third input and select two real coefficients,
\[
 A(t)=[u_1,u_2,u_4\cos t+u_5\sin t],\qquad
 n=\langle A(0),u_7\rangle,\qquad f(t)=-\tfrac14\langle A(t),u_6\rangle .
\]
The ordered units, rotation, scale and extraction rule are choices. They are part of the model. There is no asserted invariance under arbitrary changes of octonion basis with the marked units held fixed.""")
tested('4 75',r"""For inputs \(u_4,u_5\) the two differences are \(2u_7,-2u_6\), respectively. Trilinearity gives
\[
 A(t)=2u_7\cos t-2u_6\sin t,\qquad n=2,\qquad f(t)=\tfrac12\sin t .
\]""")
define(r"""Let \(\Gamma_n\) consist of the following transformations, with \(p,q,r\) integers,
\[
 D(p,q,r)(x,y,z)=(x+p,y+q,z+r+npy).
\]
Set \(\Sigma_n=\Gamma_n\backslash\mathbb R^3\). Define the manifold, connection form and metric by
\[
 \boxed{\mathcal M_{\rm L}=\mathbb R\times\Sigma_2},\qquad
 \theta=dz-nx\,dy+f(t)\,dx,\qquad
 \boxed{g_{\mathrm{Loom}}=dt^2-dx^2-dy^2-\theta^2}.
\]
Squares of one-forms denote tensor squares. Use time first and signature \(+---\) throughout this construction. No field equation for the metric is assumed.""")
level('Control experiment')
consequence('75 76 77 79',r"""Replace the rotating input by \(u_3\) in the same quaternion subalgebra as \(u_1,u_2\). Both projections vanish. The recipe then gives the flat product of time with three circles. Thus the nonzero associator changes both the gluing and local geometry. The resulting spacetime itself is an ordinary smooth manifold.""")

section('A square that moves a point by half a turn')
school()
tested('76 79',r"""On a time slice keep the measured vertical displacement \(\theta\) equal to zero. Moving east by \(dx\) changes \(z\) by \(-f(t)\,dx\). Moving north by \(dy\) changes \(z\) by \(2x\,dy\). The two horizontal legs cancel. Only the northward leg at \(x=1/2\) contributes to the net change.""")
figure('loom-lift','75 76 79',r"""\textbf{Figure 6. Checks 75, 76 and 79.} A counterclockwise path in the base and its effect on the starting circle. The arrow on the circle represents the net shift. The path is spatial, at fixed time.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,font=\small\sffamily,text=ink]
\fill[mist] (0,0) rectangle (2.6,2.6);
\draw[->,slate] (-.3,0)--(3.25,0) node[right] {\(x\)};
\draw[->,slate] (0,-.3)--(0,3.1) node[above] {\(y\)};
\foreach \x/\y/\a/\b in {0/0/2.6/0,2.6/2.6/0/2.6,0/2.6/0/0}
 \draw[->,very thick,sea] (\x,\y)--(\a,\b);
\draw[->,very thick,rust] (2.6,0)--(2.6,2.6) node[midway,right] {\(+1/2\)};
\node at (1.3,1.3) {Area \(1/4\)};
\node[below] at (2.6,0) {\(1/2\)};
\node[left] at (0,2.6) {\(1/2\)};
\fill[ink] (0,0) circle (2pt) node[below left] {\(0\)};
\draw[->,thick,slate] (4.4,1.3)--(7.35,1.3) node[midway,above] {\(\Delta z=n/4\)};
\draw[slate] (9.8,1.3) circle (1.22);
\draw[dashed,slate] (9.8,.08)--(9.8,2.52);
\draw[->,very thick,rust] (9.8,2.52) arc (90:269:1.22);
\fill[sea] (9.8,2.52) circle (2.4pt) node[above] {Start \(z=0\)};
\fill[rust] (9.8,.08) circle (2.4pt) node[below] {Finish \(z=1/2\)};
\end{tikzpicture}""")
graduate()
consequence('76',r"""Composition adds the first two indices and gives \(r+r'+npq'\) for the third. The inverse has indices \((-p,-q,-r+npq)\). Only the identity fixes a point. For a compact set to meet its translate, bounded \(x,y\) first bound \(p,q\), then bounded \(z\) bounds \(r\). Thus the action is free and properly discontinuous. Local coordinate balls with disjoint translates give smooth charts. Reducing \(x,y\) and then \(z\) gives representatives in the unit cube. Its closed image covers the quotient, proving compactness.""")
consequence('76 79',r"""Projection onto \(x,y\) modulo one gives a circle bundle over a two-torus. Vertical shifts commute with the identifications and have period one. In particular \(dz\) acquires \(np\,dy\), canceled by the change of \(-nx\,dy\). Thus \(\theta\) is a global connection with vertical value one. The potential \(-nx\,dy+f\,dx\) is local. At fixed time, around a lifted contractible base loop, the shift modulo one is
\[
 \Delta z=\oint(nx\,dy-f\,dx)=n\iint dx\,dy\pmod 1.
\]""")
consequence('76',r"""The universal cover is contractible. Hence the fundamental group is the deck group. Its commutator \(D(1,0,0)D(0,1,0)D(1,0,0)^{-1}D(0,1,0)^{-1}=D(0,0,2)\) is nonidentity on the cover. This distinguishes the topology from that of the flat control. An integer shift acts trivially on the quotient.""")

section('What a local observer can measure')
school()
tested('76 77',r"""The vertical displacement measured by a ruler along a circle can differ from the change in the coordinate \(z\). With three spatial rulers and a clock the metric at every event has the familiar Lorentz form. Curvature compares nearby events. Its value changes with time even though the spatial gluing stays fixed.""")
figure('loom-curvature','75 77',r"""\textbf{Figure 7. Checks 75 and 77.} Scalar curvature along a stationary clock, in inverse squared length units. The vertical scale shows only the range from \(15/8\) to \(2\). The flat control has curvature zero, outside this range.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,font=\small\sffamily,text=ink]
\fill[mist] (0,0) rectangle (11,2);
\draw[slate,->] (0,-.1)--(0,2.55) node[left] {\(R\)};
\draw[slate,->] (0,0)--(11.75,0) node[right] {\(t\)};
\foreach \y/\v in {0/{15/8},1/{31/16},2/{2}}{
\draw[slate!35] (0,\y)--(11,\y);\node[left] at (0,\y) {\(\v\)};}
\draw[very thick,sea,domain=0:360,samples=121] plot ({11*\x/360},{2*sin(\x)^2});
\foreach \x/\y/\lab in {0/0/0,2.75/2/{\pi/2},5.5/0/{\pi},8.25/2/{3\pi/2},11/0/{2\pi}}{
\draw[dashed,slate!60] (\x,0)--(\x,\y);\fill[rust] (\x,\y) circle (2pt);
\node[below] at (\x,-.06) {\(\lab\)};}
\end{tikzpicture}""")
graduate()
tested('76 77',r"""For \(g_{\mathrm{Loom}}=dt^2-dx^2-dy^2-\theta^2\) the coframe \((dt,dx,dy,\theta)\) is triangular with determinant one, so \(\det g_{\mathrm{Loom}}=-1\). The dual frame is
\[
 E_0=\partial_t,\quad E_1=\partial_x-f\partial_z,\quad
 E_2=\partial_y+nx\partial_z,\quad E_3=\partial_z .
\]
It is globally orthonormal with one time and three space directions. Its only independent nonzero brackets are \([E_0,E_1]=-f'E_3\) and \([E_1,E_2]=nE_3\).""")
consequence('77',r"""For the Levi-Civita connection let \(C_{abc}=g_{\mathrm{Loom}}([E_a,E_b],E_c)\). Use
\(2g_{\mathrm{Loom}}(\nabla_a E_b,E_c)=C_{abc}-C_{bca}+C_{cab}\).
Writing \(\Gamma_a\) for the matrix of \(\nabla_a\) on frame vectors gives curvature \(E_a\Gamma_b-E_b\Gamma_a+[\Gamma_a,\Gamma_b]-C_{ab}{}^c\Gamma_c\), raising with \(\eta=\operatorname{diag}(1,-1,-1,-1)\). Contract the output with the first curvature argument for Ricci, then trace with \(\eta\). The result is
\[
 R=\tfrac12(n^2-f'^2)=2-\tfrac18\cos^2 t .
\]
The frame calculation is quadratic in \(n,f'\) and linear in \(f''\). Three values per variable determine these polynomials. A second derivation differentiates the full coordinate metric.""")
consequence('76 77',r"""Isometries preserve \(R\), so their action cannot be transitive. In fact a Killing field \(V\) satisfies \(V^t R'(t)=0\). The derivative is nonzero on a dense set, hence \(V^t=0\) everywhere by continuity. There is no timelike Killing field. A Lorentzian tangent metric does not supply global Poincaré symmetry.""")

section('Can a clock or light ray run off the edge?')
school()
consequence('76 78',r"""A clock at fixed spatial coordinates reads \(t\). For a light ray or a slower traveler, elapsed time bounds the distance measured by the three spatial rulers. Even if the traveler crosses an edge of the square map, the next map continues the journey. A second calculation checks that free trajectories cannot end after a finite amount of their natural path parameter.""")
graduate()
level('Every time slice is a Cauchy surface')
consequence('76 78',r"""Orient time by \(E_0\). A nonzero future causal tangent has \(dt>0\) and, with \(t\) as parameter, spatial speed at most one in the positive metric \(h_t=dx^2+dy^2+\theta|_{dt=0}^2\) on \(\Sigma_2\). On a closed finite time slab these metrics are uniformly comparable to \(h_0\), by continuity and compactness. A future causal curve with a finite upper limit of \(t\) therefore has a spatial limit. It extends from that limit by a vertical-in-time timelike curve. The past argument is identical. Every inextendible causal curve meets each slice exactly once. The slices are Cauchy surfaces, so the spacetime is globally hyperbolic.""")
level('All geodesics extend in both directions')
tested('76 78',r"""Lift to the cover. Write a dot for differentiation in an affine parameter \(s\), and a prime for differentiation in \(t\). The Lagrangian is \(\mathscr L=(\dot t^2-\dot x^2-\dot y^2-b^2)/2\), where
\[
 b=\dot z-nx\dot y+f(t)\dot x .
\]
The cyclic coordinate \(z\) conserves \(-b\). The three remaining Euler equations are
\[
 \frac{d}{ds}\begin{pmatrix}\dot t\\\dot x\\\dot y\end{pmatrix}
 =b\begin{pmatrix}0&-f'&0\\-f'&0&-n\\0&n&0\end{pmatrix}
 \begin{pmatrix}\dot t\\\dot x\\\dot y\end{pmatrix}.
\]
The matrix is skew relative to \(\operatorname{diag}(1,-1,-1)\), preserving \(\dot t^2-\dot x^2-\dot y^2\). At rest in space all four accelerations vanish.""")
consequence('75 78',r"""Let \(v=(\dot t,\dot x,\dot y)\). The Euclidean operator norm of the coefficient matrix including \(b\) is at most \(K=|b|(|n|+1/2)\), since \(|f'|\le1/2\). Integrating the norm inequality gives \(\|v(s)\|\le\|v(0)\|\exp(K|s|)\). Coordinates and velocities therefore stay bounded on any finite parameter interval, including \(\dot z=b+nx\dot y-f\dot x\). A smooth ordinary differential equation extends past such a finite endpoint. Projection gives completeness for timelike, null and spacelike geodesics alike.""")
assume(r"""This proof uses exact identities and bounds. A source of this four-dimensional metric satisfying a specified gravitational action and physical energy conditions is \textbf{NOT COMPUTED}.""")

section('A detector that stays dark, then fires')
school()
tested('79 81',r"""Prepare a pulse that occupies one eighth of a circle. Place an equally wide detector a half-turn away, exactly the offset picked out by the square. The pulse moves once around the circle per unit time. It first touches the detector after three eighths of a unit. At half a unit the detector catches the entire pulse. The cost of this exact delay in this time-independent model is an energy spectrum extending arbitrarily far below zero.""")
figure('loom-detector','79 81',r"""\textbf{Figure 8. Checks 79 and 81.} Probability in the half-turn detector for one period. The horizontal segments are exactly zero. This is an ideal transport model, with no measurement noise.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,font=\small\sffamily,text=ink]
\fill[mist] (4.5,0)--(6,2.15)--(7.5,0)--cycle;
\draw[->,slate] (0,0)--(12.55,0) node[right] {\(t\)};
\draw[->,slate] (0,0)--(0,2.6) node[left] {\(P\)};
\draw[dashed,slate] (0,2.15) node[left] {\(1\)}--(6,2.15)--(6,0);
\draw[very thick,sea] (0,0)--(4.5,0)--(6,2.15)--(7.5,0)--(12,0);
\foreach \x/\v in {0/0,4.5/{3/8},6/{1/2},7.5/{5/8},12/1}
 {\node[below] at (\x,0) {\(\v\)};}
\fill[rust] (6,2.15) circle (2.3pt);
\node[sea] at (2.25,.44) {No overlap};
\node[sea] at (9.75,.44) {No overlap};
\end{tikzpicture}""")
graduate()
assume(r"""For cases 8 and 9 take \(\mathcal H=L^2(\Sigma_2,dV)\), with \(dV=dx\,dy\,dz\) in bundle charts. The volume is time independent. Postulate the strongly continuous unitary evolution \(U(s)\psi(x,y,z)=\psi(x,y,z-s)\) and projection \(P_B\psi=\mathbf1_B\psi\) for each measurable spatial set \(B\). This is a preferred evolution in the global time coordinate.""")
consequence('76 81',r"""The shift commutes with the deck group, preserves volume and moves along the null curves tangent to \(E_0+E_3\). Fourier decomposition along the circle gives generator \(H=-i\partial_z\) for \(U(s)=e^{-isH}\), with eigenvalues \(2\pi k\) for every integer \(k\). Each occurs by multiplying a local Fourier mode by a base function supported inside a trivializing chart, then extending by zero. The self-adjoint domain consists of states with square-summable energy-weighted coefficients.""")
consequence('79 81',r"""Use a normalized base function as above and vertical factor \(\sqrt8\,\mathbf1_{[0,1/8)}\). In the same chart use the whole base support and detector arc \([1/2,5/8)\). The probability is eight times the length of intersection. For \(0\le s\le1\),
\[
 P(s)=\max(0,1-8|s-1/2|).
\]
This realizes the Hegerfeldt diagnostic by violating the lower bound. Keeping a lower bound would restore the obstruction even here. For Malament, disjoint projections are orthogonal, vertical shifts transport them and all time-translated multiplication projections commute. Positive-measure sets have nonzero projections. The Minkowski translation law and energy condition are absent. Neither calculation demonstrates controllable signaling.""")

section('Which symmetries survive the interaction?')
school()
tested('79 80',r"""Give the pulse two internal labels. Arrange for half a turn of the circle to carry a plus sign for one label and a minus sign for the other. Combining this operation with the identity can tie the position to the label. Adding an energy cost for each pair of pulses leaves the operation intact. This is a symmetry of a particular evolution. It does not describe the scattering of relativistic particles.""")
graduate()
define(r"""For cases 1, 2 and 7 extend \(\mathcal H\) by a two-state factor with basis \(|0\rangle,|1\rangle\). Give these labels even and odd parity for the graded calculation. Put \(Z=\operatorname{diag}(1,-1)\), \(W=U(1/2)\), \(P_-=(I-W)/2\) and
\[
 X=W\otimes Z,\qquad Q_o=P_-\otimes |1\rangle\langle0| .
\]
The symbol \(Q_o\) denotes an operator. The octonion norm is \(Q\).""")
tested('79 80 81',r"""The half-turn satisfies \(W=W^\dagger=W^{-1}\). Both \(X\) and \(Q_o\) commute with transport. On a pair of normalized, disjoint translated packets \(|a\rangle,|b\rangle=W|a\rangle\), \(W\) is the exchange matrix. Thus \(X^2=I\), and \(e^{i\pi X/4}\) maps \(|a\rangle|+\rangle\) to
\((|a\rangle|+\rangle+i|b\rangle|-\rangle)/\sqrt2\), with \(|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2\). The coefficient determinant is \(-i/2\) in the original label basis. The output cannot factor. Also
\[
 Q_o^2=0,\qquad Q_oQ_o^\dagger+Q_o^\dagger Q_o=P_-\otimes I .
\]""")
consequence('80 81',r"""In a separate bosonic interpretation of the two labels, take all symmetric particle sectors. In sector \(m\) use the sum \(H_0\) of the \(m\) transport generators and add \(\lambda m(m-1)/2\), \(\lambda>0\). The direct sum defines \(H_\lambda\). Acting by the same \(e^{i\alpha X}\) on every particle commutes with both operators. So does the sum of one-body operators \(Q_o\), as an ordinary conserved operator on each sector. The displayed graded relation here concerns just one particle.""")
consequence('80 81',r"""At time zero take the same Hermitian fields \(a(v)+a^\dagger(v)\) in both theories for a test state \(v\), using the usual bosonic annihilation and creation operators. The interaction picture is exactly \(e^{itH_0}e^{-itH_\lambda}=e^{-it\lambda m(m-1)/2}\) on each sector. A pair gains energy \(\lambda\) relative to two separate one-particle energies. This is a nonlocal interaction. Haag's relativistic vacuum assumptions fail. The even mixing and odd bracket supply neither the Coleman--Mandula scattering operator nor a Haag--Łopuszański--Sohnius extension of it. Both relativistic scattering realizations are \textbf{NOT COMPUTED}.""")

section('An exact scattering operator on Loom')
school()
tested('80 81 87',r"""Run two copies of the pulse experiment, labeled left and right. Briefly turn on an interaction that exchanges their complete states. To measure only the effect of the interaction, undo the distance the pulses would have traveled freely. Use two normalized pulses with disjoint supports, each carrying the even label. At the chosen strength each of their two possible orders has probability one half. The two alternatives have different complex phases.""")
figure('loom-exchange','80 87',r"""\textbf{Figure 9. Checks 80 and 87.} The two final configurations are orthogonal when \(a,b\) are normalized even packets with disjoint supports. The labels at the arrows give amplitudes. The squared moduli give probabilities. Free motion has been removed.""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink]
\node[fill=mist,rounded corners,minimum width=2.2cm,minimum height=.85cm] (input) at (0,0) {\(\lvert a,b\rangle\)};
\node[draw=slate,rounded corners,minimum width=2.4cm,minimum height=.85cm] (op) at (3.6,0) {Interaction};
\node[fill=mist,rounded corners,minimum width=2.2cm,minimum height=.8cm] (out1) at (8.7,.94) {\(\lvert a,b\rangle\)};
\node[fill=sand,rounded corners,minimum width=2.2cm,minimum height=.8cm] (out2) at (8.7,-.94) {\(\lvert b,a\rangle\)};
\draw[->,thick,slate] (input)--(op);
\draw[->,thick,sea] (op.east)--(out1.west) node[midway,above=4pt] {\(1/\sqrt2\)};
\draw[->,thick,rust] (op.east)--(out2.west) node[midway,below=4pt] {\(-i/\sqrt2\)};
\node[right=6pt] at (out1.east) {\(P=1/2\)};
\node[right=6pt] at (out2.east) {\(P=1/2\)};
\end{tikzpicture}""")
graduate()
assume(r"""For cases 1 and 2 take two distinguishable copies of \(V=\mathcal H\otimes\mathbb C^2\) with the even and odd labels above. Use \(H_f=H\otimes I+I\otimes H\), extending \(H\) trivially on labels. For parity eigenvectors \(v,w\) with parity numbers \(|v|,|w|\) define the graded exchange \(F(v\otimes w)=(-1)^{|v||w|}w\otimes v\). Use \(H_f+\nu(t)F\), where \(\nu=\pi/4\) for \(0<t<1\) and zero elsewhere. This switched interaction is a separate choice from the bosonic pair energy.""")
consequence('80 81 87',r"""Exchange is a self-adjoint involution commuting with free transport. Write the state outside the switching interval as \(e^{-itH_f}\psi_{\rm in}\) before it and \(e^{-itH_f}\psi_{\rm out}\) after it. In the interaction picture the only generator is \(\nu F\). Thus
\[
 \psi_{\rm out}=S\psi_{\rm in},\qquad S=e^{-i\pi F/4}=(I-iF)/\sqrt2,\qquad S^\dagger S=I.
\]
This is scattering relative to free transport. It exists here because the interaction switches off, even on compact space.""")
consequence('80 87',r"""Let \(Z_V=I\otimes Z\), \(P_V=P_-\otimes I\) on \(V\). The even generator \(X_\Sigma=X\otimes I+I\otimes X\) and odd operator \(q=Q_o\otimes I+Z_V\otimes Q_o\) commute with \(S\). Exchange interchanges the two even terms. For odd terms, moving \(Q_o\) past the first factor gives its parity sign, precisely the action of \(Z_V\). Since \(Z_VQ_o=-Q_oZ_V\), cross terms cancel,
\[
 q^2=0,\qquad qq^\dagger+q^\dagger q=P_V\otimes I+I\otimes P_V .
\]
The finite check exhausts the two positions of a half-turn pair and both parities. The tensor identities give the general proof. This nonlocal model lacks the positive-energy Poincaré scattering setting. Its symmetries do not provide a relativistic exception to either classification.""")

section('What ordering one circle can teach')
school()
tested('76 82',r"""A finite circle has no infinitely distant sites. To ask about order at arbitrarily large separation, unwind one circle and put a spin at each integer on the resulting line. Two experiments have different answers to different questions. In the first, neighbors prefer to agree at zero temperature. In the second, every spin exchanges with every other spin, no matter how far apart they are.""")
graduate()
assume(r"""For cases 4 and 5 use a chain of \(L\) spin one-half sites, with a periodic end condition for convenience. The limit \(L\to\infty\) belongs to this auxiliary chain on the covering line. It is not a thermodynamic limit at fixed size on \(\Sigma_2\). Let \(P_{ij}\) exchange spins \(i,j\), \(\sigma_a\) denote the three Pauli matrices and \(J>0\).""")
level('A vacuum with broken rotations')
consequence('82',r"""Use \(H_{\rm near}=J\sum_j(I-P_{j,j+1})\). Every summand has eigenvalues \(0,2J\). A product with all spins up has energy zero, as does every uniform rotation. The infinite product defines a ground state on local observables, since each term has its minimum there. It has \(\langle\sigma_z\rangle=1\) and
\[
 i\langle [\sigma_x/2,\sigma_y]\rangle=-1 .
\]
An infinitesimal rotation changes a local expectation. A single reversed spin at \(j\) is mapped to \(J(2|j\rangle-|j-1\rangle-|j+1\rangle)\). Its plane waves have energy \(2J(1-\cos k)\sim Jk^2\). This is a nonrelativistic ordered ground state. It does not yield Coleman's relativistic two-dimensional vacuum.""")
level('Magnetization at positive temperature')
consequence('82',r"""Use \(H_{\rm all}=J\sum_{i<j}(I-P_{ij})-h\sum_j\sigma_z^{(j)}\), with \(h>0\) and inverse temperature \(\beta>0\) satisfying \(\beta J>\log 2\). Write \(\mathbf S=\sum_j\boldsymbol\sigma^{(j)}/2\). Since \(2P_{ij}=I+\boldsymbol\sigma^{(i)}\cdot\boldsymbol\sigma^{(j)}\), the exchange term is \(J[(L/2)(L/2+1)-\mathbf S^2]\). The symmetric spin \(L/2\) occurs once, generated by lowering the unique all-up vector. All lower spins are at most \(L/2-1\), so the gap in exchange energy is at least \(JL\).""")
consequence('82',r"""Relative to the all-up weight, all nonsymmetric states together contribute at most \(2^Le^{-\beta JL}\to0\). Within the symmetric sector the weights for \(r=0,\ldots,L\) reversed spins are proportional to \(q^r\), \(q=e^{-2\beta h}<1\). Their mean is bounded by \(\sum_{r\ge0}rq^r=q/(1-q)^2\). Therefore the mean magnetization per site tends to one, then remains one as \(h\downarrow0\). Reversing the limits gives zero by spin reversal at finite \(L\). This changes the range assumption of Mermin and Wagner. Pair strengths are unscaled and the total exchange can grow quadratically.""")

section('A long-range correlation at finite temperature')
school()
tested('82 83',r"""Imagine that a particle can jump directly between every pair of sites. The wave that has equal amplitude everywhere has lower energy than all other waves. Put enough bosons into that wave and the correlation between faraway sites remains positive. The distance-independent jumps are essential to this example.""")
figure('loom-range','82 83',r"""\textbf{Figure 10. Checks 82 and 83.} A six-site ring and the same sites with every pair coupled. The last panel gives the exact off-diagonal correlation for \(\rho_0=1\) and \(e^{\beta\Delta}=2\), namely \(1-1/(L+2)\). The dashed line marks its limit.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,font=\small\sffamily,text=ink]
\foreach \c/\n in {0/Neighbors,3.8/All pairs}{
\begin{scope}[shift={(\c,0)}]
\foreach \i in {0,...,5}{\coordinate (a\i) at ({60*\i+30}:1.17);}
\ifdim\c pt>0pt
\foreach \i in {1,...,5}{\foreach \j in {0,...,4}{\ifnum\j<\i \draw[sea] (a\i)--(a\j);\fi}}
\else\draw[sea,thick] (a0)--(a1)--(a2)--(a3)--(a4)--(a5)--cycle;\fi
\foreach \i in {0,...,5}\fill[rust] (a\i) circle (2.6pt);
\node at (0,-1.68) {\n};
\end{scope}}
\begin{scope}[shift={(6.7,-1.05)}]
\draw[slate,->] (0,0)--(4.8,0) node[right] {\(L\)};
\draw[slate,->] (0,0)--(0,2.72);
\draw[slate,dashed] (0,2.2) node[left] {\(1\)}--(4.55,2.2);
\node[left] at (0,0) {\(0.7\)};
\foreach \i in {2,...,16} {\fill[sea] ({.27*\i},{2.2-7.33333/(\i+2)}) circle (1.9pt);}
\foreach \i in {2,8,16}\node[below] at ({.27*\i},0) {\(\i\)};
\end{scope}
\end{tikzpicture}""")
graduate()
assume(r"""For case 6 use a separate ideal Bose gas on the same sequence of chains. Let \(u=L^{-1/2}(1,\ldots,1)\). Take one-particle Hamiltonian \(\Delta(I-|u\rangle\langle u|)\), with gap \(\Delta>0\). At inverse temperature \(\beta>0\) choose grand canonical fugacity \(z_L=(1+1/(\rho_0 L))^{-1}\), where \(\rho_0>0\).""")
consequence('83',r"""At energy \(E\) successive occupation weights have ratio \(z_Le^{-\beta E}\), so the mean occupation is \(1/(z_L^{-1}e^{\beta E}-1)\). Thus \(u\) has mean occupation \(\rho_0 L\) while the \(L-1\) orthogonal modes each have \(b_L=(z_L^{-1}e^{\beta\Delta}-1)^{-1}\). In the site basis the correlation matrix is
\[
 \langle a_i^\dagger a_j\rangle=b_L\delta_{ij}+\rho_0-b_L/L .
\]
The density tends to \(\rho_0+1/(e^{\beta\Delta}-1)\). At any distinct sites the correlation tends to \(\rho_0\), independently of separation. Taking separation to infinity after this limit gives long-range order.""")
consequence('83',r"""Hohenberg's low-momentum argument for the stated fluid does not transfer to this dispersion. At every finite size all nonconstant Fourier modes, even the first mode with momentum \(2\pi/L\), cost the full gap. The hopping matrix elements between distinct sites are \(-\Delta/L\) regardless of distance. Neither the gap nor the gas follows from octonion multiplication.""")

section('A charged helicity-two comparison')
school()
tested('62 84',r"""Can a wave carry charge and momentum if the formulas for its densities use a preferred observer? Compare two rays moving in opposite directions. Their polarization overlap is zero. An observer moving sideways sees a different angle between them. Applying the same preferred-frame recipe there gives nonzero overlap. A Lorentz transformation cannot turn a zero vector into a nonzero vector. That is the price paid by this recipe.""")
graduate()
assume(r"""For both parts of case 3 use a single marked tangent space with the Loom orthonormal frame. This is a flat one-particle model. Take future null momenta \(p=(|\mathbf p|,\mathbf p)\ne0\), with inner product measure \(d^3\mathbf p/[(2\pi)^3\,2p^0]\). Use charge one and the helicity line generated by \(\epsilon_p=\chi_p^{\otimes4}\), where \(\chi_p\) is a normalized positive eigenvector of \(\hat{\mathbf p}\cdot\boldsymbol\sigma\), \(\hat{\mathbf p}=\mathbf p/|\mathbf p|\). Choose phases locally. A rotation by \(\varphi\) about the ray gives phase \(e^{-i\varphi/2}\) per spinor, hence \(e^{-2i\varphi}\) for this polarization.""")
define(r"""For momenta \(p,p'\), let \(c=\epsilon_{p'}^\dagger\epsilon_p\), \(K=p'+p\), \(q=p'-p\). Postulate current and stress matrix elements at the origin, with spacetime dependence \(e^{iq\cdot x}\),
\[
 J^\mu=K^\mu c,\qquad T^{\mu\nu}=\tfrac12 K^\mu K^\nu c.
\]
These kernels can be smeared between smooth wave packets of compact momentum support away from the origin.""")
consequence('84',r"""The contractions with \(q\) vanish because \(q\cdot K=p'^2-p^2=0\). The kernels are Hermitian under exchange. The continuous forward limits in a local phase convention are \(2p^\mu\) and \(2p^\mu p^\nu\). Integrating the time rows over space gives the spatial delta function times \((2\pi)^3\). The measure cancels \(2p^0\), leaving charge one and four-momentum \(p^\nu\), including for limits from noncollinear momenta.""")
consequence('62 84',r"""The spinor projector is \((I+\hat{\mathbf p}\cdot\boldsymbol\sigma)/2\). Taking the trace of two projectors yields
\[
 |c|^2=\left[(1+\hat{\mathbf p}'\cdot\hat{\mathbf p})/2\right]^4 .
\]
For \(p,p'=(1,0,0,\pm1)\) it vanishes. A common boost sends the pair to \((5/3,4/3,0,\pm1)\), giving \((16/25)^4\). Helicity phases cannot repair this change from zero. Both kernels fail Lorentz covariance, exactly where the Weinberg--Witten argument would require it. A local charged spin-two field on Loom is \textbf{NOT COMPUTED}.""")

section('A single crossing and a positivity test')
school()
tested('67 85',r"""Cut open the cube of lattice momenta. A straight line through the center has one zero. To wrap that straight line around the cube one must jump at the join. Keeping the jump makes one crossing possible. It also forces very long jumps in the corresponding lattice of sites.""")
figure('loom-seam','67 84 85',r"""\textbf{Figure 11. Checks 67, 84 and 85.} Left, the two null directions before and after the transverse boost, drawn as unit spatial directions. Right, the dimensionless linear momentum component \(k/\pi\) jumps at the identified faces. The smooth comparison \(\sin k\) has another zero at the join.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,font=\small\sffamily,text=ink]
\draw[slate!45] (0,0) circle (1.18);
\draw[slate!45] (3,0) circle (1.18);
\foreach \s in {-1,1}{
 \draw[very thick,->,sea] (0,0)--(0,{1.18*\s});
 \draw[very thick,->,rust] (3,0)--(3.944,{.708*\s});}
\node at (0,-1.62) {Opposite};\node at (3,-1.62) {After boost};
\begin{scope}[shift={(8.1,0)}]
\draw[slate,->] (-2.65,0)--(2.88,0) node[right] {\(k\)};
\draw[slate,->] (0,-1.35)--(0,1.53);
\foreach \s in {-1,1} \draw[dashed,slate!60] ({2.35*\s},-1.18)--({2.35*\s},1.18);
\draw[very thick,sea,domain=-180:180,samples=91] plot ({2.35*\x/180},{1.18*sin(\x)});
\draw[very thick,rust] (-2.35,-1.18)--(2.35,1.18);
\fill[rust] (-2.35,-1.18) circle (2pt);
\draw[fill=white,rust] (2.35,1.18) circle (2pt);
\node at (-2.35,-1.6) {\(-\pi\)};\node at (2.35,-1.6) {\(\pi\)};
\node[sea] at (-.93,-1.6) {Smooth};\node[rust] at (.95,-1.6) {Linear};
\end{scope}
\end{tikzpicture}""")
graduate()
assume(r"""For case 10 put sites at the integer span of the three spatial basis vectors in one tangent space. Use an infinite translation-invariant lattice with one two-component charge-one sector. Its Hamiltonian acts in momentum space by the bounded Hermitian multiplier \(H(k)=\sum_{j=1}^3 k_j\sigma_j\) on the half-open cube \([-\pi,\pi)^3\) with opposite faces identified measurably.""")
consequence('67 85',r"""The Pauli relations give \(H(k)^2=|k|^2 I\). The only crossing is at the origin. Its coefficient derivative is \(I_3\), so the chirality is \(+1\). The two limits at face \(j\) differ by \(2\pi\sigma_j\). For nonzero integer separation \(r\) along this axis, integration by parts gives
\[
 \frac1{2\pi}\int_{-\pi}^{\pi} k e^{irk}\,dk=\frac{(-1)^r}{ir}.
\]
Thus locality and continuity at the seam fail. The flux cancellation proof of Nielsen and Ninomiya cannot discard this boundary. This lattice has no claim to be a periodic lattice of the full curved spacetime.""")
level('Why a negative norm would be a problem')
consequence('65 80 81',r"""For case 11 the original transport states have norm squared \(\int\sum_{\alpha=0,1}|\psi_\alpha|^2\,dV\ge0\). Restriction to any subspace preserves the inequality. A zero-norm vector is already zero in this Hilbert space. Negative energies of transport do not imply negative norms. No string constraints have been imposed on transport states. Within the Goddard--Thorn hypotheses a physical state of negative squared norm is \textbf{NOT COMPUTED}. Requiring such a state and a positive physical inner product in the same space would be inconsistent.""")

section('Crossing the string dimension bound')
school()
tested('65 88',r"""A positive physical norm is desirable. To see why a dimension bound matters, add independent oscillator directions to the four directions marked by a Loom observer. One combination passes the stated linear constraints. Its squared norm changes sign as the number of oscillator directions increases. A negative answer cannot be a probability. The extra directions are an explicit change of model.""")
figure('loom-norm','88',r"""\textbf{Figure 12. Check 88.} The constrained squared norm divided by the positive number \(2(D-1)\), for integer oscillator dimensions. The value zero at 26 belongs to this particular vector. It is not a count of physical states.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,font=\small\sffamily,text=ink]
\fill[mist] (0,0) rectangle (5.5,1.38);
\fill[sand] (5.5,0) rectangle (11,-1.38);
\draw[->,slate] (0,0)--(11.55,0) node[right] {\(D\)};
\draw[slate,->] (0,-1.4)--(0,1.55);
\foreach \d in {22,...,30}{
 \pgfmathsetmacro{\ptx}{1.2*(\d-22)+.7}
 \pgfmathsetmacro{\pty}{.31*(26-\d)}
 \draw[slate!55] (\ptx,0)--(\ptx,\pty);
 \ifnum\d<26\fill[sea] (\ptx,\pty) circle (2.3pt);
 \else\ifnum\d=26\fill[ink] (\ptx,0) circle (2.3pt);
 \else\fill[rust] (\ptx,\pty) circle (2.3pt);\fi\fi
 \node[below] at (\ptx,-1.4) {\(\d\)};}
\foreach \s in {-4,0,4}\node[left] at (0,{.31*\s}) {\(\s\)};
\node[sea] at (2.6,-.55) {Positive};
\node[rust] at (8.4,.6) {Negative};
\end{tikzpicture}""")
graduate()
assume(r"""For case 11 take \(D\ge4\), \(d=D-1\). In the marked frame at a point use the opposite metric sign and append \(D-4\) positive directions, giving \(\eta_o=\operatorname{diag}(-1,1,\ldots,1)\). Use oscillators with \([\alpha_m^\mu,\alpha_n^\nu]=m\delta_{m+n,0}\eta_o^{\mu\nu}\), \((\alpha_m^\mu)^\dagger=\alpha_{-m}^\mu\). The unit vacuum \(|p\rangle\) is annihilated by positive modes, with \(\alpha_0=p=(\sqrt2,0,\ldots,0)\). Use the bosonic constraints \(L_m|\Psi\rangle=0\) for \(m>0\) and \(L_0|\Psi\rangle=|\Psi\rangle\), where \(L_m=\tfrac12\sum_r:\alpha_{m-r}\cdot\alpha_r:\). Colons place annihilators on the right. The dot uses \(\eta_o\).""")
consequence('88',r"""The two factors in the sum give equal contributions to \([L_m,\alpha_{-r}^\mu]=r\alpha_{m-r}^\mu\). At level two take
\[
 |\Psi\rangle=\left[d(\alpha_{-1}^0)^2+5\sum_{i=1}^d(\alpha_{-1}^i)^2-\sqrt2\,d\,\alpha_{-2}^0\right]|p\rangle .
\]
The \(L_0\) eigenvalue is \(p^2/2+2=1\). The coefficient of \(\alpha_{-1}^0|p\rangle\) under \(L_1\) is \(2\sqrt2 d-2\sqrt2 d=0\). Under \(L_2\) the vacuum coefficient is \(-d+5d-4d=0\). Higher positive modes lower the level below zero, hence annihilate the vector.""")
consequence('65 88',r"""Distinct occupation patterns are orthogonal. Two pairings for identical first modes and the negative second-mode commutator give
\[
 \langle\Psi|\Psi\rangle=2d^2+50d-4d^2=2d(26-D).
\]
At \(D=27\) this is \(-52\), so the state is outside the radical, the vectors orthogonal to every constrained vector. It survives quotient by that radical. This formal negative squared norm lies beyond the Goddard--Thorn bound. It supplies neither a positive quantum theory nor a string quantization of Loom.""")

section('A warped compactification using the slice')
school()
tested('76 86',r"""Here the three compact directions play a different role. They become hidden directions attached to a flat four-dimensional world. The size of an external ruler now varies as one goes around a hidden circle. An explicit source makes this possible, but its kinetic coefficients can have the wrong sign. This seven-dimensional example does not turn Loom into de Sitter space.""")
figure('loom-warp','75 76 86',r"""\textbf{Figure 13. Checks 75, 76 and 86.} External length factor on one internal period. At the maximum the second derivative of the logarithm is negative. The model permits a source with an indefinite kinetic form.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,font=\small\sffamily,text=ink]
\draw[->,slate] (0,0)--(11.65,0) node[right] {\(x\)};
\draw[->,slate] (0,0)--(0,2.7) node[left] {\(e^a\)};
\foreach \y/\labelv in {.294/{e^{-1}},.8/1,2.175/{e}}{
\draw[slate!35] (0,\y) node[left,text=ink] {\(\labelv\)}--(11,\y);}
\draw[very thick,sea,domain=0:360,samples=101] plot ({11*\x/360},{.8*exp(cos(\x))});
\foreach \x/\y/\v in {0/2.175/0,2.75/.8/{1/4},5.5/.294/{1/2},8.25/.8/{3/4},11/2.175/1}{
\fill[rust] (\x,\y) circle (2pt);\node[below] at (\x,0) {\(\v\)};}
\end{tikzpicture}""")
graduate()
assume(r"""For case 12 freeze the positive spatial metric \(h=dx^2+dy^2+(dz-nx\,dy)^2\) on \(\Sigma_2\) at \(t=0\). Take a different metric \(G_7=e^{2a}\eta-h\) on \(\mathbb R^{1,3}\times\Sigma_2\), with \(a=\cos(2\pi x)\). Let \(\phi\) map to \(\Sigma_2\) by projection. Prescribe target scalar \(U=a''+4a'^2\) and symmetric target tensor
\[
 B=\operatorname{Ric}_h-4(\operatorname{Hess}_h a+da\otimes da)+Uh .
\]
Primes here mean \(x\) derivatives. These smooth target functions and tensors are fixed in advance of variation, independently of the dynamical metric.""")
consequence('86',r"""Use the action density \(\sqrt{|\det G_7|}\,[R_7-\operatorname{tr}_{G_7}(\phi^*B)-5U(\phi)]\), with \(\phi^*\) denoting pullback. Taking the trace of the metric equation gives \(R_7=\operatorname{tr}_{G_7}(\phi^*B)+7U\). Substitution leaves \(\operatorname{Ric}_{G_7}=\phi^*B+UG_7\). In the \(h\)-orthonormal coframe the internal Ricci tensor of \(h\) is \(\tfrac12 n^2\operatorname{diag}(-1,-1,1)\). The Hessian entries are \(a''\) at \(11\) and \(-na'/2\) at \(23,32\), zero elsewhere. The computed seven-dimensional Ricci blocks are \(Ue^{2a}\eta,0,B-Uh\), solving the equation. Diffeomorphism invariance on a metric solution makes the scalar Euler expressions contracted with \(d\phi\) vanish by variation along arbitrary compactly supported vector fields. Surjectivity of \(d\phi\) forces each expression to vanish.""")
consequence('86',r"""The external Einstein coefficient is proportional to \(\int e^{2a}dV_h\), finite and positive by compactness. But \(B_{22}=-2-4\pi^2\) at \(x=0\), and \(U\) changes sign. Indeed \((e^{4a})''=4Ue^{4a}\). The required matter signs are relaxed. This realizes a nonconstant Minkowski warp with engineered sources. Stability is \textbf{NOT COMPUTED}.""")

section('Twelve tests of the Loom proposal')
school()
consequence('63 75 79 81',r"""The octonions fix a measurable half-turn once we choose the rule for transport. They do not choose a Hamiltonian. For example the same detector can be given either the shift evolution or the identity evolution. With the latter the disjoint pulse never arrives. Thus the metric cannot determine even this one answer by itself.""")
graduate()
level('Where each calculation lives')
# Keep theorem locators tied to their original entries, including the erratum.
loom_cases=[
 ('79 80 87','Superposed shifts entangle position and label.','Switched scattering'),
 ('80 87','Odd bracket gives a sum of projections.','No Poincaré spectrum'),
 ('62 84','Charge and momentum for helicity two.','Frame dependent'),
 ('82','Ordered ground state on an infinite line.','Nonrelativistic'),
 ('82','Thermal magnetization tends to one.','Unscaled long range'),
 ('83','Coherence survives at infinite separation.','Gapped hopping'),
 ('80 81','Equal initial fields and an interacting pair.','No energy bound'),
 ('79 81','A dark interval precedes probability one.','Energy unbounded below'),
 ('76 81','Nonzero sharp projections on a slice.','No Minkowski covariance'),
 ('67 85','One positive crossing in a tangent lattice.','Nonlocal hopping'),
 ('65 81 88','Negative constrained norm in 27 dimensions.','Extra oscillators'),
 ('76 86','Nonconstant warp with compact internal slice.','Matter signs relaxed')]
rows=[('Case','Observable or construction','Scope or cost')]
entries=[]
for i,((author,_),(ids,result,scope),ref) in enumerate(zip(catalog,loom_cases,applications),1):
    rows.append((str(i),r'\textbf{'+author+r'}\newline '+result,scope+r'\newline '+('Checks ' if ' ' in ids else 'Check ')+ids.replace(' ',', ')))
    entries.append(dict(computed(list(map(int,ids.split()))),kind='Loom comparison',
                       reference=ref['reference'],source_page=ref['source_page']))
assert len(entries)==len(catalog)==len(loom_cases)
table(rows,entries)
level('Answer to the joint question')
consequence('63 65 76 77 80 81 82 83 84 85 86 87 88',r"""\textbf{Loom does not establish all twelve evasions.} Cases 1, 2 and 7--9 use dynamics on the quotient. Cases 4--6 change the system size on a covering line. Cases 3 and 10 use a tangent space. Case 12 uses the slice as an internal factor. Case 11 enlarges the oscillator space and loses positivity. Even combining these calculations cannot turn their different premises into a single physical model.""")
assume(r"""The preceding examples alone leave a joint realization \textbf{NOT COMPUTED}. To decide the stronger question we now specify the physical probability rule explicitly. Neither priority nor empirical relevance is claimed.""")

# The joint question uses the published witness definitions without
# weakening them. Separate it from the new model and the older examples.
section('Can one theory pass all twelve tests?')
school()
consequence('63 65 88 89',r"""\textbf{No, under the stated physical tests.} Suppose you have done everything required to turn a calculation into a physical state. Its squared length is used to assign probabilities. Test 11 asks for a state whose squared length is still negative at this last step. This contradicts the probability rule. It takes only one incompatible requirement to rule out the full list. This conclusion does not depend on the shape of space.""")
figure('loom-physical-form','65 88 89',r"""\textbf{Figure 14. Checks 65, 88 and 89.} Follow the candidate of oscillator dimension 27. A different positive form can give a valid probability rule, but then the original negative sign is no longer the sign of its physical squared norm.""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink]
\node[fill=mist,rounded corners,align=center,minimum width=3.1cm,minimum height=1.25cm] (in) at (0,0)
 {Constrained vector\\\(\langle\Psi|\Psi\rangle=-52\)};
\foreach \y/\lab/\res/\colour in {1.08/Retain sign/Positivity fails/rust,0/Remove vector/No physical witness/sea,-1.08/Use positive form/Negative sign lost/sea}{
\node[draw=\colour,rounded corners,minimum width=3.4cm,minimum height=.78cm] (mid) at (5,\y) {\lab};
\node[anchor=west,text=\colour] (end) at (7.45,\y) {\res};
\draw[->,slate] (in.east)--(mid.west);
\draw[->,\colour] (mid.east)--(end.west);}
\end{tikzpicture}""")
graduate()
assume(r"""Use ordinary probabilistic quantum mechanics. Let \(\mathcal H_{\rm phys}\) denote the state space after all constraints, identifications and choices of physical inner product. Require \(h(v,v)\ge0\) for every physical vector, with null directions removed. The same form \(h\) defines the adjoint and the Born rule. No assumption about the signs of energies, a preferred basis or a particular quantum field equation enters this requirement.""")
define(r"""For theory \(\mathcal T\), let \(W_j(\mathcal T)\) mean that the requested outcome in row \(j\) of the original twelve questions is realized physically. Distinct states, phases or controlled limits of that theory may supply different witnesses. With the published row 11,
\[
 W_{11}(\mathcal T)\ \Longrightarrow\
 \exists v\in\mathcal H_{\rm phys}\colon h(v,v)<0 .
\]""")
consequence('63 65 88 89',r"""\textbf{Joint obstruction.} Positivity gives \(\neg W_{11}(\mathcal T)\). Consequently
\[
 \boxed{\quad\bigwedge_{j=1}^{12} W_j(\mathcal T)\ \text{is false}\quad}
\]
for every such theory, even if every other outcome is granted. Since a constructive evasion additionally requires leaving a hypothesis, that stronger conjunction also fails. This is a proof about the chosen physical target, independent of whether the dimension assumptions of Goddard and Thorn hold.""")
consequence('88 89',r"""A concrete check uses \(J_o=\operatorname{diag}(1,-1)\), \(B_o=|2\rangle\langle1|\) in that basis. With \(B_o^\sharp=J_o^{-1}B_o^\dagger J_o\), one gets \(B_o^\sharp B_o=-|1\rangle\langle1|\), whereas \(B_o^\dagger B_o=|1\rangle\langle1|\). The first has expectation \(-1\) on the positive unit vector. This illustrates the sign conflict if that transition is allowed. The proof above needs no assumption that every transition is allowed.""")

consequence('65 88 89',r'''Neither adding an independent positive system nor changing coordinates cures a surviving negative direction. Tensoring with a positive unit vector preserves its sign. An invertible basis change still represents that vector. Removing it by a further physical constraint or assigning a different positive inner product instead removes the requested witness. An indefinite auxiliary space alone therefore gives no exception.''')

section('One theory on Loom')
school()
consequence('75 76 78 79 90 91 95',r"""Choose four points on the square map. At each one place two laboratories half a turn apart on its circle. Inside each laboratory put two channels. An excitation in one channel changes the phase picked up by an excitation in the other. All eight laboratories use one law, the same clock setting and the same rule for reading probabilities. The prescribed local drive transmits no signal between them.""")
figure('loom-array','76 79 90 91',r"""\textbf{Figure 15. Checks 76, 79, 90 and 91.} Each pair of dots represents two stationary laboratories over one base point. The separation is the shift produced by the square in Figure 6. Only channels inside a single laboratory interact.""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink]
\fill[mist] (0,0) rectangle (3.5,2.55);
\draw[slate,dashed] (0,0) rectangle (3.5,2.55);
\foreach \x in {0,1.75}\foreach \y in {0,1.275}{
 \draw[slate] (\x,\y) ellipse (.38 and .31);
 \fill[sea] (\x,{\y+.31}) circle (2.75pt);
 \fill[rust] (\x,{\y-.31}) circle (2.75pt);}
\node at (1.7,2.15) {Base square};
\node[below] at (0,-.4) {\(0\)};
\node[below] at (1.75,-.4) {\(1/2\)};
\node[right] at (3.5,0) {\(x\)};
\node[left] at (-.44,1.275) {\(1/2\)};
\node[above] at (0,2.55) {\(y\)};
\fill[sea] (5.1,2.05) circle (2.75pt) node[right,text=ink] {\(z=0\)};
\fill[rust] (5.1,1.3) circle (2.75pt) node[right,text=ink] {\(z=1/2\)};
\draw[slate,rounded corners] (7.55,.06) rectangle (12.25,2.64);
\node at (9.9,2.22) {One laboratory};
\node[fill=mist,rounded corners,minimum width=1.52cm,minimum height=.75cm] (plus) at (8.61,1.36) {\(+\)};
\node[fill=sand,rounded corners,minimum width=1.52cm,minimum height=.75cm] (minus) at (11.19,1.36) {\(-\)};
\draw[<->,very thick,sea] (plus)--(minus);
\node at (9.9,.52) {Joint phase if both occupied};
\end{tikzpicture}""")
graduate()
define(r"""The \textbf{Loom detector array} is quantum matter supported on eight worldlines in the fixed spacetime \((\mathcal M_{\rm L},g_{\mathrm{Loom}})\). Take the marked representatives \(j=(x_j,y_j,z_j)\in\{0,1/2\}^3\). Each worldline keeps its three coordinates fixed. The laboratory placement is additional structure. The geometric half-turn \(w:z\mapsto z+1/2\) exchanges the two members of each pair.""")
consequence('76 78 79 90',r"""No two listed representatives are identified. The first two coordinates force the corresponding deck shifts to vanish, leaving only an integer vertical shift. The half-turn preserves \(\theta\), commutes with deck transformations and acts without fixed sites. The curves are timelike geodesics with proper time \(t\). The array uses the actual compact quotient, with no unwinding or auxiliary spatial dimensions.""")
define(r"""At each site \(j\) take two channels \(s=+,-\). A single channel has orthonormal basis \(|0\rangle,|b\rangle,|f\rangle\) for vacancy, an even excitation and an odd excitation. Its number projection is \(n_c=\operatorname{diag}(0,1,1)\), distinct from the winding integer \(n\). Its parity is \(Z_c=\operatorname{diag}(1,1,-1)\). Take the graded tensor product of all 16 channels with the ordinary positive product inner product. Parity is superselected. Coherent combinations of vacancy and the even excitation are allowed.""")
tested('90 91 93',r"""The dimension is \(3^{16}=43{,}046{,}721\). Write \(n_{j,s}\) for the local number projections, \(N_j=n_{j,+}+n_{j,-}\), \(K_j=n_{j,+}n_{j,-}\) and \(V_j=n_{j,-}+K_j\). The interaction \(K_j\) distinguishes double occupation from a sum of independent one-channel phases.""")

section('A nonnegative Hamiltonian with a clock')
school()
consequence('77 78 91 92',r"""The clock opens a window for one cycle of the scalar curvature. Each laboratory uses its own curvature reading to set the strength of the interaction during that window. The coupling starts and ends at zero. The detector itself is fixed. Changing the dynamics in time makes an exactly dark interval possible even though no instantaneous energy is negative.""")
graduate()
assume(r"""Use the dimensionless Loom units and set \(\hbar=1\). Prescribe a local switch enabled for \(0<t<\pi\) by the synchronized proper clocks. Use \(R(t)=2-\cos^2(t)/8\) with the curvature convention already fixed. Choose \(\omega>0\), \(N=\sum_jN_j\), \(V=\sum_jV_j\) and
\[
 H_{\rm array}(t)=\omega N+\kappa(t)V,\qquad
 \kappa(t)=512\,\mathbf1_{(0,\pi)}(t)(2-R(t))(R(t)-15/8).
\]
This is an externally driven test system. Its Hamiltonian and switch are postulates. The metric alone does not select them. Gravitational backreaction and a quantum description of the clock source are \textbf{NOT COMPUTED}.""")
consequence('77 90 91',r"""Inside the window \(\kappa=8\cos^2t\sin^2t=2\sin^2(2t)\). Both it and its first derivative join zero at the ends. At a site, the four occupations \((0,0),(1,0),(0,1),(1,1)\) give \((N_j,V_j)=(0,0),(1,0),(1,1),(2,2)\). The commuting diagonal operators give
\[
 0\le H_{\rm array}(t)\le(16\omega+32)I .
\]
Every nonempty basis vector costs at least \(\omega\). The empty array is the unique ground state at all times. It stays fixed. The bound is on each instantaneous generator. There is no requirement of conservation of energy during an external drive.""")
level('Evolution and the interaction')
consequence('91 92',r"""Define the accumulated phase by
\[
 \Phi(t)=\begin{cases}0&t\le0,\\ t-\sin(4t)/4&0<t<\pi,\\ \pi&t\ge\pi.\end{cases}
\]
It has derivative \(\kappa\). Since \(N,V\) commute, the exact two-time propagator is
\[
 U_{\rm array}(t,s)=e^{-i\omega(t-s)N}\,e^{-i(\Phi(t)-\Phi(s))V}.
\]
Differentiation gives the Schrödinger equation. Its real phases imply unitarity and add under composition. In the interaction picture the in and out comparison is \(S_{\rm array}=e^{-i\pi V}\). It exists because the switch is off outside a compact interval.""")
consequence('91 92',r"""At one site the four phases in the occupation order above are \(1,1,-1,1\). Independent channels would require the double-occupation phase times the empty phase to equal the product of the two single phases. Here \(1\ne-1\). Thus a common one-body evolution cannot explain the result. This in and out comparison describes pulses applied to stationary systems, with no asymptotic particle collisions.""")

section('One preparation, two observable effects')
school()
tested('91 92',r"""Prepare a single laboratory. Each channel is in an equal superposition of empty and excited. A detector compares the two ways of having just one excitation. Before the switch, they cancel in the detector. As their relative phase changes, the detector begins to respond. Simultaneously the two channels become entangled. The graph follows this one preparation throughout.""")
figure('loom-pulse','77 91 92',r"""\textbf{Figure 16. Checks 77, 91 and 92.} Probability of the fixed detector in green and purity of one channel in orange. Purity one means a pure local state. Its fall to one half records maximal entanglement within the two even levels used here.""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink]
\begin{scope}[x=.045cm,y=3cm]
\fill[mist] (0,0) rectangle (180,1);
\draw[->,slate] (-44,0)--(228,0) node[right] {\(t\)};
\foreach \y/\v in {0/0,.25/{1/4},.5/{1/2},.75/{3/4},1/1}{
 \draw[slate!32] (-40,\y)--(220,\y);
 \node[left] at (-40,\y) {\(\v\)};}
\foreach \x/\lab in {0/0,90/{\pi/2},180/{\pi}}{
 \draw[slate!50,dashed] (\x,0)--(\x,1);
 \node[below] at (\x,0) {\(\lab\)};}
\draw[very thick,sea] (-40,0)--(0,0);
\draw[very thick,rust] (-40,1)--(0,1);
\draw[very thick,sea,domain=0:180,samples=181] plot (\x,{.25*(1-cos(\x-45/pi*sin(4*\x)))});
\draw[very thick,rust,domain=0:180,samples=181] plot (\x,{.75+.25*cos(\x-45/pi*sin(4*\x))});
\draw[very thick,sea] (180,.5)--(220,.5);
\draw[thick,rust,dashed] (180,.5)--(220,.5);
\fill[sea] (90,.25) circle (1.9pt);
\fill[rust] (90,.75) circle (1.9pt);
\node[text=rust] at (30,.86) {Purity};
\node[text=sea] at (34,.13) {Detection};
\node[above,text=slate] at (90,1) {Clock window};
\end{scope}
\end{tikzpicture}""")
graduate()
define(r"""All other laboratories are empty. Take the state \((|0\rangle+|b\rangle)/\sqrt2\) in each of the two channels at the chosen site before switching, with phases specified at \(t=0\). Here \(|b0\rangle\) means excitation in the plus channel only. Use the fixed local projection \(P_\delta=|\delta\rangle\langle\delta|\) with \(|\delta\rangle=(|b0\rangle-|0b\rangle)/\sqrt2\).""")
consequence('91 92 93',r"""Both detector basis vectors have local number one and even parity, so \(P_\delta\) commutes with \(N\) and preserves parity. Set \(u=e^{-i\Phi(t)}\). In the interaction picture, with rows and columns indexed by \(0,b\), the normalized coefficient matrix and detector probability are
\[
 C(t)=\tfrac12\begin{pmatrix}1&u\\1&u^2\end{pmatrix},\qquad
 p_\delta(t)=\frac{|1-u|^2}{8}=\tfrac12\sin^2(\Phi(t)/2).
\]
Free phases do not affect this projection or the entanglement. At \(t=0,\pi/2,\pi\) the probabilities are \(0,1/4,1/2\). They are exactly zero for all earlier times and one half thereafter.""")
consequence('92',r"""The reduced state \(\rho_+=CC^\dagger\) has trace one and determinant \(|u^2-u|^2/16=p_\delta/2\) on the even two-level subspace. Hence
\[
 \boxed{\operatorname{tr}(\rho_+^2)=1-p_\delta(t)} .
\]
This identity ties two independently measurable quantities to the same switch. At the end the two nonzero eigenvalues are both \(1/2\). With a time-independent lower-bounded generator the Hegerfeldt result would forbid the delay. Here \(U_{\rm array}(t,s)\) depends on both times. The detector registers a local change of phase.""")

section('Symmetry, localization and stability')
school()
consequence('90 91 93 94 95',r"""The laboratories come in pairs. Exchanging the names of the two sites in every pair leaves the law unchanged. We can also shift the internal phase in opposite directions at the two sites. Exchanging the sites reverses the sign of that shift. The exchange is a symmetry of the law. Physically swapping entire states is not an available local intervention. The drive acts separately at each site.""")
graduate()
level('Two symmetries of the same evolution')
consequence('76 90 91 94',r"""Let \(W_{\rm a}\) implement \(w\) by permuting entire laboratories, including a minus sign when two odd factors cross. Set \(\epsilon_j=1-4z_j\) on the chosen representatives and \(Y_{\rm a}=\sum_j\epsilon_j n_{j,-}\). Both \(W_{\rm a}\) and \(e^{i\alpha Y_{\rm a}}\) commute with \(N,V\), hence with the full dynamics. The first permutes equal terms and the second is diagonal. Since \(w\) exchanges the signs,
\[
 W_{\rm a}Y_{\rm a}W_{\rm a}^{-1}=-Y_{\rm a}.
\]
On one pair of sites, start with one even excitation equally spread over both sites and both channels. At \(\alpha=\pi/2\) the site-by-channel coefficient matrix becomes
\(\frac12\left(\begin{smallmatrix}1&i\\1&-i\end{smallmatrix}\right)\). Its row Gram matrix is \(I_2/2\). Thus site and channel are entangled. The geometric operation is discrete and the phase rotation is position dependent.""")
consequence('91 93 94',r"""Choose an ordering of channels and write \(q_c=|f\rangle\langle b|\) on one channel. Define the odd operator \(Q_{\rm a}=\sum_\ell(\prod_{k<\ell} Z_{c,k})q_{c,\ell}\). Locally \(q_c^2=0\), \(Z_cq_c=-q_c Z_c\) and \(\{q_c,q_c^\dagger\}=n_c\), the channel occupancy. The strings of parities make different summands anticommute, also with each other's adjoints. Therefore
\[
 Q_{\rm a}^2=0,\qquad \{Q_{\rm a},Q_{\rm a}^\dagger\}=N,\qquad
 [Q_{\rm a},H_{\rm array}(t)]=0 .
\]
Changing \(b\) to \(f\) preserves occupation. The odd map relates parity sectors algebraically. It is not an allowed even measurement or a relativistic supercharge.""")
level('Local observables and equilibrium')
consequence('76 90 91 93 95',r"""On the one-excitation sector use \(P_B=\sum_{j\in B}|j\rangle\langle j|\otimes I_4\) for spatial regions \(B\). These are nonzero for regions containing a site, orthogonal for disjoint regions and covariant under \(w\). The propagator factors over laboratories. An even observable on one worldline remains there, commuting with all even operations on another, including at different times. Thus the drive cannot transmit information between laboratories.""")
consequence('91 95',r"""Freeze the drive for an equilibrium comparison only. At inverse temperature \(\beta>0\) set \(x=e^{-\beta\omega}\) and \(y=e^{-\beta\kappa}\). Counting the four occupations gives partition function \([1+2x(1+y)+4x^2y^2]^8\). The finite product Gibbs state has factorized correlations between sites. No infinite-volume limit enters this theory.""")

consequence('91 92 95',r'''For the very same pulse experiment, extend the site projections by zero outside the one-excitation sector. They commute with \(P_\delta\), which preserves the total occupation at each site. The two single-excitation amplitudes have modulus \(1/2\) each, so the probability of exactly one excitation at the prepared site and none elsewhere is \(1/2\). Every click in this state lies in that sector. At the end of the pulse the conditional probability of a click given this site outcome is one.''')

section('One model against the twelve results')
school()
consequence('63 89 91 92 95',r"""The pulse experiment answers a real question. A detector can stay completely dark for a time and later respond in a stable, driven system. It tells us nothing about the existence of a charged massless particle. Each row asks a different question about the same apparatus. Earlier examples are excluded from this tally.""")
graduate()
level('What the single theory supplies')
# Pair every entry to the original theorem locator without claiming
# that a finite test re-proves the theorem or realizes an absent sector.
joint_cases=[
 ('90 91 94','A spatial exchange reverses an internal phase.','Discrete symmetry'),
 ('91 93','An odd charge closes on occupancy.','No particle scattering'),
 ('90 91 95','No massless particle representation is assigned.','No helicity witness'),
 ('90 91','The empty ground state is unique and invariant.','No broken vacuum'),
 ('90 95','Finite equilibrium with independent sites.','No bulk magnetization limit'),
 ('90 95','Distinct laboratories have factorized Gibbs states.','No fluid limit'),
 ('91 92','The in and out map has an interacting phase.','No Wightman fields'),
 ('91 92','A fixed positive detector responds after a dark interval.','Driven Hamiltonian'),
 ('90 95','Single-excitation position projections are nonzero.','Discrete sites'),
 ('90 91 95','Stationary levels have no hopping dispersion.','No Weyl crossing'),
 ('65 88 89','The physical probability form stays positive.','Incompatible target'),
 ('76 77 90','The background is the given curved four-manifold.','No compactification')]
rows=[('Case','Result in the array','Scope and checks')]
entries=[]
for i,((author,_),(ids,result,scope),ref) in enumerate(zip(catalog,joint_cases,applications),1):
    rows.append((str(i),r'\textbf{'+author+r'}\newline '+result,scope+r'\newline Checks '+ids.replace(' ',', ')))
    entries.append(dict(computed(list(map(int,ids.split()))),kind='Single theory comparison',
                        reference=ref['reference'],source_page=ref['source_page']))
assert len(entries)==len(catalog)==len(joint_cases)
table(rows,entries)
level('Two meanings of avoidance')
consequence('63 89 90 91 92 93 94 95',r"""\textbf{Outside the hypotheses.} The array falls outside the specified settings in all twelve rows. In particular it lacks relativistic asymptotic scattering, a low-dimensional thermodynamic or field limit, a translation-covariant Minkowski localization law, string constraints and a dynamical higher-dimensional metric. The state evolves under a time-dependent Hamiltonian while the detector projection stays fixed.""")
consequence('63 89 92 95',r"""\textbf{Realizing the requested outcomes.} The delay in row 8 and sharp projections in row 9 coexist. The other rows supply partial analogues or absent sectors. The row 11 obstruction is decisive even for a future interacting field theory. Preserving positive probabilities while avoiding the string assumptions is consistent. Counting that choice as a negative physical squared norm would reverse the test.""")

# The owner's revised conjunction. Keep case numbers stable, including
# the gap between 10 and 12, and leave the earlier twelve-case audit intact.
section('One coupled model for the other eleven')
school()
consequence('63 89 96 97 98 105',r"""Removing case 11 removes the sign contradiction. It does not supply the other eleven answers. Here is a new construction. A curved extra space sets the strength of a pulse. The pulse acts on mobile particles, and changes their relative phase according to a combined reading of the other matter. This makes it possible to check that the parts actually belong to one experiment.""")
figure('loom-coupling','96 97 98 99 102 103 104',r"""\textbf{Figure 17. Checks 96--99 and 102--104.} The classical geometry supplies a clock ratio. Interference between zero and one mobile particle reads the effect of the sum \(C\). Equal sums give the same signal. The line and the grid occupy the same Loom slice as the mobile particles.""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink,rounded corners=2pt]
\node[fill=mist,minimum width=3.5cm,align=center,minimum height=1.22cm] (bg) at (0,0) {Warped sphere\\on the defect};
\node[draw=sea,thick,minimum height=1.22cm,minimum width=3.3cm,align=center] (pulse) at (5,0) {Pulse on mobile\\particles};
\draw[->,thick,sea] (bg)--(pulse) node[midway,above] {\(\gamma\)};
\node[fill=sand,minimum width=1.5cm,minimum height=.84cm] (S) at (8.5,0) {\(C\)};
\draw[->,thick,rust] (S)--(pulse);
\foreach \y/\name in {1.1/Spin energy,0/Bose number,-1.1/Weyl excitations}{
\node[fill=mist,minimum width=2.8cm,minimum height=.78cm] (m) at (11.4,\y) {\name};
\draw[->,slate] (m.west)--(S.east);}
\end{tikzpicture}""")
graduate()
define(r"""Call this the \textbf{Loom grating model}. One family \(\mathcal T_L\), indexed by odd integers \(L\ge5\), has a fixed law in microscopic units. A classical compactified defect supplies a background for quantum test matter. The quantum law is a positive-inner-product many-body theory with a preferred time, a prescribed drive and spatially nonlocal interactions. By physical consistency here we require well-defined unitary evolution, lower-bounded instantaneous energy, normalized probabilities, and a regular classical background solving its stated equations.""")
assume(r"""As in the original joint test, witnesses may be in different states, invariant sectors and controlled limits of one theory. The target is \(j\in\{1,\ldots,10,12\}\). Require both an actual outcome and a named departure from the corresponding hypotheses. The scope excludes claims of a local relativistic ultraviolet completion, of simultaneous vacuum and thermal preparation, or of a solution including the gravitational backreaction of the probes.""")
consequence('96 97 98 99 100 101 102 103 104 105',r"""Within this scope all eleven outcomes have witnesses. The scale limit matters. A temperature and density stay fixed in microscopic units on an expanding line. Scattering and helicity use a spatial continuum in the same units. The compactification gives a flat external geometry on a timelike defect, of dimension three. The ambient metric remains Loom. The extra sphere belongs only to the gravitational sector on the defect. The finite array studied earlier is a different theory and supplies no witnesses here.""")

section('Where the extra dimensions live')
school()
tested('76 96 97',r"""Cut the square map along \(x=0\). A traveler who stays on this cut can move along \(y\) and around the attached circle \(z\). The two extra terms in the vertical ruler vanish there. With time included, this gives an exactly flat three-dimensional world inside Loom. Attach a compact sphere to this world. At different latitudes of the sphere an external clock runs at a different rate.""")
graduate()
define(r"""For this construction use signs \((-++\cdots+)\) and coordinates \((s,X,Y,Z)=L(t,x,y,z)\). One microscopic unit is \(1/L\) in the original length and time units. The same Loom metric in these units, with overall sign reversed, is
\[
 -L^2 g_{\mathrm{Loom}}=-ds^2+dX^2+dY^2+
 \left(dZ-\frac{2X}{L}dY+\frac12\sin(s/L)dX\right)^2 .
\]
Let \(\mathcal D_L\) be the worldvolume \(x=0\bmod 1\), called the defect. There is no identification of time.""")
consequence('76 96',r"""Use representatives with \(X=0\). Residual deck shifts translate \(Y,Z\) independently by integer multiples of \(L\). The induced metric is \(\eta_3=-ds^2+dY^2+dZ^2\) on \(\mathbb R\times T_L^2\). On any fixed bounded coordinate window the ambient coframe approaches the Cartesian one, with the extra coefficients and their fixed-order derivatives \(O(1/L)\). The domain expands in all three spatial directions. The defect tends to \(\mathbb R^{1,2}\) on these windows. Thus the limiting Minkowski metric is derived from the same embedded family.""")
level('A five-dimensional gravitational sector')
assume(r"""Only the defect carries an intrinsic gravitational action. Its five-dimensional parent lives on \(\mathcal D_L\times S^2\). This is an added sector, with independent metric \(G_5\) and a map \(\phi\) to the unit sphere. The reduced, unwarped metric is matched to the induced metric. Loom is a prescribed support. No distributional brane stress is inserted into four-dimensional Einstein equations.""")
define(r"""Let \(h=d\vartheta^2+\sin^2\vartheta\,d\varphi^2\) on the sphere. For \(a=\epsilon\cos\vartheta\), \(\epsilon=1/4\), define smooth target data
\[
 b=|da|_h^2=\epsilon^2-a^2,\quad U=-2a+3b,\qquad
 B=(1+a+3b)h-3\,da\otimes da .
\]
With \(G_{\!N,5}>0\) the five-dimensional Newton constant, take the action
\[
 \frac1{16\pi G_{\!N,5}}\int \sqrt{|\det G_5|}
 \,[R_5-\operatorname{tr}_{G_5}(\phi^* B)+3U(\phi)]\,d^5x .
\]
The target data are fixed during variation. The curvature sign is the one defined by the frame commutator formula for Loom.""")

section('A compactification with positive kinetic terms')
school()
tested('97 98',r"""The size of an external ruler changes smoothly from pole to pole. The strength of the scalar kinetic terms stays positive everywhere. The potential energy is allowed to be positive in part of the sphere. This is the change that permits the varying scale.""")
figure('loom-sphere','96 97 98',r"""\textbf{Figure 18. Checks 96--98.} External length factor \(e^a\) and potential \(-3U\) against the height \(u=\cos\vartheta\) on the internal sphere. The panels have separate vertical scales. The pole-to-pole logarithmic clock ratio is \(1/2\).""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink]
\begin{scope}[xshift=0cm]
\draw[->,slate] (0,0)--(5.55,0) node[right] {\(u\)};
\draw[->,slate] (0,0)--(0,2.85) node[above] {\(e^a\)};
\foreach \y/\v in {0/{0.7},1.2/{1.0},2.4/{1.3}}{
\draw[slate!30] (0,\y) node[left,text=ink] {\(\v\)}--(5,\y);}
\draw[very thick,sea,domain=-1:1,samples=80] plot ({2.5*(\x+1)},{4*(exp(\x/4)-.7)});
\foreach \x in {-1,0,1}\node[below] at ({2.5*(\x+1)},0) {\(\x\)};
\end{scope}
\begin{scope}[xshift=7.7cm]
\fill[sand] (0,1.2) rectangle (5,2.4);
\draw[->,slate] (0,1.2)--(5.55,1.2) node[right] {\(u\)};
\draw[->,slate] (0,0)--(0,2.85) node[above] {\(-3U\)};
\foreach \y/\v in {0/{-1.5},1.2/0,2.4/{1.5}}\node[left] at (0,\y) {\(\v\)};
\draw[very thick,rust,domain=-1:1,samples=80] plot ({2.5*(\x+1)},{1.2+.8*(1.5*\x-9*(1-\x*\x)/16)});
\foreach \x in {-1,0,1}\node[below] at ({2.5*(\x+1)},0) {\(\x\)};
\end{scope}
\end{tikzpicture}""")
graduate()
consequence('96 97',r"""Varying \(G_5\) gives the Einstein tensor equal to \(\phi^*B-\tfrac12(\operatorname{tr}_{G_5}\phi^*B-3U)G_5\). Taking the trace and substituting back gives
\[
 \operatorname{Ric}_5=\phi^*B-U G_5.
\]
Take \(G_5=e^{2a}\eta_3+h\) and \(\phi\) the projection to \(S^2\). The mixed Ricci block vanishes. The external block is \(-(\Delta_h a+3b)e^{2a}\eta_3\). The internal block is \(h-3(\operatorname{Hess}_h a+da\otimes da)\). Since \(\operatorname{Hess}_h a=-a h\), these are exactly the required blocks. For the map equation put \(D=e^{3a}\sin\vartheta\). Its polar component is
\[
 2\partial_\vartheta(DB_{\vartheta\vartheta})-
 D(\partial_\vartheta B_{\vartheta\vartheta}+
 \csc^2\vartheta\,\partial_\vartheta B_{\varphi\varphi}-3\partial_\vartheta U)=0.
\]
The azimuthal equation follows from angle independence. Smoothness extends the identities across both poles.""")
consequence('97 98',r"""The eigenvalues of \(B\) relative to \(h\) are \(1+a\) and \(1+a+3b\), at least \(3/4\). The external curvature term picks up \(e^{3a}e^{-2a}\), giving
\[
 G_{\!N,3}^{-1}=\frac{4\pi\sinh\epsilon}{\epsilon G_{\!N,5}},\qquad
 \gamma=\log\frac{e^{a(0)}}{e^{a(\pi)}}=2\epsilon=\tfrac12 .
\]
For case 12, \(\Delta_h e^{3a}=3Ue^{3a}\) changes sign. The potential \(-3U\) is positive at the north pole, outside the nonpositive-potential premise. The warp is nonconstant with finite gravitational coupling, including in the Minkowski limit.""")
assume(r"""The solution is classical. Nonlinear stability and a quantum theory of gravity are \textbf{NOT COMPUTED}.""")

section('One space of states and one Hamiltonian')
school()
consequence('96 98 102 103 104',r"""The mobile particles serve as probes. A spin excitation, a boson on the line or a particle in the grid can alter the phase of a probe. With no probe present the other systems can remain in equilibrium, even while the pulse is scheduled. This is how the same law can be tested in a vacuum, in a hot sample and in a scattering experiment.""")
graduate()
assume(r"""Use \(\hbar=1\). On a centered half-open cube of side \(L\) use the unique Loom representatives, up to sets of zero volume. Its spatial measure is \(dX\,dY\,dZ\). Use the ordinary periodic Fourier basis of that measured cube for the material. This choice includes a preferred cut, directions and nonlocal matching at faces. It defines self-adjoint operators by Fourier multiplication. They are not the geometric Laplacian. The spatial labels refer to actual points of the quotient.""")
define(r"""The positive Hilbert space is
\[
 \mathcal H_L=\mathcal F_{\rm mob}\ \widehat\otimes\
 (\mathbb C^2)^{\otimes L}\ \widehat\otimes\
 \mathcal F_{\rm line}\ \widehat\otimes\ \mathcal F_{\rm grid}.
\]
The hat gives a minus sign when two odd factors are exchanged. Fock space means the direct sum of sectors of all particle numbers with Bose or Fermi statistics as specified below. Use the reference generator
\[
 H_{\rm ref}=H_{\rm mob}+H_{\rm spin}+H_{\rm line}+H_{\rm grid}
\]
with identities on unaffected factors. All energies use the microscopic clock \(s\).""")
define(r"""\textbf{Mobile particles.} Use a two-colour scalar multiplet of mass \(m>0\) with both an even Bose and an odd Fermi copy. Each has energy \(\sqrt{m^2+|p|^2}\). Add a charge-one bosonic spin-two multiplet with five spin components and energy \(|p|\). Momenta are \(2\pi\mathbb Z^3/L\). At zero momentum no helicity is assigned. \(H_{\rm mob}\) adds the specified energies. \(N\) now counts all mobile particles. Statistics are microscopic choices, with no assumption of local Lorentz covariance.""")
define(r"""\textbf{Line and grid.} Put spin one-half at the \(L\) integer points of the circle \(X=Y=0\) and a Bose field along the entire circle. The grid has unit spacing in each of \(X,Y,Z\), hence \(L^3\) sites with two fermionic orbitals each. The spectra below fix all three remaining reference terms. Write \(N_B\) for Bose number on the line and \(N_W\) for the grid particle-plus-hole count relative to its filled lower band.""")
consequence('96 102 103 104',r"""One spacing is \(1/L\) in Loom units. At fixed microscopic coordinates, momenta become continuous as \(L\to\infty\). Grid momenta fill a fixed Brillouin cube. A fixed temperature or density below means fixed in microscopic units, not fixed total particle number on a unit circle.""")

section('The coupling that joins the sectors')
school()
tested('97 98 99',r"""Read the clock ratio at the poles. Its logarithm sets a pulse strength. Two passing particles pick up an extra phase determined by their separation along \(Z\). Compare a branch containing one particle to an empty branch. Their relative phase reveals whether the line is empty or holds one boson when the other contributions vanish.""")
graduate()
assume(r"""Use a positive exchange scale \(J\). Define
\[
 C=N_W+N_B+H_{\rm spin}/J,\qquad
 V=\sum_{i<j}w(Z_i-Z_j)+N\,\frac{C}{1+C},\qquad
 w(r)=\tfrac12(1+\cos(2\pi r)).
\]
Here \(i,j\) label mobile particles. The smooth grating has unit period and fits every integer box. At each \(L\) prescribe a coupling to the classical background by
\[
 \lambda(s)=4\gamma\sin^2(2s)\,\mathbf1_{(0,\pi)}(s),\qquad
 \boxed{H_L(s)=H_{\rm ref}+\lambda(s)e^{-isH_{\rm ref}}V e^{isH_{\rm ref}}}.
\]
The dependence on the pole ratio and the conjugation in the laboratory Hamiltonian are design choices. They implement a spatially nonlocal interaction in the interaction picture. Making the sphere unwarped in this rule would switch off both terms of the interaction.""")
consequence('97 98 99 102 103 104',r"""The spin, Bose and grid terms below give \(C\ge0\) commuting with the reference dynamics. At fixed mobile number \(n\), \(0\le V\le n(n-1)/2+n\). The perturbation is bounded in that sector and nonnegative. The smooth multiplier preserves the reference energy domain there. Take the self-adjoint direct sum of these sector Hamiltonians. Substitution in the Schrödinger equation gives
\[
 U_L(s,r)=e^{-isH_{\rm ref}}e^{-i[\Phi(s)-\Phi(r)]V}e^{irH_{\rm ref}},
\quad \Phi(s)=\int_{-\infty}^s\lambda(v)\,dv .
\]
This unitary propagator composes exactly. For \(0<s<\pi\), \(\Phi=s-\sin(4s)/4\), with constant extensions 0 and \(\pi\). In and out comparison relative to \(H_{\rm ref}\) therefore gives \(S_L=e^{-i\pi V}\). Energy can be supplied by the drive.""")
consequence('98 102 103 104',r"""In the joint occupation basis \(N=0,1\) and \(C=0,1\), the interaction phases form the matrix \(\left(\begin{smallmatrix}1&1\\1&-i\end{smallmatrix}\right)\). Its determinant \(-1-i\) rules out a tensor product of separate phases. The \(C=1\) state may be a line boson. A spin excitation of energy \(J\) or one grid excitation gives the same shift. When \(N=0\) the coupling vanishes identically, making the stationary matter sector invariant.""")
consequence('98',r"""At fixed \(N,C\) this extra phase is global. Use a phase reference and an even Bose probe in a normalized massive mode \(f\). Prepare \(|+\rangle=(|0\rangle+|1_f\rangle)/\sqrt2\) and project back onto it after undoing the reference motion. Both probe branches have even fermion parity. The return probability is
\[
 \tfrac14|1+e^{-i\pi C/(1+C)}|^2
 =\begin{cases}1 & C=0,\\ 1/2 & C=1.\end{cases}
\]
Only the sum is resolved. This experiment cannot distinguish sources with equal \(C\).""")
assume(r"""The full evolution uses a preferred time and allows distant couplings. Relativistic microcausality and a closed microscopic source for the drive are not postulates of this effective model.""")

section('Interacting fields and sharp position')
school()
tested('98 99 105',r"""Put two distinguishable colours into narrow packets. A pair that lines up with the grating receives a different phase from a pair displaced by half a period. The four combinations of two packet positions distinguish a real interaction from separate changes to each particle. At the instant the drive starts, the free and interacting fields still coincide.""")
graduate()
level('Case 7. The equal-time map')
consequence('98 99',r"""Take \(C=0\), with the line empty, the spins aligned and no grid excitations. Restrict to even massive particles. Their reference dynamics is free. On two colours with one particle each, the outgoing multiplier is \(M(z,z')=\exp[-i\pi w(z-z')]\). Evaluated with rows \(z=0,1/2\) and columns \(z'=0,1/4\), it gives
\[
 \begin{pmatrix}-1&-i\\1&-i\end{pmatrix},\qquad \det=2i .
\]
A product of one-body phases has rank one. Continuity gives a nonzero minor on open sets, so the conclusion holds for normalizable packets. In particular a product input supported on the four combinations can leave entangled. Smoothness avoids a jump in the pair phase.""")
define(r"""For the two-colour scalar field let \(a(f)\) annihilate the one-particle wavefunction \(f\), antilinearly in \(f\). Use the Hermitian quadrature \(\mathcal A(f)=(a(f)+a^\dagger(f))/\sqrt2\) for every complex spatial test function \(f\) with two components. The two quadratures at \(f,if\) recover both creation and annihilation. They may equivalently be exponentiated to bounded Weyl operators. Use free and interacting Heisenberg evolution from time zero on this same Fock space.""")
consequence('98 99',r"""The common vacuum is fixed. For every \(f\) the time-zero intertwiner is the identity, since \(U_L(0,0)=I\). On this restricted Fock space the quadrature representation is irreducible. An operator commuting with all Weyl operators fixes the vacuum line, the common kernel of all annihilators, and acts by that scalar on all generated finite-particle states. The two-body minor excludes free evolution of the field. This realizes equal-time equivalence with an interaction by giving up the autonomous local Wightman setting.""")
level('Case 9. Spatial localization')
consequence('96 98 105',r"""On one massive particle with \(C=0\), assign to a measurable spatial region \(B\) the multiplication projection \(E(B)=\mathbf1_B\) in the material position representation. It is nonzero for any region of positive measure. It is countably additive in the strong sense and \(E(B)E(D)=E(B\cap D)\). Cube translations \(T_v\psi(r)=\psi(r-v)\) carry it to \(E(B+v)\) modulo the material periods. Time evolution carries it by unitary conjugation. These are sharp position probabilities. General cube shifts are not Loom isometries. """)
consequence('96 98 105',r"""In the limiting Minkowski one-particle sector the commuting translation multipliers are strongly continuous by dominated convergence. For \(u^0>|\mathbf u|\) and \(E_p=\sqrt{m^2+|\mathbf p|^2}\),
\[
 (u^0 E_p)^2-|\mathbf u|^2|\mathbf p|^2
 =(u^0m)^2+[(u^0)^2-|\mathbf u|^2]|\mathbf p|^2>0 .
\]
Thus \(u^0 E_p-\mathbf u\cdot\mathbf p>0\). Orthogonality, translation covariance and the lower bounds hold. By the stated Malament implication, nonzero projections then force failure of spacelike commutativity. This conclusion concerns these projections in the massive sector.""",'Malament theorem as formulated by Halvorson and Clifton, arXiv:quant-ph/0103041','3--5, Theorem (Malament)' )

section('A scattering detector with an exact delay')
school()
consequence('98 99 105',r"""The detector now asks whether a particle has left its original band of momenta. Two colours enter with narrow momentum distributions. Before the pulse, neither can trigger it. The grating then redistributes their longitudinal momenta in opposite steps. The probability of a click ends between \(77.7\) and \(77.8\) percent.""")
figure('loom-sidebands','97 98 99 105',r"""\textbf{Figure 19. Checks 97--99 and 105.} Momentum transfers for the two colours, in units \(2\pi\). The detector accepts every order except zero, including orders beyond the sketch. The outgoing probabilities come from squared Fourier coefficients.""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink]
\fill[mist] (-.5,.1) rectangle (10.5,1.5);
\fill[sand] (4.28,.1) rectangle (5.72,1.5);
\draw[->,slate] (-.75,.8)--(11.3,.8) node[right] {\(n\)};
\foreach \j in {-2,-1,0,1,2}{
\pgfmathsetmacro{\xx}{5+2.2*\j}
\draw[thick,ink] (\xx,.7)--(\xx,.9);
\node[above] at (\xx,1.5) {\(\j\)};
\ifnum\j=0
\node[rust] at (\xx,.38) {Keep};
\else
\node[sea] at (\xx,.38) {Click};
\fi
}
\node[above] at (5,2.05) {Transfer to the first colour};
\draw[->,thick,sea] (5,-.3)--(7.2,-.3) node[midway,below] {\(+2\pi\)};
\draw[->,thick,rust] (5,-.3)--(2.8,-.3) node[midway,below] {\(-2\pi\)};
\node at (5,-1.27) {Paired changes for order \(+1\)};
\end{tikzpicture}""")
graduate()
consequence('98 99 105',r"""For case 8 take the same two-colour sector. Prepare normalized incoming product packets with both longitudinal momenta in \(I=(-\pi/2,\pi/2)\). The fixed positive observable \(A_{\rm out}\) projects onto the first momentum lying outside \(I\). It commutes with \(H_{\rm ref}\). At phase \(\Phi\) the Fourier coefficients of the interaction multiplier are
\[
 c_n=\frac{e^{-i\Phi/2}}{2\pi}\int_0^{2\pi}
     e^{-i(\Phi/2)\cos v}e^{-inv}\,dv .
\]
Each order shifts the momenta by \(+2\pi n,-2\pi n\). All orders are available on the continuum cube, since \(L\) is an integer. Their supports are disjoint and Parseval gives \(\sum_n|c_n|^2=1\). These amplitudes persist as the box grows.""")
consequence('98 105',r"""Only \(n=0\) misses the detector. The mean of an odd cosine power is zero and that of \(\cos^{2j}v\) is \(\binom{2j}{j}/4^j\), by expanding in exponentials. Therefore
\[
 p_{\rm out}=1-J_0(\Phi/2)^2,\qquad
 J_0(\Phi/2)=\sum_{j\ge0}\frac{(-1)^j(\Phi/4)^{2j}}{(j!)^2}.
\]
For \(s\le0\), \(p_{\rm out}=0\). At \(s\ge\pi\) the alternating partial sums through \(j=10,11\) bound it by \(0.777<p_{\rm out}<0.778\). The Hamiltonian is nonnegative at each instant. The missing Hegerfeldt hypothesis is evolution by a single autonomous generator.""")

section('A continuous mixed scattering symmetry')
school()
consequence('98 99 100',r"""Give the two colours opposite displacements across the grating. The scattering operator cannot tell they moved, because the interaction depends only on separation along the grating axis. A particle in a superposition of colours can split into two different positions under this symmetry. Changing the colour basis before the displacement changes the result.""")
graduate()
level('Case 1. Mixing space with colour')
define(r"""In the massive multiplet let \(T_a=\sigma_a\) on colour. Use \(p_X,p_Y\) for transverse momenta. Let \(d\Gamma(A)\) denote the sum of a one-body operator \(A\) over particles with the parity sign for odd operators. Act by zero on other species at the generator level. Put \(M_X=d\Gamma(p_X T_3)\) and \(M_Y=d\Gamma(p_Y T_3)\).""")
consequence('98 99 100',r"""All these generators commute with the free dispersion, \(C\), and \(V\), which is independent of transverse positions and colour. In particular \(e^{-iaM_X}\), \(a\in\mathbb R\), is a strongly continuous product of opposite translations on the two colours. It commutes with the exact in and out map on the full space. On the two-particle channel its symmetry accompanies the explicit nonzero transfers just calculated.""")
consequence('96 100',r"""In the expanding limit let \(J_Z=-i(p_X\partial_{p_Y}-p_Y\partial_{p_X})\) on the massive scalar momenta, summed over particles. This rotation preserves the transverse plane and the grating. On smooth test functions,
\[
 [J_Z,M_X]=iM_Y,\qquad
 [M_X,d\Gamma(T_1)]=2i\,d\Gamma(p_X T_2).
\]
A sum of a colour-independent geometric generator and a momentum-independent colour rotation cannot have the latter bracket. Repeated brackets generate higher powers of momenta. For a normalized example return to a finite box. Take two orthonormal modes with opposite nonzero \(p_X\), equal other momenta and \(|a p_X|=\pi/4\). Equal colour and momentum amplitudes acquire coefficient matrix \((e^{i jk\pi/4}/2)_{j,k=\pm1}\) up to ordering. The reduced matrix is \(I_2/2\). This is continuous mixing on scattering states. Full Lorentz symmetry and analytic wide-angle scattering are absent.""")
level('Case 2. Odd generators')
consequence('93 100',r"""Let \(q=|{\rm odd}\rangle\langle{\rm even}|\) act on the parity copy. For \(A=d\Gamma(p_X q)\), \(B=d\Gamma(T_3 q^\dagger)\),
\[
 \{A,B\}=M_X .
\]
Here \(q\) is a parity-changing matrix, distinct from momentum transfer below. The two products of \(q,q^\dagger\) sum to identity. Different-particle terms cancel with the graded signs. These conserved odd operators, their adjoints and all polynomial transverse-momentum matrices on colour and parity close under graded commutators. Rotations act by derivations. Associativity cancels the six ordered products in graded Jacobi. The common domain is finite-particle smooth packets of bounded transverse momentum. The odd bracket produces a noncentral mixed generator. The conserved algebra lacks the full Poincaré action required by the massive relativistic classification. Odd generators relate sectors, while measurements remain even.""")

section('A charged massless helicity-two state')
school()
consequence('84 98 101',r"""Take one charged spin-two excitation with no other excitations. It moves with energy equal to momentum magnitude. The pair force is absent for one particle. The same excitation still participates in the grating interaction when a second particle is present. Its charge is measured in the preferred frame. Requiring the same current to transform as a Lorentz vector would destroy this construction.""")
graduate()
consequence('96 98 101',r"""Use the \(C=0\) one-particle spin-two sector of the same Hamiltonian. Its dispersion is exactly massless. In the expanding limit identify the flat momentum measure with \(d^3p/((2\pi)^3 2p^0)\) by the unitary change of normalization, \(p^0=|\mathbf p|>0\). Select the helicity \(+2\) line in the five-component symmetric fourth power by \(\epsilon_p=\chi_p^{\otimes4}\), with \(\chi_p\) the normalized positive eigenvector of \(\hat{\mathbf p}\cdot\boldsymbol\sigma\). A rotation about the ray multiplies it by \(e^{-2i\alpha}\) for angle \(\alpha\). Only rotations and the free massless kinematics are needed. The drive singles out an axis.""")
define(r"""Use the following preferred-frame one-body kernels, normally ordered in the incoming and outgoing Fock fields. With \(K=p'+p,\ q=p'-p,\ c=\epsilon_{p'}^\dagger\epsilon_p\), take
\[
 J^\mu=K^\mu c,\qquad T^{\mu\nu}=K^\mu K^\nu c/2 .
\]
They are the scalar plane-wave kernels times identity on the five fixed spin components, evaluated on the helicity line. Spatial integration uses the plane-wave delta function. Use smooth wave packets supported away from zero momentum.""")
consequence('84 98 101',r"""Hermiticity follows by exchange and conjugation. Both divergences vanish in this sector since \(q\cdot K=0\). For \(p=(1,0,0,1)\) and \(p'=(1,\sin\theta,0,\cos\theta)\), the transfer has spacelike squared magnitude \(4\sin^2(\theta/2)\) and \(c=\cos^4(\theta/2)\) in a smooth phase choice. At every nonzero momentum local continuity gives the forward values \(2p^\mu,2p^\mu p^\nu\). The time rows integrate to charge one and momentum \(p^\nu\). Spin-two number commutes with the entire driven evolution. The stress kernel is an asymptotic and one-particle statement. Total energy of the driven matter need not be conserved.""")
consequence('98 101',r"""Charge continuity also has a nonlocal extension during the pulse. In the continuum use equal-time density modes \(\rho_{\mathbf k}\) from \(J^0\) with Fourier convention \(e^{-i\mathbf k\cdot\mathbf x}\). For \(\mathbf k\ne0\) add
\[
 -\frac{\mathbf k}{|\mathbf k|^2}[H_L-H_{\rm ref},\rho_{\mathbf k}]
\]
to the free spatial current mode. Its contraction cancels the extra commutator in \([H_L,\rho_{\mathbf k}]+\mathbf k\cdot\mathbf J_{\mathbf k}=0\). These are matrix elements on finite-particle packets. At zero transfer use conserved total charge. On the single particle with \(C=0\) the correction vanishes.""")
consequence('62 84 101',r"""For opposite rays the overlap vanishes. Under the common transverse boost with hyperbolic cosine \(5/3\), \(|c|^2\) becomes \((16/25)^4\). A helicity phase cannot change zero into this value. Thus both preferred-frame kernels fail precisely the matrix-element covariance needed by Weinberg and Witten. This charged massless mode is a quasiparticle. A locally Lorentz-covariant interacting graviton is \textbf{NOT COMPUTED}.""")

section('A broken continuous symmetry in one dimension')
school()
consequence('96 98 103',r"""Follow just one circle of Loom. With no mobile particles, the pulse leaves the matter on this circle alone. A wave that is constant all the way around it costs zero energy. Waves with any nonzero momentum cost at least a fixed energy. Fill the constant wave coherently. Choosing its phase makes a local field respond to a rotation of that phase, even in a ground state.""")
graduate()
level('Case 4. A stationary vacuum sector')
define(r"""On the line \(X=Y=0\) use the periodic Bose field \(\psi(z)\), with \(z=Z\bmod L\) in microscopic units and \([\psi(z),\psi^\dagger(y)]=\delta_L(z-y)\). Here \(\delta_L\) is the periodic delta distribution. Write \(\Pi_0 f=L^{-1}\int_0^L f(y)\,dy\) for projection onto constants. For \(\Delta>0\) take
\[
 h_B=-\partial_z^2+\Delta(1-\Pi_0),\qquad H_{\rm line}=d\Gamma(h_B).
\]
Its Fourier energies are 0 for \(k=0\), and \(k^2+\Delta\) at \(k=2\pi n/L\), \(n\ne0\). Use canonical field observables including phase-sensitive quadratures. Only fermion parity is superselected here.""")
consequence('98 102 103 104',r"""In the invariant sector \(N=0\), put the spins in their aligned ground state and use the filled grid reference state. The product with a zero-mode coherent state of amplitude \(\sqrt{\rho_* L}e^{i\alpha}\), \(\rho_*>0\), has zero energy. All nonconstant modes are empty. The symmetry \(\psi\mapsto e^{i\alpha}\psi\) is generated, with the appropriate sign convention, by conserved \(N_B\). In a phase-zero ground state and for a real compactly supported test function \(f\) of integral one,
\[
 \langle\psi(f)\rangle=\sqrt{\rho_*},\qquad
 \left.\partial_\alpha\langle e^{i\alpha}\psi(f)\rangle\right|_0=i\sqrt{\rho_*}\ne0 .
\]""")
consequence('98 103',r"""For fixed local smearings the expectations converge. The mean is constant and the centered equal-time correlations are the vacuum ones. The overlap modulus of two phases is \(e^{-\rho_*L(1-\cos(\alpha-\alpha'))}\), tending to zero for distinct phases modulo \(2\pi\). Spatial averages have variance of order \(1/L\), by the canonical commutator. Hence different limiting phases are distinguishable by a macroscopic order parameter. For a fixed compact smear, \(\|\Pi_0 f\|^2=|\int f|^2/L\). The constant component of the evolved smearing thus tends to zero in \(L^2\). The remaining Fourier sums converge on smooth compact smears to propagation with energy \(k^2+\Delta\). The constant mean stays fixed. In each phase the dynamics of the centered field is implemented by the second quantization of this positive dispersion with the fluctuation vacuum at energy zero. This proves the limiting ground-state property without assuming a normalizable constant mode on the infinite line.""")
consequence('103',r"""The \(1+1\) theory conserves number, but the uniform projector couples all pairs. In the density equation it adds \(i\Delta(\psi^\dagger\Pi_0\psi-(\Pi_0\psi)^\dagger\psi)\), integrating to zero by self-adjointness. Coleman's local relativistic current assumptions are absent. The order parameter is genuine, without a claimed relativistic Goldstone pole.""")

section('Magnetization in the same stationary sector')
school()
consequence('82 98 102',r"""Each spin feels every other spin. The strength of a single bond decreases as the circle grows. The total interaction energy can still grow in proportion to the number of spins. Apply a tiny aligning field, take the large-system limit, then remove the field. Most of the magnetization remains at a strictly positive temperature.""")
figure('loom-magnet','82 102',r"""\textbf{Figure 20. Checks 82 and 102.} At \(\beta J=4\) the positive intersection of \(m\) and \(\tanh(2m)\) lies strictly between \(0.957\) and \(0.958\). A positive field selects this branch. The symmetric finite system at zero field has zero mean magnetization.""",r"""
\begin{tikzpicture}[>=Stealth,font=\small\sffamily,text=ink,x=9cm,y=2.65cm]
\draw[->,slate] (0,0)--(1.09,0) node[right] {\(m\)};
\draw[->,slate] (0,0)--(0,1.16);
\draw[slate!35] (0,1) node[left] {1}--(1,1);
\draw[thick,rust] (0,0)--(1,1);
\draw[very thick,sea,domain=0:1,samples=100] plot (\x,{(exp(4*\x)-1)/(exp(4*\x)+1)});
\draw[dashed,slate] (.9575,0)--(.9575,.9575);
\fill[ink] (.9575,.9575) circle (2pt);
\node[below] at (.9575,0) {\(m_*\)};
\node[below] at (0,0) {0};
\node[text=sea] at (.32,.87) {\(\tanh(2m)\)};
\node[text=rust] at (.57,.35) {\(m\)};
\end{tikzpicture}""")
graduate()
define(r"""For case 5 use \(L\) spins one-half with exchange \(P_{ij}\) and total spin \(\mathbf S=\sum_i\boldsymbol\sigma^{(i)}/2\). Set
\[
 H_{\rm spin}=\frac{J}{L}\sum_{i<j}(1-P_{ij})
.\]
Here \(h>0\) denotes a selecting field, distinct from the sphere metric. Add \(-hS_z\) for the equilibrium limit only. The law at zero field is isotropic. """)
consequence('82 102',r"""Use \(P_{ij}=(1+\boldsymbol\sigma^{(i)}\cdot\boldsymbol\sigma^{(j)})/2\). Expanding the total spin square gives
\[
 H_{\rm spin}=\frac JL[(L/2)(L/2+1)-\mathbf S^2].
\]
At maximal spin the energy is zero. Substitution of \(j=L/2-1\) gives \(J\).""")
consequence('82 102',r"""In spin \(j\) the multiplicity is \(\binom Lr-\binom L{r-1}\), \(r=L/2-j\), taking a negative lower index to mean zero. Subtract the dimensions of consecutive fixed-\(S_z\) sectors. This is \(\binom Lr(2j+1)/(L-r+1)\). At fixed \(h>0\) the magnetic weight lies between \(e^{\beta hj}\) and \((2j+1)e^{\beta hj}\). Stirling's formula therefore gives, up to constants and uniformly vanishing terms, the logarithm of the weight per site at \(m=2j/L\),
\[
 F(m)=-\sum_{\pm}\frac{1\pm m}{2}\log\frac{1\pm m}{2}
          +\frac{\beta J}{4}m^2+\frac{\beta h}{2}m .
\]""")
consequence('102',r"""At \(\beta J=4\), \(F'=-\operatorname{arctanh}m+2m+\beta h/2\) first increases and then decreases to minus infinity. The unique maximum attracts the weights exponentially outside every neighborhood, since there are at most \(L+1\) terms. At fixed \(h\), \(j-S_z\) has bounded mean by the geometric tail. Thus \(2\langle S_z\rangle/L\) tends to the maximizer. Sending \(h\downarrow0\) gives the positive root \(m_*\). Long-range exchange changes the Mermin--Wagner hypothesis.""")

section('Thermal coherence on the circle')
school()
consequence('98 103',r"""Use exactly the Bose particles that gave the phase-sensitive vacuum. Now warm them up. The constant wave accepts a number of particles proportional to the length. The other waves carry a finite density. Far apart, the part due to these other waves fades and the constant part remains.""")
graduate()
level('Case 6. Density and order of limits')
assume(r"""Use the same stationary \(N=0\) sector and the same positive inverse temperature \(\beta=4/J\) as for magnetization. Take the line gas grand canonically with
\[
 \mu_L=-\beta^{-1}\log(1+1/(\rho_*L))<0 .
\]
The spin Gibbs state, this Bose state and the neutral reference sector of the grid can coexist. The field selecting the spin phase does not act on the line. No equilibrium assertion is made about a state with a live pulse and mobile particles.""")
consequence('83 98 103',r"""A Fourier mode of energy \(E\) has geometric occupation weights with ratio \(e^{-\beta(E-\mu_L)}\). Its mean is \(1/(e^{\beta(E-\mu_L)}-1)\). In particular \(\langle N_0\rangle=\rho_*L\). At separation \(r\), the one-body correlation is
\[
 G_L(r)=\rho_*+\frac1L\sum_{k=2\pi n/L,\ n\ne0}
 \frac{e^{ikr}}{e^{\beta(\Delta+k^2-\mu_L)}-1}.
\]
The excited summand is bounded in modulus by \(e^{-\beta k^2}/(e^{\beta\Delta}-1)\). At fixed \(r\) the tails are uniformly controlled by Gaussian integrals. On compact momentum intervals ordinary Riemann sums converge. The missing \(k=0\) point costs only \(O(1/L)\) in the excited sum.""")
consequence('103',r"""Expand the limiting denominator in a geometric series. Absolutely summable Gaussian integrals justify interchanging sum and integral. Completing the square gives
\[
 G_\infty(r)=\rho_*+\sum_{\ell=1}^\infty
 \frac{e^{-\ell\beta\Delta-r^2/(4\ell\beta)}}{\sqrt{4\pi\ell\beta}}.
\]
The limiting density is exactly this expression at \(r=0\), finite and positive. Dominated convergence gives
\[
 \boxed{\lim_{|r|\to\infty}\lim_{L\to\infty}G_L(r)=\rho_*>0}.
\]""")
consequence('96 103',r"""At the smallest nonzero momentum the cost above the constant mode is \(\Delta+(2\pi/L)^2\). It stays gapped because the hopping contains the nonlocal kernel \(-\Delta/L\). This violates the soft long-wavelength premise used for the specified Hohenberg fluid. Distances tending to infinity are in the expanding microscopic coordinate. The proper circumference in the original Loom units stays one.""")

section('One chirality in an exact charge sector')
school()
tested('67 85 104',r"""The grid has an odd number of sites in each direction. Increasing that number fills in a cube of wave directions. Two bands touch once at the center. On passing from one face to its identified partner the Hamiltonian jumps. A second crossing is avoided at the price of hopping across many sites.""")
graduate()
level('Case 10. The grid contribution to the common law')
define(r"""Use independent fermions with exact grid charge, one two-component orbital per site in the measured cube. For \(k=2\pi\mathbf j/L\), \(j_i=-(L-1)/2,\ldots,(L-1)/2\), write \(c_k\) for their annihilation column. Put
\[
 h_W(k)=k\cdot\boldsymbol\sigma,\qquad
 H_{\rm grid}=\sum_k c_k^\dagger h_W(k)c_k-E_{\rm sea},\qquad
 E_{\rm sea}=-\sum_k |k|.
\]
Fill the negative band and choose the zero modes empty as the reference. The charge \(Q_W\) is particle number minus its reference value. The operator \(N_W\) counts particles above the sea plus holes, including any occupied zero modes. All other material has zero grid charge.""")
consequence('85 98 104',r"""Since \(h_W^2=|k|^2I_2\) and \(\operatorname{tr}h_W=0\), each nonzero \(k\) has energies \(-|k|,|k|\). Subtraction of \(E_{\rm sea}\) leaves nonnegative excitation energies. Both counters are diagonal in band occupation. Hence \(Q_W\) commutes with \(N_W,H_{\rm ref},V\) and every \(H_L(s)\). The pulse is capable of sensing a grid excitation. It vanishes in the stationary grid experiment with \(N=0\).""")
consequence('85 96 104',r"""The odd grids include \(0\) and exclude the boundary faces. Fourier sums of the bounded multiplier converge on smooth test data to the half-open momentum cube \([-\pi,\pi)^3\). In this exact orbital charge block the only crossing is at \(0\), with coefficient derivative \(I_3\). The signed total is \(+1\). Excitation holes describe the filled band, not an independent second two-band block. In direction \(i\) the limit at \(+\pi\) minus that at \(-\pi\) is \(2\pi\sigma_i\).""")
consequence('67 85 104',r"""With the inverse Fourier convention \(e^{ikr}\), the nonzero axial hopping coefficient is \((-1)^r\sigma_i/(ir)\), by integration by parts. The opposite separation has its adjoint. The operator is bounded as a one-particle Fourier multiplier, despite the long tail. There is no continuous periodic coefficient field to which the Nielsen--Ninomiya cancellation proof could apply. The material lattice and its exact charge survive the limit. No chiral gauge theory is inferred.""")

section('Eleven outcomes and their precise scope')
school()
consequence('96 97 98 99 100 101 102 103 104 105',r"""One experiment cannot be both a zero-temperature ground state and a hot sample. The claim is about one law. Without probes, it permits both the vacuum and the thermal preparations. With probes, the line population, spin exchange energy and grid excitation count enter the same relative phase. The classical background fixes the pulse strength in both descriptions.""")
graduate()
# Each result inherits the exact original theorem locator, even though
# the string positivity case is omitted from this new conjunction.
eleven_cases=[
 (1,'98 99 100','Colour-dependent spatial translations of scattering states.','Preferred axis'),
 (2,'98 100','Odd generators close on a mixed translation.','No full Poincaré group'),
 (3,'62 84 98 101','Charged helicity two with a forward current.','Frame dependence'),
 (4,'98 103','A one-dimensional vacuum with a nonzero phase variation.','Nonlocal dynamics'),
 (5,'82 98 102','Positive magnetization at positive temperature.','Long-range exchange'),
 (6,'83 98 103','A positive limiting field correlation at finite density.','Uniform hopping'),
 (7,'98 99','Equal initial fields with a two-body scattering phase.','Driven field theory'),
 (8,'98 99 105','A dark time interval and a later momentum transfer.','Time dependence'),
 (9,'96 98 105','Sharp spatial projections for a massive excitation.','Spacelike noncommutation'),
 (10,'85 98 104','One positive crossing in the grid charge block.','Discontinuous symbol'),
 (12,'96 97 98','Nonconstant Minkowski warp on the defect.','Positive potential region')]
rows=[('Case','Witness in the grating model','Changed setting')]
entries=[]
for i,ids,result,scope in eleven_cases:
    author=catalog[i-1][0]
    ref=applications[i-1]
    rows.append((str(i),r'\textbf{'+author+r'}\newline '+result,scope+r'\newline Checks '+ids.replace(' ',', ')))
    entries.append(dict(computed(list(map(int,ids.split()))),kind='Eleven outcomes',case=i,
                        reference=ref['reference'],source_page=ref['source_page']))
table(rows,entries)
level('Conclusion under the stated witness rule')
consequence('63 96 97 98 99 100 101 102 103 104 105',r"""\textbf{All eleven witnesses occur in one coupled probe theory when its controlled limits are admitted.} Case 11 was explicitly removed. None of the eleven theorems is contradicted. This claim uses the common generator and background above. It does not describe eleven simultaneous measurements in one finite state.""")
assume(r"""An autonomous microcausal relativistic field theory, a four-dimensional maximally symmetric Loom metric, a self-gravitating quantum completion and empirical agreement are \textbf{NOT COMPUTED}. The construction supplies no evidence for those stronger claims.""")

section('Two different completeness identities')
school()
tested('2 3 10',r"""A matrix unit \(E_{ij}\) has one entry equal to one in row \(i\), column \(j\), and all other entries zero. Knowing a linear formula on every matrix unit determines it on every matrix. A symmetry condition changes which tests suffice. A four by four matrix here is unrestricted. In eight dimensions the form used for measuring lengths restricts the allowed matrices.""")
tested('3',r"""There are also two real octonion products. Change the minus before \(\bar d b\) to a plus. The resulting split product gives \(u_4^2=1\), so \((1+u_4)(1-u_4)=0\). Both factors are nonzero. Their square lengths are zero for the form with four plus and four minus signs.""")
graduate()
tested('1 2 3',r"""Use \(q_{\rm s}=\operatorname{diag}(1,1,1,1,-1,-1,-1,-1)\) in a diagonal basis of each of three distinct eight-dimensional spaces. Set \(T_j=L_{u_j}\) for the split product and \(T_j^\sharp=q_{\rm s} T_j^{\mathsf T}q_{\rm s}\), the adjoint for this form. Label rows and columns from zero in this paragraph. Then
\[
T_i^\sharp T_j+T_j^\sharp T_i=2(q_{\rm s})_{ij}I_8,\qquad
\sum_{j=0}^7 (q_{\rm s})_{jj}T_j M T_j^\sharp=(\operatorname{tr} M)I_8
\quad\text{if }M^{\mathsf T}q_{\rm s}=q_{\rm s}M.
\]
The trace \(\operatorname{tr}\) sums diagonal entries. Test all 36 matrices \(E_{ii}q_{\rm s}\) and \((E_{ij}+E_{ji})q_{\rm s}\) for \(i<j\). For \(M=E_{01}\), the left side has entry \(01\) equal to one while the right side gives zero. This is a counterexample to dropping the hypothesis.""")
tested('1 2',r"""For a column \(v\), set \(M=vv^{\mathsf T}q_{\rm s}\). The map with columns \(T_jv\) multiplies the form by \(v^{\mathsf T}q_{\rm s}v\) by the first identity. For nonzero multiplier it is invertible, and reversing the order of the map and its adjoint gives the same multiplier. The result extends to null \(v\) by polynomial continuity. Combinations of these outer products give precisely the test space above.""")
tested('6',r"""Triality involves three actions on a product. For the ordinary positive form a checked example is \(A_1(xy)=(A_2x)(A_3y)\), with \(A_1=-L_{u_1}\), \(A_3=L_{u_1}\) and \(A_2\) negating only the first two coordinates. Testing all 64 basis pairs proves this example by bilinearity. The trace identity concerns a contraction. A general theorem classifying triality automorphisms is \textbf{NOT COMPUTED} here.""")

section('The six auxiliary directions')
school()
define(r"""A matrix represents a linear operation. A block is a smaller rectangular array inside a matrix. Use capital indices \(A,B=1,\ldots,6\) for auxiliary directions. The first three have positive square and the last three negative square. Write \(g=\operatorname{diag}(1,1,1,-1,-1,-1)\), \(g_A=g_{AA}\). Use off-diagonal blocks so that a product of two generators preserves each half of an eight-entry column. Keep its upper four by four block and call it \(B^{AB}\).""")
tested('8 9',r"""For distinct labels, exchanging the generators reverses the sign. The fifteen ordered choices \(A<B\) give fifteen independent trace-zero blocks. Their trace products make this easy to see. Every off-diagonal pairing is zero and every diagonal pairing is either \(4\) or \(-4\).""")
graduate()
define(r"""Use \(\epsilon\) for the permutation sign in increasing order, zero on repeated labels. Write \(\delta_{ab}=1\) for equal labels and zero otherwise. For \(h=1,2,3\) and \(a,b=1,\ldots,4\), define
\[
(S_h^\pm)_{ab}=-\epsilon_{hab4}\ \pm(\delta_{a4}\delta_{bh}-\delta_{ah}\delta_{b4}),\qquad
\Gamma^h=\begin{pmatrix}0&S_h^+\\-S_h^+&0\end{pmatrix},\quad
\Gamma^{7-h}=\begin{pmatrix}0&S_h^-\\S_h^-&0\end{pmatrix}.
\]
Let \(P^{AB}=\Gamma^A\Gamma^B\) for \(A\ne B\). Set \(V=\Gamma^1\cdots\Gamma^6\), and let \(C\) exchange the two four-entry halves.""")
tested('8 9',r"""With \([A_1,A_2]=A_1A_2-A_2A_1\) and \(\{A_1,A_2\}=A_1A_2+A_2A_1\) for matrices, the tests give
\[
\begin{aligned}
 \{\Gamma^A,\Gamma^B\}&=2g_{AB}I_8,& C\Gamma^A&=-(\Gamma^A)^{\mathsf T}C,\\
 P^{AB}&=\operatorname{diag}(B^{AB},-(B^{AB})^{\mathsf T}),&
 V&=\operatorname{diag}(I_4,-I_4).
\end{aligned}
\]
For ordered pairs the negative trace form has diagonal entries \(4g_Ag_B\), hence six positive and nine negative directions. An overall sign change still leaves both signs.""")
tested('8 9 10',r"""Define \(J=B^{56}\), \(K=B^{64}\), \(N=B^{45}\). Then \(JK=N\). Nash's four-dimensional lemma, tested on all sixteen matrix units, reads
\[
JMJ+KM^{\mathsf T}K+NM^{\mathsf T}N=M-I_4\operatorname{tr} M+J\operatorname{tr}(JM).
\]
Here \(M\) is any real four by four matrix. The identity applies also to skew-symmetric matrices. Taking \(M=J\) gives \(-3J\) on the right since \(J^2=-I_4\) and \(\operatorname{tr}J=0\).""")

section('Local changes of spinor basis')
school()
tested('13',r"""A moving basis contributes a derivative of its own. Suppose a column \(\psi\) changes to \(S\psi\), where \(S\) is an invertible matrix depending on position. Differentiating gives \((dS)\psi+S\,d\psi\). A compensating term must cancel the first summand. Its sign depends on whether the connection is added or subtracted.""")
tested('13',r"""For the convention \(D=d+\Omega\), set \(\Omega'=S\Omega S^{-1}-(dS)S^{-1}\). Multiplying by \(S\psi\) supplies the needed negative term. For \(D=d-\mathcal A\), the same operation requires \(\mathcal A' = S\mathcal A S^{-1}+(dS)S^{-1}\). The check compares the coefficients of the three independent products after expansion.""")
graduate()
assume(r"""In the following comparison \(d_a\) is one differentiating frame direction, \(\lambda_b\) is a four-component Clifford matrix with its frame index lowered, and \(\lambda^e\) uses the inverse frame metric. Use \(\operatorname{tr}(\lambda_b\lambda^e)=4\delta_b^e\) and \(\lambda^{bc}=[\lambda^b,\lambda^c]/2\). Fix the differentiating direction when testing spinor basis changes. If the frame also changes, transform this direction as a covector.""")
tested('13',r"""Differentiate \(SS^{-1}=I\), with \(I\) the identity of the relevant size. It follows that \(S(d_aS^{-1})=-(d_aS)S^{-1}\). Substitution of a plus sign before \(S(d_aS^{-1})\) in the subtraction convention leaves \(2(d_aS)\psi\). This tests the spinor part of Lord's equations (4-14) and (4-31) under the active law.""")
tested('14',r"""Define \(C_{ba}{}^e\) by \(d_a\lambda_b-[\mathcal A_a,\lambda_b]=C_{ba}{}^e\lambda_e\), summing over \(e\) and assuming the left side is in the vector span. Right multiplication by \(\lambda^e\) followed by trace yields
\[
 C_{ba}{}^e=\tfrac14\operatorname{tr}\big((d_a\lambda_b-[\mathcal A_a,\lambda_b])\lambda^e\big).
\]
For \(\mathcal A_a=(g_{\rm L}/2)\sum_{c,d} a_{acd}\lambda^{cd}\) with \(a_{acd}=-a_{adc}\) and coupling \(g_{\rm L}\), both orders of each pair contribute. Using
\([\,\lambda^{cd},\lambda_b\,]=2(\delta_b^d\lambda^c-\delta_b^c\lambda^d)\)
gives \(+2g_{\rm L}a_{ab}{}^e\) in addition to the derivative trace. Summing only \(c<d\) at the same prefactor halves this contribution. The test uses \(\lambda^b=B^{b6}\) in a real frame. A half instead of a quarter on the derivative trace doubles that coefficient.""")


section('From a connection to a metric')
school()
define(r"""A coframe consists of four independent linear measurements on a displacement. Its dual vectors form a frame. Let \(\mu,\nu=0,1,2,3\) label coordinates, time first. Let \(a,b=1,\ldots,4\) label the frame, time last. Set \(g_f=\operatorname{diag}(1,1,1,-1)\) and \(\eta=\operatorname{diag}(1,-1,-1,-1)\). For a length \(\ell>0\) use the rows of \(\ell e\) as coframe when \(e=(e_{a\mu})\) is invertible.""")
tested('12 33',r"""For displacement \(v\), take the time reading squared minus the three space readings squared in \(\ell ev\). The metric is \(G=-\ell^2 e^{\mathsf T}g_f e\). If a nonzero displacement gives all readings zero, the form is degenerate. In that case do not use an inverse metric.""")
graduate()
assume(r"""Choose \(\mathrm{SL}(4,\mathbb R)\times\mathrm{SU}(2)\). Lift \(S\) in the first factor as \(\widehat S=\operatorname{diag}(S,(S^{-1})^{\mathsf T})\) and a trace-zero matrix \(A\) as \(\widehat A=\operatorname{diag}(A,-A^{\mathsf T})\). Prescribe a pair in the simultaneous conjugacy orbit of \(Z=P^{56}\), \(Y=-\ell\Gamma^6\). These are its values in a local basis. No potential selecting this orbit is posited.""")
tested('11 28 54',r"""The infinitesimal stabilizer, the space of generators commuting with a value, has dimension seven for \(Z\), ten for \(Y\) and six for both inside the first factor. The common basis consists of \(P^{ab}\), \(a<b\le4\). The independent compact factor remains free. On a tensor product of a defining or dual spinor with a quaternion the two central minus signs multiply to plus. Distinguish the chosen covering group from its action on these fields.""")
assume(r"""With \(\partial_\mu\) denoting coordinate differentiation choose
\[
\widehat\Omega_\mu=\tfrac12\sum_{a<b\le4}w_{ab\mu}P^{ab}
+\sum_{a=1}^4(e_{a\mu}P^{a5}+f_{a\mu}P^{a6})+b_\mu P^{56}.
\]
Here \(w_{ab\mu}=-w_{ba\mu}\) is the Lorentz connection, \(f\) a second coefficient array and \(b_\mu\) the circle component. Put \(D_\mu Z=\partial_\mu Z+[\widehat\Omega_\mu,Z]\).""")
tested('8 12',r"""At the reference pair \(D_\mu Z=2\sum_a(f_{a\mu}P^{a5}-e_{a\mu}P^{a6})\). Thus
\[
E_\mu=-\tfrac14[D_\mu Z,Y]=\ell\sum_a e_{a\mu}\Gamma^a,\qquad
G_{\mu\nu}=-\tfrac18\operatorname{tr}(E_\mu E_\nu).
\]
Simultaneous conjugation preserves the trace by cyclicity.""")

section('The second array and the matter fields')
school()
tested('12 27 54',r"""Replace \(Y\) by \(-\ell(\cos\phi\,\Gamma^6+\sin\phi\,\Gamma^5)\) for angle \(\phi\). The selected array becomes \(e\cos\phi-f\sin\phi\). Squaring gives a constant part and two terms with twice the angle. This is a decomposition of one metric.""")
tested('6 28',r"""Left multiplication by a quaternion of norm one and right multiplication by another quaternion commute. This permits a prescribed right multiplication in a pair field without choosing a preferred direction for the left action. The existence of a physical paired state is \textbf{NOT COMPUTED}.""")
graduate()
tested('12 27 54',r"""Put \(U_\pm=e\pm if\), \(c_0=(e^{\mathsf T}g_f e+f^{\mathsf T}g_f f)/2\) and \(c_\pm=U_\pm^{\mathsf T}g_f U_\pm/4\). Expanding gives
\[
G=-\ell^2(c_0+\exp(2i\phi)c_++\exp(-2i\phi)c_-).
\]
Under conjugation by \(\exp(\theta Z)\), the commutators rotate \(U_\pm\) by factors \(\exp(\pm2i\theta)\), while \(\phi\) shifts by \(-2\theta\). The phases cancel term by term. The bilinear test uses the axis choices and cosine-sine pair \((3/5,4/5)\).""")
assume(r"""Let \(U\) act by left multiplication by a real unit quaternion. A classical column \(\Upsilon\) stacks blocks \(\psi,\chi\), each with four real spinor labels and four quaternion labels. Its entries anticommute. Use \(S\otimes U\) on \(\psi\) and \((S^{-1})^{\mathsf T}\otimes U\) on \(\chi\), where the tensor product acts on independent labels. Use real left multiplication to represent \(\mathrm{SU}(2)\). Choose \(\Phi=\Phi_0 J\otimes R_q\) in this basis with fixed real \(\Phi_0\), unit real quaternion \(q\) and right multiplication \(R_q\). Transform \(\Phi\) by conjugation with \(S\otimes U\). On the reduced branch the corresponding derivative is \(D_\mu\Phi=\partial_\mu\Phi+[\Omega_\mu\otimes I_4,\Phi]\).""")
tested('6 28 32 54',r"""In \(\chi^{\mathsf T}\Phi\psi\) the factors cancel by \(U^{\mathsf T}U=I_4\) and the inverse spinor actions. In particular \(U R_q U^{-1}=R_q\). This concerns the algebra of a proposed coupling.""")
tested('30 39',r"""For a smooth matrix connection \(\Omega_\mu\) and commuting coordinate derivatives define \(D_\mu=\partial_\mu+\Omega_\mu\) on columns. The product rule cancels derivatives of the test column in the commutator. The multiplying matrix is
\[
F_{\mu\nu}=\partial_\mu\Omega_\nu-\partial_\nu\Omega_\mu+[\Omega_\mu,\Omega_\nu].
\]
The cyclic sum of \(D_\mu F_{\nu\rho}\), with \(D\) acting by commutator on matrices, is zero by the operator Jacobi identity.""")

section('Which action is being varied?')
school()
assume(r"""An action is an integral of a density. Seek fields for which small variations have zero first-order effect on the integral. Set the spinor, compact connection, \(f\) and \(b_\mu\) to zero, keep \(q\) constant and choose \(\det e<0\). Vary \(e,w\) independently away from the boundary. Stationarity against every omitted field is \textbf{NOT COMPUTED} here.""")
tested('15 29 38',r"""Call the total coefficient of the oriented volume \(\det e\) in the reduced density \(\Lambda_v\). Even for a constant frame, changing one nonzero entry can change the determinant. Check \(\Lambda_v\) before discarding this term.""")
graduate()
define(r"""Set \(R_{ab\mu\nu}[w]=\partial_\mu w_{ab\nu}-\partial_\nu w_{ab\mu}+\sum_c g_c(w_{ac\mu}w_{cb\nu}-w_{ac\nu}w_{cb\mu})\). Denote this array by \(R_w\). Put \(B_{e,ab\mu\nu}=e_{a\mu}e_{b\nu}-e_{a\nu}e_{b\mu}\). Define
\[
\mathcal P(X,Y)=\sum_{a,b,c,d,\mu,\nu,\rho,\sigma}
\epsilon_{abcd}\epsilon_{\mu\nu\rho\sigma}X_{ab\mu\nu}Y_{cd\rho\sigma}.
\]
Contract \(\epsilon_{\mu\nu\rho\sigma}\operatorname{tr}(VZ\,\cdot\,)\) with \(k_1\widehat F_{\mu\nu}\widehat F_{\rho\sigma}+k_2\widehat F_{\mu\nu}E_\rho E_\sigma+k_3 E_\mu E_\nu E_\rho E_\sigma\), using real constants \(k_1,k_2,k_3\).""")
tested('9 12 15 16 29 51',r"""The Lorentz curvature contributes \((R_w+4B_e)/4\) with both orders of frame indices summed. Antisymmetrizing \(E_\mu E_\nu\) gives \(\ell^2 B_e/2\) on these bivectors. Their weighted trace is \(8\epsilon_{abcd}\), and \(\mathcal P(B_e,B_e)=96\det e\) by antisymmetry. Including the pair density gives
\[
\begin{aligned}
\mathcal L_{\rm red}&=\tfrac12 k_1\mathcal P(R_w,R_w)+k_R\mathcal P(R_w,B_e)+\Lambda_v\det e,\\
k_R&=4k_1+k_2\ell^2,\\
\Lambda_v&=96(8k_1+4k_2\ell^2+2k_3\ell^4)+128k_\Phi\Phi_0^2\ell^2 .
\end{aligned}
\]""")
tested('12 16',r"""Use pair density \((k_\Phi/2)\sqrt{|\det G|}G^{\mu\nu}\langle D_\mu\Phi,D_\nu\Phi\rangle\) with real coefficient \(k_\Phi\), inverse metric \(G^{\mu\nu}\) and repeated indices summed. The pairing multiplies the spin trace of a product by the quaternion trace of the first transpose times the second. On this branch the bracket is \(64\Phi_0^2(e^{\mathsf T}g_f e)_{\mu\nu}\). Contraction gives \(-256\Phi_0^2/\ell^2\), and \(\sqrt{|\det G|}=-\ell^4\det e\).""")


section('Vacuum equations and curvature signs')
school()
tested('33 38',r"""Define \(\pi\) by the ordered list of values \((1,2,3,0)\) on frame labels \(1,2,3,4\). Put \(\Pi_{a\mu}=\delta_{\pi(a)\mu}\). At \(e=z\Pi\), \(z>0\), with \(w=0\), the determinant is \(-z^4\) and \(G=\ell^2 z^2\eta\). Differentiating the volume density gives \(-4\Lambda_v z^3\). Tune \(\Lambda_v=0\) for this flat branch and take \(\ell z=1\) for proper coordinates.""")
graduate()
tested('17 30 36',r"""Assume \(k_R\ne0\). Put \(e_a=e_{a\mu}dx^\mu\), \(w_{ab}=w_{ab\mu}dx^\mu\), summing repeated coordinate labels. Here \(dx^\mu\) reads one component, \(d\) is exterior differentiation and \(\wedge\) is the alternating product of forms. Define torsion \(T_a=de_a+\sum_b g_b w_{ab}\wedge e_b\). Vary curvature by differentiating the connection variation covariantly. Integration by parts eliminates the curvature-square bulk variation by the cyclic identity. The other term imposes \(T_a\wedge e_b-T_b\wedge e_a=0\). In a coframe basis this system has a verified 24 by 24 left inverse. Thus \(T_a=0\).""")
tested('17',r"""Uniqueness is separate. For a skew connection difference \(A_{abc}=-A_{bac}\) with frame indices lowered, the induced difference is \(T_{abc}=A_{acb}-A_{abc}\). Then \(2A_{abc}=-T_{abc}-T_{bca}+T_{cab}\).""")
tested('15 26 34 52 53',r"""Use coordinate curvature \(R^\rho{}_{\kappa\mu\nu}\) with derivative order \(\partial_\mu\Gamma^\rho_{\nu\kappa}-\partial_\nu\Gamma^\rho_{\mu\kappa}\) plus the matrix commutator in that order. Here the three-index \(\Gamma\) denotes the torsion-free metric connection, \(R_{\kappa\nu}=R^\rho{}_{\kappa\rho\nu}\), \(R=G^{\mu\nu}R_{\mu\nu}\). Antisymmetrization gives \(\mathcal P(R_w,B_e)=8\det(e)(e^{-1})^{\mu a}(e^{-1})^{\nu b}R_{ab\mu\nu}[w]\). Transporting the commutator into frame indices gives the inner contraction \(-\ell^2 R\). The metric density up to the boundary variation is \(\sqrt{|\det G|}(8k_R R/\ell^2-\Lambda_v/\ell^4)\). The tests include all complementary minors of a symbolic coframe.""")
tested('55',r"""Assume the usual metric variation up to a divergence, \(\delta R=R_{\mu\nu}\delta G^{\mu\nu}\) and \(\delta\sqrt{|\det G|}=-\sqrt{|\det G|}G_{\mu\nu}\delta G^{\mu\nu}/2\). The resulting reduced vacuum equation is \(R_{\mu\nu}-G_{\mu\nu}R/2=oG_{\mu\nu}\) with \(o=-\Lambda_v/(16k_R\ell^2)\). Variation of the omitted fields is \textbf{NOT COMPUTED}.""")
tested('34',r"""The coordinate calculation gives \(3(\dot a/a)^2\) for the time component of the Einstein tensor of \(\operatorname{diag}(1,-a^2,-a^2,-a^2)\) with scale factor \(a(t)>0\) and time derivative \(\dot a\). It verifies \(R_{\mu\nu}=-oG_{\mu\nu}\), \(R=-4o\) for \(\operatorname{diag}(F,-1/F,-r^2,-r^2\sin^2\vartheta)\), \(F=1-2m/r-or^2/3\), radius \(r>0\), polar angle \(\vartheta\), length \(m\) and a regular static chart with \(F>0\).""")

section('The classical spinor test')
school()
tested('18 19',r"""A constant coframe has zero ordinary derivative. The connection still contains its frame coefficients. These produce a constant matrix term even when the direct coupling to a prescribed pair is turned off. Its inverse-length scale is \(4/\ell\). A many-particle excitation gap would require comparing energies in a specified state. \textbf{NOT COMPUTED} for this pair field.""")
graduate()
assume(r"""Take \(\ell e=\Pi\), with the other connections and the direct pair coupling zero. Suppress the identity on the quaternion label. The kinetic density for the anticommuting column is \(\Upsilon^{\mathsf T}M^\kappa D_\kappa\Upsilon\) with
\[
 M^\kappa=\sum_{\mu,\nu,\rho}\epsilon_{\mu\nu\rho\kappa}C E_\mu E_\nu E_\rho V,\qquad
 D_\kappa=\partial_\kappa+\ell^{-1}P^{a5},\quad a=\pi^{-1}(\kappa).
\]
There is no sum on this last \(a\). The superscript pair labels a Clifford product. The matrix \(\Pi\) is the reference coframe permutation.""")
tested('18 19',r"""Set \(d^\mu=g_a\Gamma^a Z\) for \(a=\pi^{-1}(\mu)\). The matrices satisfy
\[
\begin{aligned}
 M^\mu&=-6C d^\mu=(M^\mu)^{\mathsf T},&
 (M^\mu P^{a5})^{\mathsf T}&=-M^\mu P^{a5},\\
 \{d^\mu,d^\nu\}&=2\eta^{\mu\nu}I_8,&
 \sum_{\mu=0}^3 d^\mu P^{\pi^{-1}(\mu)5}&=4\Gamma^6 .
\end{aligned}
\]
After integration by parts and exchanging anticommuting variations, the symmetric derivative matrix and skew algebraic matrix each contribute twice. Divide out the common invertible factor to get \((d^\mu\partial_\mu+4\Gamma^6/\ell)\Upsilon=0\).""")
tested('18',r"""The matrix \(\Gamma^6\) commutes with each \(d^\mu\) and squares to \(-I_8\). Multiplying by the operator with opposite mass sign yields the necessary second-order condition \((\eta^{\mu\nu}\partial_\mu\partial_\nu+16/\ell^2)\Upsilon=0\).""")
tested('35',r"""For a tensor with the algebraic Riemann symmetries, lower the first index with the metric. In the reference frame,
\[
\tfrac18 R_{\rho\kappa\mu\nu}d^\mu d^\nu d^\rho d^\kappa=-\tfrac14 R I_8.
\]
The symmetric matrix of antisymmetric pairs has 21 independent entries before one cyclic constraint. The check contracts all 20 basis tensors. A coupled spinor solution, a torsion-induced interaction coefficient and a quantum spectrum are \textbf{NOT COMPUTED}.""")


section('Counting the two tensor waves')
school()
tested('33 37',r"""A plane wave moving along the third axis can stretch the first two axes oppositely or shear them. The two transverse blocks are
\[
 H_+=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad H_\times=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Extend them by zeros on time and the third axis. Both have zero trace. To count waves, first solve the linear equations and then remove disturbances that only change coordinates.""")
graduate()
tested('20 37',r"""For the null covector \(k=(1,0,0,-1)\), write \(h_{\mu\nu}\) for a symmetric amplitude, \(h_{\rm tr}=\eta^{\mu\nu}h_{\mu\nu}\), and raise indices with \(\eta^{-1}\). Replace each derivative by \(k_\mu\) in twice the linearized Ricci tensor. With \(k^2=\eta^{\mu\nu}k_\mu k_\nu\) this gives
\[
 (\mathcal R_k h)_{\mu\nu}=k_\mu k^\rho h_{\rho\nu}+k_\nu k^\rho h_{\rho\mu}
 -k_\mu k_\nu h_{\rm tr}-k^2 h_{\mu\nu}.
\]
The images of symmetric units at \(00,01,02,11\) are independent. The displacements \(k_\mu\xi_\nu+k_\nu\xi_\mu\) for the four coordinate columns \(\xi\), and the two displayed patterns, give six independent kernel elements. The rank is four in a ten-dimensional domain. The quotient has dimension \(6-4=2\).""")
tested('25 33',r"""For amplitudes \(p,c\) put \(h_{\mu\nu}=(pH_++cH_\times)_{\mu\nu}\). If \(e=\Pi/\ell+\tau y\) with small parameter \(\tau\), then \(G=\eta+\tau h+O(\tau^2)\) requires \(y=-\Pi h/(2\ell)\) in the symmetric transverse choice. The original coframe amplitudes give metric amplitudes multiplied by \(-\ell\). Inserting the torsion-free response gives, up to a boundary term,
\[
 \mathcal L_2=-\frac{4k_R}{\ell^2}\big((\partial_0 p)^2-(\partial_3 p)^2+
                    (\partial_0 c)^2-(\partial_3 c)^2\big).
\]
The program evaluates unit coframe gradients and pairwise sums. Converting each squared gradient to metric variables introduces \(1/(4\ell^2)\).""")
tested('25 40',r"""Variation gives \((\partial_0^2-\partial_3^2)p=(\partial_0^2-\partial_3^2)c=0\). Multiplying each velocity by its conjugate momentum and subtracting the density changes both minus signs inside the parentheses to plus signs. The energy of these polarizations is positive for \(k_R<0\) and nonzero derivatives. Positivity for the whole theory is \textbf{NOT COMPUTED}.""")

section('Handedness and the mass question')
school()
tested('23 41',r"""Rotate both transverse axes. A vector turns through the angle of rotation. The two shape patterns mix through twice that angle. The circle rotating the auxiliary directions is a different operation.""")
tested('24',r"""A formula claimed to be invariant for every small coordinate change must pass every example. Two independent examples suffice to rule out two candidate coefficients here. These examples test a universal invariance claim. They do not establish a nonzero variation for every field.""")
graduate()
tested('20 21 22 23 26',r"""Take \(\epsilon_{0123}=1\), positive rotation from axis one toward axis two and phase coordinate \(x^0-x^3\). The rotation generator \(J_\perp\) with entries \(21\) equal to one, \(12\) equal to minus one and others zero gives \([J_\perp,H_+]=2H_\times\), \([J_\perp,H_\times]=-2H_+\). The phases of \(H_+\pm iH_\times\) are \(\exp(\mp2i\theta)\), defining helicities \(\pm2\) here.""")
tested('20 21 22 26',r"""Use twice the linear curvature with derivative factors \(k\),
\[
 2R^{(1)}_{\alpha\beta\mu\nu}=k_\beta k_\mu h_{\alpha\nu}+k_\alpha k_\nu h_{\beta\mu}-k_\beta k_\nu h_{\alpha\mu}-k_\alpha k_\mu h_{\beta\nu}.
\]
All Greek labels here are coordinates. The first-pair dual is
\((\star R^{(1)})_{\mu\nu\rho\sigma}=\epsilon_{\mu\nu\alpha\beta}R^{(1)\alpha\beta}{}_{\rho\sigma}/2\).
Its eigenvalues are \(+i,-i\) in the displayed circular order. For frame labels \(a,b\), the lowered connection curvature is \(-g_a g_b R^{(1)}_{\pi(a)\pi(b)\mu\nu}\) in the unit reference normalization. With these two metric factors, left multiplication of the corresponding bivector sum by \(J\) gives the same eigenvalues.""")
tested('24',r"""Consider only a local quadratic single-metric density \(A h_{\mu\nu}h^{\mu\nu}+B h_{\rm tr}^2\) without derivatives. For \(\delta h_{\mu\nu}=\partial_\mu\xi_\nu+\partial_\nu\xi_\mu\), integration by parts gives
\[
 -4\xi_\nu(A\partial_\mu h^{\mu\nu}+B\partial^\nu h_{\rm tr})
\]
up to a divergence. Set only \(h_{01}=h_{10}\) time dependent, then only \(h_{11}\) time dependent. These isolate \(A\) and \(B\), respectively. The variation coefficients are \((-4,0)\) and \((0,-4)\) before integration by parts. Invariance for all compactly supported variations forces \(A=B=0\). Quantum corrections and theories with extra compensating fields are \textbf{NOT COMPUTED}.""")

section('A rotation through half a right angle')
school()
tested('23 41 50',r'''The first pattern stretches a circle along its horizontal diameter while contracting it along the vertical. Its rotated copy stretches along the rising diagonal and contracts along the falling one. The dashed circle marks the unperturbed shape. The deformation is exaggerated to show the axes.''')
figure('polarizations','23 41 50',r'''\textbf{Figure 21. Checks 23, 41 and 50.} Green marks the expanding axis and orange the contracting axis. The arrow shows the rotation of the expanding axis. This is a schematic of the matrices, with arbitrary amplitude.''',r'''
\begin{tikzpicture}[x=1cm,y=1cm,every node/.style={font=\small\sffamily,text=ink}]
\foreach \offset/\anglevalue in {0/0,7.35/45}{
\begin{scope}[shift={(\offset,0)}]
\draw[slate!35] (-2.65,0)--(2.65,0) (0,-2.4)--(0,2.4);
\draw[slate!70,dashed] (0,0) circle (1.6);
\begin{scope}[rotate=\anglevalue]
\draw[line width=1pt,ink] (0,0) ellipse [x radius=2.22cm,y radius=.98cm];
\draw[sea,line width=1.3pt,{Stealth}-{Stealth}] (-2.18,0)--(2.18,0);
\draw[rust,line width=1.3pt,-{Stealth}] (0,1.58)--(0,1.01);
\draw[rust,line width=1.3pt,-{Stealth}] (0,-1.58)--(0,-1.01);
\end{scope}

\end{scope}}
\node at (0,-2.67) {$H_+$}; \node at (7.35,-2.67) {$H_\times$};
\draw[sea,-{Stealth},thick] (9.23,0) arc[start angle=0,end angle=45,radius=1.88cm];
\node at (9.63,.84) {$45^\circ$};
\end{tikzpicture}''')
graduate()
tested('23 41 50',r'''Put \(S=\left(\begin{smallmatrix}1&-1\\1&1\end{smallmatrix}\right)\). The rotation \(S/\sqrt{2}\) takes the first axis to the upward diagonal. Since \(S H_+ S^{\mathsf T}=2H_\times\), the required angle is \(45^\circ\). The angle in the space of patterns is twice the physical rotation angle.''')
tested('23 41',r'''Writing \(R(\theta)=\exp(\theta J_\perp)\) on the transverse plane, the two commutators integrate to
\[
 R(\theta) H_+R(\theta)^{\mathsf T}=\cos(2\theta)H_++\sin(2\theta)H_\times.
\]
Setting \(2\theta=\pi/2\) gives \(\theta=\pi/4\). The finite test checks the eigenvectors of both matrices and verifies this rotation directly. At \(\theta=\pi/8\) both patterns still have nonzero coefficients. That angle cannot take one pattern to the other.''')
core=body[:]



body=[]
section('Corrections to the research argument')
school()
source('Original manuscript, 1,602 source lines','1--14',r"""The line numbers identify the statements being assessed. A correction can repair an error, add a missing condition or remove a claim whose supporting calculation is absent. A correct formula retained with a narrower scope is identified as such.""")
original('8--23',r"""Line 16 of the abstract proposes that a super-loop can evade no-go theorems without identifying a model that does so. The opening promises two questions but develops only the metric question explicitly. The revision proves the obstruction to group representations and examines every theorem named in the guide. A physical exception from the loop alone remains \textbf{NOT COMPUTED}. The proposal does not attribute these revisions to the original author.""")
original('25--54',r"""The metric construction needs independent coframe readings, and a classical perturbation does not supply a quantum state. State the invertibility assumption before using the inverse. Keep the graviton interpretation conditional. Quantization is \textbf{NOT COMPUTED}.""")
original('58--178',r"""The original loop definition already included both divisions. Keep it. Replace \(\mathbf e_j,\mathbb B_{\rm LL},N_{\rm LL}(x),\mathbb L_{\rm LL}\) by \(u_j,\mathbb O_{\mathbb C},Q(x),\mathcal L\), respectively. Write \(x^{\mathsf T}y\) for the polarized form. Supply the quantifiers, both operators, their inverse equations and a finite table. Specify the central scalar \(i\), distinguish the quadratic norm from a Hermitian length and retain the full norm-one set. Checks 1, 5, 32, 42--44 and 56 give the algebraic tests.""")
original('179--280',r"""Write \(M\) for \(M_{\rm LL}\). The term spinor direction needs an action. Separate the event action, the action on the quaternion subalgebra and the dual action on the second component. Give the tangent-space dimension and the sign obstruction explicitly. Checks 7, 31 and 45--48 make the distinction reproducible.""")
graduate()
original('281--432',r"""Keep independent quaternion factors for the real Euclidean action. Restrict the triality example to its actual three maps. Distinguish a checked product identity from the classification of all triples and the global automorphism statement. These broader classifications are \textbf{NOT COMPUTED} here.""")
original('433--597',r"""A bivector can denote an eight-dimensional product or its upper block. Give the two separate symbols \(P^{AB}\) and \(B^{AB}\). Distinguish group and infinitesimal lifts. The positive connection convention in the input passes check 13. Reversing its derivative sign to match a different convention would spoil covariance. Separate the two spinor blocks from their quaternion multiplicities.""")
original('598--755',r"""Retain the two completeness identities. The split formula assumes self-adjointness for a specified indefinite form. The four-dimensional lemma accepts an arbitrary matrix and transposes two occurrences. Checks 2, 3 and 10 test the distinction. At line 731 the phrase about disjoint linear spans omits their common zero. Check 32 verifies that zero is their only common element.""")

section('Corrections to the physical interpretation')
school()
original('756--878',r"""The text sometimes calls a space of generators a stabilizer. Give dimensions for its Lie algebra inside the split factor, separate the compact action and restrict the basis choice to a local patch. A choice of reference fields is an assumption. Label the rotated coefficients as parts of one metric. Independent charged tensor particles are \textbf{NOT COMPUTED}.""")
original('879--990',r"""The normalization depends on whether antisymmetric pairs occur in both orders. Show the factors of four and two before multiplying the traces. Distinguish the frame-induced test-field mass from a pairing gap. Supply the action and its field restrictions before quoting a result. Global stability and a paired ground state are \textbf{NOT COMPUTED}.""")
original('991--1038',r"""Make the orientation and zero-volume-coefficient condition explicit. Setting a field to zero before variation does not test its own equation. The proposal treats the reduced variational problem as its domain. Consistency of the entire truncation is \textbf{NOT COMPUTED}.""")
graduate()
original('1039--1146',r"""Distinguish the torsion equation from uniqueness of its solution. Specify the curvature order and both metric signs. Check 34 evaluates the two example metrics using coordinate derivatives. The input's claim of two independent geometric derivations is withdrawn. Keep the algebraic spinor contraction separate from an unsolved sourced connection and contact interaction.""")
original('1147--1196',r"""Transversality alone leaves an incomplete count. The null Ricci map and the displacement space determine the two-dimensional quotient in check 37. The coframe amplitudes at lines 1176--1180 differ from metric amplitudes by the factor \(-\ell\) in check 33. The original coefficient applies to its coframe convention. Metric variables require the factor \(1/\ell^2\) in check 25.""")
original('1197--1249',r"""Fix the propagation direction, orientation and both frame conversions before comparing dualities. Keep helicity separate from the circle action. Replace the universal nonzero variation assertion at line 1245 by a test of whether invariance holds for every field. Two independent test variations in check 24 exclude a nontrivial invariant within the stated two-parameter family.""")
original('1256--1440',r"""Remove the unfilled supplementary reference, unconnected observational citation, missing pairing-matrix example and unsupported claim of agreement of three finite-density methods. The statistical distribution, a criterion for superfluidity and the omitted applications are \textbf{NOT COMPUTED}.""")
original('1441--1602',r"""Retire unused symbols for a separate quantized pair model, hidden potentials and neutral matter. Replace the description of 28 historical tests with actual numbered programs and explicit domains. The historical identifiers are not reused as evidence.""")

section('Source conventions for products and spinors')
school()
assume(r"""Read a symbol with its domain. For instance, a bar on a quaternion reverses the signs of its three imaginary basis components. Taking the adjoint of a matrix also changes its row and column positions. Use the operation specified for that input.""")
source('Super-loop avoids No-Go Theorems in High-Energy Physics','1--6',r"""The six-page study guide uses the same printed norm symbol for a quadratic form and its polarization. Reserve \(Q\) for the former, \(x^{\mathsf T}y\) for the bilinear form, \(\mathbb O_{\mathbb C}\) for the ambient algebra and \(\mathcal L\) for the loop. Pages 4--6 define the scope of the twelve comparisons. Separate the two current and momentum results and the three different low-dimensional systems.""")
source('Bryant, Submanifolds and special structures on the octonians','188--193 and 227--228',r"""Bryant writes the doubling element as \(e\) and uses right multiplication for complex structures. Call the doubling direction \(u_4\) and scalar complex multiplication \(i\). Right multiplication by \(u_4\) is a separate operation. Use the convention of the displayed pair product throughout.""")
source('Harvey and Lawson, Calibrated geometries','112--123 and 140--145',r"""The Euclidean real octonions and their calibrated planes use a positive inner product. Restrict that interpretation to the positive real form. The Cayley--Dickson construction and the Moufang identities motivate the product tests. Use \(Q\) with explicit scalar domain, and \(q_{\rm s}\) for the split metric.""")
source('Brown and Gray, Vector cross products','222--228 and 233--236',r"""Their \(X\) for a vector cross product has a specified number of vector arguments. The product of two octonions here includes a scalar part. Reserve \(X\) in the Lorentz action for a Hermitian event matrix. Do not insert a cross product in the division rule.""")
graduate()
source('Lord, The Dirac spinor in six dimensions','765--770 and 774--777',r"""The six-direction example in Lord's introduction uses five positive squares and one negative square. Its four-component spinors do not fix a real form merely by their size. For the present six directions specify \(g\) with three signs of each kind. Use \(\lambda_b\) only in the four-component connection comparison.""")
source('Dirac, A remarkable representation of the 3 + 2 de Sitter group','901--909',r"""Dirac's infinitesimal operators acting on wavefunctions and their group restrictions are different objects from the real matrices \(B^{AB}\) acting on columns. Keep the matrices finite dimensional. No spectrum of the former is assigned to the latter.""")
source('Nash, A new spin-half wave equation','1363--1367',r"""The internal real spinor argument in the infinite-component equation labels a wavefunction. Here \(\Upsilon\) denotes a classical column with anticommuting entries. The inverse-length result is specific to the displayed operator. It is not a transferred eigenvalue from the earlier equation.""")

section('Source conventions for gravitation')
school()
source('Nash, Identities satisfied by the generators of the Dirac algebra','204--209',r"""Nash uses a tilde for transpose, a four by four identity and two-index generators. Use \(\mathsf T,I_4,B^{AB}\), respectively. The singled-out generator \(J=B^{56}\) differs from the fifth eight-dimensional matrix \(\Gamma^5\). Check 10 implements equation (45) on page 207 with both transposes.""")
source('Nash, On the structure of the split octonion algebra','33--38',r"""The paired spin spaces, the vector space and the identity spinor are different inputs. Equations (2.14)--(2.19) restrict the matrices entering the trace formulas. Here \(T_j\) goes from one spin space to the other and \(T_j^\sharp\) returns. A specified diagonal realization avoids treating the ordinary transpose as an indefinite adjoint.""")
source('Nash, Second gravity','042501-5--13 and 042501-20--25',r"""The paper uses \(\sigma\) for the spinor form, also used elsewhere for Pauli matrices. In the split realization choose diagonal bases with form \(q_{\rm s}\). Reserve \(\sigma_j\) for Pauli matrices. Its equations (35)--(37) on page 11 motivate check 2. The gravitational model at the end of that paper is separate from the reduced action assumed here.""")
graduate()
source('Lord, General relativity from gauge invariance','433--438',r"""Reserve \(\mathcal A_a\) for Lord's subtracted connection, \(\Omega_\mu\) for the added connection, and three-index \(\Gamma^\rho_{\mu\nu}\) for coordinate connection coefficients. \(C\) exchanges spinor blocks. \(C_{ba}{}^e\) is a frame coefficient. They carry different index types. Checks 13 and 14 fix the derivative sign and the projection factor under explicitly stated conventions.""")
original('442--508',r"""Use \(g\) with auxiliary indices only in the six-dimensional matrix construction. The letter \(g\) as a complex quaternion occurs locally in the automorphism formula. Reserve \(g_f\) for the first four auxiliary directions and \(G\) for the coordinate metric. Use \(\Pi\) for the frame permutation, \(P^{AB}\) for the Clifford product and \(\mathcal P\) for the double alternating contraction.""")
original('623--755',r"""A generic matrix in a completeness formula has the size prescribed by its formula. \(M(a)\) with an argument is the quaternion matrix map. \(M^\mu\) is a spinor density. The split form \(q_{\rm s}\) and the quaternion orientation \(q\) must never be substituted for each other. The local letters of a definition are bound to that definition.""")
original('1147--1249',r"""Use \(h_{\mu\nu}\) for the metric perturbation and \(h_{\rm tr}\) for its trace. \(H_+,H_\times\) are fixed matrices. Their metric coefficients are \(p,c\). \(J_\perp\) rotates transverse axes. \(J\) acts on a spinor block. Circle angle, spatial rotation angle and phase must be specified by their actions.""")
corrections=body[:]


body=[]
lordref='Lord, General relativity from gauge invariance (1971), Section 4'
# Include the additional label (4-7a) on page 434 as a separate item.
lord_topics=[
'Change of spinor basis','Transformation of the Hermitian basis','Conjugate matrix definition',
'Transformation of the conjugate basis','Block Clifford matrices','Product rule and constants',
'Commutator of frame derivatives','Jacobi condition for frame derivatives',
'Lorentz action on the basis','Infinitesimal two-component generators','Four-component Lorentz action',
'Free spinor equations','Lorentz transformation of the equations','Subtracted spinor derivative',
'Correct derivative sign at fixed direction','Bivector normalization used as input',
'Auxiliary field transformation','Derivative of a lower frame component','Derivative of an upper frame component',
'Compatibility used as projection input','Correct four-component trace projection',
'Transformed derivative trace','Transformation of Clifford matrices','Expansion of transformed trace',
'Skew frame coefficients','Derivative of the volume symbol',
'Spin-two spinor equation','Tensor divergence','Cyclic tensor derivative','Spin-one equation',
'Local spinor transformation','Correct derivative sign for active spinors',
'Auxiliary gauge transformation','Four reference vectors','Contravariant metric',
'Projection of vector components','Frame metric relation','Derivative of the reference vectors',
'Derivative in coordinate components','Commutator in the new basis','Reference basis transformation',
'Integrability condition','Coordinate connection transformation','Symmetric connection part',
'Antisymmetric connection part','Covector derivative commutator','Curvature convention',
'Spinor derivative commutator','Spin curvature coefficients','Jacobi identity of operators',
'Differential curvature identity','Cyclic curvature identity']
numbers=list(range(1,8))+['7a']+list(range(8,52))
assert len(lord_topics)==len(numbers)==52
for half in range(2):
    section(['Lord, Section 4, equations 1 through 25','Lord, Section 4, equations 26 through 51'][half])
    school()
    source(lordref,['433--435','436--438'][half],r"""A printed equation number locates an item. \textbf{NOT COMPUTED} means this work makes no claim to have derived and tested that equation. A check number covers only the operation described in its row.""")
    graduate()
    if not half:
        tested('13 14',r"""The changing derivative direction in (4-14) is factored out for the spinor sign test. Equations (4-15) and (4-19) are inputs to the projection. The check for (4-20) concerns the corrected trace and the explicitly normalized split.""")
    else:
        tested('13 30',r"""For (4-31) use the active spinor law with a fixed frame derivative. For (4-49) expand the three nested commutators in ordered products. Each coefficient cancels. The two subsequent curvature identities require additional steps.""")
    rows=[('Equation','Object or tested correction','Evidence')]
    meta=[]
    for num,topic in list(zip(numbers,lord_topics))[26*half:26*(half+1)]:
        chk={14:13,20:14,31:13,49:30}.get(num)
        page=434 if num=='7a' else 433 if num<=7 else 434 if num<=14 else 435 if num<=25 else 436 if num<=36 else 437 if num<=48 else 438
        rows.append(('4-'+str(num),topic,'Check '+str(chk) if chk else 'NOT COMPUTED'))
        meta.append(computed([chk]) if chk else citation(lordref,str(page)))
    table(rows,meta)
lord=body[:]

body=[]
topics=[
'Both orders of Clifford multiplication','Self-adjoint basis contractions','Counterexample and split zero divisors',
'Three quaternion and octonion products','Polarized Moufang identity','Quaternion actions and a triality triple',
'Event determinant and diagonal action','Clifford relations, exchange form, Pfaffian',
'Volume element and trace pairings','Four-dimensional basic lemma','Stabilizer kernels and constrained vector',
'Frame selection and pair trace','Covariance residual for each sign','Frame trace and bivector coefficient',
'Alternating contractions and determinant','Trace coefficients with denominators cleared',
'Inverse of the connection difference map','Spinor Clifford and mass matrices','Spinor density transpose signs',
'Linear Ricci tensor for both patterns','First-pair dual of metric curvature','Spin curvature dual',
'Transverse rotation commutators','Two algebraic mass variations','Quadratic action on coframe gradients',
'Linearized torsion and frame conversion','Circle expansion in real components','Central sign pairs',
'Oriented volume coefficients','Jacobi coefficients of ordered products','Cancellation of opposite outputs',
'Left and right translations and trace products','First variation at three frame scales',
'Two example geometries and static coefficients','Contraction on algebraic curvature tensors',
'Left inverse of the torsion equations','Null Ricci rank and displacement quotient',
'Determinant variation at the reference frame','Derivative cancellation on a test column',
'Energy and first derivatives of the density','Principal axes and finite rotation',
'Signed quaternion table and two divisions','Conjugation, identity, inverse, alternativity',
'Marked points on the two real curves','Quaternion matrices and determinant',
'Automorphism and central spinor sign','Norm differential and tangent curves',
'Lorentz derivative and its rank','Both bracketings on all basis triples',
'Repeated rotation test for the drawing','Lorentz curvature normalization',
'Complementary minors and cofactor test','Transport and inverse metric contraction',
'Circle generator and quaternion pairing','Reduced vacuum coefficient sign','Division on the finite example',
'Seven quadratic curves in the kernel','Derivative of the product of seven curves',
'Cyclic sum in the Jacobi identity','Odd brackets and their scalar parts',
'Common fixed vectors and the time axis','Vector and tensor rotation weights',
'Counterexample and physical witness conditions','Contraction to the real unit sphere',
'Complex square and squared modulus','Inverse parametrization of a complex conic',
'Jacobian signs of the eight lattice crossings',
'Translation flows and both trace matrices','Reflection products, all quadratic coefficients',
'Sign projections and brackets on distinct axes','Adjoint eigenvector and a nonunitary matrix',
'Rotation and boost derivatives in both actions','Null coordinates and the translation algebra',
'Conjugation reversing the time generator',
'Two associator projections and control','Deck group, coframe and determinant',
'Curvature in an orthonormal frame','Geodesic equations and speed invariant',
'Transport around a square','Half-turn, graded bracket and pair energy',
'Projection and detector overlap','Spin exchange and graph Laplacians',
'Uniform mode and correlation matrix','Boosted polarization and conservation',
'Pauli derivatives and seam jumps','Warped Ricci tensor and matter source',
'Graded exchange and scattering amplitudes','Level-two oscillator constraints and norm',
'Physical form and joint truth table','Quotient sites and half-turn permutation',
'Local spectra, switch and outgoing phases','Detector, joint phase and reduced state',
'Graded charge and occupation algebra','Site exchange and signed channel phase',
'Local commutation, projections and thermal weights',
'Flat defect and expanding-coordinate metric','Warped sphere field equations and signs',
'Joint occupation phase and pulse area','Pair grating and interaction minor',
'Continuous and graded symmetry brackets','Helicity, current and forward normalization',
'Spin counting and equilibrium extrema','Bose occupation, hopping and thermal kernel',
'Grid charge and complete Weyl spectra','Sidebands, projections and witness indices']
assert len(topics)==105
for start in (1,29):
    section('Calculation record, checks '+str(start)+' through '+str(start+27))
    school()
    source('Execution record at '+commit,'All six blocks, entries '+str(start)+' through '+str(start+27),r"""A comparison checks equality of one pair of integers. The last column counts those comparisons per implementation. It does not measure the number of independent proofs.""")
    graduate()
    source('Calculation specification at '+commit,'Common integer comparisons and separate symbolic assertions',r"""The six interpreters agree on every listed count. The independent symbolic calculations in Wolfram are additional assertions. For example, the two coordinate metrics are differentiated symbolically. Those operations are outside the counts.""")
    rows=[('Check','Quantity tested','Comparisons')]
    meta=[]
    for n in range(start,start+28):
        rows.append((str(n),topics[n-1],str(counts['rust'][n])))
        meta.append(computed([n]))
    table(rows,meta)
section('Calculation record, checks 57 through 67')
school()
source('Local verification record at '+commit,'Each implementation, entries 57 through 67',r"""These are the new checks used in comparing the algebra with theorems about physics. Each number counts exact integer comparisons by one implementation. A proof explains how a finite identity can apply to infinitely many inputs. A count of successful comparisons alone cannot do that.""")
rows=[('Check','Quantity tested','Comparisons')]
for n in range(57,68):
    rows.append((str(n),topics[n-1],str(counts['rust'][n])))
table(rows,[computed([n]) for n in range(57,68)])
graduate()
source('Local verification programs and execution at '+commit,'Entries 1 through 67 in each of six implementations, separate symbolic assertions in the Wolfram program',r"""Each of the six implementations completed \textbf{"""+format(sum(counts['rust'][n] for n in range(1,68)),',')+r""" comparisons} across 67 checks. A common arithmetic specification generates the integer instructions. Independently, the Wolfram program multiplies symbolic octonions, verifies the coefficient identity and tangent directions, computes the fixed-space rank and finds the eigenvalues of the rotation generators. It also verifies phase multiplication, the inverse parametrization and the eight Jacobian signs independently.""")
tested('57 58 59 60 61 62 63 64 65 66 67',r"""Checks 65--67 add phase multiplication, the inverse parametrization and an explicit lattice example. The topological steps and the arguments about applicability are deductions from stated premises. Check 63 certifies the truth table alone. It does not decide the premises of any physics theorem. For the loop alone a physical realization of an exception is \textbf{NOT COMPUTED}.""")
level('Source and review record')
source('Owner instruction on no-go theorems, local guide, verification commit and independent review assignments','Study guide pages 4--6, checks 57--67 and project review activity on 24 December 2026',r"""The theorem statements have separate publication and page references. The comparisons use the guide as a list of questions. Later precise formulations are identified for Haag, Hegerfeldt and Malament. The terminology reviewer is /root/terminology. The two text and ledger reviewers are /root/record\_audit and /root/master\_audit. Match their assignments and reports to the project activity.""")
section('Which group can act on particles?')
school()
source('User request on translation groups and the preceding edition at commit a66ccf0f68ba629fe8f3589934f479587db315a5','Proposed context, former page 11, and master provenance, former page 16',r"""The earlier edition explained why a map preserving every loop product loses all information. It left open what happens when transformations are composed freely. The present question concerns exactly that second construction. Changing parentheses in a loop product and composing a list of matrices are different operations.""")
tested('68 69 72 73 74',r"""The larger group contains a copy of the transformations of spacetime. A physical symmetry would also have to act on quantum states. The obstruction concerns extending such an action to the whole group. It places no such restriction on a representation of the Poincaré subgroup alone.""")
graduate()
source('Verification at '+commit,'Six execution records, comparisons 68 through 74',r"""The last column gives the number of integer comparisons in each implementation. Check 69 compares the coefficients of a quadratic polynomial. Check 70 uses all even sign changes. Neither test relies on numerical tolerances.""")
table([('Check','Quantity tested','Comparisons')]+[(str(n),topics[n-1],str(counts['rust'][n])) for n in range(68,75)],
      [computed([n]) for n in range(68,75)])
source('Program sources and recorded verification at '+commit,'Checks 1 through 74 and independent symbolic calculations',r"""Each of the six implementations completed \textbf{"""+format(sum(counts['rust'][n] for n in range(1,75)),',')+r""" comparisons across 74 checks}. The local Wolfram program also constructed both translation families from the product, differentiated the spin action, checked the symbolic finite translations and exponentiated the boost matrices. These additional operations are outside the counts.""")
level('Scope of the proof')
consequence('68 69 70 71 72 73 74',r"""The matrix identities support the reflection, rank, ideal and conjugation arguments. Nonnegative energy is an assumption. Group equality, simplicity and the conclusion \(H=0\) under that assumption are deductions. The result for an embedded Poincaré algebra needs only the specified positive-energy unitary extension. The result for a larger symmetry group also uses the Coleman--Mandula hypotheses. We assume ordinary continuous group actions throughout the scattering discussion.""")
assume(r"""For a proposed interacting theory the spectrum, elastic amplitudes, occurrence of scattering and generator kernels are \textbf{NOT COMPUTED}. The multiplication-group calculation supplies no relativistic scattering operator. Discarding a hypothesis would require a new physical construction and a separate analysis.""")
source('Owner correction of the interpretation of B4, 24 December 2026','Stop at 42c147b, proposal page 17 and corresponding master text',r'''The word “kills” was acceptable in context. Stopping over that word was an editorial mistake. For clarity we spell out both images, the group identity and the zero of the Lie algebra. The revised rule requires review and correction while work continues.''')
source('Project review activity for the multiplication group study','Independent assignments and reviews on 24 December 2026',r"""The terminology reviewer is /root/terminology. The independent text and ledger reviewers are /root/record\_audit and /root/master\_audit. Check those names against their separate assignments and returned findings in the activity record.""")
section('Loom construction and calculation record')
school()
source('Owner request after the B4 correction, author declaration and project activity, 24 December 2026','Construction request and instruction against external lookup',r"""The request supplied the dimension, signature, octonions and twelve questions. The rotating triple, two projections, gluing, metric, name and model choices were developed for this exercise. The author used no external search for this construction. The name identifies this proposal. Historical priority has not been checked.""")
tested('75 76 79',r"""The ingredients play different roles. The symbol \(A(t)\) is an octonion difference, \(n\) counts the winding, \(f(t)\) changes the horizontal direction and \(\theta\) measures vertical displacement. None denotes the earlier gravitational connection or a particle amplitude. The square gives \(n/4\) modulo one, determining \(n\) only modulo four.""")
graduate()
table([('Check','Quantity tested','Comparisons')]+[(str(n),topics[n-1],str(counts['rust'][n])) for n in range(75,89)],
      [computed([n]) for n in range(75,89)])
source('Calculation and run record at '+commit,'Six local executions, checks 1 through 88, with separate Wolfram derivations',r"""Each implementation completed \textbf{"""+format(sum(counts['rust'][n] for n in range(1,89)),',')+r""" integer comparisons across 88 checks}. All six execute the same arithmetic instructions. The separate Wolfram derivation uses the full coordinate metric in four and seven dimensions, differentiates the geodesic Lagrangian and tests polarization, interval, thermal and Fourier identities. It exponentiates exchange and checks the oscillator constraints by polynomial differentiation. The additional symbolic tests are outside the counts.""")
consequence('76 77 78 81 82 83 86',r"""The information in the finite tests varies. Curvature is fixed by polynomial coefficients. A finite chain illustrates the exchange identities. Infinite-volume limits, extension of curves and implications of diffeomorphism invariance require the arguments in the text. No numerical integration, simulation of scattering or experimental input is involved.""")
source('Project activity, construction, compilation and review on 24 December 2026','Verification diagnostics and independent reviewer assignments',r"""Verification first caught a bracket mismatch and then an unsimplified symbolic limit. The correction fixes the bracket, simplifies the difference under positive density and a positive gap, and reports a failing symbolic test before exiting. The reviewers are /root/terminology, /root/record\_audit and /root/master\_audit. Their assignments and replies can be checked in the project activity.""")

source('Independent reviews of the Loom draft and owner-authorized B4 procedure','Review activity on 24 December 2026, geometry, comparison table and construction record',r'''Review distinguished three rulers from one clock, spatial periods from unbounded time, fixed-time shifts from general transport and a superposition from a single translation. The revised measurement specifies its ambiguity modulo four. The Loom metric now has a distinct subscript from Lord's coupling. The lattice multiplier is a Hamiltonian.''')
source('Extension of the first Loom edition at 7e9c7fa and verification at '+commit,'Cases 1, 2 and 11, checks 87 and 88',r'''The first comparison left scattering and a constrained oscillator example open. The extension specifies a switched interaction and a separate oscillator space. Review replaced mere distinctness of the two incident packets with disjoint supports and unit norms, so the two final orders are orthogonal. Neither change enlarges the four-dimensional manifold itself.''')
section('Joint theory and verification record')
school()
source('Owner request for a single physically consistent theory on Loom and the published proposal at 91f424f','Previous proposal pages 8, 24, 36 and 38, 24 December 2026',r"""The earlier study tested several different systems. The new question requires one theory. We kept its twelve requested outcomes, including a physical negative squared norm after the constraints. The earlier study left the joint construction open.""")
consequence('63 88 89',r"""The proof needs only one row. A program also considered all \(2^{12}=4096\) assignments of yes or no to the twelve outcomes. Exactly 2048 obey the single restriction that row 11 be false. Zero of these have twelve yes answers. This counts logical assignments, not possible theories. The reason for setting row 11 false is the positive physical form. It excludes the joint physical realization.""")
graduate()
table([('Check','Quantity tested','Comparisons')]+[(str(n),topics[n-1],str(counts['rust'][n])) for n in range(89,96)],
      [computed([n]) for n in range(89,96)])
source('Common arithmetic program, independent symbolic calculations and recorded execution at '+commit,'All six local run blocks, entries 1 through 95',r"""Each implementation completed \textbf{"""+format(sum(counts['rust'][n] for n in range(1,96)),',')+r""" integer comparisons across 95 checks}. Checks 89--95 add """+format(sum(counts['rust'][n] for n in range(89,96)),',')+r""" per implementation. Separate symbolic checks include satisfiability, curvature substitution, exact integration, the matrix exponential, time-dependent detector and purity identities, and exchange of graded laboratories. The finite matrix tests use local factors. The proof extends them by the tensor product law.""")
level('Design choices and correction')
source('Author construction and project activity on 24 December 2026','New model, initial verification diagnostic, corrected run and review assignments',r"""The fixed geometry, product convention and cases are inherited. The eight placements, channel states, parity, pulse, switch and prepared state are new choices for this investigation. No external search was used. The earlier transport, oscillator and compactification models supply no sectors of this one. The independent reviewers are /root/terminology, /root/record\_audit and /root/master\_audit. Compare their separate assignments and replies in the project activity.""")
consequence('77 91 92',r"""The first symbolic test used coefficient 128 in the curvature product. That gives \(\sin^2(2t)/2\), a quarter of the intended coupling. The corrected coefficient 512 gives pulse area \(\pi\). The six implementations and the independent symbolic test were rerun before reporting the detector probability. No numerical time integrator was used.""",'Project activity on 24 December 2026 and successful local execution at '+commit,'Initial curvature identity failure and corrected verification, checks 91 and 92')
source('Independent wording and evidence reviews for the array, 24 December 2026','Proposal sections on the array, symmetry, detector and verification record',r'''Review clarified that the site exchange is a symmetry and the prescribed drive acts locally. The detector stays fixed as the state changes. Its two defining vectors agree in both occupation number and parity. Each property is stated separately. The revised account assigns the commutation and positivity conclusions to the checked deductions and separates the numerical identity from the history of the correction.''')
assume(r"""No empirical validation or fundamental theory of the apparatus is claimed. A different meaning of physical probability would require its own axioms and tests.""")

section('The eleven-case construction record')
school()
source('Owner revision excluding case 11 and the prior publication at 37ebd8e5ae183c0e29479f9520182396fa5a7db5','Former proposal pages 8, 24, 39 and 44, instructions of 24 December 2026',r"""The owner removed the physical ghost requirement. The previous sign argument no longer decides the question. The original test permits different states, phases and controlled limits of one theory. We retained that rule and the original numbering. The new test requires a witness in every retained row, beyond identifying a missing assumption.""")
consequence('96 97 98 99 102 103 104 105',r"""The earlier examples were separate systems. Here the sphere sets the pulse strength and the interference test reads a function of the sum of three matter contributions. The thermodynamic calculations come from an invariant sector of the coupled dynamics. The old indefinite target tensor, unbounded transport energy and auxiliary oscillator states are not ingredients of this construction.""")
graduate()
table([('Check','Quantity tested','Comparisons')]+[(str(n),topics[n-1],str(counts['rust'][n])) for n in range(96,106)],
      [computed([n]) for n in range(96,106)])
source('Local computation and execution at '+commit,'Common program, six recorded runs and independent Wolfram identities, checks 96 through 105',r"""Each implementation completed \textbf{"""+format(sum(counts['rust'][n] for n in range(1,106)),',')+r""" comparisons in 105 checks}. The ten additional checks account for """+format(sum(counts['rust'][n] for n in range(96,106)),',')+r""". Independent symbolic tests include coordinate Ricci and map equations, the redshift, pulse phase, mixed bracket, helicity limit, spin extrema, thermal kernel, lattice Jacobian and alternating bounds. They are outside the counts. The common integer instructions are shared across all six languages.""")
consequence('97 99 100 102 103 104 105',r"""Finite matrix or grid tests alone cannot establish infinite-system limits. The proofs use the full multiplier, a uniform entropy estimate, Gaussian domination and an exact Fourier series. The four-point transform in check 105 is a separate sampling test. The detector bound uses the continuum Fourier coefficients. The sphere is compact and fixed in microscopic units as the external windows expand.""")
source('Author construction and project activity, 24 December 2026','Model choices, diagnostic history and review assignments',r"""This construction used no external lookup. A sharp trial phase was replaced by a smooth grating to keep the outgoing packets in the energy domain. The redshift coupling, choice of defect, material cut and statistics are assumptions. The case statements retain their original publication locators. The independent reviewers are /root/terminology, /root/record\_audit and /root/master\_audit. Their assignments and responses can be checked in the activity record.""")

source('Independent review and local retest at '+commit,'Grating model, cases 1, 2, 3, 4, 5 and 9 and coupled readout. Project activity on 24 December 2026, initial unsuccessful timelike simplification, positive-root quantifier elimination and corrected six-language rerun, checks 98, 101–103 and 105',r"""Review found a missing phase reference and an ambiguous continuum example. The corrected protocol compares an empty probe branch with one even probe. The translation example uses normalized box modes and the product of displacement with momentum. The exchange identity and gap are now deductions. The graded comparison specifies which spacetime symmetry is absent. The code names the polar direction on the sphere. The longitudinal current correction uses nonzero momentum. At zero momentum we use charge conservation. Checks 98, 101--103 and 105 were extended and rerun. Direct simplification left the timelike inequality undecided. Quantifier elimination with the positive energy root resolved it.""")
checks=body[:]

body=[]
section('Corrections after independent review')
school()
source('Unreleased preliminary draft and independent terminology review on 24 December 2026 and user message authorizing resumption','Opening page, draft generator lines 137--138 and opening paragraph of the resumption message',r"""The first draft gave half the required angle in the introduction. It also described three octonions with an ambiguous expression that could refer to the multiplicative identity. The user authorized resumption after the review stopped the first draft. Both replacements are now part of the opening explanation.""")
tested('23 41 50',r"""The axes of the two tensor patterns differ by \textbf{45 degrees}. A diagonal of a square bisects its vertex angle. The rotation generator mixes the two patterns with twice the angle of the physical axes. The finite rotation verifies the actual axes independently of that explanation.""")
tested('4 43 49',r"""The three factors are \textbf{elements of norm one}. In the basis used here they are \(u_1,u_2,u_4\). Each has one coefficient equal to one and the rest zero. The identity is \(u_0\). Naming the norm condition removes the ambiguity.""")
graduate()
tested('1 5 32 42 43 56',r"""The finite example tests every table entry, every row and every column. The infinite construction requires a different argument. The entries of both translation-inverse products are quadratic polynomials. The diagonal coefficients and all pairwise mixed coefficients give equality for arbitrary complex inputs. Norm composition places every quotient back in the level set. Polarization also proves the Moufang law, which is extra structure beyond the definition of a loop.""")
tested('44 45 46 47 48',r"""The marked points test both real sections of the same complex quadric. The rank calculation concerns the derivative of the subgroup action on Hermitian matrices. The checked automorphism identity is polynomial in quaternion coordinates. Its residual for an unrestricted quaternion is divisible by the quadratic norm minus one. The argument uses no inference from a finite sample to the entire level set.""")
level('Why the squared modulus matters')
source('Second stop record, commit 42c3c6434b3e040a5487b0318a71e196d469901a, and owner authorization to resume','Page 1, citing withheld draft pages 16 and 21, generator line 631',r"""The second review stopped the draft on page 16 of the proposal and page 21 of the master provenance. I had omitted the word “modulus” in the explanation of a complex probability amplitude. The user authorized the correction. Both editions now distinguish the complex square from the squared modulus.""")
tested('65',r"""The star conjugates complex coefficients. The octonion bar leaves those coefficients unchanged. Check 65 tests the real multilinear identity \((za)^*(wb)=(z^*w)(a^*b)\) on the basis \(1,i\) in all four arguments. Taking \(z=w\) and \(a=b\) proves the modulus formula. The independent symbolic test also checks the two squares.""")
level('How to verify the review history')
source('Project review activity, resumed turn','Terminology reviewer creation and follow-up messages',r"""The independent terminology reviewer was created as /root/terminology. Match that name in the creation record, the separate findings and the follow-up reviews of the corrections, diagrams and provenance. Review of wording and review of the claims ledger have separate roles. Neither replaces an execution result.""")
source('Input inventory, exact versions by SHA-256','All pages, extraction and selected visual comparisons',r"""The original input consisted of a six-page guide and ten research papers totaling 267 pages, together with the five pages of project rules and the original manuscript. The review used full-page text extraction, optical character recognition for scanned text and visual inspection of selected equations. This is not a character-by-character verification of every scan.""")
history=body[:]
body=[]
section('Reproducing checks 1 to 105')
school()
source('Local execution record at '+commit,'All six output blocks',r"""This Git commit identifies the original calculation for checks 1 through 105. Each implementation reads the same integer instructions. This tests agreement in arithmetic and evaluation. Separate matrix and polynomial calculations check selected formulas by another route.""")
source('Git commit of the verification programs','Root tree of '+commit,r"""\texttt{"""+commit+'}')
source('Project execution procedure','Verification commands',r"""In the project directory on the specified Mac, run \texttt{make verify} outside the sandbox. It uses the local Python environment, builds and runs Rust through Cargo, builds C with CMake, and also runs C++, Python, Ruby and the local Wolfram kernel. Rule D3 names four languages and requires six. C++ and Ruby complete the six. This is exact algebra. No differential equation integrator is needed.""")
graduate()
source('Project execution procedure','Program compilation and argument contract',r"""Each implementation evaluates \texttt{verify(path)} with one file path. A record has three integers. Operation zero appends a literal. Operations one and two append the sum and product of two numbered entries. A negative operation compares two entries and assigns that comparison to the absolute value of the operation. The first stored entry is numbered one. Failure aborts verification. The six outputs are retained separately within the run record.""")
source('Project execution procedure','Individual Rust commands',r"""For an individual Rust run use the following commands from the project root, in order. The argument after the double hyphen is the generated instruction file. The verification script uses a temporary directory for the same steps.""")

for command in ['source my-venv/bin/activate','python checks/program.py /tmp/context-instructions','cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline','/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions','cd ../..']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Project execution procedure','Shell command')))
source('Build and publication procedure','Registered editions',r'''Run \texttt{make build} to compare the complete sources and the calculation digests with the claims ledger before each typesetting pass. After an intentional reviewed edit, \texttt{python scripts/documents.py --write} regenerates the registered editions. Never use regeneration to bypass review.''')
source('Project publication procedure','Publisher entry points',r'''The command \texttt{make publish} publishes the named deliverables directly to main without force. Use \texttt{make watch} to repeat every 60 seconds. It uses a separate checkout and excludes unrelated local files and deletions.''')
source('Repository organization, main tree at 7f9f3e4e07504f7d03da28f30711e77e148bcfbe and current file inventory, plus the independent reviewer creation and repository review records','Repository root, registered paths and /root/terminology assignment and responses for the reorganization',r"""The repository guide records the transition from the earlier root directory. The current editions and guide belong in \texttt{docs/}, the evidence in \texttt{checks/evidence/}, the maintenance tools in \texttt{scripts/} and the previous stop record in \texttt{archive/}. Use \texttt{make check} to validate the layout, links and texts. The independent terminology reviewer for this transition is /root/terminology.""")
source('Owner request and approval for a mandatory framework, assignment of /root/terminology, original input digest, revised rules and GitHub repository ruleset 30437363','Original HARD-RULES.pdf, pages 1–5, SHA-256 3c6c89a6f5955fc54576ecf143c1c1723c74ee1fb790819ec0ac31cde1f66d0b and revised provisions A4, G1, G2, K1 through K8, ruleset 30437363 and successful protected push 15739fe',r"""The owner made the framework mandatory for OpenAI and Anthropic agents. The source is \texttt{docs/guide/HARD-RULES.tex}. Section K supplies both root instruction files and their common printable edition. The original five-page rules retain their input digest. The updated rules refine B4, add the framework, reformat long commands and identify checks 13 and 14. GitHub now requires the HARD RULES result on the candidate commit under ruleset 30437363. The local check supplements it.""")
operations=body[:]


# Each edition contains the complete argument, illustrations and its own provenance.
# The master leads with the changes and symbol decisions for readers auditing them.
proposal=core+history+corrections+lord+checks+operations
master=history+corrections+core+lord+checks+operations
# Operational record. The command lines use W and K exactly as defined below.
body=[]
section('Local Wolfram startup and recovery')
school()
source('Local verification activity on 24 December 2026','Startup probes and independent full verification runs',r"""Two short tests were intended to check that the launcher could start a local calculation. Both stalled. Work through that launcher stopped. The activity record did not confirm termination of the two original processes after interruption requests. A direct run of the installed kernel completed the full tests. The kernel is the application that evaluates the mathematics.""")
graduate()
source('Local verification activity on 24 December 2026','Commands for startup tests, sessions 44441 and 98233',r"""These are the two probes for the 360-second handoff. The first expression tests a direct evaluation. The temporary file in the second contained \texttt{Print[1+1];}. Its absolute name is historical. The timeout on the second probe did not return a confirmed exit in the session. The process listing was unavailable. No cause is established.""")
for cmd in ['/Applications/WolframScript.app/Contents/MacOS/wolframscript',
            '/Applications/Wolfram.app/Contents/MacOS/WolframKernel']:
    body.append(('Path',r'\texttt{'+('W=' if 'WolframScript' in cmd else 'K=')+cmd+'}',citation('Local Mac startup probes','Launcher and kernel paths')))
for cmd in ["$W -local $K -code '1+1'",r'D=/var/folders/vq/g388v0qd5\_d5r0nyfqyhj4pr0000gn/T',
            'timeout 30 $W -local $K -file $D/tmp.fASQk5tZzr/check.wls']:
    body.append(('Probe',r'\texttt{'+cmd.replace('$',r'\$')+'}',citation('Local diagnostic commands','24 December 2026, expanded shell paths')))
level('How to continue')
source('Successful local run, 24 December 2026','Direct script invocation and verification results',r"""From the project root, activate the local Python environment with \texttt{source my-venv/bin/activate}. Run \texttt{DIRECT\_WOLFRAM\_KERNEL=1 make verify}. This selects the same local Wolfram kernel with its script option. The shell compares all six outputs before replacing the run record. No cloud service is used. For any further launcher diagnosis, use a fresh temporary file and a time limit with a forced stop for that probe alone.""")
level('Provenance')
source('Project activity on 24 December 2026','Local verification logs and project publication diagnostics',r"""The script mode returned the expected integer in a separate startup test. The direct kernel then completed symbolic checks and the common arithmetic program. This resolves the calculation dependency. The original launcher problem remains open. A separate Git transport probe could not resolve github.com. Local checks do not confirm a remote update.""")
handoff=body[:]

# GRAVITY STUDY

# These claim blocks form a standalone edition. Repeat them in the
# master so the assumptions, checks and symbol choices stay together.
body=[]
section('Can a collision reveal an extra gravity mode?')
school()
assume(r"""Keep the usual quantum rules. Change how spacetime bends by including the square of its scalar curvature, a number describing one aspect of the bending at each event. Treat gravity and two kinds of matter as quantum fields. Work close to flat spacetime, at energies where the leading terms are reliable. This is a proposed low-energy model. A complete theory at every energy is \textbf{NOT COMPUTED}.""")
tested('106 107 108 109 110',r"""In this model gravity has a massive vibration called the \textbf{scalaron} alongside two transverse tensor vibrations. Imagine colliding two particles of kind 1 head-on and counting pairs of kind 2. Gravity can transfer energy between the two kinds. At leading order the scalaron changes the pattern of outgoing directions.""")
define(r"""Let \(\theta\) be the angle from a beam to an outgoing particle and \(x=\cos\theta\). The quantity \(s\) is the square of the total energy in the frame where the beams balance. Write \(M_s\) for the scalaron mass, \(r_s=s/M_s^2\), and \(D_s(x)\) for the differential cross section, which measures scattering per unit solid angle. Use units with light speed and the reduced Planck constant equal to one.""")
figure('gravity-angles','109 110 111',r"""\textbf{Angular prediction. Checks 109--111.} Each curve is divided by its own value at a right angle. The ends are the beam directions. Exchanging the outgoing particles sends \(x\) to \(-x\) and leaves the shape unchanged. These curves show calculated shapes, with no experimental points.""",r"""
\begin{tikzpicture}[x=5.5cm,y=3.7cm,font=\sffamily\small]
\foreach \y/\l in {0/0,.5/0.5,1/1}{
 \draw[slate!23] (-1,\y)--(1,\y);
 \node[left,slate] at (-1,\y){\l};}
\draw[slate] (-1,1.06)--(-1,0)--(1,0);
\foreach \x/\l in {-1/-1,-.5/-0.5,0/0,.5/0.5,1/1}
 \node[below,slate] at (\x,0){$\l$};
\node[above right,ink] at (-1,1.04){$D_s(x)/D_s(0)$};
\node[below,ink] at (0,-.11){Direction $x=\cos\theta$};
\draw[sea,very thick,domain=-1:1,samples=81] plot (\x,{(1-.6*\x*\x)^2});
\draw[rust,thick,dashed,domain=-1:1,samples=81] plot (\x,{(1-\x*\x)^2});
\fill[sea] (1,.16) circle (2pt) node[right] {$4/25$};
\node[sea,anchor=west] at (.52,.93){$r_s=1/2$};
\draw[sea] (.65,.85)--(.65,.558);
\node[rust,anchor=east] at (.71,.19){Einstein limit};
\draw[rust] (.71,.19)--(.82,.107);
\end{tikzpicture}""")
graduate()
tested('110 111',r"""For two distinct massless real scalar species with minimal gravitational coupling, at \(s=M_s^2/2\) the forward value divided by the sideways value is
\[
\frac{D_s(1)}{D_s(0)}=\frac{4}{25}.
\]
In the Einstein limit this ratio is zero for this channel at tree level. Tree level means that the calculation uses diagrams without a closed sequence of internal propagators. The ratios concern pointwise angular densities. Finite detector bins would require angular integration.""")
assume(r"""The scalaron lies well below the cutoff, the energy where the chosen expansion loses accuracy. Higher-order interactions are small over the comparison range. The numerical benchmark illustrates a hypothesis. The mass, experimental feasibility and evidence that nature selects this model are \textbf{NOT COMPUTED}.""")

section('Change the gravitational action')
school()
define(r"""An action assigns a number to a history of the fields. The classical equations require its first change to vanish under small variations that vanish near the boundary. In the formula below \(R\) is scalar curvature.""")
tested('106',r"""The \(R^2\) term changes the equation. We can identify the extra mode in two ways. One uses the trace, a sum of components of the field equation. The other rewrites the curvature square using a new variable. Both give the same mass \(M_s\).""")
graduate()
define(r"""Use four coordinates \(x^\mu\), with Greek indices from 0 through 3 summed when repeated in opposite positions. The matter metric \(G_J\) has signature \((+---)\). For a metric \(g\) write \(dV_g=d^4x\sqrt{|\det g|}\), \((\partial u)_g^2=g^{\mu\nu}\partial_\mu u\,\partial_\nu u\), with \(g^{\mu\nu}\) its inverse. Use the torsion-free metric derivative \(\nabla\), \(\Box_g=\nabla_\mu\nabla^\mu\) and \([\nabla_\mu,\nabla_\nu]v^\rho=R^\rho{}_{\lambda\mu\nu}v^\lambda\) on vectors. Contract \(R_{\lambda\nu}=R^\rho{}_{\lambda\rho\nu}\), \(R=g^{\lambda\nu}R_{\lambda\nu}\). Subscripts on curvature select the metric.""")
assume(r"""Set \(\kappa_g^2=32\pi G_N>0\) with Newton constant \(G_N\), and choose \(\kappa_g,M_s>0\). With zero vacuum term take the following leading action for real fields \(\varphi_1,\varphi_2\).
\[
 S_J=\int dV_{G_J}\left[-\frac{2}{\kappa_g^2} f(R_J)
       +\frac12\sum_{a=1}^2(\partial\varphi_a)_{G_J}^2\right],
 \qquad f(R)=R-\frac{R^2}{6M_s^2}.
\]
Keep the curvature square dynamically. Assume independent constant shifts and sign changes of each matter field and neglect other local operators at this order.""")
assume(r"""Use the metric variation identity below with \(g=G_J\), \(F=df/dR\). The tensor \(T_{\mu\nu}\) is twice the variation of the matter action with respect to the inverse metric per unit invariant volume. Boundary variations are discarded.
\[
 \delta\!\int dV_g f(R)=\int dV_g\,\mathcal E_{\mu\nu}\,\delta g^{\mu\nu},\qquad
 \mathcal E_{\mu\nu}=F R_{\mu\nu}-\tfrac12 g_{\mu\nu} f
 +(g_{\mu\nu}\Box_g-\nabla_\mu\nabla_\nu)F .
\]""")
tested('106',r"""Stationarity gives \(\mathcal E_{\mu\nu}=\kappa_g^2 T_{\mu\nu}/4=8\pi G_N T_{\mu\nu}\). For \(f=R\) the left side is \(R_{\mu\nu}-g_{\mu\nu}R/2\), Einstein's tensor. For the quadratic choice, contraction in vacuum gives
\[
 0=F R-2f+3\Box_g F=-R-\Box_g R/M_s^2,
 \qquad (\Box_g+M_s^2)R=0 .
\]
The zero on the left assumes zero source. A matter trace would source this equation.""")

section('Make the additional field explicit')
school()
tested('106',r"""Replace a square by a simpler expression with an adjustable variable \(F\). Solving for that variable puts back exactly what was removed. After a change of the metric used to measure lengths, the derivatives of \(F\) describe a propagating field. Its potential energy has a minimum at the flat vacuum.""")
graduate()
tested('106',r"""Inside the gravitational term replace \(f(R_J)\) by
\[
 F R_J+\tfrac32 M_s^2(F-1)^2.
\]
Varying \(F\) gives \(R_J+3M_s^2(F-1)=0\). Substitution yields the original \(f\). On the branch \(F>0\) define the Einstein metric \(G_E=F G_J\), the scalaron \(\chi=\sqrt6\log F/\kappa_g\) and \(b_g=\kappa_g/\sqrt6\).""")
assume(r"""Use the four-dimensional conformal identities
\[
 dV_{G_J}=F^{-2}dV_{G_E},\quad G_J^{\mu\nu}=F G_E^{\mu\nu},\quad
 R_J=F\left[R_E+3\Box_{G_E}\log F-\tfrac32(\partial\log F)_{G_E}^2\right].
\]
Take fields and boundary terms such that the integrated wave operator on \(\log F\) can be dropped. Quantize perturbatively in the Einstein variables. Equivalence of arbitrary quantum measures is \textbf{NOT COMPUTED}.""")
tested('106',r"""The remaining factors of \(F\) give the action and scalar potential
\[
\begin{aligned}
S_E&=\int dV_{G_E}\left[-\frac{2R_E}{\kappa_g^2}
 +\frac12(\partial\chi)_{G_E}^2-V_s(\chi)
 +\frac{e^{-b_g\chi}}2\sum_{a=1}^2(\partial\varphi_a)_{G_E}^2\right],\\
V_s(\chi)&=\frac{3M_s^2}{\kappa_g^2}(1-e^{-b_g\chi})^2 .
\end{aligned}
\]
The coefficient \(3 b_g^2/\kappa_g^2=1/2\) fixes the kinetic sign. At \(\chi=0\), \(V_s=V_s'=0\) and \(V_s''=M_s^2\), where primes denote derivatives with respect to \(\chi\). The factor \(e^{-b_g\chi}\) has derivative \(-b_g\) there. This fixes the coupling used in the collision.""")
level('Where the approximation enters')
assume(r"""Treat this as an effective field theory, an expansion valid below an assumed cutoff \(\Lambda_{\rm cut}\). Use \(0<s\le M_s^2/2\), \(M_s\ll\Lambda_{\rm cut}\) and \(\kappa_g^2s\ll1\). Assume a power counting in which all remaining symmetry-allowed local terms are subleading here. Include them as counterterms when going to higher orders. Their finite coefficients, the region near the scalaron resonance and a short-distance completion are \textbf{NOT COMPUTED}.""")

section('What is second quantized?')
school()
define(r"""One field can carry zero, one or many quanta. A creation operator adds one quantum in a chosen wave mode. Its adjoint removes one with a weight set by the occupation number. A state is a superposition of occupation patterns. The vacuum is the state with no quanta in any of the free modes.""")
tested('107',r"""Represent a state of \(n\) quanta by the unnormalized monomial \(z^n\). Multiplication by \(z\) creates and differentiation removes. On the vacuum \(1\), two creations followed by two removals give \(d^2z^2/dz^2=2\). This counts the two ways to remove a pair. The number 2 here is a matrix element in this basis, not a probability.""")
graduate()
assume(r"""Use the Minkowski background \(\eta=\operatorname{diag}(1,-1,-1,-1)\) and write \(G_E=\eta+h\) with \(h=\kappa_g\gamma^{(g)}\). Quantize the two transverse tensor polarizations of the canonical field \(\gamma^{(g)}\), the scalaron and both matter species. For the free expansion use mode labels \(A=+,\times,\chi,1,2\), masses \(m_\chi=M_s\) and all other \(m_A=0\). The scalaron denotes a free perturbative mode. Exact stability is \textbf{NOT COMPUTED}.""")
define(r"""For spatial momentum \(\mathbf p\), set \(\omega_A=\sqrt{|\mathbf p|^2+m_A^2}\), \(p\cdot x=\omega_A x^0-\mathbf p\cdot\mathbf x\) and \(d\Pi_A=d^3\mathbf p/[(2\pi)^3 2\omega_A]\). The dot on spatial vectors is Euclidean. The symbol \(i\) squares to \(-1\), and \(\dagger\) means adjoint.""")
assume(r"""Use bosonic Fock space, the direct sum of symmetric many-particle spaces. Let \(a_A\) annihilate the vacuum and \(a_A^\dagger\) create a quantum. With \([U,V]=UV-VU\), label delta \(\delta_{AB}\) and spatial Dirac delta \(\delta^3\), impose
\[
 [a_A(\mathbf p),a_B^\dagger(\mathbf k)]
  =(2\pi)^3 2\omega_A\delta_{AB}\delta^3(\mathbf p-\mathbf k).
\]
Annihilators commute with each other, as do creators. For \(X_\chi=\chi\) and \(X_a=\varphi_a\) with \(a=1,2\), use the free field expansion
\[
 \widehat X_A(x)=\int d\Pi_A\big[a_A(\mathbf p)e^{-ip\cdot x}
             +a_A^\dagger(\mathbf p)e^{ip\cdot x}\big] .
\]
For the radiative tensor, multiply each annihilation term by its direction-dependent unit polarization tensor and the creation term by its complex conjugate, then sum over \(+,\times\).""")
tested('107',r"""For one normalized wave packet take \(\langle z^m,z^n\rangle=n!\delta_{mn}\), where \(n!\) is the factorial. Differentiation and multiplication are adjoints in this norm. Their commutator is one and \(z\,d/dz\) has eigenvalue \(n\). A finite test retaining \(N\) states gives \(1-N\) on the top state. The exact identity uses unrestricted polynomials. Each time factor solves the mode equation \((\partial_0^2+\omega_A^2)X=0\).""")

section('Two tensor polarizations and a virtual exchange')
school()
tested('108',r"""A tensor wave moving along the third spatial axis can stretch two perpendicular directions oppositely or shear them. The two patterns below are the two independent ways that a conserved source couples at the massless pole. A pole is a singular factor in a propagator, the rule for carrying an excitation from one interaction to another.""")
graduate()
define(r"""Raise and lower flat indices with \(\eta\). Define \(U:V=U^{\mu\nu}V_{\mu\nu}\), \({\rm tr}_\eta U=\eta_{\mu\nu}U^{\mu\nu}\). In the plane of axes 1 and 2 use the following blocks, extended by zeros along time and axis 3.
\[
 H_+=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 H_\times=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 e_\lambda=H_\lambda/\sqrt2\quad(\lambda=+,\times).
\]""")
assume(r"""Use the perturbative scattering prescription around flat spacetime. Use de Donder gauge \(\partial^\mu\gamma^{(g)}_{\mu\nu}=\partial_\nu{\rm tr}_\eta\gamma^{(g)}/2\), with gauge fixing and the corresponding Faddeev--Popov determinant in the path integral. The determinant accounts for the gauge orbit measure. Take the graviton propagator contracted with symmetric sources \(U,V\) and the scalaron propagator to be
\[
 \frac{i\,\mathcal P_g(U,V)}{q^2+i0},\quad
 \mathcal P_g(U,V)=U:V-\tfrac12{\rm tr}_\eta U\,{\rm tr}_\eta V,\qquad
 \frac{i}{q^2-M_s^2+i0}.
\]
Here \(q\) is the four-momentum carried between vertices, \(q^2=q\cdot q\), and \(i0\) is the positive infinitesimal imaginary displacement. These covariant rules are inputs. A derivation of the full gauge-fixed quantum measure is \textbf{NOT COMPUTED}.""")
tested('108',r"""At \(q=(1,0,0,1)\), source conservation \(q_\mu U^{\mu\nu}=0\) equates rows 0 and 3. Symmetry equates the corresponding columns. Do the same for \(V\). The remaining terms are
\[
 \mathcal P_g(U,V)=\tfrac12(U^{11}-U^{22})(V^{11}-V^{22})+2U^{12}V^{12}
 =\sum_{\lambda=+,\times}(U:e_\lambda)(V:e_\lambda).
\]
The six independent symmetric sources span this constrained space. Their pairwise contractions test the bilinear identity. Each \(e_\lambda\) has unit norm and the two are orthogonal.""")
consequence('108 109',r"""For \(V=U^*\), where the star conjugates entries, the numerator \(\mathcal P_g(U,U^*)\) is a sum of two squared moduli. In the collision the exchanged momentum is timelike, \(q^2=s>0\). There we use the covariant numerator. Substituting only the two on-shell patterns into that exchange would apply the null-momentum identity outside its domain.""")

section('One collision, two quantum amplitudes')
school()
tested('109 110',r"""Two particles can disappear from one field and two can appear in another. The two possible mediators lead to the same final state. Add their amplitudes before taking the squared modulus. At exactly zero angle the tensor-exchange diagram gives zero. Only the scalaron diagram contributes to this forward amplitude at the stated order.""")
graduate()
define(r"""Write \(11\to22\) for \(\varphi_1\varphi_1\to\varphi_2\varphi_2\). With \(E=\sqrt{s}/2\), choose four-momenta
\[
 p_{1,2}=E(1,0,0,\pm1),\qquad
 p_{3,4}=E(1,\pm\sqrt{1-x^2},0,\pm x).
\]
The first sign in each pair goes with the first index. For incoming momenta \(a,b\) at one vertex set
\[
 W^{\mu\nu}(a,b)=a^\mu b^\nu+b^\mu a^\nu-\eta^{\mu\nu}a\cdot b,\qquad
 W_i=W(p_1,p_2),\quad W_f=W(-p_3,-p_4).
\]""")
assume(r"""Use plane waves \(e^{-ip\cdot x}\), weight \(e^{iS_E}\) and define \(i\mathcal M\) as the connected scattering coefficient after removing the overall four-momentum delta factor. At the order retained include the two exchange diagrams. Use \(\delta\sqrt{|\det G_E|}={\rm tr}_\eta h/2\) and \(\delta G_E^{\mu\nu}=-h^{\mu\nu}\) to first order about \(\eta\).""")
tested('106 109',r"""Taking the term bilinear in two incoming waves of the same species gives vertices \(i\kappa_g W^{\mu\nu}/2\) and \(i b_g\,a\cdot b\). The two derivatives contribute \((-i)^2\). The scalaron vertex uses the derivative of \(e^{-b_g\chi}\). For \(q=p_1+p_2=p_3+p_4\) all four external squares are zero and
\[
 q_\mu W_i^{\mu\nu}=q_\mu W_f^{\mu\nu}=0,\qquad
 {\rm tr}_\eta W_i={\rm tr}_\eta W_f=-s,\qquad
 \mathcal P_g(W_i,W_f)=-s^2(1-x^2)/4 .
\]""")
tested('109 110',r"""Multiplying each pair of vertices by its propagator and dividing by \(i\) gives, away from the poles,
\[
\begin{aligned}
 \mathcal M_g&=-\frac{\kappa_g^2}{4s}\mathcal P_g(W_i,W_f)
       =\frac{\kappa_g^2s}{16}(1-x^2),&
 \mathcal M_\chi&=-\frac{b_g^2s^2}{4(s-M_s^2)},\\
 \mathcal M_{\rm tree}&=\mathcal M_g+\mathcal M_\chi
       =C_s[B_s-P_2(x)],&
 C_s&=\frac{\kappa_g^2s}{24},\qquad B_s=\frac{1}{1-r_s}.
\end{aligned}
\]
Here \(P_2(x)=(3x^2-1)/2\) is the second Legendre polynomial. At fixed \(s\), sending \(M_s^2\) formally to infinity recovers \(\mathcal M_g\). Sending \(\kappa_g\) to zero removes the exchange amplitude.""")

section('From an amplitude to a measurable rate')
school()
tested('110 111 112',r"""A cross section is an effective area. A differential cross section tells us how that area is distributed over directions. Measuring the same collision at two angles cancels an overall factor. That is why a shape can give information about a mass even when the overall scale is uncertain. We assume a probability-conservation rule that relates forward scattering to a sum over possible outcomes. We calculate the term for a pair of kind 2.""")
graduate()
assume(r"""Use relativistically normalized incoming states, flux \(2s\) and massless two-body phase space \(d\Phi_2=d\Omega/(32\pi^2)\), including the four-momentum delta factor in the definition of phase space. A solid angle element is \(d\Omega=d\phi\,dx\) with azimuth \(\phi\) and \(x\) increasing from \(-1\) to 1. Integrate over the whole sphere and divide by \(2!\) for the identical 22 pair.""")
tested('110 111',r"""With \(\sigma_{22}\) the cross section for \(11\to22\), the leading result is
\[
 D_s(x)=\frac{d\sigma_{22}}{d\Omega}
 =\frac{1}{2s}\,\frac{1}{2!}\,\frac{|\mathcal M_{\rm tree}|^2}{32\pi^2}
 =\frac{C_s^2}{128\pi^2s}[B_s-P_2(x)]^2 .
\]
Define the angular average by \(\langle u\rangle=\tfrac12\int_{-1}^1u(x)\,dx\). The averages of \(1,x^2,x^4\) are \(1,1/3,1/5\). Thus \(\langle P_2\rangle=0\) and \(\langle P_2^2\rangle=1/5\). Integrating gives
\[
 \sigma_{22}=\frac{C_s^2}{32\pi s}(B_s^2+1/5).
\]
The interference between the constant and \(P_2\) parts integrates to zero. The constant part includes a contribution from Einstein exchange.""")
level('A quantum consistency condition')
assume(r"""Assume the perturbative optical theorem, which relates the imaginary part of forward elastic scattering to a sum over physical intermediate states. A cut selects a term in that sum by putting the indicated particles on their mass shells. Use this rule to predict the contribution required from a pair of kind 2 to \(11\to11\) at fourth order in \(\kappa_g\).""")
tested('111',r"""Writing \({\rm Im}\) for the imaginary part, this single contribution is
\[
 \left.2\,{\rm Im}\,\mathcal M_{11\to11}^{(1)}(s,0^\circ)\right|_{22}
 =\frac{1}{2!}\int d\Phi_2\,|\mathcal M_{\rm tree}|^2
 =\frac{C_s^2}{16\pi}(B_s^2+1/5)=2s\sigma_{22}.
\]
Here the superscript \((1)\) denotes one loop and \(0^\circ\) specifies the forward angle. The calculation evaluates the right-hand integral. An independent loop evaluation, cuts through gravitons, the full forward limit with long-range contributions and a proof of unitarity are \textbf{NOT COMPUTED}.""")

section('A test that can fail at a second energy')
school()
tested('110 112',r"""If one unknown mass sets the shape, inferring it at two beam energies should give the same answer. A different interaction can pass an angular test at a single energy. The example below shows how changing the beam energy can expose that ambiguity.""")
graduate()
tested('110 112',r"""Below the resonance in our range the amplitude is real and positive. Write \(Y_s(x)=\sqrt{D_s(x)}\) and \(y_s=Y_s(1)/Y_s(0)\). Then
\[
 y_s=\frac{B_s-1}{B_s+1/2}=\frac{2r_s}{3-r_s},\qquad
 \widehat M_s^2(s)=\frac{s(2+y_s)}{3y_s},\qquad
 2Y_s(1/\sqrt2)=Y_s(0)+Y_s(1).
\]
The inferred mass squared \(\widehat M_s^2\) requires \(y_s>0\). The midpoint identity follows because \(Y_s\) is linear in \(x^2\) plus a constant. The normalized curve is \([1-(1-y_s)x^2]^2\). At \(r_s=1/2\), \(y_s=2/5\). Squaring produces the ratio \(4/25\).""")
assume(r"""For a competing model add a direct local interaction \(c_d(\partial\varphi_1)^2_\eta(\partial\varphi_2)^2_\eta\) to the flat-space density with \(c_d=\kappa_g^2/(24M_s^2)\). This deliberately tests the assumption that other terms are small.""")
tested('112',r"""The two assignments within each pair give \(\Delta\mathcal M=4c_d(p_1\cdot p_2)(p_3\cdot p_4)=c_d s^2\). This shifts \(B_s\) to \(B_s+r_s\) and preserves the midpoint relation. Applying the original estimator to the altered rates gives
\[
 \frac{\widehat M_s^2}{M_s^2}=\frac{1+r_s-r_s^2}{2-r_s}.
\]
In a common unit of energy squared take \(M_s^2=4\) and \(s=1,4/3\). The inferred values are \(19/7\) and \(44/15\). Both exceed their respective \(2s\), so each fit is in range. No single mass reproduces both ratios.""")
figure('gravity-test','110 111 112',r"""\textbf{Tests over an energy range. Checks 110--112.} Left, the total cross section for this channel and the selected cut share the dimensionless factor \(B_s^2+1/5\). Right, the dashed curve shows the inferred mass squared divided by the input value when the extra contact term is present. Only the two marked fits have been tested against the energy bound. Elsewhere the dashed curve shows the formal estimate. Values at zero are limits from positive energy.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,font=\sffamily\small]
\foreach \offset/\title in {0/Cross section factor,7.2/Inferred mass squared ratio}{
 \begin{scope}[xshift=\offset cm]
 \node[anchor=west,ink,font=\sffamily\bfseries\small] at (-.2,3.25){\title};
 \draw[slate] (0,2.85)--(0,0)--(5.5,0);
 \foreach \pos/\lab in {0/0,2.7/0.25,5.4/0.5}
  {\node[below,slate] at (\pos,0){$\lab$}; \draw[slate!20] (\pos,0)--(\pos,2.75);}
 \node[below right,ink] at (5.7,0){$r_s$};
 \end{scope}}
\foreach \y in {1,2,3,4} {
 \node[left,slate] at (0,.63*\y){$\y$};
 \draw[slate!18] (0,.63*\y)--(5.4,.63*\y);}
\draw[sea,very thick,domain=0:.5,samples=60] plot ({10.8*\x},{.63*(1/(1-\x)^2+.2)});
\begin{scope}[xshift=7.2cm]
\foreach \y in {0.5,0.75,1} {
 \node[left,slate] at (0,{4.4*(\y-.4)}){$\y$};
 \draw[slate!20] (0,{4.4*(\y-.4)})--(5.4,{4.4*(\y-.4)});}
\draw[sea,very thick] (0,2.64)--(5.4,2.64);
\node[below,sea] at (1.7,2.63){Single mass};
\draw[rust,thick,dashed,domain=0:.5,samples=60]
 plot ({10.8*\x},{4.4*((1+\x-\x*\x)/(2-\x)-.4)});
\foreach \x in {.25,.333333} \fill[rust] ({10.8*\x},{4.4*((1+\x-\x*\x)/(2-\x)-.4)}) circle (2pt);
\node[rust] at (3.8,.52){With contact term};
\end{scope}
\end{tikzpicture}""")

section('Provenance and limits of the conclusion')
school()
source('Owner request and local project record, 24 December 2026','Choice of theory and research scope',r"""The requested choice was to change gravity, quantum theory or both. This calculation changes gravity. It keeps the familiar rule for combining amplitudes and uses the same quantum description for the gravitational waves and the matter fields. The collision is a thought experiment. The work contains no new measurements and makes no claim of historical priority.""")
consequence('106 107 108 109 110 111 112',r"""The result is conditional. It connects an action, free quantum states, a tree amplitude and the contribution that one channel must make under a probability-conservation rule. It supplies a way to reject a one-mass description. Agreement would leave open other explanations for the same angular pattern.""")
graduate()
assume(r"""Start from a reduced torsion-free metric theory. Its coordinate metric \(G\) becomes \(G_J\) before the field change and \(G_E\) labels the rescaled variable. Match the curvature coefficient \(8 k_R/\ell^2=-2/\kappa_g^2\) for a length \(\ell>0\) and dimensionless \(k_R<0\), with zero volume coefficient \(\Lambda_v\). The limits on quantization of the original classical system still apply. This calculation begins with a new metric model. Quantization of an unrestricted connection or of additional spinor sectors is \textbf{NOT COMPUTED}.""")
tested('106 108',r"""For either transverse pattern the metric coefficient in \(h\) is \(\kappa_g/\sqrt2\) times the corresponding unit-mode field. Thus a reduced kinetic coefficient \(-4k_R/\ell^2\) becomes \(1/2\). Here \(G_N\) is a coupling, \(\gamma^{(g)}\) a tensor field, \(F\) a curvature derivative, \(M_s\) a mass, \(s\) an invariant and \(x\) without an index the angular cosine in a scattering formula. The symbols \(\varphi_a\) label matter and \(\phi\) is an azimuth. The symbol \(q\) in a propagator denotes momentum. A loop in a scattering diagram refers to an internal momentum integration.""")
level('Origins of the inputs')
source('J. F. Donoghue, General relativity as an effective field theory, gr-qc/9405057','Preprint pp. 9--10, 12 and 14, equations 18--21 and expansion procedure',r"""The effective-field-theory prescription follows J. F. Donoghue, \emph{General relativity as an effective field theory}, \href{https://arxiv.org/abs/gr-qc/9405057}{gr-qc/9405057}, pp. 9--10, 12 and 14. The assumption that one extra scalar is light enough to retain explicitly is part of this model.""")
source('Y. Ema, Dynamical Emergence of Scalaron in Higgs Inflation, arXiv:1907.00993','Preprint pp. 6, 8--9, 11, 18--19, equations 3.2, 3.18--3.22, 4.3 and Appendix A',r"""Y. Ema, \emph{Dynamical Emergence of Scalaron in Higgs Inflation}, \href{https://arxiv.org/abs/1907.00993}{arXiv 1907.00993}, pp. 6, 8--9, 11 and 18--19, supplies context for the curvature square, scalar exchange and conformal convention. Here the Ricci sign is reversed relative to Ema, matter is minimally coupled in the original metric and we retain its original field coordinates.""")
source('Particle Data Group, Kinematics (2024) and University of Texas, Optical Theorem','Kinematics pp. 6--7, equations 49.27--49.33. Optical Theorem pp. 1--3, forward identity and intermediate states',r"""Scattering conventions use the Particle Data Group, \href{https://pdg.lbl.gov/2024/reviews/rpp2024-rev-kinematics.pdf}{Kinematics} (2024), pp. 6--7, and University of Texas notes, \href{https://web2.ph.utexas.edu/~vadim/Classes/2024f-qft/Optical.pdf}{Optical Theorem}, pp. 1--3. The flux, state normalization and cutting rule are assumptions. The contractions and integrals were evaluated locally.""")

section('How to reproduce the checks')
school()
source('Local run of the common arithmetic instructions and a separate symbolic derivation','All six run blocks, checks 106 through 112, 24 December 2026',r"""A check number identifies a calculation. The six implementations use the same list of integer operations. Agreement checks the arithmetic across languages. An error in the common list could survive that comparison. The additional symbolic calculation starts from field and momentum formulas. It does not use the list to derive its identities.""")
gravity_topics=['Auxiliary field, trace and normalization','Creation, removal and the finite boundary',
                'Massless pole on conserved tensors','Vertices and four-momentum contractions',
                'Coherent sum and angular ratio','Integrated rate and selected cut',
                'Two energies and a contact interaction']
table([('Check','What was compared','Comparisons per run')]+
      [(str(n),gravity_topics[n-106],str(counts['rust'][n])) for n in range(106,113)],
      [computed([n]) for n in range(106,113)])
graduate()
source('Local calculation snapshot '+gravity_commit,'Verified six-language output, integer comparisons only',r"""The seven additions contribute \textbf{"""+format(sum(counts['rust'][n] for n in range(106,113)),',')+r"""} of the \textbf{"""+format(sum(counts['rust'][n] for n in range(1,113)),',')+r"""} comparisons per implementation. These counts exclude symbolic assertions. The local calculation snapshot in \texttt{.local/gravity-evidence.git} has identifier
\par \texttt{"""+gravity_commit+r"""}.
\par The ledger records the digest of each input and result. The build checks the snapshot from the registered files independently of publication.""")
source('Local execution procedure','Invocation on the configured Mac, direct kernel option',r"""Run the following commands from the project root on the configured Mac. Each language implements \texttt{verify(path)}. Its input is a list of triples, with operations for integer literals, sums, products and equality tests. The negative of a check number selects an equality test. Rust, C, C++, Python, Ruby and Wolfram Language must agree.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                'python checks/program.py /tmp/context-instructions','cd checks/rust',
                '/Users/nsh/.cargo/bin/cargo build --offline',
                '/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions','cd ../..']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Local reproduction procedure','Full verification and standalone Cargo invocation')))
source('Review activity and execution diagnostics, 24 December 2026','Calculation wording and independent text and ledger assignments',r"""The first program comments left the tensor normalization and contact term ambiguous. The revised comments distinguish a unit tensor from its coefficient and a full amplitude from its dimensionless factor. The complete verification was repeated. Match the assignments and replies for /root/terminology, /root/study\_audit and /root/master\_audit in the activity record. Review is separate from execution.""")
source('Corrections from independent review and rerun, 24 December 2026','Study sections 1, 2, 5, 6, 8 and 9 and check 112',r"""Review restored the tensor check and the source link, identified the numerator in the pole argument and removed an implication of experimental sensitivity. One trial fit exceeded the allowed energy range. The replacement tests both fitted masses against that bound.""")
study=body[:]
# ALL-ENERGY STUDY
body=[]

section('A model with no maximum energy')
school()
define(r"""Imagine making a wave more energetic in two ways. Shorten its wavelength, or put more quanta into the same wave. An all-energy model needs rules for both operations, however far they go. Here a quantum is one excitation of a wave mode.""")
assume(r"""I change gravity. I give space a preferred grid of coordinates and use one physical clock. The grid is continuous. A fixed length \(\ell>0\) sets the resolution of the interaction. I keep the usual quantum rules for adding amplitudes and computing probabilities. I take one massless real matter field and the six independent entries of a spatial metric, the matrix used to measure distances.""")
consequence('117 118 119 120 122',r"""\textbf{What works.} One Hamiltonian, the operator that generates motion in time, acts on all these quantum fields. It couples them, has a lower energy bound and permits arbitrarily high energies. Its time evolution preserves probabilities for every real time. The proof uses an operator bound valid on the entire space of states.""")
consequence('113 114 115 116 121',r"""\textbf{What fails.} Two ways of labeling flat space can evolve differently. I give an explicit flat initial geometry that leaves Einstein's constraints. The model treats the labels as physical. It therefore leaves a serious gap in any claim to recover Einstein gravity fully.""")
graduate()
define(r"""The target is a quantum law in three spatial dimensions plus time, with unbounded energy, a positive Hilbert norm and interacting geometry and matter. A further test is recovery of Einstein evolution, including its gauge equivalences. A gauge equivalence identifies descriptions of the same physical situation.""")
consequence('113 114 115 116 117 118 119 120 121 122',r"""The construction below gives a preferred-frame Hamiltonian with a controlled classical limit at fixed resolution. I compare its classical vector field to Einstein's on smooth constrained data and test the discrepancy at finite resolution. The free reference waves have \(\omega^2=k^2\) in units with light speed one. The interacting model singles out a time slicing. Classical constraint preservation fails at fixed resolution. A quantum subspace enforcing the constraints, a viable cosmology and agreement with observation are \textbf{NOT COMPUTED}. A complete physical unification remains open.""")
level('How to read the argument')
define(r"""Count the sixteen sections locally from this opening page. Sections 2--5 specify the law and its quantization. Sections 6--8 prove the energy, coupling and classical-limit statements. Sections 9--12 test gravity. Section 13 gives a bound on high-frequency response. The final sections distinguish calculations from physical assumptions and give reproduction instructions.""")

section('The Einstein dynamics to be matched')
school()
define(r"""Think of a movie of three-dimensional spaces. A lapse says how much time passes between frames. A shift says how the coordinate labels slide. Einstein's constraints restrict which initial frames and rates of change are allowed. Fixing the lapse and shift before varying the theory can lose those restrictions. Here the restrictions will serve as tests.""")
graduate()
define(r"""Set \(c=1\). Use a flat reference three-torus of side \(L\) with periodic coordinates \(x^i\), \(i=1,2,3\), coordinate volume \(\mathcal V=L^3\) and measure \(d^3x\). Sum repeated spatial indices. Write \(q_{ij}\) for a positive spatial metric, \(q=\det(q_{ij})\), \(q^{ij}\) for its inverse and \(\Pi^{ij}\) for its symmetric canonical momentum density of weight one. Lower its indices with the metric and set \(\Pi=q_{ij}\Pi^{ij}\). The matter pair is \((\varphi,\pi)\). Write \(\kappa^2=32\pi_{\rm c}G_N\) with \(G_N>0\), \(\kappa>0\) and circle constant \(\pi_{\rm c}\).""")
assume(r"""Use the Arnowitt--Deser--Misner (ADM) formulation of Einstein gravity with zero cosmological constant and a minimally coupled massless scalar as the reference law. With \(R\) the spatial scalar curvature, take
\[
\begin{aligned}
 C&=\frac{\kappa^2}{2\sqrt q}\left(\Pi^{ij}\Pi_{ij}-\frac12\Pi^2\right)
       -\frac{2\sqrt q}{\kappa^2}R+\frac{\pi^2}{2\sqrt q}
       +\frac{\sqrt q}{2}q^{ij}\partial_i\varphi\,\partial_j\varphi,\\
 D_i&=-2q_{ij}\nabla_k\Pi^{jk}+\pi\,\partial_i\varphi,\qquad
 H_{\rm ADM}[N,N^i]=\int (NC+N^iD_i)\,d^3x .
\end{aligned}
\]
Here \(N,N^i\) are lapse and shift. Vary them independently to require \(C=D_i=0\). Use canonical Hamilton equations, differentiating before imposing constraints. Take the Einstein constraint propagation law for smooth solutions as a reference assumption.""")
define(r"""Use \(\partial_i=\partial/\partial x^i\), \(\nabla_k\Pi^{jk}=\partial_k\Pi^{jk}+\Gamma^j_{ka}\Pi^{ak}\), and
\[
\begin{aligned}
\Gamma^i_{jk}&=\tfrac12 q^{ia}(\partial_jq_{ak}+\partial_kq_{aj}-\partial_a q_{jk}),\\
 R&=q^{ij}(\partial_a\Gamma^a_{ij}-\partial_j\Gamma^a_{ia}
       +\Gamma^a_{ab}\Gamma^b_{ij}-\Gamma^a_{jb}\Gamma^b_{ia}).
\end{aligned}
\]
All reference-coordinate traces and norms outside these metric formulas use the Euclidean matrix inner product \(A:B=\operatorname{tr}(A^T B)\).""")

section('Quantum variables for a positive metric')
school()
define(r"""Lengths squared must stay positive in every spatial direction. For one number the exponential turns any real input into a positive output. Applying this idea to a symmetric matrix gives a metric even for a large wave. Its logarithm is the variable we quantize.""")
graduate()
define(r"""Use a real symmetric matrix \(h\) and its conjugate \(p\). In matrix notation set
\[
 q_{\rm mat}=\exp(\kappa h),\qquad
 p=\mathcal J_h^*\Pi_{\rm mat},\qquad
 \mathcal J_h X=\kappa\int_0^1 e^{(1-r)\kappa h}X e^{r\kappa h}\,dr .
\]
Here \(q_{\rm mat}=(q_{ij})\), \(\Pi_{\rm mat}=(\Pi^{ij})\), and the star denotes the Euclidean adjoint. Use six coordinates in a Frobenius-orthonormal symmetric basis, so an off-diagonal component has coordinate \(\sqrt2\,h_{ij}\) for \(i<j\).""")
consequence('113',r"""Diagonalize \(h\) by an orthogonal transformation. Each metric eigenvalue is positive. On a matrix entry, the derivative \(\mathcal J_h\) multiplies by \(\kappa(e^a-e^b)/(a-b)\), with \(a,b\) the two eigenvalues of \(\kappa h\) involved. At coincidence use \(\kappa e^a\). The integral above is strictly positive on each entry. Hence \(p\) determines \(\Pi_{\rm mat}\) uniquely. The identity \(\Pi_{\rm mat}:\delta q_{\rm mat}=p:\delta h\) proves canonicity.""")
define(r"""Denote the seven coordinate fields collectively by \(Q=(h,\varphi)\) and their momenta by \(P=(p,\pi)\). Use the free reference density and its integral
\[
 C_0=\tfrac12\sum_{A=1}^7\left(P_A^2+|\nabla_0 Q_A|^2\right),\qquad H_0=\int C_0\,d^3x .
\]
Here \(\nabla_0\) is the ordinary spatial gradient. In the full model each canonical pair evolves by \(\dot Q_A=\delta H/\delta P_A\), \(\dot P_A=-\delta H/\delta Q_A\). The dot means derivative in the preferred time \(t\).""")
assume(r"""Quantize the logarithmic variables. In the interaction evaluate the nonlinear metric formulas as classical symbols and apply the ordering in section 5 of this study. A sharp pointwise metric operator is \textbf{NOT COMPUTED}.""")

section('One Hamiltonian at every energy')
school()
assume(r"""Let every wave move freely and add a correction to the energy. The correction sees a blurred picture of the fields. If the blurred amplitudes or their derivatives become very large it smoothly switches off. Neither operation removes a wave from the state space. The switch is a physical assumption that makes the interaction finite.""")
graduate()
define(r"""Let \(K=-\sum_i\partial_i^2\) and \(S_\ell=e^{-\ell^2K/2}\). A Fourier vector \(\mathbf k=2\pi_{\rm c}\mathbf n/L\), \(\mathbf n\in\mathbb Z^3\), has length \(k=|\mathbf k|\) and multiplier \(e^{-\ell^2 k^2/2}\). Set \(K^{-1}=0\) on constants and \(1/k^2\) otherwise. Use \(\langle f,g\rangle_x=\int f g\,d^3x\) for real functions.""")
define(r"""Form a finite real list \(Z(x)\) of \(S_\ell Q,S_\ell P\), spatial derivatives of \(S_\ell Q\) through order two and of \(S_\ell P\) through order one. Take each distinct entry once. Fix positive scales \(R_j\) in the units of those entries. With \(z=\sum_j(Z_j/R_j)^2\), use
\[
 b(y)=\begin{cases} e^{-1/y}&y>0,\\0&y\le0,\end{cases}
 \quad w(z)=\frac{b(4-z)}{b(4-z)+b(z-1)} .
\]
Thus \(w=1\) through \(z=1\) and \(w=0\) from \(z=4\) onward. Evaluate \(C,D_i,C_0,p\) in the next line on the smoothed list. Define \(U=w(C-C_0)\), \(F=w C\), \(J_i=w D_i\), \(T=w\,\operatorname{tr}p\).""")
assume(r"""The proposed classical law is
\[
\begin{aligned}
 H&=H_0+V,\\
 V&=\int U\,d^3x+\frac{\kappa^2}{8}\langle F,K^{-1}F\rangle_x
            +\frac{\kappa}{4}\langle T,K^{-1}\partial_i J_i\rangle_x .
\end{aligned}
\]
Only \(H_0\) outside the correction uses the original fields. The two additional terms control scalar perturbations. Sections 9 and 10 derive their effect. No condition \(C=D_i=0\) is imposed on this Hilbert space.""")
define(r"""Model parameters are \(L,\ell,\kappa\) and the scales \(R_j\). Fix them once for the entire energy spectrum. Products in \(V\) will use a single joint Weyl ordering, including products at two different points.""")


section('Second quantization and ordering')
school()
define(r"""A quantum state can contain a superposition of different wave counts. A creation operator adds an excitation to a chosen wave. Its adjoint removes one. The zero-frequency coordinates are ordinary quantum particles. This avoids dividing by zero when writing the wave operators.""")
graduate()
assume(r"""Use a real orthonormal sine and cosine basis on the torus, one pair per opposite nonzero Fourier pair, with normalized constant \(\mathcal V^{-1/2}\). Let \(j\) label field and real mode. Use the symmetric bosonic Fock space over the nonzero modes tensored with \(L^2(\mathbb R^7)\) for the constants. For \(k_j>0\) set
\[
 b_j=\frac{\sqrt{k_j}Q_j+iP_j/\sqrt{k_j}}{\sqrt2},\quad
 [b_j,b_m^\dagger]=\hbar\delta_{jm},\qquad
 \widehat H_0=\sum_{k_j>0} k_j b_j^\dagger b_j+\tfrac12\sum_{k_j=0} P_j^2 .
\]
Here \(i^2=-1\), \([A,B]=AB-BA\), \(\dagger\) is adjoint, \(\delta\) the label delta and \(\hbar>0\) the reduced Planck constant. Annihilators commute. The integer occupation is the eigenvalue of \(b_j^\dagger b_j/\hbar\). The free vacuum constant is subtracted. For the constants use position multiplication and \(P_j=-i\hbar\partial_{Q_j}\). Define \(b_j\) for them by replacing \(k_j\) with a fixed reference frequency set to one in chosen units. Their kinetic Hamiltonian stays unchanged.""")
define(r"""For square-summable complex coefficients \(f\), put
\[
 L_f=\sum_j(f_j b_j^\dagger+\overline f_j b_j),\qquad W(f)=e^{iL_f}.
\]
Use the regular Weyl representation in which \(L_f\) is self-adjoint, \(W(f)\) is unitary and \(W(f)^\dagger=W(-f)\). Each real linear combination \(\xi\cdot Z(x)+\eta\cdot Z(y)\) has this form by substituting the mode formulas. One-point terms use \(\eta=0\).""")
assume(r"""Fourier expand each ordinary function of the lists \(Z\). For a function \(g\) of \(m\) real entries use \(\widetilde g(\xi)=(2\pi_{\rm c})^{-m}\int e^{-i\xi\cdot z}g(z)\,d^mz\). Quantize a Fourier exponential as one \(W(f)\). For a two-point product integrate its two Fourier weights against that single operator. This specifies all ordering choices without multiplying distributions at sharp points.""")

section('Why evolution exists for all energies')
school()
consequence('117 118',r"""Each exponential used in the correction preserves lengths of states. Adding them with finite total absolute weight can change a length by at most that weight. This one bound works even on a state with a trillion quanta or a wavelength much shorter than \(\ell\).""")
graduate()
consequence('113 117',r"""Each local function \(U,F,J_i,T\) is smooth with compact support in its list, since the inverse metric map is smooth there. Its Fourier transform has finite absolute moments of every order by repeated integration by parts. For a unit list coefficient, the largest nonzero-mode weight at large \(k\) is a constant times \(k^{3/2}e^{-\ell^2 k^2/2}\). Two position derivatives give \(k^2/\sqrt{k}\) and one momentum derivative gives \(k\sqrt{k}\). The shell \(\max_i|n_i|=m>0\) contains \(24m^2+2\) lattice points. The squared coefficients sum uniformly over positions.""")
consequence('117',r"""The periodic inverse has an integrable kernel, as does its first derivative. Near a source subtract a smooth cutoff times \(1/(4\pi_{\rm c}r)\), where \(r\) is distance. Its flux for \(K\) is one by spherical integration. The residual source is smooth with zero mean, so division of its rapidly decaying nonzero Fourier coefficients by \(k^2\) gives a smooth remainder. The singularities \(1/r,1/r^2\) are integrable against \(r^2dr\). Move the derivative in the shift term to this kernel.""")
consequence('117 118',r"""Push the complex weights and spatial kernels forward to the coefficient \(f\). Call the resulting measure \(\mu\) and write \(M_a=\int\|f\|^a\,d|\mu|(f)\) for its absolute moments, with \(M_0=\int d|\mu|\). The preceding bounds give \(M_0,M_1,M_2<\infty\). Reality pairs \(f\) with \(-f\) at conjugate weight. Thus the integral on each state defines
\[
 \widehat V=\int W(f)\,d\mu(f)=\widehat V^\dagger,\qquad
 \|\widehat V\|\le M_0,\qquad
 \widehat H=\widehat H_0+\widehat V\ \ge -M_0 .
\]""")
consequence('118',r"""In the occupation and zero-mode momentum representation the free operator is real multiplication on its maximal square-integrability domain. Adding a bounded symmetric operator preserves self-adjointness there. Indeed at imaginary spectral parameter \(i y\) with \(|y|>M_0\), the free resolvent times the perturbation has norm below one. The geometric inverse works at both signs. Spectral calculus gives the unitary group \(e^{-it\widehat H/\hbar}\) for every real \(t\). Occupying any one mode \(n\) times gives mean energy at least \(\hbar k n-M_0\). The spectrum is unbounded above.""")

section('Does matter really couple to gravity?')
school()
consequence('120',r"""Change the momentum of a uniform matter field. Its energy cost depends on the metric. The test below subtracts off the energy changes of each field separately. A leftover term means that the two fields interact. The argument also checks that quantization cannot erase this dependence.""")
graduate()
define(r"""In the region \(w=1\) use spatially constant data \(h=uI_3\), \(p=0\), \(\varphi=0\), \(\pi=P_*\), where \(I_3\) is the identity matrix. These are allowed model data. They need not obey the Einstein constraints. Take all four combinations of \(u\) or zero and \(P_*\) or zero inside the window.""")
tested('120',r"""The heat operator fixes constants. The inverse Laplacian removes constants. The energy per coordinate volume is \(P_*^2 e^{-3\kappa u/2}/2\). Subtract the two separate changes to obtain
\[
 \frac{H(u,P_*)-H(u,0)-H(0,P_*)+H(0,0)}{\mathcal V}
       =\tfrac12 P_*^2(e^{-3\kappa u/2}-1).
\]
The linear coefficient is \(-3\kappa P_*^2/4\). For \(e^{\kappa u/2}=2\), provided the window contains these data, the mixed difference per volume is \(-7P_*^2/16\). A trace-free strain \(h=\operatorname{diag}(a,-a,0)\) instead changes the matter gradient density to first order by \(\kappa a[(\partial_2\varphi)^2-(\partial_1\varphi)^2]/2\), using smoothed fields in the correction.""")
assume(r"""Use normalized coherent states with mean annihilation coordinates \(\alpha\). Their characteristic function is
\[
 \langle W(f)\rangle_\alpha=
 e^{-\hbar\|f\|^2/2}\exp\big(i\,2\operatorname{Re}\sum_j\overline f_j\alpha_j\big).
\]
Use uniqueness of the Fourier transform of finite measures on a separable real Hilbert space, obtained by finite-dimensional projections and uniqueness on cylinder sets.""")
consequence('118 119 120',r"""If \(\widehat V\) were a sum of separate bounded metric and matter terms, its coherent expectation would have zero mixed finite difference for every base point and both translations. Each difference multiplies the Fourier measure by the two translation differences. Uniqueness forces that product measure to vanish. The Gaussian factor is strictly positive, so removing it preserves this zero. The classical symbol would have zero mixed difference everywhere, contradicting the calculation. Thus the coupling survives at every fixed \(\hbar>0\).""")

section('From quantum states to classical motion')
school()
consequence('117 119',r"""Start with a quantum packet centered on a classical wave. Over a fixed time interval its spread about the predicted classical motion can be bounded. Making the quantum scale smaller improves the bound. This argument follows the modified law. Agreement with Einstein's law needs a further test.""")
graduate()
define(r"""Write \(b\) for the column of annihilators and \(\alpha(t)\) for their classical complex coordinates. The classical interaction is the Fourier integral with \(W(f)\) replaced by \(w_f(\alpha)=\exp(i\,2\operatorname{Re}\sum_j\overline f_j\alpha_j)\).""")
consequence('117 119',r"""Differentiating the exponential with the canonical equations gives the interaction term in \(\dot\alpha\). Its value is \(\int f w_f\,d\mu\). Its Lipschitz constant is at most \(2M_2\) since \(|e^{ix}-e^{iy}|\le|x-y|\).""")
consequence('117 119',r"""Free nonzero modes rotate at frequency \(k_j\). Free zero modes shear by \(Q_j(t)=Q_j(0)+tP_j(0)\), in units of the reference frequency. The shear generator has norm one in real phase coordinates. The integral equation in the rotating frame has a globally Lipschitz right side. Successive approximations on short intervals, repeated, give unique motion for all finite times.""")
consequence('118 119',r"""Start with the coherent state of center \(\alpha(0)\) and evolve it to \(\Psi(t)\). Write \(E=\| (b-\alpha(t))\Psi(t)\|_{\ell^2\otimes\mathcal H}\), where \(\mathcal H\) is the state space. This measures centered annihilation amplitudes and excludes the ordinary coherent vacuum variance. The commutator \([b_j,W(f)]=i\hbar f_j W(f)\) gives the quantum force \(\int f W(f)\,d\mu\). By spectral calculus and the commutator of a single projected mode,
\[
 \|(W(f)-w_f(\alpha))\Psi\|\le
 \|f\|(E+\sqrt{E^2+\hbar})\le\|f\|(2E+\sqrt{\hbar}).
\]
Only the direction \(f\) contributes a vacuum term. No sum of one vacuum term per mode occurs.""")
consequence('119',r"""In the frame removing state evolution and free rotations, the two forces differ by at most \(M_2(2E+\sqrt{\hbar})\). The seven constant modes contribute a shear. With \(\delta b=b-\alpha\) its centered generator is \((\delta b-\delta b^\dagger)/(2i)\) on those modes. The creation column has squared norm \(E_0^2+7\hbar\) on the state, where \(E_0\le E\) is the annihilation norm for the constants. Therefore
\[
 \text{shear contribution}\le\tfrac12(E_0+\sqrt{E_0^2+7\hbar})
 \le E+\tfrac12\sqrt{7\hbar}.
\]
For free motion alone, the exact deviation is \(|t|\sqrt{7\hbar}/2\). Integrate the total differential inequality with \(E(0)=0\) and \(a_*=1+2M_2\). This gives
\[
 E(t)\le (M_2+\sqrt7/2)\sqrt{\hbar}\,\frac{e^{a_*|t|}-1}{a_*}.
\]
For domain control use the norm \(\|\Psi\|+\|b\Psi\|\). Weyl translations preserve its domain by the commutator and \(M_1<\infty\). Free motion is bounded there on compact time intervals by the shear formula. The perturbation series therefore converges there for fixed \(\hbar\), justifying the integrated identities first on finite smooth vectors and then by closure. The bound holds at fixed \(\ell\), with no uniform claim as \(\ell\) shrinks.""")


section('Finding the instability')
school()
consequence('113 115',r"""Short-distance blurring changes the balance between a wave's motion and the force that restores it. In the first attempt, one combination of metric components accelerates away from equilibrium. Testing only very long and very short waves would have missed the interval in between.""")
graduate()
define(r"""Expand at zero fields, so \(w=1\). For each nonzero wave choose an orthonormal frame with axis 3 along the wave. Use a common profile of unit mean square. Modal energies below are per unit coordinate volume. Set \(u=(h_{11}+h_{22})/\sqrt2\), \(v=h_{33}\), with conjugate momenta \(p_u,p_v\), and \(d=e^{-\ell^2 k^2}\). A quadratic term in smoothed fields acquires weight \(d\).""")
tested('113',r"""At zero field, \(\Pi_{\rm mat}=p/\kappa\). The kinetic part of twice the quadratic ADM energy is \(\|p\|^2-(\operatorname{tr}p)^2/2\). For a metric amplitude \(h\) the gradient part divided by \(k^2\) is
\[
 \|h\|^2-2\|h e_3\|^2+2v\,\operatorname{tr}h-(\operatorname{tr}h)^2
       =2(h_{12}^2-h_{11}h_{22}) .
\]
Here \(e_3\) is the third unit vector. To obtain this expression take \(h\) times a cosine of unit mean square. The linear connection is \(\kappa(\delta_{i3}h_{aj}+\delta_{j3}h_{ai}-\delta_{a3}h_{ij})/2\) times the derivative of the profile for \(\Gamma^a_{ij}\). In the integral the second-order connection derivative drops out. Contract the two connection products and the linear Ricci tensor times \(\kappa[(\operatorname{tr}h)I_3/2-h]\). Two independent calculations give the displayed form.""")
define(r"""Write the scalar quadratic energy as \((p_s^T A p_s+k^2 h_s^T B h_s)/2\), where \(h_s=(u,v)^T\) and \(p_s=(p_u,p_v)^T\). Omit the two nonlocal terms for this first trial only.""")
tested('113 115',r"""Mix the ADM weights with the free identity weights. Hamilton's equations give \(\ddot h_s=-k^2AB h_s\) with
\[
 A=\begin{pmatrix}1-d&-d/\sqrt2\\-d/\sqrt2&1-d/2\end{pmatrix},\quad
 B=\operatorname{diag}(1-2d,1-d),\quad
 \det(AB)=(1-3d/2)(1-2d)(1-d).
\]""")
consequence('115',r"""For \(1/2<d<2/3\) the determinant is negative, so the two real eigenvalues have opposite signs. At \(d=3/5\) it is \(-1/125\). One solution grows exponentially if the torus admits such a wave. This rejects the first trial as a linearly stable vacuum model.""")

section('Repairing the nonzero modes')
school()
consequence('114 115',r"""Two extra terms change the balance of motion and restoring force. Each squared frequency below is positive at every finite nonzero wave number. Even the slowest waves in the box have a restoring force. A spatially uniform change needs a separate test.""")
figure('energy-spectrum','113 114 115',r"""\textbf{Squared frequency divided by squared wave number. Checks 113--115.} All three curves give the repaired classical equations. The shaded interval marks the first trial's negative determinant. The plotted continuum shows the formulas, with only discrete modes available in a fixed box.""",r"""
\begin{tikzpicture}[x=11.8cm,y=3.3cm,font=\sffamily\small]
\fill[sand] (.5,0) rectangle (.66667,1.1);
\foreach \y in {0,.5,1}{\draw[slate!25] (0,\y)--(1,\y);\node[left,slate] at (0,\y){\y};}
\draw[slate] (0,1.12)--(0,0)--(1,0);
\foreach \x/\lab in {0/0,.25/0.25,.5/0.5,.75/0.75,1/1}
 {\draw[slate] (\x,0)--(\x,-.02);\node[below,slate] at (\x,-.02){\lab};}
\draw[ink,very thick] (0,1)--(1,1);
\draw[sea,very thick,domain=0:1,samples=90] plot(\x,{(1-\x)*(1+\x/2)});
\draw[rust,thick,dashed] (0,1)--(1,0);
\node[anchor=south east,ink] at (1,1){Matter and tensor};
\node[sea,anchor=west] at (.665,.53){Longitudinal};
\draw[sea] (.66,.53)--(.635,.481);
\node[rust] at (.24,.45){Vector and transverse trace};
\draw[rust] (.32,.50)--(.395,.605);
\node[slate] at (.5,-.235){Squared smoothing factor \(d\)};
\end{tikzpicture}""")
graduate()
tested('113 114',r"""Before smoothing, the linear parts are \(C^{(1)}=-2\sqrt2 k^2u/\kappa\) and \(D_i^{(1)}=-2\partial_j p_{ij}/\kappa\). Thus \(K^{-1}\partial_i D_i^{(1)}=2p_v/\kappa\). The two added energies are \(d k^2u^2\) and \(d(\sqrt2p_u+p_v)p_v/2\). The first reverses the negative gradient contribution. The second cancels the momentum mixing.""")
tested('114 115',r"""Now \(A=\operatorname{diag}(1-d,1+d/2)\) and \(B=\operatorname{diag}(1,1-d)\). Thus \(\omega_u^2/k^2=1-d\) and \(\omega_v^2/k^2=(1-d)(1+d/2)\). At \(d=3/5\) they are \(2/5,13/25\). The two vector amplitudes \(\sqrt2h_{13},\sqrt2h_{23}\) give \(1-d\). The tensor pair \((h_{11}-h_{22})/\sqrt2,\sqrt2h_{12}\) and the matter field give one.""")
consequence('113 114 115 118',r"""At \(k=0\) the repairs vanish. For homogeneous \(p=s_0 I_3\), the quadratic kinetic density is \(-3s_0^2/4\). The full Hamiltonian has a lower bound because of the window. Flat space still has a negative homogeneous energy direction. A stable gravitational ground state is \textbf{NOT COMPUTED}.""")

section('The classical comparison with Einstein gravity')
school()
consequence('116 121',r"""An energy can equal zero and still produce motion. Think of the height of a road where it crosses sea level. The slope can be nonzero there. We therefore compare changes of the energies when the fields vary. The slopes determine motion.""")
graduate()
define(r"""Take a smooth classical configuration with \(C=D_i=0\) and all lists inside \(z<1\) with a uniform margin. First evaluate the comparison formula at \(S_\ell=I\), the identity on smooth classical inputs. No quantum operator at zero smoothing length is assumed.""")
consequence('116',r"""At this point \(H_0\) cancels its subtraction. Differentiating the scalar penalty gives zero since \(C=0\). In the last term the variation of \(T\) multiplies \(D_i=0\). Integrate by parts on the torus to get
\[
 \delta H=\int (\delta C+\beta^i\delta D_i)\,d^3x,\qquad
 \beta^i=-\frac{\kappa}{4}\partial_i K^{-1}\operatorname{tr}p .
\]
This is the Einstein vector field with lapse one and shift \(\beta^i\) held fixed during variation. The variation of a field-dependent shift in the ADM expression also multiplies zero on these data. This step tests all metric components, including nonlinear terms.""")
consequence('117 121',r"""For finite \(\ell\), \(0\le1-e^{-x}\le x\) for \(x\ge0\) by integrating \(e^{-x}\). Hence
\[
 \|(I-S_\ell)f\|_{H^m}\le \tfrac12\ell^2\|f\|_{H^{m+2}},
 \quad \|f\|_{H^m}^2=\sum_{\mathbf k}(1+k^2)^m|f_{\mathbf k}|^2
\]
in fixed reference units. Here \(m\) is a nonnegative integer and \(f_{\mathbf k}\) are orthonormal Fourier coefficients. For fixed smooth fields the same order holds for each required derivative in the uniform norm by absolute Fourier summation. Smooth compositions on bounded ranges, the integrable kernels and the outer smoothing in the variation preserve this order. Therefore the vector field differs by \(O(\ell^2)\) on those data, with constants depending on their derivatives.""")
tested('113',r"""As a normalization test insert \(q_{ij}=(1-2\Phi)\delta_{ij}\) at zero metric momentum. Then \(R^{(1)}=4\sum_i\partial_i^2\Phi\). The linear constraint gives \(\sum_i\partial_i^2\Phi=4\pi_{\rm c}G_N\rho\) for nonzero Fourier modes of a weak matter source \(\rho\) in \(C\). This checks a reference constraint. A nonzero mean source on the torus needs a separate background solution.""")
define(r"""An instantaneous comparison does not control the separation of entire solution histories. Uniform convergence of the evolution as \(\ell\) tends to zero is \textbf{NOT COMPUTED}.""")

section('A flat geometry that fails the constraint test')
school()
consequence('115 121',r"""Take a flat ruler and mark it unevenly along one direction. Its spacing varies while its intrinsic curvature remains zero. Einstein gravity allows this relabeling. In the proposed model the markings begin to move. The effect becomes small for widely separated markings, yet it survives at every nonzero wave number.""")
graduate()
define(r"""Use \(z_3=x^3\), \(h_{33}=v(z_3)=A_*\cos(kz_3)\) and set all other variables to zero. Choose a nonzero allowed \(k\) and \(A_*\ne0\) small enough for the window plateau. The spatial line element is \(dx_1^2+dx_2^2+e^{\kappa v}dz_3^2\).""")
consequence('113 116 121',r"""The only possible connection is \(\Gamma^3_{33}=\kappa v'/2\). Its derivative and square cancel in the Ricci tensor. The same holds for \(S_\ell v\). The metric is flat, with longitudinal circumference \(\int_0^L e^{\kappa v/2}dz_3\). Use that circumference for the evenly marked comparison. Both constraints vanish. The first variation of integrated curvature is zero here. The Ricci term vanishes and the connection variation integrates to a boundary divergence. Both repairs have zero derivative since \(C,D_i,T\) vanish.""")
consequence('115 121',r"""Only the free energy minus its smoothed copy contributes. The exact initial momentum derivative and the linear part of the subsequent constraint derivative are
\[
 \dot p_{33}=-k^2(1-d)v,\qquad
 \dot D_3=\frac{2k^2(1-d)}{\kappa}\partial_3 v+O(A_*^2).
\]
The nonzero linear term proves failure for all sufficiently small nonzero amplitudes. In uniform longitudinal coordinates with constant metric the force is zero. This discrepancy obstructs interpreting the preferred coordinates as pure gauge.""")
figure('energy-constraint','115 121',r"""\textbf{Fraction of the free restoring force. Checks 115 and 121.} The curve is \(1-e^{-(k\ell)^2}\). It approaches one at short wavelengths and behaves as \((k\ell)^2\) at long wavelengths. This is a classical diagnostic of the proposed law.""",r"""
\begin{tikzpicture}[x=4cm,y=2.25cm,font=\sffamily\small]
\foreach \y in {0,.5,1}{\draw[slate!25] (0,\y)--(3,\y);\node[left,slate] at (0,\y){\y};}
\draw[slate] (0,1.1)--(0,0)--(3,0);
\foreach \x in {0,1,2,3}{\node[below,slate] at (\x,0){\x};}
\draw[sea,very thick,domain=0:3,samples=100] plot(\x,{1-exp(-\x*\x)});
\draw[rust,dashed] (1,0)--(1,.63212);\fill[rust] (1,.63212)circle(1.8pt);
\node[anchor=west,rust] at (1.05,.33){\(1-e^{-1}\)};
\node[slate] at (1.5,-.36){\(k\ell\)};
\end{tikzpicture}""")


section('An exact bound at arbitrarily high energy')
school()
consequence('117 119 122',r"""At high frequency the interaction can make only a small absolute change in the amplitude of one mode during a fixed time. At high occupation it can make only a small fractional change in that mode's mean population. These are distinct ways of raising energy. The bounds apply even when the other fields also contain many quanta.""")
graduate()
define(r"""Set \(b_j(t)=e^{it\widehat H/\hbar}b_j e^{-it\widehat H/\hbar}\), with the same convention for \(W_t\). For a nonzero mode define \(B_j=\int |f_j|\,d|\mu|(f)\).""")
consequence('117 119 122',r"""Integrate the exact equation for a single mode to obtain
\[
 b_j(t)-e^{-ik_jt}b_j
   =\int_0^t e^{-ik_j(t-s)}\int f_j W_s(f)\,d\mu(f)\,ds .
\]
First take vectors in the common annihilator domain. Truncation in the other modes approximates every vector in the single-mode domain in its graph norm. Closedness then extends the identity to that domain. The difference extends to a bounded operator of norm at most \(|t|B_j\). The derivative weights from the list give \(B_j\le C_* k_j^{3/2}e^{-\ell^2 k_j^2/2}\) with a finite mode-independent constant \(C_*\) at fixed \(L,\ell,R_j,\kappa\). Lower powers can be absorbed because \(k_j\ge 2\pi_{\rm c}/L\).""")
consequence('122',r"""Let \(n_j(t)=\|b_j(t)\Psi\|^2/\hbar\) for a normalized state with finite initial mean in that mode. Put \(\epsilon_j=|t|B_j/\sqrt{\hbar}\). The reverse triangle inequality gives
\[
 |\sqrt{n_j(t)}-\sqrt{n_j(0)}|\le\epsilon_j,\qquad
 |n_j(t)-n_j(0)|\le2\epsilon_j\sqrt{n_j(0)}+\epsilon_j^2 .
\]
At fixed time the fractional bound goes to zero for large initial occupation. This is a restriction on energy transfer built into the model. Whether nature has such behavior is \textbf{NOT COMPUTED}.""")
figure('energy-response','117 122',r"""\textbf{High-frequency envelope. Checks 117 and 122.} The vertical axis is \(y^{3/2}e^{-y^2/2}\) for \(y=k\ell\), after factoring out \(C_*\ell^{-3/2}\). This bounds the amplitude response per unit time. The curve describes a bound on the model's dynamics.""",r"""
\begin{tikzpicture}[x=2.95cm,y=3cm,font=\sffamily\small]
\foreach \y in {0,.3,.6}{\draw[slate!25] (0,\y)--(4,\y);\node[left,slate] at (0,\y){\y};}
\draw[slate] (0,.74)--(0,0)--(4,0);
\foreach \x in {0,1,2,3,4}{\node[below,slate] at (\x,0){\x};}
\draw[sea,very thick,domain=0:4,samples=100] plot(\x,{\x*sqrt(\x)*exp(-.5*\x*\x)});
\node[slate] at (2,-.29){\(k\ell\)};
\node[anchor=west,ink] at (2.45,.38){Upper envelope};
\end{tikzpicture}""")

section('What the construction establishes')
school()
consequence('113 115 118 120 121 122',r"""There is a meaningful difference between giving rules at any energy and finding the rules that govern nature. This model meets the first test. It assigns different classical motion to two coordinate descriptions of the same flat geometry in Einstein gravity. A claim that it reproduces all of Einstein gravity would already fail on flat space.""")
graduate()
table([('Checks','Question','Conclusion'),
       ('117, 118','Does a continuum quantum Hamiltonian exist for fixed positive smoothing length on a finite torus?','Yes, at all energies.'),
       ('119, 120','Can the metric and matter evolve as two independent quantum systems?','The mixed difference rules this out.'),
       ('114, 115','Are the nonzero linear frequencies real at the origin?','Yes, after both corrections.'),
       ('113, 118','Is the flat origin a local energy minimum for the full classical model?','No. Test the uniform trace momentum.'),
       ('116, 121','Do constrained classical data reproduce the Einstein vector field?','In the smooth comparison limit inside the window.'),
       ('115, 121','Are the Einstein constraints preserved at fixed resolution?','No. The flat example fails.'),
       ('117, 122','Can the amplitude of an arbitrarily short wave respond strongly in fixed time?','Its absolute change from free evolution is bounded by a decaying envelope.')],
      [computed(ids) for ids in ([117,118],[119,120],[114,115],[113,118],[116,121],[115,121],[117,122])])
level('What a stronger construction would have to change')
consequence('113 115 121',r"""Reducing \(\ell\) cannot make the constraint failure identically zero at finite \(\ell\). Changing the two penalty coefficients alone cannot fix the flat example because both corrections have zero first variation there. Possible changes include modifying how the free subtraction treats longitudinal coordinates or reducing the phase space before applying the smoothing.""")
define(r"""A proof of Einstein evolution on a physical quantum constraint space, a stable vacuum with the observed gravitational degrees of freedom, and a relativistic interacting theory without preferred coordinates are \textbf{NOT COMPUTED}. The construction gives no impossibility theorem for other approaches. It also gives no evidence of a black-hole resolution or of observational viability.""")

section('Provenance and notation')
school()
source('Owner request and local derivation on 24 December 2026','All-energy requirement and instruction to work without search',r"""The question explicitly includes arbitrarily high energies. The model was developed algebraically without web or literature searches for this attempt. Its parameters were chosen to make a definite mathematical test possible. There are no fitted observations, external simulations or claims of historical priority.""")
graduate()
define(r"""The ADM constraints, bosonic representation, Weyl ordering and preferred spatial smoothing are inputs. The interaction and its two coefficients are a proposed choice. Theorems used as mathematical background include the spectral theorem, Fourier inversion and the canonical representation of free bosons. The analytic estimates concern the specified model. A program checking an identity is not a proof about an infinite-dimensional domain.""")
level('Symbol choices')
define(r"""Here the metric is spatial and positive. \(h\) is its logarithm divided by \(\kappa\), with \(p\) its conjugate. A spacetime perturbation about Minkowski space would have different components. \(C\) is the scalar constraint density, \(D_i\) a momentum constraint density, \(K\) the positive reference Laplacian, \(F\) a weighted constraint and \(T\) a weighted trace. None denotes a spacetime curvature derivative or a stress tensor here. A hat denotes an operator, except that the mode and Weyl operators are written without hats. \(\ell\) is a fixed length in the reference metric. It is independent of any algebraic length used to normalize a curvature action.""")
define(r"""The symbol \(\pi\) denotes scalar momentum and \(\pi_{\rm c}\) is the circle constant. \(b(y)\) is a real switch function and \(b_j\) an annihilator scaled by \(\sqrt{\hbar}\). \(R\) is the curvature of a spatial slice and \(R_j\) a positive window scale. \(k\) is a spatial wave number. \(d\) is the squared multiplier of the smoothing operator. \(E\) in the packet estimate is a norm of a deviation. It is distinct from energy. The index \(j\) is local to a list or a mode expansion.""")
level('Checks and corrections')
source('Local calculation activity on 24 December 2026','Checks 113--122, separate symbolic script and complete rerun',r"""The first symbolic run stopped at an unmatched bracket. A divided difference was then checked by integrating the exponential. A quantified inequality replaced a comparison of expression forms. The matrix test subtracts both sides before simplification. The heat bound uses its integral identity. All six calculations ran again after these corrections. Review found that I had omitted the creation part of the free zero-mode shear. Check 119 now tests the seven vacuum contributions, and the bound includes \(\sqrt{7\hbar}/2\) in its forcing term. The full rerun passed. Review also clarified the modal volume convention, the distinction between momentum and velocity, the constraint test and the labels on the frequency plot.""")

section('Reproducing the calculations')
school()
source('Local six-language run record','Entries 113--122 of each block, 24 December 2026',r"""Each program checks the same integer instructions. The numbers below count comparisons in one run. Separate symbolic work checks identities from formulas. Shared arithmetic can reproduce a shared mistake. The proof of the operator estimates is given in words and equations.""")
energy_topics=['Metric, constraint and curvature contractions','Constraint corrections to the quadratic form',
               'Instability, frequencies and restoring force','Variation on constrained data',
               'Lattice shells and kernel integrability','Ordering analogues and energy bounds',
               'Commutators and packet estimate','Matter coupling and mixed differences',
               'Flat data and smoothing discrepancy','Response and occupation bounds']
table([('Check','Subject','Comparisons per run')]+
      [(str(n),energy_topics[n-113],str(counts['rust'][n])) for n in range(113,123)],
      [computed([n]) for n in range(113,123)])
graduate()
source('Local calculation snapshot '+energy_commit,'Common program, symbolic identities and results, checks 1--122',r"""Rust, C, C++, Python, Ruby and Wolfram Language each performed \textbf{"""+format(sum(counts['rust'][n] for n in range(113,123)),',')+r"""} additional comparisons, for \textbf{"""+format(sum(counts['rust'][n] for n in range(1,123)),',')+r"""} each overall. The common function \(\mathrm{verify}(\mathrm{path})\) reads triples for literals, sums, products and equalities. The local calculation commit, independent of the publication state, is
\par \texttt{"""+energy_commit+r"""}.""")
source('Configured Mac and build procedure','Full local verification and individual Rust run',r"""From the project root run the commands below. The full verification builds the C program with CMake and the Rust package with Cargo. It uses the installed Wolfram kernel and compares all outputs. The last five commands repeat the Rust calculation alone.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                'python checks/program.py /tmp/context-instructions','cd checks/rust',
                '/Users/nsh/.cargo/bin/cargo build --offline',
                '/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions','cd ../..']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Local reproduction procedure','Full verification and Cargo invocation')))
source('Independent review assignments','Activity record for the all-energy study and master, 24 December 2026',r"""For independent review, match the assignments and replies under /root/energy\_terms, /root/energy\_audit and /root/energy\_master. These reviews concern terminology and coverage of statements by the ledger.""")

energy_study=body[:]
# CONSTRAINT REPAIR
body=[]

section('Preserving the Einstein constraints')
school()
define(r"""Einstein's equations include four tests on a snapshot of the universe. One checks how spatial curvature, expansion and energy fit together. Three check the flow of momentum. A movie can start with a valid frame and still fail at the next one. The question is whether the evolution can pass all four tests at every energy.""")
consequence('123 125 126 127 128 129 130 132',r"""\textbf{The repair.} Remove the force that acts on the coordinate grid itself. Classically I use the Einstein evolution on admissible data. For the quantum model I change which quantities are independent. I build a complete snapshot by solving the four tests for almost every input list. The exceptional lists have probability zero. The same reconstruction works at arbitrarily high generator energies.""")
graduate()
consequence('123 124 125 126 127 128 129 130 131 132 133',r"""\textbf{Result.} For smooth classical initial data I obtain constraint propagation for as long as a smooth Einstein development exists. For a modified quantum theory I construct a family of inhomogeneous states with positive reconstructed expansion, a separate static flat sector, and unitary evolution. On the specified physical space the full nonlinear constraint residuals are zero operators at every clock time. The instantaneous generator of this positive-trace sector is positive and unbounded above. No restriction on its spectral energy is used.""")
assume(r"""\textbf{Price of the repair.} The quantum model assigns simultaneous values to the reconstructed metric, matter and their Einstein momenta at a given time. These quantities commute at equal time. Quantum creation and annihilation operators act on the independent input modes. This changes the canonical quantum algebra. Here expansion labels the assigned trace of the curvature of a slice in spacetime. Its relation to measured growth is an open issue. The construction uses a preferred constant-mean-curvature clock, specified coordinate charts and a positive spatial smoothing length for the inputs.""")
consequence('129 133 134',r"""The result concerns the actual four initial-data expressions in that algebra. It gives no representation of unrestricted quantum changes of time slicing. A separate homogeneous calculation preserves the usual canonical commutators. The general quantum relation between the reconstructed momenta and spacetime velocities, the full Einstein evolution equations and a complete physical unification are \textbf{NOT COMPUTED}.""")
level('Reading guide')
define(r"""Count sections locally from this page. Sections 2--4 cover the classical repair and flat regression test. Sections 5--8 solve the nonlinear equations and give an exact wave. Sections 9--13 construct the quantum model. Section 14 tests ordinary canonical quantization. The remaining sections describe scope, evidence and reproduction.""")

section('The four equations we must keep')
school()
define(r"""A spatial metric is a symmetric matrix that turns a displacement into a squared distance. Its momentum encodes the rate and direction of deformation in classical gravity. A scalar field assigns a single real number to each point. The same four equations will test both the classical snapshots and the quantum data.""")
graduate()
define(r"""Use a compact three-dimensional space without boundary, a three-torus for explicit constructions. Set the speed of light, the reduced Planck constant and \(16\pi G_N\) equal to one, with \(G_N\) Newton's constant. Use the spatial line element \(q_{ij}dx^i dx^j\), positive definite, and \(q=\det(q_{ij})\). Raise and lower indices \(1,2,3\) with \(q^{ij},q_{ij}\). Repeated spatial indices are summed. Write \(\Pi^{ij}\) for a symmetric momentum density of weight one and \(\Pi=q_{ij}\Pi^{ij}\). Write \(\phi\) for the real massless scalar and \(p\) for its momentum density.""")
assume(r"""Keep the Einstein constraints in Arnowitt--Deser--Misner (ADM) form with zero cosmological constant,
\[
\begin{aligned}
 C&=\frac{\Pi^{ij}\Pi_{ij}-\Pi^2/2+p^2/2}{\sqrt q}
       +\sqrt q\left(-R+\tfrac12 q^{ij}\partial_i\phi\,\partial_j\phi\right)=0,\\
 D_i&=-2q_{ij}\nabla_k\Pi^{jk}+p\,\partial_i\phi=0 .
\end{aligned}
\]
Here \(\partial_i=\partial/\partial x^i\), and \(\nabla_k\Pi^{jk}=\partial_k\Pi^{jk}+\Gamma^j_{ka}\Pi^{ak}\). Use the torsion-free metric derivative and curvature convention
\[
\begin{aligned}
 \Gamma^a_{ij}&=\tfrac12 q^{ab}(\partial_i q_{bj}+\partial_j q_{bi}-\partial_b q_{ij}),\\
 R&=q^{ij}(\partial_a\Gamma^a_{ij}-\partial_j\Gamma^a_{ia}
          +\Gamma^a_{ab}\Gamma^b_{ij}-\Gamma^a_{jb}\Gamma^b_{ia}).
\end{aligned}
\]""")
define(r"""For a smooth lapse \(N\) and shift vector \(X\), put \(H[N]=\int NC\,d^3x\) and \(D[X]=\int X^iD_i\,d^3x\). The lapse sets the local normal rate of advance. The shift slides spatial coordinates. Classically let the generator be \(H[N]+D[X]\). Use the canonical Poisson bracket, pairing \(q_{ij}\) with \(\Pi^{ij}\) symmetrically and \(\phi\) with \(p\). For functions \(F,G\) each pair \(Q,P\) contributes \(\int(F_QG_P-F_PG_Q)d^3x\), with subscripts denoting functional derivatives.""")

section('Classical propagation without an energy expansion')
school()
consequence('123',r"""The key is to express the time derivative of each test using the tests themselves. If the tests are initially zero, the resulting smooth propagation system keeps them zero. A correction whose value alone vanishes could still exert a force. Its first variation has to be checked.""")
graduate()
consequence('123',r"""Integrating \(D[X]\) by parts gives \(\int(\Pi^{ij}\mathcal L_Xq_{ij}+p\mathcal L_X\phi)d^3x\), where \(\mathcal L_X\) is the tensor derivative along the flow of \(X\). Its canonical action is spatial transport. Commuting the two transports and integrating a transported density yield
\[
 \{D[X],D[Y]\}=D[[X,Y]],\qquad
 \{D[X],H[N]\}=H[X^i\partial_i N].
\]
Here \([X,Y]^i=X^j\partial_jY^i-Y^j\partial_jX^i\).""")
consequence('123',r"""For \(\{H[N],H[M]\}\) terms proportional to \(NM\) cancel. The lapse-derivative part of the curvature variation is \(\sqrt q(q^{ij}\Delta N-\nabla^i\nabla^jN)\), with \(\Delta=\nabla^i\nabla_i\). Contract it with \(2M(\Pi_{ij}-q_{ij}\Pi/2)/\sqrt q\). In three dimensions the trace cancels, leaving \(-2M\Pi^{ij}\nabla_i\nabla_j N\). Antisymmetrize and integrate once. The two first derivatives contracted against a symmetric tensor cancel. The scalar contributes \(p\nabla^i\phi(N\partial_iM-M\partial_iN)\). Thus
\[
 \{H[N],H[M]\}=D[q^{ij}(N\partial_j M-M\partial_j N)] .
\]""")
consequence('123',r"""For prescribed \(N,X\) independent of the canonical variables, dualizing the brackets gives
\[
 \dot C=\mathcal L_X C+\partial_i(Nq^{ij}D_j)+q^{ij}D_j\partial_iN,\qquad
 \dot D_i=\mathcal L_X D_i+C\partial_iN .
\]
For the density \(C\), \(\mathcal L_X C=\partial_j(X^j C)\). For \(D_i\) add \(D_j\partial_i X^j\) to \(\partial_j(X^jD_i)\). This is triangular in spatial derivatives. In the special gauge \(N=1,X=0\), \(\dot D_i=0\) and \(\dot C=\partial_i(q^{ij}D_j)\).""")
consequence('123',r"""For general slicing prescribe \(\nu\) of density weight minus one. Vary \(N=\nu\sqrt q\) with the metric and evaluate it along the trajectory. This specifies the repaired continuation off the surface. It changes the vector field there by a term proportional to \(C\), leaving constrained motion unchanged. The extra terms are \(N\Pi C/(2\sqrt q)\) in \(\dot C\) and \(\sqrt q\,\partial_i(\nu C)\) in \(\dot D_i\). They follow from \(\delta N=Nq^{ij}\delta q_{ij}/2\) and integration by parts. Apart from shift transport, the principal matrix for a covector \(\xi\) is
\[
 N\begin{pmatrix}0&(q^{-1}\xi)^T\\ \xi&0\end{pmatrix},
 \qquad S=\operatorname{diag}(1,q^{-1}),
\]
where \(q^{-1}\) here denotes the inverse matrix. Multiplying by the positive \(S\) makes it symmetric. The integral of \((C^2+q^{ij}D_iD_j)/\sigma\) for a fixed positive volume density \(\sigma\) has derivative bounded in absolute value by a bounded coefficient times itself, by integration by parts on each compact smooth time interval. Zero initial error stays zero. No continuation beyond a singularity is assumed.""")
consequence('123',r"""An optional smooth quadratic form in the exact residuals has zero first variation at \(C=D_i=0\). I set its coefficient to zero. No blurred version of the constraint generator is retained.""")

section('Retesting a stretched coordinate on flat space')
school()
consequence('132',r"""Put uneven marks on a ruler. The gaps vary, but the total length and the intrinsic geometry do not. The failed law assigned a restoring force to the marks. With the replacement law the evenly and unevenly marked versions both stay still.""")
graduate()
define(r"""On a torus with period \(2\pi\) take positive \(f(z)\), metric \(dx^2+dy^2+f(z)^2dz^2\), zero momenta and constant scalar. Its invariant longitudinal circumference is \(L_f=\int_0^{2\pi} f(z)\,dz\). Use \(Z=\int_0^z f(u)\,du\) modulo \(L_f\). This handles the earlier exponential example \(f=e^{v/\sqrt2}\) as well as \(f=1+a\cos(kz)\), \(|a|<1\), \(k\) a positive integer.""")
consequence('123 132',r"""In \(Z\) the metric is constant. In \(z\) the only possible connection is \(\Gamma^3_{33}=f'/f\), whose derivative and square terms cancel separately in the Ricci tensor. Thus \(C=D_i=0\). For unit lapse and zero shift, the first derivatives of the momentum-quadratic terms vanish. The integrated curvature variation contains the zero Einstein tensor and a boundary divergence. The scalar is constant. All canonical velocities are zero for any such \(f\).""")
tested('132',r"""For comparison, in logarithmic coordinate \(v=\sqrt2\log f\), the old mismatch in one longitudinal mode of amplitude \(v_k\) had quadratic energy \(\tfrac12 k^2(1-d)v_k^2\), where \(d=e^{-\ell^2 k^2}\) and \(\ell>0\). Its force was \(-k^2(1-d)v_k\). That term is absent from the new generator. Varying coefficients of penalties with zero first variation could never cancel it.""")
figure('constraint-flat','123 132',r"""\textbf{Coordinate test. Checks 123 and 132.} Left, \(f=1+\cos(z)/2\) and its mean. Right, the magnitude of the old linear force divided by \(k^2|v_k|\), and the replacement force in the same units. The curves show the formulas at continuous arguments.""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,font=\sffamily\small]
\begin{scope}
\node[anchor=west,ink] at (0,3.05){Local spacing};
\foreach \y in {.5,1,1.5}{\draw[slate!25] (0,{1.6*\y})--(5.2,{1.6*\y});\node[left] at (0,{1.6*\y}){\y};}
\draw[slate] (0,2.68)--(0,0)--(5.2,0);
\draw[ink,dashed] (0,1.6)--(5.2,1.6);
\draw[sea,very thick,domain=0:360,samples=81] plot({5.2*\x/360},{1.6+.8*cos(\x)});
\foreach \x/\lab in {0/0,2.6/\pi,5.2/2\pi}{\node[below] at (\x,0){\(\lab\)};}
\node[slate] at (2.6,-.67){Coordinate \(z\)};
\end{scope}
\begin{scope}[xshift=7.1cm]
\node[anchor=west,ink] at (0,3.05){Relative force};
\foreach \y in {0,.5,1}{\draw[slate!25] (0,{2.4*\y})--(5.2,{2.4*\y});\node[left] at (0,{2.4*\y}){\y};}
\draw[slate] (0,2.68)--(0,0);
\draw[rust,thick,dashed,domain=0:3,samples=70] plot({5.2*\x/3},{2.4*(1-exp(-\x*\x))});
\draw[sea,very thick] (0,0)--(5.2,0);
\node[sea] at (3.75,.32){Repaired};
\node[rust] at (3.75,1.93){Earlier};
\foreach \x in {0,1,2,3}{\node[below] at ({5.2*\x/3},0){\x};}
\node[slate] at (2.6,-.67){Wave number times length \(k\ell\)};
\end{scope}
\end{tikzpicture}""")


section('Solve first, then quantize')
school()
define(r"""Separate how space changes shape from how its volume changes. On each snapshot require the same fractional expansion rate at every point. Different points can still have different shapes, wave amplitudes and matter densities. A single number describing the expansion now labels the frame.""")
graduate()
define(r"""Use \(K^{ij}=(\Pi^{ij}-q^{ij}\Pi/2)/\sqrt q\), \(\tau=q_{ij}K^{ij}\), \(A^{ij}=K^{ij}-\tau q^{ij}/3\). Use the classical sign convention \(\dot q_{ij}-\mathcal L_Xq_{ij}=2NK_{ij}\). Fix \(\tau>0\) constant in space. This is constant mean curvature (CMC). Set \(T=-4\tau/3<0\), \(T(t)=-T_0 e^{-t}\) with \(T_0>0\), and \(c_T=2\tau^2/3=3T^2/8\). The real parameter \(t\) is a logarithmic clock.""")
tested('124',r"""Then \(\Pi^{ij}=\sqrt q(A^{ij}-2\tau q^{ij}/3)\) and \(\Pi=-2\tau\sqrt q\). The gravitational kinetic part of \(C/\sqrt q\) is \((\Pi^{ij}\Pi_{ij}-\Pi^2/2)/q=|A|_q^2-2\tau^2/3\). With \(V=\int\sqrt q\,d^3x\) the trace part of \(\int\Pi^{ij}\delta q_{ij}\,d^3x\) is
\[
 -\tfrac43\tau\,\delta V=\delta(TV)-V\,\delta T .
\]
Dropping the total variation motivates volume as the generator for York time \(T\), and \(h_t=(-T)V\) for \(t\), since \(dT/dt=-T\).""")
define(r"""Write \(q_{ij}=\psi^4 g_{ij}\) with \(\psi>0\), \(g=\det g_{ij}\), and \(A^{ij}=\psi^{-10}a^{ij}\) with \(g_{ij}a^{ij}=0\). In constraint formulas a bar denotes geometry of \(g_{ij}\). Hold the matter density \(p\) fixed in this transformation and define \(P=p/\sqrt g\).""")
consequence('124 126',r"""The trace-free part of the canonical one-form becomes \(\int \sqrt g\,a^{ij}\delta g_{ij}\,d^3x\). The \(\delta\psi\) term vanishes by tracelessness. The scalar contribution is \(\int p\,\delta\phi\,d^3x\). These identities guide the choice of independent inputs. The quantum ordering and the smoothing of those inputs below are extra postulates.""")

section('Three momentum equations and their zero modes')
school()
consequence('125 126',r"""Start with two shapes of a gravitational wave and independent matter data. The momentum equations tell us how to supply the other components. We must also decide what happens to the spatially uniform part. Trying to divide that part by a wave number would divide by zero.""")
graduate()
tested('126',r"""The connection change for \(u_i=\partial_i\log\psi\) is \(2(\delta^i_j u_k+\delta^i_k u_j-g_{jk}g^{il}u_l)\) in \(\Gamma^i_{jk}\). In the divergence of \(\psi^{-10}a^{ij}\), the derivative weight and the two connection terms give \(-10+6+4=0\) times \(a^{ij}u_j\). Since \(\tau\) is constant, \(D_i=0\) becomes
\[
 \bar\nabla_j a^{ij}=\tfrac12 P\,g^{ij}\partial_j\phi .
\]""")
assume(r"""For a concrete chart use \(2\pi\)-periodic coordinates. Require invariance under \(x\mapsto-x\). Scalar and rank-two components are even, vector components odd. Use the flat reference metric \(I\). Let \(\mathcal P\) be orthogonal projection on flat transverse traceless (TT) tensors, those with zero flat trace and divergence. Choose \(g_{ij}=I_{ij}+h_{ij}\), \(h\) TT and small, and prescribe the TT momentum \(b=\mathcal P W\), \(W^{ij}=\sqrt g\,a^{ij}\). No smallness is imposed on \(b,p,\phi\).""")
consequence('125 126',r"""Solve the linear equations for \(W\) with its TT part fixed. The other rows are \(g_{ij}W^{ij}=0\) and \(\partial_j W^{ij}+\bar\Gamma^i_{jk}W^{kj}=p\,g^{ij}\partial_j\phi/2\). At \(g=I\) rotate each nonzero Fourier vector to axis 3. After dividing its divergence by \(i k\), set the specified third row to \((x_1,x_2,x_3)\). For trace \(r\) and TT difference \(d=W^{11}-W^{22}\), take
\[
 W^{11}=(r-x_3+d)/2,\quad W^{22}=(r-x_3-d)/2 .
\]
The TT part also fixes \(W^{12}\). At zero wave number there is no odd constant source. Five trace-free constants and the trace fix all six entries.""")
consequence('125',r"""Let \(H^m\) have squared Fourier norm weighted by \((1+k^2)^m\). For integer \(m\ge4\) the displayed inverse is bounded from trace and TT data in \(H^m\) and divergence in \(H^{m-1}\) to \(H^m\). Perturbing the coefficients by small \(\|h\|_{H^{m+1}}\) changes the map by a bounded amount tending to zero by the Sobolev product estimates. Choose the radius so the perturbation times the flat inverse has norm below one half and \(g\) stays positive. The geometric series proves invertibility with a uniform bound.""")

section('The remaining scalar equation')
school()
consequence('126 127',r"""There is one unknown scale factor at each point. Its equation is nonlinear. A positive lower barrier keeps the solution away from a collapsed metric. An upper barrier keeps it finite. Comparing two proposed solutions shows that they must agree.""")
graduate()
tested('124 126',r"""The connection change yields \(R=\psi^{-5}(-8\bar\Delta\psi+\bar R\psi)\), where \(\bar\Delta=\bar\nabla_i\bar\nabla^i\). The two kinetic squares \(|A|_q^2\) and \(p^2/q\) acquire weight \(\psi^{-12}\), and the gradient square weight \(\psi^{-4}\). Define
\[
 A_0=|a|_g^2+P^2/2,\qquad B_0=\bar R-\tfrac12|\bar\nabla\phi|_g^2.
\]
With \(E_T(\psi)=-\psi^5 C/\sqrt q\), the remaining equation is exactly
\[
 E_T(\psi)=-8\bar\Delta\psi+B_0\psi+c_T\psi^5-A_0\psi^{-7}=0 .
\]""")
assume(r"""Take sufficiently regular inputs, for example smooth inputs, with \(A_0\ge0\) and \(A_0\) not identically zero. Use the maximum principle, existence for coercive linear elliptic equations on a compact connected manifold, and elliptic regularity. The even chart construction also works at the indicated Sobolev regularity, with identities interpreted weakly when needed.""")
consequence('127',r"""Choose \(\lambda>0\) with \(B_0+\lambda\ge1\). Solve \((-8\bar\Delta+B_0+\lambda)w=A_0\). Then \(w>0\). At \(\epsilon w\) the residual is
\[
 A_0[\epsilon-(\epsilon w)^{-7}]+\epsilon w[c_T(\epsilon w)^4-\lambda]\le0
\]
for small positive \(\epsilon\). A sufficiently large constant has positive residual. Between these barriers add a constant \(M\) big enough that \(Mu-B_0u-c_Tu^5+A_0u^{-7}\) is increasing in \(u\). Iterating the positive inverse of \(-8\bar\Delta+M\) on this right side from below increases to a bounded solution by elliptic compactness.""")
consequence('127',r"""For a solution \(\psi\) and \(r>1\),
\[
 E_T(r\psi)-r E_T(\psi)=c_T(r^5-r)\psi^5+A_0(r-r^{-7})\psi^{-7}>0 .
\]
At the maximum ratio of a lower solution to a positive upper solution, a ratio above one contradicts the Laplacian sign at contact. This proves comparison and uniqueness. At the maximum of \(\psi\), \(y=\psi^4\) satisfies \(c_T y^3\le\max A_0+\max(0,-\min B_0)y^2\). The resulting polynomial growth bound will control the quantum integrals.""")

section('An exact wave and two ways to break it')
school()
consequence('128',r"""The example has both a matter wave and a gravitational wave. The positive gradient and tensor contributions vary in opposite ways. Together with the uniform matter momentum they balance the negative expansion term at every point. Deliberately changing one coefficient leaves an error at the crests. Changing another produces a momentum error a quarter cycle away. These are tests of the equations themselves.""")
graduate()
define(r"""Take \(g=I,\ c_T=4,\ \psi=s>0\). Choose any integer \(k\ge2s^2\), \(k>0\). Write \(\theta=kz\), \(R_s=s^6\), \(p=2R_s\), \(\phi=2s^2\cos\theta/k\), \(b_3=p\phi/2\), and \(\alpha=R_s\sqrt{1-3s^4/k^2}\). Set
\[
 a=\operatorname{diag}(\alpha\cos\theta-b_3/2,
                   -\alpha\cos\theta-b_3/2,b_3).
\]""")
tested('126 128',r"""Its trace is zero and \(2\partial_z b_3=p\,\partial_z\phi\). The other two divergences vanish. The squared tensor norm is \(2R_s^2\cos^2\theta\). Thus \(A_0=2s^{12}(1+\cos^2\theta)\), \(B_0=-2s^4\sin^2\theta\), and
\[
 s^7 E_T(s)=s^{12}(4-2\sin^2\theta-2-2\cos^2\theta)=0 .
\]
Direct substitution in the original ADM equations also gives zero. The volume is \((2\pi)^3s^6\). At fixed \(s\) the wave number can grow without bound. Increasing \(s\) with \(k\ge2s^2\) gives unbounded volume at the same clock reading.""")
tested('128',r"""With everything else fixed, increase \(\alpha^2\) by \(s^{12}\). The ADM density becomes \(C=2s^6\cos^2\theta\). In a separate trial replace \(b_3\) throughout the tensor by \(b_3+s^6\cos\theta\). Then \(D_3=2s^6 k\sin\theta\). These deliberate errors have different shapes.""")
figure('constraint-wave','128',r"""\textbf{Nonlinear tests. Check 128.} The exact family gives the central line. Each colored curve reports a different deliberate change. The vertical scale divides \(C\) by \(2s^6\) and \(D_3\) by \(2s^6 k\).""",r"""
\begin{tikzpicture}[x=1cm,y=1cm,font=\sffamily\small]
\foreach \y in {-1,0,1}{\draw[slate!25] (0,{1.1*\y})--(11.7,{1.1*\y});\node[left] at (0,{1.1*\y}){\y};}
\draw[slate] (0,-1.2)--(0,1.25);
\draw[sea,very thick,domain=0:360,samples=121] plot({11.7*\x/360},{1.1*cos(\x)*cos(\x)});
\draw[rust,thick,dashed,domain=0:360,samples=121] plot({11.7*\x/360},{1.1*sin(\x)});
\draw[ink,thick] (0,0)--(11.7,0);
\foreach \x/\lab in {0/0,2.925/\frac{\pi}{2},5.85/\pi,8.775/\frac{3\pi}{2},11.7/2\pi}{\node[below] at (\x,-1.15){\(\lab\)};}
\node[sea] at (2.2,1.57){Changed tensor amplitude};
\node[rust] at (8.6,1.57){Changed longitudinal component};
\node[slate] at (5.85,-1.92){Phase \(\theta\)};
\end{tikzpicture}""")


section('Where the quantum rules change')
school()
assume(r"""Each wave has two input numbers. The model assigns probabilities to whole lists of those numbers. For almost every list, solve the momentum and scale equations before reading out the geometry. The excluded lists have probability zero. Only independent inputs are blurred. The final constraints use the actual output fields.""")
graduate()
define(r"""Index a real orthonormal even Fourier basis for the flat TT tensor and scalar inputs by \(j\). Include the constant modes. Use one complex coordinate \(z_j\) per mode and product Gaussian probability \(d\gamma=\prod_j\pi^{-1}e^{-|z_j|^2}d^2z_j\), where \(\pi\) here is the circle constant. The Hilbert space \(\mathcal F\) is the closure of holomorphic polynomials of finitely many coordinates in \(L^2(\gamma)\). Monomials divided by square roots of factorials form the occupation basis. On polynomials, creation is multiplication by \(z_j\) and annihilation is \(\partial_{z_j}\).""")
assume(r"""Choose fixed dimensionless reference units, \(\ell>0\), \(m=4\), and \(\omega_j=\sqrt{1+k_j^2}\) for wave number \(k_j\). This weight is a choice of units for each quadrature. With \(\rho_j=\exp(-\ell^2 k_j^2/2)\) use
\[
 X_j=\rho_j\sqrt{2/\omega_j}\operatorname{Re}z_j,\qquad
 Y_j=-\rho_j\sqrt{2\omega_j}\operatorname{Im}z_j .
\]
Separate tensor and scalar lists by subscripts \(g,\phi\). Synthesize fields in the given basis, then use
\[
 h=\frac{\epsilon_g X_g}{\sqrt{1+\|X_g\|_{H^{m+1}}^2}},\quad
 b=Y_g,\qquad \phi=X_\phi,\qquad p=Y_\phi .
\]
Choose \(\epsilon_g\) inside the uniform inverse radius of section 6. This bounds the conformal metric displacement. It leaves all mode labels and arbitrarily large momenta available.""")
consequence('125 127 129 130',r"""Each Sobolev norm of the unsaturated lists has finite moments of every finite order. The sums of polynomial frequency weights times \(\rho_j^2\) converge, and the Gaussian moment bounds extend from finite sums by monotone convergence. Thus almost every list defines sufficiently regular fields. The scalar momentum constant has continuous nondegenerate distribution, so \(p\equiv0\) is a null event. In particular \(A_0\not\equiv0\) almost surely. The same full-measure set works for every finite \(t\). The elliptic iteration gives measurable fields. Values on the null set can be assigned using any one valid snapshot.""")

section('Two oscillator families and one joint readout')
school()
consequence('129',r"""Usually a quantum position and its momentum cannot both be read as ordinary numbers. Here a second oscillator supplies an opposite commutator. The two numbers read out together then commute. The original creation and annihilation rules still hold for each oscillator. This changes which quantities represent the Einstein data.""")
graduate()
assume(r"""Take the enlarged physical space \(\mathcal K=L^2(\gamma)\), equivalently two oscillator families \(\mathcal F_+\otimes\mathcal F_-\). At fixed time use multiplication by the reconstructed quantities as the actual ADM observables. Products use their joint spectral calculus, that is, multiplication by the complete pointwise products. No projection is inserted between factors. The second family provides the extra quantum variables needed for these commuting measurements.""")
consequence('129',r"""For one mode, let \(a_+=\partial_z,\ a_-=\partial_{\bar z}\) on polynomials in \(z,\bar z\). By Gaussian integration by parts their adjoints are \(a_+^\dagger=z-\partial_{\bar z}\) and \(a_-^\dagger=\bar z-\partial_z\). Each pair has commutator one, and operators from different pairs commute. The constant is a joint vacuum. Repeated creation gives orthogonal polynomials with leading terms \(z^n\bar z^m\) and squared norms \(n!m!\). Their triangular span is dense. Finite products give the stated identification for countably many modes.""")
tested('129',r"""Writing \(M_f\) for multiplication by \(f\), the measured coordinates satisfy
\[
 M_z=a_+^\dagger+a_-,\qquad M_{\bar z}=a_++a_-^\dagger,\qquad
 [M_z,M_{\bar z}]=-1+1=0 .
\]
The derivatives here treat \(z,\bar z\) as independent polynomial variables. The finite matrix comparisons use only columns away from the truncation boundary.""")
consequence('129',r"""Let \(P_+\) project onto the minus vacuum and \(\mathcal Q(f)=P_+ M_f P_+\) on that copy of \(\mathcal F_+\), interpreted by forms for unbounded positive symbols. For the occupation state \(|n\rangle\),
\[
 \mathcal Q(|z|^2)|n\rangle=(n+1)|n\rangle,\qquad
 \mathcal Q(z)\mathcal Q(\bar z)|n\rangle=n|n\rangle .
\]
Consequently solving the classical equations and then multiplying separately compressed quantum observables would be unjustified. The enlarged space and the product rule are essential parts of the repair.""")

section('An interacting generator with no upper bound')
school()
consequence('124 128 130',r"""The expansion rate acts as a clock. The generator uses the reconstructed volume to set energy costs. Its mean energy and the volume readout are different quantities. Changing a matter wave changes the cost of a gravitational wave. We can raise the mean energy as far as desired while keeping all four tests satisfied.""")
graduate()
assume(r"""Use the positive symbol \(h_t(z)=(-T(t))\int\psi_t^6\sqrt g\,d^3x\). On the plus space define the Hamiltonian \(H_t^+\) by the quadratic form
\[
 \mathfrak h_t[u]=\int h_t(z)|u(z)|^2\,d\gamma(z),\qquad
 \mathcal D_t=\{u\in\mathcal F_+:\mathfrak h_t[u]<\infty\}.
\]
On the two-family space use \(H_t^+\otimes I_-\). The extra family stays idle in this dynamics. The Hamiltonian uses a compression of the whole volume. The metric and constraints use the joint readout. These are separate postulates.""")
consequence('125 127 130',r"""Put \(A_{\max}=\max A_0\) and \(B_-=\max(0,-\min B_0)\). The maximum estimate implies
\[
 \max\psi^4\le\max\{(2A_{\max}/c_T)^{1/3},\,2B_-/c_T\}.
\]
The uniform momentum inverse bounds \(W\) by a constant times \(\|b\|_{H^m}+\|p\,g^{-1}d\phi\|_{H^{m-1}}\). Here \(d\phi\) is the spatial gradient covector. Metric coefficients and curvature are bounded in the chosen chart. Thus \(h_t\) has finite moments of all finite orders. All holomorphic cylinder polynomials belong to the form domain. The graph norm of multiplication by \(\sqrt{h_t}\) is complete on the closed holomorphic subspace intersected with its domain. The positive closed form therefore determines a self-adjoint operator.""")
consequence('127 130',r"""Translate the constant scalar momentum by a real amount \(R\). A normalized coherent function \(u_\zeta(z)=\exp(\bar\zeta z_0-|\zeta|^2/2)\) tilts the Gaussian into a translation by \(\zeta\) in that coordinate. Choose imaginary \(\zeta\) to produce \(R\), leaving \(\phi\) unchanged. For each fixed initial list and \(|R|\ge 2\max |p|\), the shifted \(\min A_0\) is at least \(R^2/(8\max g)\) from the scalar term alone. At the minimum of \(\psi\), \(c_T y^3+\max|B_0|y^2\ge\min A_0\) for \(y=\min\psi^4\). Hence the volume tends to infinity. Fatou's lemma makes the coherent means unbounded. This proves spectral unboundedness at every fixed clock reading.""")

section('Why time evolution stays unitary')
school()
consequence('127 131',r"""The energy function can depend on the clock reading. To justify continuous motion, first hold the generator fixed during each short interval. Each step preserves probability. The comparison below ensures that refining the steps gives one reversible evolution. The construction does not assume an energy ceiling.""")
graduate()
consequence('127 131',r"""For \(\delta\ge0\), advancing from \(t\) to \(t+\delta\) multiplies \(c_T\) by \(e^{-2\delta}\). The old \(\psi_t\) is a lower solution. Set \(r=e^{\delta/2}\). At \(r\psi_t\) the positive fifth-power term scales by \(r\) and the inverse-power term by \(r^{-7}\), making it an upper solution. Therefore
\[
 \psi_t\le\psi_{t+\delta}\le e^{\delta/2}\psi_t,\qquad
 e^{-\delta}h_t\le h_{t+\delta}\le e^{2\delta}h_t .
\]
All \(\mathcal D_t\) coincide. On compact time intervals the form norms are equivalent. Differences of the polarized forms are bounded by a constant times the time difference times the two common form norms, by the pointwise estimate and Cauchy--Schwarz.""")
consequence('131',r"""On a partition freeze the Hamiltonian at each left endpoint and use its spectral unitary group. It preserves its own form norm. Changes of frozen time cost at most \(e^{2|\delta|}\) in squared form norm. Multiplying these factors gives a uniform bound on every compact interval, also backward. For the same initial form vector \(u\), let \(v,w\) be two step solutions with maximal step \(\eta\). On common subintervals the derivative of \(\langle v,w\rangle\) is, up to \(i\) and sign, the difference of the two forms on \(v,w\). This weak derivative follows by spectral truncation for each frozen operator in its form norm. Its absolute value is at most \(C\eta\|u\|_{\rm form}^2\), for an interval-dependent \(C\).""")
consequence('131',r"""Integrating the overlap and using the identical initial data bounds \(\|v-w\|^2\) by a constant times \(\eta\). Thus refinements converge strongly, uniformly on compact intervals, first on the form domain and then on the full space by density. Reverse products converge by the same estimate. Their limits are inverses. Partition refinement through any intermediate time gives the composition law. This defines a unitary propagator \(U_+(t,s)\) for every finite pair of clock readings. Tensor with the identity for the full evolution.""")
consequence('131',r"""For initial data in the common form domain, uniform form bounds and strong Hilbert convergence imply weak convergence in the form domain at each time. In the integrated evolution equation test against a fixed form vector \(f\). Replacing frozen forms by the actual forms costs \(O(\eta)\) on compact intervals. Dominated convergence then gives \(i\,d\langle f,u(t)\rangle/dt=\mathfrak h_t[f,u(t)]\) weakly, with inner product linear in the second slot.""")
define(r"""The time argument \(s\) here is an initial clock reading, independent of the amplitude \(s\) used in the exact wave. Instantaneous energy means the spectrum of \(H_t^+\), with no claim that it is a conserved energy in proper time.""")


section('The quantum preservation theorem')
school()
consequence('126 127 129 133',r"""The probability of observing a failed constraint is exactly zero in this model. Opposite errors cannot hide by averaging to zero. Each allowed outcome separately passes the tests. The tests hold for every state at every finite clock time, including after quantum evolution.""")
graduate()
consequence('125 126 127 129 131 133',r"""Let \(r_t(z)=(q_{ij},\Pi^{ij},\phi,p)\) denote the reconstruction at clock time \(t\). Derivatives in the constraint expressions differentiate the spatial profiles, never the quantum probability amplitudes. By the momentum inverse, the scalar equation and the common full-measure property, the original nonlinear expressions obey
\[
 C(r_t(z))(x)=0,\qquad D_i(r_t(z))(x)=0
\]
for all spatial points and all finite times on one set of full measure. Define each residual using the joint multiplication calculus. For any smooth lapse \(N\) and shift \(X\),
\[
 \widehat C_t[N]=M_{\int N C(r_t)\,d^3x}=0,\qquad
 \widehat D_t[X]=M_{\int X^i D_i(r_t)\,d^3x}=0 .
\]
These are zero operators on the whole physical space, including states outside the energy form domain. For a fixed smearing, separate the finitely many summands first on sets where their absolute values are bounded. These sets exhaust the measure space up to a null set. Their sum has the unique bounded zero extension.""")
consequence('129 131 133',r"""With \(U=U_+(t,s)\otimes I_-\), conjugation by the same \(U\) transports the joint spectral measure and hence transports products. Both Heisenberg residuals \(U^\dagger\widehat C_t[N]U\) and \(U^\dagger\widehat D_t[X]U\) vanish. In particular their squared norms on every state are zero. This argument permits an explicitly time-dependent reconstruction. It requires no commutator between a time-independent constraint and a time-dependent Hamiltonian.""")
assume(r"""For the old zero-expansion counterexample add a static direct summand \(L^2((0,\infty),dL_f)\), with zero generator, constant matter, zero momenta and flat representatives \(q=\operatorname{diag}(1,1,(L_f/2\pi)^2)\). All admissible stretched representatives are identified by their circumference. This summand is stipulated separately. No transition between it and the expanding sector is included.""")
consequence('132 133',r"""Both constraints vanish identically on the static summand. Thus the coordinate artifact does not return in this quantum implementation. The theorem is a statement about a reconstructed physical space. There is no assertion of a quantum constraint algebra acting on arbitrary unconstrained geometries.""")

section('A test with ordinary canonical quantization')
school()
consequence('134',r"""As a separate check, require space to look the same at every point but allow different lengths in its three directions. Use the logarithm of the overall scale as the clock. In this smaller problem the usual quantum rules work, and the energy associated with this clock can be arbitrarily large.""")
graduate()
define(r"""Take a homogeneous flat torus with diagonal metric, diagonal gravitational momentum and spatially constant scalar and matter momentum. Put \(q_{ii}=\exp(2\alpha+2\beta_1 e_{1i}+2\beta_2 e_{2i})\) without summing \(i\), with \(e_1=(1,-1,0)/\sqrt2\), \(e_2=(1,1,-2)/\sqrt6\). Let \(m_i=\int q_{ii}\Pi^{ii}d^3x\) without summing, \(p_\alpha=2\sum_i m_i\), \(p_a=2e_a\cdot m\) for \(a=1,2\), and \(p_\phi=\int p\,d^3x\). These are the coefficients of \(\delta\alpha,\delta\beta_a,\delta\phi\) in the canonical one-form.""")
tested('134',r"""Spatial derivatives vanish, so all momentum constraints hold. Multiplying the uniform scalar constraint integral by \(24V\) gives
\[
 24V\int C\,d^3x
 =24\left[\sum_i m_i^2-\tfrac12(\sum_i m_i)^2+\tfrac12p_\phi^2\right]
 =-p_\alpha^2+6(p_1^2+p_2^2)+12p_\phi^2 .
\]
Choose the branch \(p_\alpha=-\Omega\) with \(\Omega=\sqrt{6(p_1^2+p_2^2)+12p_\phi^2}\).""")
assume(r"""Quantize this densitized expression with momenta \(-i\partial\) on the corresponding coordinates. Use square-integrable physical wave packets in \((\beta_1,\beta_2,\phi)\) at fixed \(\alpha\). Fourier transformation uses plane waves with spatial phase \(p_1\beta_1+p_2\beta_2+p_\phi\phi\).""")
consequence('134',r"""In momentum space multiply incoming packets by \(e^{-i(\alpha-\alpha_0)\Omega}\). Its modulus is one. On smooth packets of compact momentum support, \(i\partial_\alpha\Psi=\Omega\Psi\) gives
\[
 (\partial_\alpha^2-6\partial_{\beta_1}^2-6\partial_{\beta_2}^2
                      -12\partial_\phi^2)\Psi=0 .
\]
The multiplier gives unitary evolution on all packets by density. The constraint holds distributionally for general packets. The spectrum of \(\Omega\) is \([0,\infty)\) by its essential range. This independent example has no inhomogeneous modes. Its clock and momentum convention are distinct from the doubled construction.""")

section('Interaction and an observable distinction')
school()
consequence('129 130',r"""If gravity and matter were independent, changing the matter momentum would cost the same amount of energy for every gravitational momentum. Here the cost changes. A second test distinguishes the joint measurement from a prescription that discards the extra oscillator after each factor.""")
graduate()
tested('124 130',r"""Use constant \(g=I\), \(a=\operatorname{diag}(a_*,-a_*,0)\), constant \(\phi\), and \(p=P_*\). For \((a_*,P_*)\ne(0,0)\) the constant solution satisfies \(c_T\psi^{12}=2a_*^2+P_*^2/2\). The log-clock energy per reference volume \(\mathcal V=(2\pi)^3\) and its mixed derivative are
\[
 \frac{h_t}{\mathcal V}=\frac{2}{\sqrt3}\sqrt{4a_*^2+P_*^2},\quad
 \partial_{a_*}\partial_{P_*}\frac{h_t}{\mathcal V}
 =-\frac{8a_*P_*}{\sqrt3(4a_*^2+P_*^2)^{3/2}} .
\]""")
consequence('125 127 129 130',r"""This difference survives compression in the generator. Near these constant data the constraint inverse is continuous. For the scalar equation its linearization is \(-8\bar\Delta+5c_T\psi^4+7A_0\psi^{-8}\) there, with strictly positive constant potential. Local continuity follows by elliptic inversion. A mixed finite difference under two constant-mode translations is therefore nonzero on an open neighborhood. Such a neighborhood has positive Gaussian probability by finite-dimensional support and control of the smoothed tail in Sobolev norm.""")
consequence('129 130',r"""If the generator split into separate tensor and matter forms, this mixed finite difference of every translated coherent expectation would vanish. Such expectations integrate the symbol translated by any finite list of complex shifts. The resulting mixed difference is square integrable by the polynomial bound. Orthogonality to all finite Gaussian shift densities would make it zero almost everywhere. Indeed derivatives in the shifts generate every finite Hermite polynomial, whose span is dense. This contradicts the neighborhood above.""")
figure('constraint-clock','129 130',r"""\textbf{Two operator tests. Checks 129 and 130.} Left, the energy symbol divided by \(2\mathcal V/\sqrt3\) for three tensor inputs. The origin is a continuous limit. Right, the means of \(M_{|z|^2}\) in \(|n\rangle_+|0\rangle_-\) and of the separately compressed product in \(|n\rangle_+\). Each plotted value is an expectation.""",r"""
\begin{tikzpicture}[font=\sffamily\small]
\begin{scope}[x=1.12cm,y=.52cm]
\foreach \y in {0,2,4,6}{\draw[slate!20](0,\y)--(4,\y);\node[left] at (0,\y){\y};}
\draw[slate](0,6)--(0,0)--(4,0);
\foreach \x in {0,1,2,3,4}{\node[below] at (\x,0){\x};}
\foreach \a/\col in {0/ink,1/sea,2/rust}{
\draw[\col,very thick,domain=0:4,samples=50] plot(\x,{sqrt(4*\a*\a+\x*\x)});}
\node[ink] at (2.0,1.01){\(a_*=0\)};
\node[sea] at (.81,2.89){\(a_*=1\)};
\node[rust] at (.81,4.85){\(a_*=2\)};
\node[slate] at (2,-1.4){Matter momentum \(P_*\)};
\end{scope}
\begin{scope}[xshift=7.35cm,x=1.08cm,y=.52cm]
\foreach \y in {0,2,4,6}{\draw[slate!20](0,\y)--(4.1,\y);\node[left] at (0,\y){\y};}
\draw[slate](0,6)--(0,0)--(4.1,0);
\foreach \x in {0,1,2,3,4}{\node[below] at (\x,0){\x};\draw[slate!50](\x,\x)--(\x,{\x+1});
\fill[ink] (\x,\x) circle (2.1pt);\fill[sea] (\x,{\x+1}) circle (2.1pt);}
\node[sea] at (1.4,5.07){Joint mean \(n+1\)};
\node[ink] at (3.02,1.12){Separate mean \(n\)};
\node[slate] at (2,-1.4){Occupation \(n\)};
\end{scope}
\end{tikzpicture}""")


section('Scope, assumptions and provenance')
school()
consequence('123 128 129 130 131 132 133 134',r"""The repair prevents the four errors without banning high energies. It does so by changing the rules for constructing a snapshot. There is still a separate question about the motion connecting snapshots. Passing these four tests alone cannot establish every law of gravity.""")
graduate()
level('What is exact')
consequence('123 125 126 127 128 129 130 131 132 133',r"""The classical result applies on smooth developments without a CMC restriction. The quantum construction is local in the space of conformal metrics and uses inversion symmetry on the torus. It includes infinitely many inhomogeneous modes and has no maximum generator energy. The conformal metric bound and the input smoothing are real restrictions. The theorem gives no estimate uniform in the limit \(\ell\to0\). High energy here means unbounded spectral support at each clock time. It does not mean that every Einstein initial geometry is represented.""")
level('What remains open')
assume(r"""Use the doubled law as a replacement quantum theory. Its measured Einstein momenta are input-dependent operators. Whether they agree with the extrinsic curvature obtained from the evolving metric and a spacetime lapse and shift is \textbf{NOT COMPUTED}. Correspondence of this quantum generator with all classical Einstein histories, changes between arbitrary time slicings, a stable Lorentz-invariant vacuum and observed phenomenology are \textbf{NOT COMPUTED}. No measured data are used.""")
consequence('129 133 134',r"""There is a precise distinction between this result and canonical quantization of unrestricted gravity. The extra oscillator supplies the opposite commutator. Keeping the original canonical pair while multiplying compressed components would lose the joint-product identity. Only the separate homogeneous example in this study retains the ordinary canonical momentum rule for the reduced gravitational coordinates.""")
level('Derivation record')
source('Owner request and local construction, 24 December 2026','Constraint-preservation requirement and instruction to work without searches',r"""I used no external search or literature retrieval for this attempt. The ADM starting equations, linear elliptic facts, Gaussian representation and elementary operator theory are inputs. I derived the scaling, reconstructed wave, comparison estimates and countertests directly. No priority claim is made. An initial calculation checked the unit-lapse case. The final checks include a densitized lapse for general propagation and a quantitative bound for large uniform scalar momentum. Review clarified the null exceptions, the signs in the wave example, which momenta are diagonal, and the distinction between means and individual outcomes.""")
define(r"""Notation is local to this study. In scalar factors \(q,g\) denote determinants. In matrix equalities, inverses and norm subscripts they denote the respective metrics. A tensor norm contracts all indices with the indicated metric or its inverse. \(p\) is matter momentum density. \(K^{ij}\) is the expansion tensor. \(T\) is York time. \(C\) and \(D_i\) always denote the original constraints. \(z\) labels a spatial coordinate in the wave example and a complex oscillator coordinate in the Gaussian construction. \(M_f\) denotes a multiplication operator. \(H[N]\) is a smeared classical constraint, distinct from the physical generator \(H_t^+\).""")

section('Reproducing the checks')
school()
source('Local execution record, 24 December 2026','Six output blocks, checks 123--134',r"""Each comparison checks one integer equality. The programs share a list of arithmetic instructions. A separate symbolic calculation starts from the equations. The printed arguments justify statements about all energies and infinitely many modes. Sample counts measure arithmetic work.""")
constraint_topics=['Lapse, shift and constraint propagation','Trace split and clock coefficient',
    'Momentum inversion and the TT data','Conformal divergence and curvature',
    'Barriers, comparison and maximum bound','Exact wave and both negative controls',
    'Doubled oscillators and compressed products','Volume and mixed derivative',
    'Clock and form comparisons','Flat coordinate regression',
    'Products under common unitary conjugation','Homogeneous canonical quantization']
table([('Check','Subject','Comparisons per run')]+
      [(str(n),constraint_topics[n-123],str(counts['rust'][n])) for n in range(123,135)],
      [computed([n]) for n in range(123,135)])
graduate()
source('Calculation snapshot '+constraint_commit,'Local source and run record, checks 1--134',r"""Rust, C, C++, Python, Ruby and Wolfram Language each completed \textbf{"""+format(sum(counts['rust'][n] for n in range(123,135)),',')+r"""} new comparisons, \textbf{"""+format(sum(counts['rust'][n] for n in range(1,135)),',')+r"""} overall per implementation. The function \(\mathrm{verify}(\mathrm{path})\) reads triples for constants, addition, multiplication and equality. The independent symbolic tests are extra. The local calculation commit is
\par \texttt{"""+constraint_commit+r"""}.""")
source('Configured Mac, project root','Full verification with CMake, Cargo and the direct local Wolfram kernel',r"""Run from the project root. The first two commands verify all implementations, building the C program with CMake and Rust with Cargo. The rest repeat Rust separately.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                'python checks/program.py /tmp/context-instructions','cd checks/rust',
                '/Users/nsh/.cargo/bin/cargo build --offline',
                '/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions','cd ../..']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Local execution procedure','Verification and standalone Rust instructions')))
source('Project review activity on 24 December 2026','Independent terminology and blind evidence reviewers',r"""In the activity record match each assignment with its reply. The terminology reviewer is /root/constraint\_terms. The two document reviewers are /root/constraint\_audit and /root/constraint\_master.""")

constraint_study=body[:]
# EINSTEIN EVOLUTION
body=[]

section('Can the order of creation affect gravity?')
school()
assume(r"""\textbf{Change the quantum rule.} Keep Einstein's field equations. Give a collection of quanta an ordered list of mode labels. When a new quantum arrives, allow two possibilities at once. It can enter at the beginning or at the end. Its energy and the energy already present set the amplitudes. The two possibilities have a relative phase of one quarter turn.""")
consequence('148 149 150',r"""\textbf{A way to tell.} Add one quantum of energy 1 and one of energy 2. Repeat in reverse order. Both preparations have energy 3. The two resulting states have squared overlap \(9/25\). In a one-directional wave model the mean gravitational curvature component specified below differs by \(21/650\) in the model's units. The numbers are predictions of postulated rules. No measurement is claimed.""")
level('What had to be fixed')
consequence('135 144 147',r"""A spatial snapshot can satisfy all four Einstein constraints while its proposed motion contradicts its momentum. In the expanding example, matching only the volume loses the change of shape. The corrected evolution gives a separate expansion rate for each principal direction.""")
graduate()
consequence('137 138 139 140 146 148 151',r"""\textbf{Exact result in a restricted sector.} I construct operator-valued plane-fronted gravity and massless matter waves. One positive generator translates every field. The reconstructed momenta equal those obtained by differentiating the evolving metric and matter. Every component of the Einstein--scalar equations, all four constraints and the complete spatial momentum equation hold with a specified rule for products containing velocities. The identities use no expansion in energy, amplitude or wavelength.""")
consequence('123 136 145 152',r"""\textbf{General data.} Starting with a smooth Einstein development, one can also transport full histories and compress their readouts to positive clock frequencies. That construction requires a classical solution as input and a separate composite rule. It does not provide independent quantum dynamics for arbitrary geometries.""")
assume(r"""\textbf{Open target.} The wave solution includes only one direction of propagation and a fixed mode profile. A universal relativistic quantum gravity theory with arbitrary interacting wave packets, ordinary spacelike locality and unrestricted changes of slicing is \textbf{NOT COMPUTED}. The proposal was devised here without a literature search. I make no claim of historical priority.""")
define(r"""Count sections locally from this page. Sections 2--4 give the new quantum law and a test. Sections 5--8 address the missing dynamical equation. Sections 9--18 give the wave solution and continuous energy test. The closing sections cover general histories, limitations and verification.""")

section('A different creation operator')
school()
define(r"""A mode label specifies a wave frequency in a fixed unit. The lists \(12\) and \(21\) now count as two perpendicular state vectors. A quantum state can be a complex superposition of lists. The empty list is the vacuum. The usual squared-norm probability rule is retained.""")
graduate()
assume(r"""Choose units with \(\hbar=1\) and fundamental angular frequency one. For one species take
\[
 \mathcal W=\bigoplus_{r=0}^{\infty}\ell^2(\mathbb N_{>0}^{\,r}),\qquad
 H|w\rangle=E_w|w\rangle,\qquad E_w=\sum_{j=1}^{r}w_j .
\]
The list \(w=(w_1,\dots,w_r)\) has length \(r\). Basis vectors are orthonormal. The empty list \(\Omega\) has energy zero. For \(n>0\), let \(nw\) and \(wn\) denote concatenation. Use
\[
 \boxed{\displaystyle
 C_n^\dagger|w\rangle=
   \frac{n|nw\rangle+iE_w|wn\rangle}{\sqrt{n^2+E_w^2}} .}
\]
Here \(i^2=-1\), and \(C_n\) is the Hilbert adjoint of the displayed insertion. \(C_n\) is distinct from the scalar constraint \(C\).""")
level('Why those coefficients?')
assume(r"""On the vacuum use only left insertion. For a nonempty list require that the ratio of the magnitudes of the two amplitudes equal the ratio of the incoming and resident energies. Demand that each basis input have unit output norm, including a list for which the two insertions coincide. The ratio is a hypothesis. The choice of the positive imaginary relative phase fixes an orientation.""")
consequence('148 152',r"""For different outputs the two squared magnitudes sum to one. For coincident outputs the extra cross term must be zero. For nonzero magnitudes this requires the cosine of the phase difference to vanish. The quarter turn solves both conditions. Multiplying all mode energies by the same positive constant leaves the amplitudes unchanged.""")
consequence('148 149 150',r"""Each end insertion by itself is an isometry, composed here with a bounded diagonal weight. Thus \(\|C_n^\dagger\|\le2\). On superpositions the paths can interfere. The creation operator need not preserve the norm of an arbitrary input. Preparations below use normalized outputs. For a probabilistic implementation \(C_n^\dagger/2\) is a contraction and the stated state is conditional on success.""")

section('Removal, energy and the change in statistics')
school()
consequence('142 148 149',r"""One can remove a quantum from either exposed end. A label deep inside the list cannot be removed in one step. Repeating a label still allows arbitrarily many quanta. The transition strength has changed even for a list containing just one kind of quantum.""")
graduate()
define(r"""For nonempty \(w\), write \(w_{\rm L}\) for the list after deleting its first entry and \(w_{\rm R}\) for deletion of its last entry. The indicator \(\mathbf{1}_A\) equals one when \(A\) holds and zero otherwise.""")
tested('148',r"""Taking the adjoint gives \(C_n|\Omega\rangle=0\) and
\[
 C_n|w\rangle=
 \frac{n\,\mathbf1_{w_1=n}|w_{\rm L}\rangle
       -i(E_w-n)\mathbf1_{w_r=n}|w_{\rm R}\rangle}
      {\sqrt{n^2+(E_w-n)^2}} .
\]
For an all-\(n\) list of positive length both the upward and downward amplitudes have modulus one. With \([A,B]=AB-BA\), the commutator \([C_n,C_n^\dagger]\) is one on the vacuum and zero on those nonempty repeated lists.""")
consequence('142 148 149',r"""For comparison, on the conventional polynomial oscillator \(a^\dagger f=x f,\ af=df/dx\), one has \([a,a^\dagger]=I\), with \(I\) the identity. Independent bosonic creators commute. The ordered rule violates both properties. The two states on the next page cannot be identified by a change of basis that preserves the creators and the vacuum.""")
consequence('148',r"""The real diagonal operator \(H\) is self-adjoint on the sequences with \(\sum_w E_w^2|\Psi_w|^2<\infty\). Its spectrum is the nonnegative integers with unbounded upper end. Every output of \(C_n^\dagger\) has gained exactly \(n\), so
\[
 [H,C_n^\dagger]=nC_n^\dagger,\quad [H,C_n]=-nC_n,\qquad
 e^{itH}C_n^\dagger e^{-itH}=e^{int}C_n^\dagger .
\]
The commutators hold first on finite lists of basis states and the bounded time identity extends by continuity. The vacuum is stable. No upper occupation or frequency restriction was used.""")
define(r"""For the gravitational example take three independent copies of \(\mathcal W\), two for the gravitational polarizations and one for matter. The total generator is the sum of the three energies. Symbols in different copies commute.""")

level('Can creation reach the entire ordered space?')
consequence('148',r"""Yes, in the sense of dense linear span for the discrete model. Assume all shorter lists are in the span. On a rotation orbit of length \(d\) of a word with \(m\) entries, make a column for each rotation by inserting its first letter \(k_j\) into its tail. Suppress each nonzero normalization. The two entries go to that rotation and the next, with coefficients \(k_j,i(E-k_j)\), where \(E\) is the common energy. The determinant is
\[
 \prod_{j=1}^d k_j-(-i)^d\prod_{j=1}^d(E-k_j).
\]
For \(m>2\), each \(E-k_j\) exceeds the next cyclic letter. The second product is strictly larger. For \(m=2\) the phase gives a sum or a nonreal term. A single letter is immediate. Thus every such block is invertible, closing the induction from the vacuum.""")


section('A same-energy experiment with two orders')
school()
consequence('149',r"""Prepare mode 2 first, then mode 1. In a second run prepare mode 1 first, then mode 2. A filter that projects onto the one-dimensional span of the first state accepts the second with probability \(9/25\). This thought experiment needs a phase-sensitive test. A measurement of total energy cannot distinguish the runs.""")
graduate()
tested('148 149',r"""For \(l\ne r\), put \(U=C_l^\dagger C_r^\dagger|\Omega\rangle\) and \(V=C_r^\dagger C_l^\dagger|\Omega\rangle\). With the inner product linear in its second argument,
\[
 U=\frac{l|lr\rangle+ir|rl\rangle}{\sqrt{l^2+r^2}},\qquad
 V=\frac{r|rl\rangle+il|lr\rangle}{\sqrt{l^2+r^2}},
\quad
 \langle U,V\rangle=i\frac{l^2-r^2}{l^2+r^2}.
\]
For \(l=1,r=2\) the overlap is \(-3i/5\). The normalized states span two dimensions because \(1-|\langle U,V\rangle|^2=4l^2 r^2/(l^2+r^2)^2>0\). Equal labels are a separate case with identical preparations.""")
level('A way to rule out the proposed law')
consequence('142 149 150',r"""For ordinary independent boson modes the two prepared vectors coincide. In this proposal the predicted probability depends only on the energy ratio. The wave calculation below supplies a second distinction, a difference in the mean of a particular Ricci component. It uses the same two states and a specified matter-field normalization. Neither calculation establishes that physical particles obey the new rule.""")
figure('flow-tide','149 150 152',r"""\textbf{Two order tests. Checks 149, 150 and 152.} Left, the overlap probability for distinct labels as a function of \(r/l\). The curve shows the formula between the allowed ratios. At equal labels the probability is one. Right, the excess of \(\langle{}^{4}R_{uu}\rangle\) over its vacuum value in the wave model, with \(l=1,r=2\). Both predictions are dimensionless in the chosen units.""",r"""
\begin{tikzpicture}[font=\sffamily\small]
\begin{scope}[x=1.45cm,y=2.85cm]
\foreach \y in {0,.5,1}{\draw[slate!25](1,\y)--(5,\y);\node[left]at(1,\y){\y};}
\draw[slate](1,1.05)--(1,0)--(5,0);
\foreach \x in {1,2,3,4,5}{\node[below]at(\x,0){\x};}
\draw[sea,very thick,domain=1:5,samples=90] plot(\x,{((\x*\x-1)/(\x*\x+1))^2});
\draw[sea,fill=white](1,0)circle(1.7pt);\fill[sea](1,1)circle(1.7pt);
\fill[rust](2,.36)circle(2pt);\node[ink] at(2.60,.25){\(9/25\)};
\node[slate]at(3,-.28){Energy ratio};
\end{scope}
\begin{scope}[xshift=9cm,x=1cm,y=14.25cm]
\foreach \y in {0,.1,.2}{\draw[slate!25](0,\y)--(4.25,\y);\node[left]at(0,\y){\y};}
\fill[sea] (.58,0)rectangle(1.62,{2/13});
\fill[rust] (2.66,0)rectangle(3.70,{121/650});
\node[white] at (1.1,.113){\(2/13\)};\node[white] at(3.18,.145){\(121/650\)};
\node[below]at(1.1,0){\(2\to1\)};\node[below]at(3.18,0){\(1\to2\)};
\node[slate]at(2.1,-.056){Preparation order};
\end{scope}
\end{tikzpicture}""")

section('The metric, momentum and four constraints')
school()
define(r"""Think of a stack of spatial maps labeled by time. The lapse \(N\) tells how much proper time separates adjacent maps in the normal direction. The shift \(X\) describes how the spatial labels slide between them. Subtracting the slide isolates the change in distances.""")
graduate()
define(r"""Use signature \((-+++)\), \(16\pi G_N=1\), light speed and reduced Planck constant one. Spatial indices \(i,j,k\) run from 1 through 3. Sum repeated upper and lower indices. With a positive metric \(q_{ij}\), inverse \(q^{ij}\), \(q=\det(q_{ij})\), and \(N>0\), write
\[
 ds^2=-N^2dt^2+q_{ij}(dx^i+X^i dt)(dx^j+X^j dt).
\]
Dots denote coordinate time derivatives. Let \(\nabla\) be the spatial metric connection. Write \(R_{ij}\) for its Ricci tensor, \(R=q^{ij}R_{ij}\) and \(\Delta=\nabla^i\nabla_i\). For either metric use
\[
 \Gamma^a_{bc}=\tfrac12 g^{ad}(\partial_b g_{dc}+\partial_c g_{db}-\partial_d g_{bc}),\qquad
 R_{ij}=\partial_k\Gamma^k_{ij}-\partial_j\Gamma^k_{ik}
       +\Gamma^k_{kl}\Gamma^l_{ij}-\Gamma^k_{jl}\Gamma^l_{ik}.
\]
Here \(g\) in the connection formula denotes the metric being differentiated. Use a left superscript \(4\) for spacetime curvature.""")
assume(r"""Use a massless real scalar \(\phi\). The classical definitions and the initial-data tests are
\[
\begin{aligned}
 K_{ij}&=(\dot q_{ij}-\mathcal L_X q_{ij})/(2N),&
 K&=q^{ij}K_{ij},\\
 \Pi^{ij}&=\sqrt q(K^{ij}-q^{ij}K),&
 p&=\sqrt q(\dot\phi-X^i\partial_i\phi)/N,\\
 \Pi&=q_{ij}\Pi^{ij},&
 B&=\Pi^{ij}\Pi_{ij}-\Pi^2/2,\\
 C&=(B+p^2/2)/\sqrt q+\sqrt q(-R+|\nabla\phi|^2/2),\\
 D_i&=-2q_{ij}\nabla_k\Pi^{jk}+p\,\partial_i\phi .
\end{aligned}
\]
Require \(C=0\) and \(D_i=0\) for all three indices. Here \(\mathcal L_X\) is the Lie derivative, \(|\nabla\phi|^2=q^{ij}\partial_i\phi\partial_j\phi\), and \(\Pi^{ij},p\) are densities of weight one. Hence \(\nabla_k\Pi^{jk}=\partial_k\Pi^{jk}+\Gamma^j_{ka}\Pi^{ak}\).""")
tested('135',r"""Taking the trace gives \(\Pi=-2\sqrt q K\). Thus \(K_{ij}=(\Pi_{ij}-q_{ij}\Pi/2)/\sqrt q\). The factor of one half requires three spatial dimensions.""")

section('The complete evolution test')
school()
define(r"""We must test the rate of change of every independent entry of the metric and its momentum, and both scalar variables. An error can occur in the acceleration even when the initial velocity is right. The tests below keep those two questions separate.""")
graduate()
assume(r"""Use the Arnowitt--Deser--Misner (ADM) equations with generator \(\int(NC+X^iD_i)d^3x\), varying with lapse and shift fixed. Use periodic data or local variations supported away from boundaries. With zero cosmological constant the spacetime form is \({}^{4}R_{\mu\nu}=\partial_\mu\phi\,\partial_\nu\phi/2\) and \({}^{4}\Box\phi=0\), where \(\mu,\nu\) include time and \(\Box\) is the metric wave operator.""")
assume(r"""Take the general Hamilton equations as input in these conventions. Checks 135, 139 and 140 test the reconstruction and wave specialization.
\[
\begin{aligned}
 \dot q_{ij}&=\frac{2N}{\sqrt q}(\Pi_{ij}-\tfrac12 q_{ij}\Pi)+\mathcal L_Xq_{ij},\\
 \dot\phi&=N p/\sqrt q+X^i\partial_i\phi,\\
 \dot p&=\partial_i(N\sqrt q\,\nabla^i\phi+X^i p),\\
 \dot\Pi^{ij}&=\mathcal R^{ij}+\mathcal L^{ij}+\mathcal B^{ij}+
                  \mathcal M^{ij}+\mathcal L_X\Pi^{ij},\\
 \mathcal R^{ij}&=-N\sqrt q(R^{ij}-q^{ij}R/2),\\
 \mathcal L^{ij}&=\sqrt q(\nabla^i\nabla^j N-q^{ij}\Delta N),\\
 \mathcal B^{ij}&=\frac{N}{\sqrt q}
  \left(\tfrac12Bq^{ij}-2\Pi^{ik}q_{kl}\Pi^{lj}+\Pi\,\Pi^{ij}\right),\\
 \mathcal M^{ij}&=\frac{Np^2}{4\sqrt q}q^{ij}+
     \frac{N\sqrt q}{2}\left(\nabla^i\phi\nabla^j\phi-\tfrac12q^{ij}|\nabla\phi|^2\right).
\end{aligned}
\]
In the curvature variation use two integrations by parts on the derivatives of \(\delta q\). For the other metric derivatives use \(\delta\sqrt q=\sqrt q\,q^{ij}\delta q_{ij}/2\) and \(\delta q^{-1}=-q^{-1}(\delta q)q^{-1}\) in matrix notation.""")
define(r"""The two transport terms differ because the momentum is a density,
\[
\begin{aligned}
 (\mathcal L_X q)_{ij}&=X^k\partial_k q_{ij}+q_{kj}\partial_iX^k+q_{ik}\partial_jX^k,\\
 (\mathcal L_X\Pi)^{ij}&=\partial_k(X^k\Pi^{ij})-\Pi^{kj}\partial_kX^i-\Pi^{ik}\partial_kX^j .
\end{aligned}
\]
For a proposed motion, the momentum residual below means right side minus time derivative. The metric and its momentum each contribute six equations.""")

section('Why valid snapshots can give the wrong motion')
school()
consequence('135 144',r"""Imagine that an initially cubic cell has momentum asking it to stretch along one edge and shrink along another. Scaling all edges by the same factor cannot supply this motion. The missing information is shear, the change of shape at fixed volume.""")
graduate()
define(r"""On a flat torus take initial metric \(q_{ij}=s^4\delta_{ij}\), constant \(s>0\), spatially constant matter and constant density \(p\). Write \(K^i{}_j=\tau\delta^i_j/3+s^{-6}\operatorname{diag}(a_1,a_2,a_3)^i{}_j\), with \(\tau>0,\ \sum_i a_i=0\). These are the diagonal, constant trace-free momentum inputs of a conformal reconstruction with flat reference metric. The momentum \(\Pi^{ij}\) is defined by section 5.""")
consequence('124 135 144',r"""All momentum constraints hold. The scalar constraint is
\[
 \sum_i a_i^2+\tfrac12p^2=\tfrac23 s^{12}\tau^2.
\]
At fixed \(a_i,p\), varying only \(\tau\) and solving this equation again changes the volume. The trace-free part of \(\dot q_{ij}\) remains zero for that sequence of isotropic metrics. Einstein evolution instead requires, at the initial slice,
\[
 \left[\frac{\dot q_{ii}}{q_{ii}}-\frac{\dot q_{jj}}{q_{jj}}\right]_{\rm average}
   =2s^{-6}(a_i-a_j)\langle N\rangle
\]
with no sum over \(i,j\). The spatial mean of each periodic shift derivative is zero. For nonzero shear some difference is nonzero since \(N>0\). This refutes fixed-label volume rescaling as a general evolution rule.""")
level('A second obstruction')
consequence('136',r"""Suppose a self-adjoint generator \(H\) is bounded below and a bounded real multiplication observable \(B_0\) has purely multiplicative Heisenberg velocity \(D=i[H,B_0]\). Assume the phase operators \(e^{irB_0}\) preserve a common form core and the following differentiation is legitimate there. Then
\[
 \frac{d}{dr}\langle e^{irB_0}v,H e^{irB_0}v\rangle
 =\langle v,Dv\rangle .
\]
Since \(D\) commutes with \(B_0\), the slope is constant. A lower bound for every real \(r\) forces zero slope. Polarization gives \(D=0\) as a form. This argument concerns commutator motion. Explicit time dependence of the readout is separate. It does not exclude noncommuting quantum fields.""")

section('An exact repair for the expanding cell')
school()
consequence('144 147',r"""Start all three edges at the same length. The repaired cell can expand at different rates in different directions. The old and new cells can have identical volumes throughout. Measuring only that volume misses the error.""")
graduate()
define(r"""Use proper time \(T>0\), unit lapse and zero shift. Set
\[
 T_0=1/\tau,\quad r_i=\tfrac13+T_0a_i/s^6,\quad b=T_0p/s^6,\qquad
 \lambda=T/T_0 .
\]""")
tested('135 144',r"""Then \(\sum_i r_i=1\) and \(\sum_i r_i^2+b^2/2=1\). The scalar Kasner solution matching all initial data is
\[
\begin{aligned}
 q_{ii}&=s^4\lambda^{2r_i},& \sqrt q&=s^6\lambda,&
 \phi&=\phi_0+b\log\lambda,\\
 K^i{}_i&=r_i/T,& \Pi^{ii}&=\frac{\sqrt q}{T}q^{ii}(r_i-1),&
 p&=\frac{\sqrt q}{T}b .
\end{aligned}
\]
The metric and momentum are diagonal. Repeated \(i\) in these individual entries does not indicate summation.""")
consequence('144',r"""The time-time Ricci component is \((1-\sum_i r_i^2)/T^2=b^2/(2T^2)\). Each spatial diagonal component divided by \(q_{ii}\) is \(r_i(\sum_j r_j-1)/T^2=0\). All mixed components vanish by the diagonal homogeneous connection. Since \(\sqrt q/T\) is constant, \(\dot p=0\) and \(\dot\Pi^{ii}=-2r_i\Pi^{ii}/T\), also obtained from the momentum equation. The four constraints hold for every \(T>0\). This gives no evolution through \(T=0\).""")
figure('flow-kasner','144 147',r"""\textbf{Equal volumes, different shapes. Checks 144 and 147.} For \((r_1,r_2,r_3)=(2/3,1/3,0)\) and \(b^2=8/9\), the normalized edge lengths are \(x^2,x,1\) at \(x=(T/T_0)^{1/3}\). Uniform rescaling gives \(x\) on every axis. Both products equal \(x^3\).""",r"""
\begin{tikzpicture}[x=6cm,y=.77cm,font=\sffamily\small]
\foreach \y in {0,1,2,3,4}{\draw[slate!20](0,\y)--(2,\y);\node[left]at(0,\y){\y};}
\draw[slate](0,4.1)--(0,0)--(2,0);
\foreach \x in {.5,1,1.5,2}{\node[below]at(\x,0){\x};}
\draw[sea,very thick,domain=.25:2,samples=72]plot(\x,{\x*\x});
\draw[rust,very thick,dashed](.25,.25)--(2,2);
\draw[ink,thick](.25,1)--(2,1);
\fill[ink](1,1)circle(2pt);
\node[sea]at(1.42,3.45){First edge};
\node[rust]at(1.85,2.45){Second};
\node[ink]at(1.8,.57){Third};
\node[slate]at(1,-.86){Cube root of the proper time ratio \(x\)};
\end{tikzpicture}""")

section('Three quantum fields on a wave front')
school()
define(r"""Let a wave move along the positive \(z\) axis at the speed of light. Its pattern depends on \(u=t-z\), so moving forward with the wave keeps the pattern fixed. Use two fields for the stretching of space and one for matter. Each frequency has its own creation and removal operations. High frequencies enter with small but nonzero weights.""")
graduate()
assume(r"""Use coordinates \(u=t-z,\ v=(t+z)/2,\ x,y\), all real in fixed units. A prime denotes \(d/du\). For each \(Y=A,B_\times,\phi\) in its own copy of the ordered space, postulate
\[
 Y(u)=\sum_{n=1}^\infty 2^{-n}
       \left(e^{-inu}C_n+e^{inu}C_n^\dagger\right),\qquad J=\phi'.
\]
The two polarizations are \(A,B_\times\). The scalar current is \(J\). Take ordinary Hilbert space products for the spacetime field equations, including \(J^2\) with its vacuum term. Use no subtraction.""")
consequence('143 148 152',r"""Every derivative of order \(k\ge0\) has a norm bound \(4\sum_{n\ge1}n^k2^{-n}\), finite by the ratio test. In particular these are smooth bounded self-adjoint fields on the full Hilbert space. Translation in \(t\) is conjugation by \(e^{itH}\) using the total additive energy. Each factor is periodic in \(u\). A translation in \(z\) gives the opposite phase. The equal-\(u\) triple \(A,B_\times,J\) commutes because the factors are independent.""")
level('A test of noncommutativity')
consequence('142 143 148 150',r"""Write \(\langle O\rangle_\Omega\) for a vacuum expectation, with the product vacuum for several fields. Only the one-letter intermediate states contribute, since \(C_m C_n^\dagger|\Omega\rangle=\delta_{mn}|\Omega\rangle\). Hence
\[
\begin{aligned}
 \langle[A(u),A(w)]\rangle_\Omega
    &=-2i\sum_{n\ge1}4^{-n}\sin(n(u-w)),\\
 \langle[A,A']\rangle_\Omega&=2i\sum_{n\ge1}n4^{-n}=8i/9,\qquad
 \langle J^2\rangle_\Omega=\sum_{n\ge1}n^24^{-n}=20/27 .
\end{aligned}
\]
The sums follow by applying \(x\,d/dx\) to \(x/(1-x)\) once and twice at \(x=1/4\). These expectation identities do not require a scalar commutator on all states. In particular the ordered law cannot be replaced by commuting random wave amplitudes at different times.""")

section('An exact spacetime with a quantum source')
school()
consequence('137 138 147',r"""The two stretching patterns change the shape of a small ring. Their contributions to the trace of its tidal acceleration cancel. The scalar wave changes the trace. This gives a separate test for how matter curves spacetime.""")
graduate()
define(r"""Put \(\rho^2=x^2+y^2,\ P_+=x^2-y^2,\ P_\times=2xy,\ \Delta_\perp=\partial_x^2+\partial_y^2\). Choose
\[
\begin{aligned}
 F&=\tfrac14+A^2+B_\times^2+P_+ A+P_\times B_\times+(1-\rho^2)J^2/4,\quad G=1+F,\\
 ds^2&=-2du\,dv+dx^2+dy^2+Fdu^2 .
\end{aligned}
\]
Scalar constants multiply the identity. Subscripts on \(G\) denote partial derivatives. Transverse indices \(a,b\) range over \(x,y\).""")
consequence('137 138',r"""For \(\rho\le1\), completing the two squares gives
\[
 G=1+(A+P_+/2)^2+(B_\times+P_\times/2)^2
       +(1-\rho^4)/4+(1-\rho^2)J^2/4\ \ge 1 .
\]
This ensures spacelike \(t\)-slices in the interior of this cylinder. The spacetime calculation itself needs no division by \(G\).""")
tested('137 138',r"""Write \(\eta\) for the flat metric and \(l=du\) with indices raised by \(\eta\). Then \(l^2=0,\ l^\mu\partial_\mu F=0\). The metric inverse is \(\eta^{\mu\nu}-F l^\mu l^\nu\) and the determinant is \(-1\). Substitution gives
\[
 {}^4\Gamma^\lambda_{\mu\nu}
 =\tfrac12\left[l^\lambda(l_\nu F_\mu+l_\mu F_\nu)-l_\mu l_\nu\partial^\lambda_\eta F\right].
\]
Here \(F_\mu=\partial_\mu F\). Each quadratic Ricci term contracts two null factors or a null factor with a derivative along the invariant direction. This eliminates it in the displayed order. Thus
\[
 {}^4R_{\mu\nu}=-\tfrac12\Delta_\perp G\,l_\mu l_\nu
   =\tfrac12J^2 l_\mu l_\nu,\qquad {}^4\Box\phi=\partial_\mu(l^\mu J)=0 .
\]
Indeed \(\Delta_\perp P_+=\Delta_\perp P_\times=0\) and \(\Delta_\perp\rho^2=4\).""")
consequence('138 143 147 148',r"""The transverse tidal entries are \({}^4R_{uaub}=-G_{ab}/2\). Their off-diagonal entry is \(-B_\times\). The difference \(\mathcal T={}^4R_{uxux}-{}^4R_{uyuy}=-2A\) has \(\langle[\mathcal T,\mathcal T']\rangle_\Omega=32i/9\). Thus a component of curvature exhibits the quantum commutator directly.""")

section('How to multiply a velocity by a field')
school()
consequence('141 151',r"""An operator may take a state from one value of a field to another. A derivative must then account for both values. For a cube the usual slope at one value is three times its square. Averaging the two endpoint slopes generally gives the wrong answer. Averaging over the whole interval gives the exact change per unit step.""")
graduate()
tested('141 151',r"""For a transition between values \(x,y\) of a self-adjoint \(Y\), the product rule for \((Y^3)'\) gives the coefficient \(x^2+xy+y^2\) of \(Y'\). The Jordan prescription, half the sum of the two orders of \(3Y^2\) and \(Y'\), gives \(3(x^2+y^2)/2\). The first minus the second is \(-(x-y)^2/2\).""")
assume(r"""For the ADM decomposition fix \(Z=(A,B_\times,J)\). Combine classical expressions in this chart first. Use joint functional calculus for functions of \(Z\). For a term linear in velocities, a one-form \(\omega=\sum_j f_j(z)\,dz_j\) on the space of values \(z\) of \(Z\), prescribe
\[
 [\omega]_Z=\sum_j\int_0^1 f_j((1-r)L_Z+rR_Z)[Z'_j]\,dr .
\]
Here \(L_Z,R_Z\) are left and right multiplication. This formula is shorthand for replacing each Fourier wave \(e^{i\xi\cdot z}\) of \(f_j\) in the integral by \(e^{i(1-r)\xi\cdot Z}Z'_j e^{ir\xi\cdot Z}\). Preserve derivatives of entire fluxes. Cancel identical quadratic velocity terms before evaluation. No rule for arbitrary higher powers of velocity is assumed.""")
consequence('139 140 151',r"""Multiply the smooth coefficients by a smooth compact cutoff equal to one on a convex box containing the spectra. Their Fourier transforms decay faster than any power, so the integrals converge in norm. Joint spectral step approximations reduce the rule to integration along a segment between two spectral points. Norm convergence of the approximations and the integrable Fourier bound give independence of the extension. Reversing \(r\) gives self-adjoint output for real coefficients.""")
consequence('151',r"""Differentiating the exponential power series inserts one \(i\xi\cdot Z'\) in each possible position. The integral of \((1-r)^a r^b/(a!b!)\) is \(1/(a+b+1)!\) for nonnegative integers \(a,b\). The coefficients therefore agree term by term and \([df]_Z=\partial_u f(Z)\) for \(f\) without explicit \(u\). Transverse differentiation acts only on coefficients. This linear rule preserves identities of one-forms. It is specific to these field coordinates.""")
section('Reconstruction from the moving metric')
school()
consequence('135 139 151',r"""Use two ways to determine momentum. First differentiate the distances on each space slice and remove the slide of the coordinates. Then run the momentum formula backwards to predict how the distances change. Each entry agrees, including those that stay at zero.""")
graduate()
consequence('137 139',r"""Restrict to \(\rho<1\). Use \(\partial_z=-\partial_u\) on wave profiles. Write \(\delta_{ab}\) for the identity matrix. Reading off the metric in \(t,x,y,z\) gives
\[
 q_{ij}=\operatorname{diag}(1,1,G),\qquad
 N=G^{-1/2},\qquad X^z=\beta=G^{-1}-1,\quad X^a=0.
\]""")
define(r"""Set \(P=\partial_u(\log G)/2,\ S_a=G_a/(2G)\). In subsequent component equations \(P\) inside a product represents the one-form \(dG/(2G)\) before applying section 11. In particular \(fP\) denotes \([f\,dG/(2G)]_Z\). A prime outside a lifted quantity differentiates the whole operator.""")
tested('135 139 151',r"""Subtracting the shift and dividing by \(2N\) as in the definition of \(K_{ij}\) gives
\[
 K_{ab}=0,\qquad K_{az}=\frac{G_a}{2\sqrt G},\qquad
 K_{zz}=-\frac{G'}{2\sqrt G},\qquad K=-\frac{G'}{2G^{3/2}} .
\]
For example \(\dot q_{zz}-(\mathcal L_Xq)_{zz}=G'+\beta G'-2G\partial_z\beta=-G'/G\). Raising indices and subtracting the trace gives the densities
\[
 \boxed{\Pi^{ab}=\delta^{ab}P,\quad\Pi^{az}=S_a,\quad
       \Pi^{zz}=0,\quad \Pi=2P,\quad p=J .}
\]
Here \(p=G(1+\beta)J\).""")
consequence('135 139 151',r"""Conversely the metric right sides for \(ab,az,zz\) reduce respectively to
\[
 0,\qquad 2S_a+G\partial_a\beta=0,\qquad
 -2P-\beta G'+2G\partial_z\beta=G' .
\]
The last equality is an identity of one-forms, since \(\partial_z\beta=G'/G^2\). For the matter equations the two right sides are \(J/G-\beta J=J\) and \(\partial_z(-J/G+\beta J)=J'\). These are exactly the derivatives under the quantum energy generator. There is no independently adjustable momentum.""")

section('All four constraints at every time')
school()
consequence('138 139',r"""The spreading of the wave across the two transverse directions has just the right size to balance the squared matter current. This same balance appears in two of the four constraints. The other two hold because differentiating the same smooth function in opposite orders gives the same result.""")
graduate()
define(r"""Let \(S^2=S_x^2+S_y^2\) and let \(\mathcal E=\Delta_\perp G+J^2\) measure the local mismatch of curvature and matter. Keep this mismatch arbitrary until the end of the test.""")
tested('139 151',r"""The only possibly nonzero spatial connection components up to symmetry in the lower indices are
\[
 \Gamma^a_{zz}=-G_a/2,\qquad \Gamma^z_{az}=S_a,\qquad \Gamma^z_{zz}=-P .
\]
The spatial Ricci entries and trace are
\[
 R_{ab}=-G_{ab}/(2G)+S_a S_b,\qquad R_{az}=0,\qquad
 R_{zz}=GR/2,\qquad R=-\Delta_\perp G/G+2S^2 .
\]
In \(R_{zz}\) the two derivatives of \(\Gamma^z_{zz}\) cancel, as do its two squared terms. In \(R_{az}\) the derivatives of \(S_a\) cancel and the two products involving \(P\) have opposite signs.""")
consequence('135 139',r"""The transverse diagonal momenta contribute \(2P^2\) and trace subtraction contributes \(-2P^2\). The off-diagonal entries give \(B=2GS^2\) after this cancellation. The two scalar contributions together give \(J^2/\sqrt G\). Thus
\[
 C=\frac{2GS^2+J^2-GR}{\sqrt G}=\frac{\mathcal E}{\sqrt G}.
\]""")
consequence('138 139 151',r"""For the longitudinal divergence use \(\sum_a(\partial_a S_a+2S_a^2)=\Delta_\perp G/(2G)\). For the transverse divergence use \(S_a=\partial_a(\log G)/2\). Hence
\[
 D_z=-\Delta_\perp G-J^2=-\mathcal E,\qquad
 D_a=-2(\partial_a P-\partial_u S_a)=0 .
\]
Since the wave has \(\mathcal E=0\) identically, all four constraints hold at every time as operator identities. No selection of initial quantum states or cancellation between expectation values is required.""")

section('The six momentum equations')
school()
consequence('140 146',r"""The hardest test is the entry along the direction of travel. Its momentum is zero. Every force that would change it must therefore be balanced. The full calculation gives exactly half the source mismatch divided by the square of the metric entry. A wrong source is detectable.""")
graduate()
tested('140',r"""For \(ab\) the curvature, kinetic and transverse lapse terms from section 6, respectively, are
\[
\begin{aligned}
 &G_{ab}/(2G)-S_aS_b+\delta_{ab}(-\Delta_\perp G/(2G)+S^2),\\
 &\delta_{ab}S^2-2S_aS_b,\\
 &-G_{ab}/(2G)+3S_aS_b+\delta_{ab}(\Delta_\perp G/(2G)-2S^2).
\end{aligned}
\]
They sum to zero, and the two scalar terms cancel. Here \(\partial_a N=-NS_a\), and the transverse part of \(\sqrt G\Delta N\) is \(\sum_a\partial_a(\sqrt G\partial_a N)\).""")
consequence('140 151',r"""The longitudinal lapse contribution combines with shift transport as
\[
 \delta_{ab}\partial_z(\beta P-N\partial_z N)
  =-\delta_{ab}\partial_z P=\delta_{ab}P' .
\]
Indeed \(N\partial_z N=P/G\) in the one-form rule. Evaluate the flux first, then take the derivative. This avoids any factorization of its second derivative.""")
tested('140 151',r"""For \(az\) the curvature and matter entries vanish. The two kinetic products cancel. The lapse and shift give
\[
 \frac{\partial_aP-2S_aP}{G}
  -\beta\partial_a P+\frac{2S_aP}{G}
   =\partial_aP=S_a' .
\]
Here \(\partial_aP\) inside the rule is the transverse derivative of \(dG/(2G)\).""")
consequence('139 140 151',r"""For \(zz\) the curvature term vanishes since \(R_{zz}=GR/2\). The longitudinal Hessian cancels against its own trace contribution. In order, the kinetic, lapse, shift and matter terms give
\[
 -\frac{S^2}{G}
 +\underbrace{\frac{\Delta_\perp G}{2G^2}-\frac{3S^2}{G}}_{-N\Delta_\perp N}
 +\frac{4S^2}{G}+\frac{J^2}{2G^2}
 =\frac{\mathcal E}{2G^2}.
\]
For the wave this equals \(0=\dot\Pi^{zz}\). The three transverse, two mixed and one longitudinal entries now all agree with differentiation of the reconstructed momentum.""")

section('A deliberate error in the gravitational source')
school()
consequence('138 139 140 146',r"""A test that always reported zero would tell us little. Change the curvature by a small known amount and leave the matter alone. Two constraints and one momentum equation now fail. Their errors grow in fixed proportions, with one going in the opposite direction.""")
graduate()
define(r"""Replace \(G\) by \(G_\epsilon=G+\epsilon\rho^2\) with \(\epsilon\ge0\). Reconstruct the lapse, shift and momenta from this perturbed metric. Write \(\mathcal P^{ij}\) for the momentum residual defined in section 6 at these new data.""")
tested('138 139 140 146',r"""The extra term keeps \(G_\epsilon\ge1\) in the cylinder. Since \(\Delta_\perp(\epsilon\rho^2)=4\epsilon\), the defect becomes \(4\epsilon\). The three scaled errors are
\[
 \sqrt{G_\epsilon}\,C=4\epsilon,\qquad
 D_z=-4\epsilon,\qquad G_\epsilon^2\,\mathcal P^{zz}=2\epsilon .
\]
The two transverse constraints still hold. In spacetime the change in \({}^4R_{uu}\) is \(-2\epsilon\). Thus the error also appears directly in the spacetime field equation.""")
figure('flow-source','138 139 140 146',r"""\textbf{Response to an incorrect source. Checks 138--140 and 146.} All three curves pass through zero only at the correct source. Multiplication by the indicated powers of the metric removes spatial factors. The scales are those of the dimensionless wave coordinates.""",r"""
\begin{tikzpicture}[x=9cm,y=.75cm,font=\sffamily\small]
\foreach \y in {-4,-2,0,2,4}{\draw[slate!20](0,\y)--(1,\y);\node[left]at(0,\y){\y};}
\draw[slate](0,4.2)--(0,-4.3);
\foreach \x in {0,.25,.5,.75,1}{\draw[slate!18](\x,-4)--(\x,4);\node[below]at(\x,-4.2){\x};}
\draw[sea,very thick](0,0)--(1,4)node[right]{\(\sqrt{G_\epsilon}\,C\)};
\draw[rust,very thick,dashed](0,0)--(1,-4)node[right]{\(D_z\)};
\draw[ink,very thick,densely dotted](0,0)--(1,2)node[right]{\(G_\epsilon^2\,\mathcal P^{zz}\)};
\fill[ink](0,0)circle(2pt);
\node[slate]at(.5,-5.55){Added coefficient \(\epsilon\)};
\end{tikzpicture}""")
section('A curvature measurement that distinguishes order')
school()
consequence('149 150',r"""Return to the two preparations of energy 3. A detector that couples to the squared matter current can see interference between insertions at opposite ends of a list. The curvature sourced by that current carries the same information. The following calculation compares the two means in the same coordinate frame.""")
graduate()
define(r"""Prepare \(U,V\) of section 4 in the scalar factor with \(l=1,r=2\). Leave the gravitational modes in their vacua. For either unit vector \(\psi\), set \(g_n=\|C_n^\dagger\psi\|^2-1,\ d_n=\|C_n\psi\|^2\). Compare \({}^4R_{uu}=J^2/2\) in this frame, with \(u=t-z\) fixed by the mode convention.""")
consequence('143 148 150',r"""In \(J\psi\) all terms of different final energy \(3+n\) or \(3-n\) are orthogonal. Consequently
\[
 \langle{}^4R_{uu}\rangle_\psi-\langle{}^4R_{uu}\rangle_\Omega
   =\tfrac12\sum_{n\ge1}n^2 4^{-n}(g_n+d_n),\qquad
 \langle{}^4R_{uu}\rangle_\Omega=10/27.
\]
For \(n>2\) neither end can be removed, and the four inserted words are distinct, so \(d_n=g_n=0\). Both remaining weights \(n^2 4^{-n}\) equal \(1/4\).""")
tested('148 149 150',r"""For example the two amplitudes reaching \(121\) in \(C_1^\dagger U\) have numerators \(2i,3i\) over \(\sqrt{50}\). Their interference contributes \(12/50\). For \(C_2^\dagger U\) the common word is \(212\) with numerators \(2,-6\) over \(\sqrt{65}\). The corresponding cross terms reverse sign in \(V\). Removal reaches the two one-letter channels. In full,
\[
\begin{array}{crrrrc}
 &g_1&g_2&d_1&d_2&\text{excess curvature}\\
 U&6/25&-24/65&1&9/25&2/13\\
 V&-6/25&24/65&9/25&1&121/650
\end{array}
\]
Thus \(\langle{}^4R_{uu}\rangle_V-\langle{}^4R_{uu}\rangle_U=21/650\).""")
consequence('138 149 150',r"""The number is a component difference for a fixed normalization of the null coordinate. A rescaling of that coordinate changes the component. The vacuum contribution is retained in Einstein's equation and cancels from the difference. The diagnostic depends on the chosen field weights and on the creation law.""")

section('A continuum of positive energies')
school()
consequence('148 152',r"""The integer labels were convenient for an experiment involving just two frequencies. A wave packet can also use a whole interval of frequencies. The order rule still compares the arriving energy with the sum already present. The interval may be centered at any positive energy.""")
graduate()
assume(r"""Replace the one-species space by \(\bigoplus_{m\ge0}L^2((0,\infty)^m,d^mk)\), with a one-dimensional vacuum. On the \(m\)-particle sector let \(H\) multiply by \(E=\sum_i k_i\). Write \(\mathbf k=(k_1,\ldots,k_{m+1})\), and let the subscript \({\rm L}\) or \({\rm R}\) delete the first or last coordinate as before. Put \(E_{\rm L},E_{\rm R}\) equal to the energies of the shortened lists. For a square-integrable packet \(f\), define
\[
\begin{aligned}
 (C^\dagger(f)\psi_m)(\mathbf k)
 &= \frac{k_1 f(k_1)\psi_m(\mathbf k_{\rm L})}{\sqrt{k_1^2+E_{\rm L}^2}}\\
 &\quad+\frac{iE_{\rm R} f(k_{m+1})\psi_m(\mathbf k_{\rm R})}
             {\sqrt{k_{m+1}^2+E_{\rm R}^2}} .
\end{aligned}
\]
Take \(C(f)\) to be its adjoint. Use the same three independent copies.""")
consequence('148 152',r"""Each summand has norm at most \(\|f\|_2\|\psi_m\|_2\) by integrating the added coordinate. Thus the creator norm is at most \(2\|f\|_2\). Conjugation by \(e^{itH}\) replaces \(f(k)\) by \(e^{itk}f(k)\). On the one-particle sector alone the spectrum covers \([0,\infty)\). Any open interval of positive energy supports a nonzero packet.""")
consequence('137 138 139 140 148 151 152',r"""Take \(f_u(k)=e^{iku}h(k)\) with \(h(k)=e^{-k}\), or any everywhere nonzero profile with \(k^j h\in L^2\) for all nonnegative integers \(j\). Use \(Y=C^\dagger(f_u)+C(f_u)\). The norm estimate gives all derivatives by differentiating \(f_u\) in \(L^2\). The three fields retain smoothness, translation and interspecies commutation, the only field properties used in sections 10--14. Hence the same spacetime and ADM identities hold on this continuum. Section 16 used integer modes. For continuous packets use the following comparison.""")

section('Reversing two continuous wave packets')
school()
consequence('148 149 152',r"""Choose one packet in a low band of frequencies and one in a disjoint higher band. Swapping their order leaves every energy measurement with the same probabilities. A measurement sensitive to the relative phase of the two possible lists still distinguishes them. Scaling both bands up by the same factor keeps the distinction.""")
graduate()
define(r"""Let \(f,g\) be normalized packets of disjoint support in \((0,\infty)\). Prepare \(U_f=C^\dagger(f)C^\dagger(g)\Omega\) and \(V_f=C^\dagger(g)C^\dagger(f)\Omega\). At \(p\) in the first band and \(q\) in the second, collect the amplitudes at \((p,q)\) and \((q,p)\), in that order.""")
consequence('148 149 152',r"""The two columns are
\[
  \frac{f(p)g(q)}{\sqrt{p^2+q^2}}
       \begin{pmatrix}p&i p\\ i q&q\end{pmatrix}.
\]
Both columns have squared length \(|f(p)g(q)|^2\). The energy on either output is \(p+q\). Integration gives unit norms and identical distributions for every function of energy. Their inner product is
\[
 \langle U_f,V_f\rangle
  = i\int_0^\infty\!\int_0^\infty
       |f(p)g(q)|^2\,\frac{p^2-q^2}{p^2+q^2}\,dp\,dq .
\]
Its modulus is strictly less than one. The integrand ratio has modulus less than one everywhere on the positive quadrant. On shrinking bands about \(a,2a\), for any \(a>0\), it converges uniformly to \(-3/5\). Hence the squared overlap tends to \(9/25\).""")
level('Changing the energy scale')
consequence('148 152',r"""For \(b>0\), let \(D_b\psi_m(\mathbf k)=b^{-m/2}\psi_m(\mathbf k/b)\). The Jacobian \(b^m\) gives unitarity, and \(D_b^\dagger H D_b=bH\). Each insertion weight is homogeneous of degree zero. Thus \(D_b C^\dagger(f)D_b^\dagger=C^\dagger(D_b f)\) and both overlaps and energy ratios are preserved.""")
consequence('148 152',r"""This scaling of preparations need not preserve the field profile. A square-integrable \(h\) fixed by the dilation \(D_2\) would have equal squared norm on each \([2^j,2^{j+1})\) for all integers \(j\). Finiteness then forces \(h=0\). A nonzero fixed profile makes a scale choice. The insertion symmetry alone cannot establish boost invariance of the fields.""")


section('What carries over to general initial data?')
school()
consequence('123 135 144',r"""As long as a smooth classical solution exists, keep both the geometry and its reconstructed momentum as the starting data. Advance all entries together. The four constraint errors then obey a system in which zero initial error remains zero. The calculation is independent of the size of the initial momentum.""")
graduate()
assume(r"""For this section take smooth classical Einstein--scalar data on a compact space without boundary, satisfying section 5. Assume a smooth development on a time interval, in a regular slicing with \(N>0\). This is a conditional transport result. A proof of global existence for arbitrary initial data is \textbf{NOT COMPUTED}.""")
consequence('123 135',r"""Use section 6 and extend off the constraint surface by prescribing \(\nu=N/\sqrt q\) of density weight minus one and varying \(N=\nu\sqrt q\). The only extra momentum term is \(-Nq^{ij}C/2\) from variation of \(N\). It disappears on the constraint surface. The classical constraint equations for the errors are
\[
\begin{aligned}
 \dot C&=\mathcal L_X C+\partial_i(Nq^{ij}D_j)+q^{ij}D_j\partial_iN
             +N\Pi C/(2\sqrt q),\\
 \dot D_i&=\mathcal L_X D_i+C\partial_iN+\sqrt q\,\partial_i(\nu C).
\end{aligned}
\]
Here \(\mathcal L_X C=\partial_j(X^j C)\) and \(\mathcal L_X D_i=\partial_j(X^jD_i)+D_j\partial_i X^j\). The last terms follow by contracting the extra momentum term with \(\partial C/\partial\Pi^{ij}\) and applying the momentum divergence to it.""")
consequence('123',r"""To obtain the fixed-lapse terms, smear \(C,D_i\) with a test lapse and vector and use the classical ADM brackets. Two lapse smearings \(f,N\) give the shift \(q^{ij}(f\partial_jN-N\partial_j f)\). A shift acts by spatial Lie derivative. Integrate the test derivatives by parts. The principal matrix at a covector \(\xi\), apart from scalar shift transport, is
\[
 N\begin{pmatrix}0&(q^{-1}\xi)^T\\ \xi&0\end{pmatrix}.
\]
Left multiplication by \(\operatorname{diag}(1,q^{-1})\) makes it symmetric. With fixed positive reference density \(\sigma\), the integral \(I=\int(C^2+q^{ij}D_iD_j)/\sigma\) satisfies \(|\dot I|\le cI\) on each compact smooth time interval. Integration by parts moves the paired top derivatives onto bounded coefficients. Thus \(I=0\) persists. This argument uses classical brackets only.""")

section('A positive clock for complete histories')
school()
consequence('136 145 152',r"""A second construction can display an already known history at a quantum clock reading. One must evaluate a product of quantities at the same instant before restricting the clock to positive frequencies. Restricting each factor on its own can give a different answer. This method needs the history as input.""")
graduate()
consequence('145 152',r"""Use the nonvacuum continuum sectors of one species. For length \(m\ge1\) set \(k_i=E\xi_i,\ \sum_i\xi_i=1\). The volume factor is \(E^{m-1}\) by extracting \(E\) from each of the \(m-1\) fraction columns and adding the rows into the last row. Absorb \(E^{(m-1)/2}\) into the packet. In the total energy variable take the Fourier transform with kernel \(e^{iEs}/\sqrt{2\pi}\). The resulting space is the positive-frequency subspace in clock coordinate \(s\) with the fractions as spectator labels. There \(H=-i\partial_s\).""")
assume(r"""Choose any one smooth history from section 19 on an open interval of coordinate time \(\tau\). Work with a finite list of symbols \(f\) including the data, spatial derivatives and complete equation terms in that time. Use fixed units and norms on the compact slices. Take \(ds/d\tau\) smooth and larger than one plus the sum of \(\sup|\partial_\tau f|\) and the reciprocal distances to finite endpoints.""")
consequence('135 145',r"""A smooth upper bound exists by a locally finite partition of unity on the interval. Then \(s\) covers the real line and the listed symbols grow at most linearly in \(s\). Multiply lapse and shift by \(d\tau/ds\). Each term of the evolution equations scales by this common slice constant. In the velocity definitions the same factor cancels from numerator and denominator, preserving \(K_{ij},p\). Evaluate these quotients before compression.""")
consequence('136 145 152',r"""With positive-frequency projection \(P_+\) and multiplication \(M_f\), set \(T_f=P_+ M_f P_+\). Use smooth energy packets of compact support away from zero as test vectors. Their transforms decay rapidly. As forms, \(i[H,T_f]=T_{\partial_s f}\) for the data by integration by parts. Full classical identities give equal compressed forms by linearity. However \(S=T_{\exp(is)}\) shifts energy up by one, so \(SS^\dagger\) projects onto \(E\ge1\), whereas \(T_1=I\). This prescription for complete expressions supplies no autonomous quantum source for a general spacetime.""")
section('What the proposal changes and what it costs')
school()
consequence('138 142 148 149 150 151',r"""The incoming quantum can join a list in two ways. Reversing the arrival order changes the relative phase between the two lists. It changes the mean value of the Ricci component even at fixed energy. This gives a way to distinguish the proposal from ordinary bosonic addition. Einstein's equation relates the squared matter current to curvature.""")
graduate()
level('What is preserved')
consequence('135 137 138 139 140 142 148 149 151 152',r"""The additive energy on the ordered tensor space is retained. The state space, exchange properties, creation and removal law and evaluation of products involving velocities change relative to standard bosonic quantization. The wave model evolves by a positive Hamiltonian and solves the Einstein--scalar field equations using ordinary operator composition in spacetime. Its ADM description uses the explicit prescription of section 11. The equality holds simultaneously for all generator energies in the continuum version and for all real times on the stated domain.""")
level('Where relativity is restricted')
consequence('138 143 147 148',r"""Take the integer-mode model. It violates ordinary four-dimensional spacelike commutativity in the flat reference coordinates. Choose two points with identical \(z\), a fixed nonzero transverse separation and a sufficiently small time difference. They are spacelike in the flat reference metric. The bounded \(F\) in the cylinder also makes the transverse term dominate the straight displacement locally. The vacuum commutator of \(A\) has nonzero derivative at zero time separation and is independent of transverse separation. The same test applies to the difference of transverse tidal entries. The model cannot represent an ordinary local four-dimensional field theory.""")
assume(r"""The wave construction assumes a preferred null direction and a frequency profile that suppresses high momenta. It allows no independent counterpropagating modes. There is no derivation here of a Lorentz-invariant vacuum, a generator of arbitrary changes of slicing, or a Hamiltonian for scattering on generic geometries. These questions and recovery of observed particle statistics are \textbf{NOT COMPUTED}. Unbounded energy support alone does not settle them.""")
level('Meaning of the result')
consequence('123 136 138 144 145 148 149 150 152',r"""The expanding cell repairs a classical mismatch. The clock construction transports classical identities. Only the wave construction supplies an explicit modified matter and gravitational field algebra with the predicted curvature response. None of these results proves a universal unification.""")

section('Verification record')
school()
source('Local execution record, 24 December 2026','Checks 135--152 in six runs',r"""The numbers count exact integer comparisons in one run. Finite tests can reveal mistakes. The arguments for continuous energies and infinitely many particles are the derivations in the text.""")
flow_topics=['Trace, shear and scalar momentum','Double commutator and clock projection',
  'Null metric and inverse','Transverse curvature and scalar wave',
  'Data, velocities and four constraints','All spatial momentum components',
  'Symmetric ordering in a polynomial model','Ordinary oscillator controls',
  'Frequency sums and bosonic controls','Anisotropic scalar solution',
  'Clock translation and time rescaling','Perturbed source',
  'Expansion and tidal components','Insertion, adjoint and cyclic span',
  'Order reversal and overlap','Matter current and curvature',
  'Transition derivatives and endpoint error','Packets, energy scaling and fractions']
table([('Check','Subject','Comparisons per run')]+
      [(str(n),flow_topics[n-135],str(counts['rust'][n])) for n in range(135,153)],
      [computed([n]) for n in range(135,153)])
graduate()
source('Calculation snapshot '+flow_commit,'Local runs, checks 1--152',r"""Rust, C, C++, Python, Ruby and Wolfram Language each completed \textbf{"""+format(sum(counts['rust'][n] for n in range(135,153)),',')+r"""} new comparisons and \textbf{"""+format(sum(counts['rust'][n] for n in range(1,153)),',')+r"""} in total. Each implementation evaluates the same integer instructions. Additional Wolfram calculations differentiate the metric and construct matrices on spaces of fixed energy. The local calculation snapshot is
\par \texttt{"""+flow_commit+r"""}.""")
source('Proof and calculation crosswalk','Checks 123, 124 and 135--152',r"""Checks 123 and 124 cover the earlier propagation and trace conventions used here. Checks 141--143 include ordinary bosonic comparisons. The frequency sums use only the vacuum and one-letter sector. The new insertion and interference calculations use checks 148--150. Check 151 tests finite powers and the Fourier factor. Check 152 uses equal fractions in integer tests and independent fractions in the symbolic determinant. Norm limits and propagation estimates are analytic deductions. No time-stepping integrator was used.""")

section('Provenance, notation and reproduction')
school()
source('Owner request, 24 December 2026','Change second quantization and test complete Einstein evolution',r"""I developed the two-ended insertion proposal and worked out the consequences here without web or literature searches. I took the classical equations, Hilbert space probability rule, spectral calculus and Fourier transform as inputs. The magnitude ratio, orientation, mode profiles and ordered treatment of velocities are choices. Historical novelty and experimental validity are unverified.""")
graduate()
level('Notation in this study')
define(r"""Section numbers refer to the local sequence beginning with the creation-order question. \(G_N\) is Newton's constant, \(G\) the longitudinal metric entry. \(q\) in scalar factors is the spatial determinant. In matrix expressions \(q^{-1}\) is the inverse metric. \(B\) is the kinetic contraction and \(B_\times\) the cross polarization. \(C\) is the scalar constraint and \(C_n\) removes a mode. \(P_+\) is a transverse polynomial in the wave calculation and a spectral projection only in the clock calculation. The time \(T\) and scale \(s\) of the expanding cell are separate from the clock coordinate \(s\). The word energy generates translations. No conserved total gravitational energy for the infinite plane wave is assumed.""")
level('Reproduction on the configured Mac')
source('Local calculation procedure','Root commands for CMake, Cargo and the direct Wolfram kernel',r"""Run the first two lines from the project root for the six implementations. The remaining commands reproduce the Rust calculation separately. Its verification function takes the path of the arithmetic instruction stream.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                'python checks/program.py /tmp/context-instructions','cd checks/rust',
                '/Users/nsh/.cargo/bin/cargo build --offline',
                '/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions','cd ../..']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Local execution procedure','Verification and standalone Rust instructions')))
level('Correction and review record')
source('Local calculation and terminology review','Transition test and independent reviews',r"""I expanded the polynomial integrand before symbolic evaluation. Review distinguished endpoint averaging from midpoint sampling, clarified the scaled Jacobian column and separated symmetric ordering from self-adjointness. I reran the checks and added rotation and packet tests. Review also led me to specify a rank-one filter, diagonal shear data and which equations are assumed. Match assignments and replies in the activity record for /root/flow\_terms on terminology and /root/flow\_audit and /root/flow\_master on text and evidence.""")

flow_study=body[:]
# LOCALITY AND COLLAPSE
body=[]
section('Can collapse avoid trapping?')
school()
consequence('158 159',r"""\textbf{The exact dust solution cannot.} Send two flashes from the same sphere, one inward and one outward. In the late stages of Oppenheimer--Snyder collapse even the outgoing flash moves to spheres of smaller area. This happens while the matter density is finite. Keeping that spacetime keeps both shrinking areas.""")
consequence('155 156 158 160 161 162 163 164 165',r"""\textbf{Changing the source can prevent it.} I give a second star with the same Einstein equations. A negative contribution to the gravitational source grows faster than the dust density, and an exterior stress supplies the pressure needed at the surface. The star reverses its fall. A separate argument excludes every smooth closed future trapped surface, including distorted ones, in this model.""")
graduate()
level('The quantum proposal and the boundary of the result')
consequence('153 154 155 156 157',r"""Replace ordered insertion by a local algebra of even field observables. Use two positive quantum states and let the difference of their stress expectations gravitate. A smooth finite-rank difference of two-point functions closes the source equations on finitely many signed classical waves. This gives self-consistent classical metric evolution with a state-dependent source on general smooth Cauchy developments. The proposed equations impose no frequency or occupation cutoff. The locality argument uses causal propagation on each resulting metric.""")
assume(r"""\textbf{Unsolved.} The metric is classical. A quantum metric coupled to a local operator stress tensor for arbitrary spacetimes at all energies is \textbf{NOT COMPUTED}. The collapse example requires additional boundary and exterior assumptions. Neither the opposite gravitational sign nor the exterior response follows from locality. No physical detection of this effect is claimed.""")
level('Reading order')
define(r"""Count sections from this page. Sections 2--6 construct the local quantum observables, source and metric evolution. Sections 7--9 derive the dust obstruction and the threshold for a modified star. Sections 10--14 check the geometry, matching and absence of trapping. Sections 15--17 give the limits, tests and derivation record. Use light speed and reduced Planck constant one, signature \((-+++)\), Newton constant \(G>0\) and zero cosmological constant.""")

section('Local field pairs instead of ordered lists')
school()
define(r"""Imagine two laboratories too far apart for light to travel from either experiment to the other. Spacelike commutativity means the order in which we multiply their observable operators makes no difference. To test this property we must specify where the experiments occur. A frequency label by itself gives no such location.""")
graduate()
assume(r"""Work on a smooth, oriented and time-oriented globally hyperbolic spacetime \((\mathcal M,g)\). Take the existence and causal support of the advanced and retarded Green operators of the massless scalar wave operator \(\Box_g=\nabla^\mu\nabla_\mu\) as inputs. Globally hyperbolic means here that the spacetime admits a Cauchy surface crossed exactly once by every inextendible causal curve. Use the real antisymmetric pairing \(\sigma_g(f,h)=\int f E_g h\,dV_g\) for real smooth compactly supported test functions. Here \(dV_g\) is the metric volume and \(E_g\) the difference of retarded and advanced operators, with sign fixed by the convention below.""")
assume(r"""Take two independent copies of the scalar Weyl algebra, labeled \(+\) and \(-\). Within each copy use unitaries \(W(f)=\exp(i\Phi(f))\), with
\[
 W(f)W(h)=e^{-i\sigma_g(f,h)/2}W(f+h),\qquad W(f)^*=W(-f).
\]
Impose the wave equation in the test-function quotient. Take the subalgebra invariant under \(\Phi\mapsto-\Phi\) in each copy as physical. The local subalgebra uses test functions supported within the laboratory. For example \((W(f)+W(-f))/2\) is physical. The sign restriction is imposed on each field as a whole.""")
consequence('153',r"""For spacelike separated supports causal support gives \(\sigma_g(f,h)=0\). Reversing the Weyl factors then gives the same product, also for either sign of each test function. Products, sums and norm limits preserve this commutativity. Independence gives it across copies. Thus the local even algebras commute exactly. This is a statement at fixed self-consistent \(g\).""")
tested('153',r"""On a common polynomial domain put \(X=\Phi(f),Y=\Phi(h)\) and \([X,Y]=i\sigma_g(f,h)I\), where \([X,Y]=XY-YX\) and \(I\) is the identity. Twice using the product rule gives
\[
 [X^2,Y^2]=2i\sigma_g(f,h)(XY+YX).
\]
The observable commutator can be noncentral where the pairing is nonzero. Its spacelike zero does not require a frequency cutoff.""")

section('What changes in second quantization?')
school()
consequence('153 154',r"""A preparation can create two quanta of one mode in a single step. Odd changes of the total number in one copy are excluded for the polynomial observables in the particle representation. If the mode already contains pairs, the next step grows stronger at a different rate from that of an elementary bosonic oscillator.""")
graduate()
assume(r"""In a particle representation take one normalized mode of frequency \(\omega>0\) in a stationary example. Let \(a,a^\dagger\) obey \([a,a^\dagger]=I\), with number \(N_0=a^\dagger a\). In the even oscillator subspace use the pair operators
\[
 b^\dagger=(a^\dagger)^2/\sqrt2,\qquad b=a^2/\sqrt2,\qquad H_0=\omega N_0 .
\]
These are mode operators. A single positive-frequency mode need not be localized. Section 2 establishes locality for the physical observables built in spacetime.""")
tested('154',r"""On finite particle vectors, with \(j\) a nonnegative integer,
\[
 [b,b^\dagger]=2N_0+I,\qquad [H_0,b^\dagger]=2\omega b^\dagger,\qquad
 \|b^\dagger|2j\rangle\|^2=(j+1)(2j+1).
\]
The upward squared norm exceeds that for an elementary creator on \(|j\rangle\) by \(2j(j+1)\). There is no highest pair level.""")
consequence('153 154 155',r"""This is an even subalgebra of a conventional field representation. Ordinary two-particle operators already exhibit this enhancement. The proposed physical changes are restriction to even observables and the signed gravitational coupling in section 4. Both copies retain positive Hilbert norms. The gravitational sign is independent of the pair commutator.""")
figure('collapse-pairs','154',r"""\textbf{One-mode transition strengths. Check 154.} The bars give squared norms before normalization. These matrix elements are not probabilities. The horizontal labels count existing pairs or existing elementary excitations respectively.""",r"""
\begin{tikzpicture}[x=1.63cm,y=.067cm,font=\sffamily\small]
\foreach \y in {0,15,30,45}{\draw[slate!22](0,\y)--(6.8,\y);\node[left]at(0,\y){\y};}
\foreach \j in {0,1,2,3,4}{
\fill[sea](\j+.18,0)rectangle(\j+.47,{(\j+1)*(2*\j+1)});
\fill[rust](\j+.51,0)rectangle(\j+.8,{\j+1});
\node[below]at(\j+.49,0){\j};}
\node[sea,right]at(5.05,36){Pair creation};
\node[rust,right]at(5.05,15){Elementary};
\draw[slate](0,47)--(0,0)--(6.8,0);
\node[slate]at(2.5,-13){Initial level \(j\)};
\end{tikzpicture}""")

section('A finite source from two quantum states')
school()
consequence('155 156',r"""Start both sectors in the same background. A wave with an independent random sign in the plus sector adds its stress to the gravitational source. Adding it instead to the minus sector subtracts that stress. Adding it to both cancels the two changes. The opposite gravitational signs are a hypothesis.""")
graduate()
assume(r"""Use identical free massless, minimally coupled fields. In each sector let \(W_\pm(x,y)\) now denote the two-point function of a state, distinguished by its two point arguments from a Weyl operator. Choose states with the same short-distance singularity and the same local stress subtraction. Postulate
\[
 \mathcal G_{\mu\nu}=8\pi G(T^{\rm other}_{\mu\nu}+\mathcal S_{\mu\nu}),\qquad
 \mathcal S_{\mu\nu}=\langle T_{\mu\nu}\rangle_+-\langle T_{\mu\nu}\rangle_- .
\]
Here \(\mathcal G_{\mu\nu}={}^{4}R_{\mu\nu}-g_{\mu\nu}{}^{4}R/2\) is the Einstein tensor. Other matter is conserved within each smooth region. At an interface require continuity of the total normal stress-energy flux. Restrict the difference to a finite sum of \(n_{\rm s}\) terms
\[
 D(x,y)=W_+(x,y)-W_-(x,y)
       =\sum_{\alpha=1}^{n_{\rm s}}\epsilon_\alpha u_\alpha(x)u_\alpha(y),\quad
 \epsilon_\alpha=\pm1,\qquad \Box_g u_\alpha=0
\]
for smooth real solutions \(u_\alpha\).""")
consequence('155 156',r"""Such differences are realizable. Begin with the same centered, sign-invariant free state with the usual short-distance form in both copies. Shift the field by a real solution \(u\) or \(-u\) with equal probability. These shifts preserve the wave equation and multiply Weyl operators by phases. Convex averaging preserves positivity and cancels the terms linear in \(u\). The added two-point kernel is \(u(x)u(y)\). Use independent signs for all the modes assigned to each sector.""")
consequence('155 156',r"""Subtract before coincidence. Differentiating \(D\) once in each argument, taking \(y=x\) and subtracting half the metric trace gives
\[
 \mathcal S_{\mu\nu}=\sum_\alpha\epsilon_\alpha T_{\mu\nu}[u_\alpha],\qquad
 T_{\mu\nu}[u]=\nabla_\mu u\nabla_\nu u-\tfrac12g_{\mu\nu}\nabla^\lambda u\nabla_\lambda u .
\]
The same purely geometric subtractions cancel. Smoothness is required of the difference. The individual unsmeared quantum fields need not be defined at points.""")

section('Closing the evolution on initial data')
school()
consequence('155 156 157',r"""Begin with the shape of space, how it is changing and the initial values and velocities of the waves. The waves determine a source and the metric determines the wave equation. They evolve together. We do not need a precomputed movie of the star.""")
graduate()
consequence('155 156',r"""A number state also illustrates the reduction. For an occupied mode \(f\) with number \(n=2j\) relative to its vacuum, the extra kernel is \(n(f(x)\overline{f(y)}+\overline{f(x)}f(y))\). It equals \(2n\) times the sum of the real and imaginary mode products. Both are real wave solutions, and the positive coefficient is absorbed into their amplitudes. This follows by expanding \(\Phi=fa+\bar f a^\dagger\) for that mode. The gravitational law cannot distinguish states with the same \(D\).""")
tested('156',r"""By the product rule and symmetry of the scalar Hessian,
\[
 \nabla^\mu T_{\mu\nu}[u]=(\Box_g u)\nabla_\nu u .
\]
Thus the signed sum is conserved. In an orthonormal frame with unit future normal \(n^\mu\), write \(v=n^\mu\nabla_\mu u\) and \(D_i u\) for spatial derivatives. One unsigned wave contributes
\[
 \rho_u=(v^2+|Du|^2)/2,\quad T_{ni}=vD_i u,\quad
 S_{ij}=D_i uD_j u+\tfrac12 q_{ij}(v^2-|Du|^2).
\]
Here \(D_i\) is the derivative for the positive spatial metric \(q_{ij}\), distinct from the two-point kernel \(D(x,y)\).""")
assume(r"""Take the usual local existence and uniqueness in a hyperbolic gauge for smooth Einstein--wave data as a mathematical input. Choose the common background quantum state on the resulting globally hyperbolic development. In the reduced equations the relative signs multiply lower-derivative sources. The principal metric and scalar wave operators are unchanged. Any additional matter must have its own consistent evolution.""")
consequence('155 156 157',r"""The reduced initial data consist of \((q_{ij},K_{ij},u_\alpha,v_\alpha)\) and the other matter data, subject to the four constraints. No symmetry of the slice or upper frequency is imposed. This closes a finite-rank class of relative sources. It gives no evolution for arbitrary quantum correlations coupled to quantum geometry.""")

section('The metric and all four constraints')
school()
consequence('156 157',r"""One equation checks the energy and three check the momentum. The other six Einstein equations determine how the bending of the spatial slice changes. Keeping all six is essential even when the initial four tests pass.""")
graduate()
assume(r"""Use the Einstein equations in spatial form. Set \(\kappa=8\pi G\), let \(N>0\) be lapse, \(X\) shift, and \(\partial_0=\partial_t-\mathcal L_X\) with spatial Lie derivative \(\mathcal L_X\). Define \(K_{ij}=\partial_0q_{ij}/(2N)\), \(K=q^{ij}K_{ij}\), and \(q=\det q_{ij}\). For the total source set \(\rho=T_{nn},\,J_i=T_{ni},\,S_{ij}=T_{ij},\,S=q^{ij}S_{ij}\). Use \(R_{ij},R\) for spatial curvature and raise spatial indices with \(q^{ij}\). Require
\[
 R+K^2-K_{ij}K^{ij}=2\kappa\rho,\qquad D_jK^j{}_i-D_iK=\kappa J_i.
\]
The full evolution, including each wave, is
\[
\begin{aligned}
 \partial_0 q_{ij}&=2NK_{ij},\\
 \partial_0 K_{ij}&=D_iD_jN+N\big[-R_{ij}+2K_{ik}K^k{}_j-KK_{ij}\\
                  &\hspace{42mm}+\kappa(S_{ij}+q_{ij}(\rho-S)/2)\big],\\
 \partial_0 u&=Nv,\qquad \partial_0 v=D_i(ND^iu)-NKv .
\end{aligned}
\]""")
consequence('157',r"""For \(\Pi^{ij}=\sqrt q(K^{ij}-q^{ij}K)/(2\kappa)\), put \(F_{ij}=\partial_0K_{ij}\). Differentiating the volume and both inverse metrics gives every momentum rate,
\[
\begin{aligned}
 \frac{2\kappa}{\sqrt q}\partial_0\Pi^{ij}
 &=NK(K^{ij}-q^{ij}K)+F^{ij}-4NK^i{}_kK^{kj}+2NKK^{ij}\\
 &\quad-q^{ij}(q^{kl}F_{kl}-2NK_{kl}K^{kl}).
\end{aligned}
\]
The Lie derivative here acts on a density of weight one.""")
consequence('156 157',r"""For \(E=\mathcal G-\kappa T\), the spatial trace-reversed evolution implies \(E_{ij}=q_{ij}E_{nn}\). The Bianchi identity and conservation give \(\nabla^\mu E_{\mu\nu}=0\). In an orthonormal normal frame its principal equations are \(\partial_n E_{nn}=\partial_i E_{ni}\), \(\partial_n E_{ni}=\partial_i E_{nn}\). The coefficient matrices are symmetric. The remaining terms are linear homogeneous in the errors. By uniqueness for smooth symmetric hyperbolic systems with zero incoming error, the four initially zero errors remain zero.""")

section('The dust solution forces trapping')
school()
consequence('158 159',r"""Consider a sphere made of freely falling dust. The radial light that tries to escape eventually encounters a shrinking area even in the outward direction. This is a geometric test. Waiting for a distant observer to see the surface cross a particular coordinate radius gives a different question.""")
graduate()
assume(r"""Use the bound Oppenheimer--Snyder model, a homogeneous ball of pressureless dust matched to Schwarzschild vacuum. Write \(d\Omega^2\) for the unit sphere metric and \(\tau\) for dust proper time. For \(0\le\chi\le\chi_b<\pi/2\), take
\[
 ds^2=-d\tau^2+a^2(d\chi^2+\sin^2\chi\,d\Omega^2),\quad
 R=a\sin\chi,\qquad \kappa\rho_{\rm d}=3A/a^3,\quad A>0 .
\]
Here \(R\) is areal radius from this section onward, a dot is \(d/d\tau\), and \(a\) has units of length.""")
tested('158 159',r"""Starting from rest at \(a=A\), the collapsing branch obeys
\[
 \dot a^2=A/a-1,\qquad
 a=\tfrac A2(1+\cos\eta),\qquad \tau=\tfrac A2(\eta+\sin\eta),\quad 0\le\eta<\pi .
\]
Indeed \(d\tau/d\eta=a\) and \(\dot a=-\tan(\eta/2)\). The future radial null vectors \(k_\pm=\partial_\tau\pm a^{-1}\partial_\chi\) have inner product \(-2\). Their fractional area rates are
\[
 \theta_\pm=\frac{2k_\pm R}{R}
   =\frac2R(\dot a\sin\chi\pm\cos\chi),\qquad
 \frac{R^2}{4}\theta_+\theta_-=\frac{A\sin^2\chi}{a}-1 .
\]""")
consequence('159 161',r"""Define the enclosed mass \(m_{\rm enc}\) by \(1-2Gm_{\rm enc}/R=\nabla R\cdot\nabla R\). Thus \(2Gm_{\rm enc}=A\sin^3\chi\). For \(0<\chi\le\chi_b\) and \(\dot a<0\) the ingoing expansion is negative. Both are strictly negative, making a future trapped sphere, exactly when \(R<2Gm_{\rm enc}\). Any positive rescaling of a null normal preserves this sign.""")
tested('159',r"""For \(\chi_b=\pi/6\) the outgoing expansion reaches zero at \(a=A/4\), \(\eta=2\pi/3\), \(\tau=A(\pi/3+\sqrt3/4)<\pi A/2\). At \(a=A/8\) the two values \(R\theta_\pm=-\sqrt7\pm\sqrt3\) are negative. Nearby interior spheres also pass this strict test. Exact reproduction of this dust spacetime and removal of its trapped surfaces are incompatible.""")

section('Changing the source before the crossing')
school()
consequence('155 156 158',r"""As the radius halves, dust density grows eightfold. The magnitude of a spatially uniform scalar velocity grows eightfold as well, so its squared contribution grows by a factor of 64. Giving this contribution the opposite gravitational sign lets it become important late in contraction.""")
graduate()
assume(r"""Retain the interior form of the metric and separately conserved dust. In the minus sector introduce one homogeneous smooth displacement \(h(\tau)\) with zero spatial gradient. Use the relative-state prescription of section 4 and a constant \(B>0\) of dimension length to the fourth power. Prescribe
\[
 a^3\dot h=\sqrt{6B/\kappa},\qquad
 \kappa\rho=3A/a^3-3B/a^6,\qquad \kappa p=-3B/a^6 .
\]
Here \(p\) denotes isotropic pressure. The first equation is the homogeneous wave equation integrated once. The interior scalar contribution is used as an effective confined source. Boundary physics is discussed in sections 11 and 15.""")
tested('156 158',r"""For the closed homogeneous metric the Einstein tensor has normal entry \(3(1+\dot a^2)/a^2\), zero time--space entries and spatial entries \(-q_{ij}(1+\dot a^2+2a\ddot a)/a^2\). The equations are
\[
 \boxed{\dot a^2=\frac A a-\frac B{a^4}-1,\qquad
        \ddot a=-\frac A{2a^2}+\frac{2B}{a^5}.}
\]
The second equation follows from the spatial components even at a turn, where division by \(\dot a\) would fail. Conservation gives \(\dot\rho+3(\dot a/a)(\rho+p)=0\).""")
consequence('157 158',r"""In the comoving slicing \(N=1,X=0\) put \(H=\dot a/a\). Then \(K_{ij}=Hq_{ij}\), \(R_{ij}=2q_{ij}/a^2\) and \(J_i=0\). The scalar constraint becomes \(6(a^{-2}+H^2)=2\kappa\rho\). All three momentum constraints reduce to \(-2D_i H=0\). The six spatial evolution entries equal the derivative of \(a\dot a\) times the unit three-sphere metric, since
\[
 \dot a^2+a\ddot a=-2-\dot a^2+\kappa a^2(\rho-p)/2 .
\]
This checks the motion as well as the energy balance.""")

section('A bounce can come too late')
school()
consequence('159 160 164',r"""Stopping the star at a nonzero radius prevents a zero-radius endpoint in this model. The outgoing light could still start shrinking earlier. To keep the outgoing light strictly expanding, the largest compactness reached anywhere along the way must remain below one.""")
graduate()
define(r"""Set \(s=\sin\chi_b\), \(y=a/A\), \(\lambda=B/A^4\) and \(h_*(y)=1/y-\lambda/y^4\). The symbol \(h_*\) denotes a dimensionless function, distinct from the wave \(h\). Write \(\mathcal C=2Gm_{\rm enc}/R\) for compactness.""")
consequence('158 159 164',r"""For \(\lambda>0\), \(\dot a^2=h_*-1\) and
\[
 \mathcal C(\chi)=\sin^2\chi\,h_*(y),\qquad
 \frac{dh_*}{dy}=\frac{4\lambda-y^3}{y^5}.
\]
There is one maximum at \(y_*=(4\lambda)^{1/3}\), with \(h_*(y_*)=3/(4y_*)\). Since \(h_*\) goes to minus infinity at zero and tends to zero at infinity, two distinct positive turns exist precisely for \(0<\lambda<27/256\). Full contraction between them passes through \(y_*\). The boundary is the most compact shell.""")
tested('159 164',r"""Cubing its peak value gives
\[
 \mathcal C_{\rm max}^3=\frac{27s^6}{256\lambda}.
\]
Hence the band for two turns with strictly positive outgoing expansion throughout contraction is
\[
 \boxed{\displaystyle \frac{27s^6}{256}<\lambda<\frac{27}{256}.}
\]
At the lower equality there is a marginal sphere. Below it, with \(0<\lambda<27s^6/256\), a strictly trapped sphere occurs during contraction despite a later bounce. At the upper equality the two turns merge.""")
level('Why a high density correction may fail')
consequence('159 164 166',r"""For fixed \(s\), keeping \(B\) fixed while increasing \(A\) drives \(\lambda\) to zero. Even \(B\) proportional to \(A^2\), as would occur for a fixed coefficient multiplying dust density squared, eventually fails this test. At the dust crossing \(a=As^2\), \(\kappa\rho_{\rm d}=3/(A^2s^6)\). The density of a newly marginal boundary sphere can be arbitrarily small. Suppressing only very high density collapse cannot ensure this particular bound for every mass.""")

section('An explicit family at any length scale')
school()
consequence('159 160 161 164 166',r"""Choose the largest radius to be four times the smallest. The surface always remains below the compactness threshold, even though its smallest radius is slightly less than the Schwarzschild radius associated with the mass measured far away. The difference is mass stored outside the surface.""")
graduate()
define(r"""Take \(L>0,\ s=1/2,\ A=85L/21,\ B=64L^4/21\) and \(x=a/L\). Write \(M=As^3/2\) for the exterior mass in length units. Its physical mass is \(M/G\).""")
tested('160',r"""The scale equation factorizes as
\[
 \dot a^2=\frac{85}{21x}-\frac{64}{21x^4}-1
    =\frac{(x-1)(4-x)(21x^2+20x+16)}{21x^4}.
\]
The acceleration \(L\ddot a\) at \(x=1,4\) is \(57/14,-27/224\), respectively. The travel time \(L\int_1^4 dx/\sqrt{\dot a^2(x)}\) is finite because each endpoint is a simple root of the squared speed. The smooth acceleration equation continues the motion through each turn. Time reversal and uniqueness yield repeated cycles.""")
consequence('160 161 164',r"""The peak is at \(x_*=(256/85)^{1/3}>1\), with \(\mathcal C_{\rm max}=255/(336x_*)<1\). The minimum radius \(L/2\) is below \(2M=85L/168\). The relevant mass at a sphere is the enclosed mass \(m_{\rm enc}\), which changes when pressure does work.""")
figure('collapse-bound','159 160 161 164',r"""\textbf{Peak compactness. Checks 159--161 and 164.} Contraction proceeds from right to left. The dust comparison uses the same \(A,s\) with \(B=0\). Each curve starts at its own outer turning point. Only part of the late dust history is shown. The threshold is one.""",r"""
\begin{tikzpicture}[x=3.5cm,y=2.0cm,font=\sffamily\small]
\foreach \y in {0,.5,1,1.5}{\draw[slate!22](.6,\y)--(4.1,\y);\node[left]at(.6,\y){\y};}
\draw[slate](.6,1.75)--(.6,0)--(4.1,0);
\foreach \x in {1,2,3,4}{\node[below]at(\x,0){\x};}
\draw[ink,dashed](.6,1)--(4.1,1);\node[ink]at(3.49,1.17){Threshold};
\draw[rust,very thick,domain=.6:4.047619,samples=96]plot(\x,{85/(84*\x)});
\draw[sea,very thick,domain=1:4,samples=96]plot(\x,{85/(84*\x)-16/(21*\x*\x*\x*\x)});
\fill[rust]({85/84},1)circle(2pt);
\fill[sea](1,.25)circle(2pt);
\node[rust] at(1.36,1.40){Dust};
\node[sea] at(1.86,.24){Modified star};
\node[slate]at(2.4,-.34){Scale factor \(x=a/L\)};
\end{tikzpicture}""")

section('Joining the star to its exterior')
school()
consequence('158 161 162',r"""The dust ball can have empty space immediately outside it because it has no pressure. The modified star has a nonzero surface pressure. Simply pasting the same empty exterior onto the new interior would leave a force imbalance. The next construction lets the exterior carry the needed stress.""")
graduate()
assume(r"""Assume a spherical, static exterior throughout the cycles with
\[
 ds^2=-f(r)dT^2+f(r)^{-1}dr^2+r^2d\Omega^2,\quad
 f(r)=1-\frac{2M}{r}+\frac{Q}{r^4},\quad
 2M=As^3,\quad Q=Bs^6.
\]
Here \(T\) is exterior time, \(r\) exterior areal radius and \(Q\) a length to the fourth power. Use this profile on the full region \(r\ge R_b=a s\). Continuing it outside the radii swept by the star is an extra assumption.""")
consequence('161 164',r"""At \(r=R_b\) the identity \(f=1-s^2h_*(a/A)\) follows from the required boundary mass. The same expression with \(a=r/s\) applies at any positive \(r\). Section 9 bounds \(s^2h_*\) at its global maximum. Therefore \(f>0\) everywhere used. Define \(c_b=\cos\chi_b>0\), \(w=\dot R_b\). The scale equation gives
\[
 f(R_b)+w^2=c_b^2,\qquad \dot T=c_b/f(R_b),\qquad
 \ddot R_b=-f'(R_b)/2 ,
\]
where \(f'=df/dr\). The last equation follows from the acceleration law, also at either turn.""")
tested('161',r"""The exterior boundary tangent and outward normal in the \(T,r\) plane are \(V=(c_b/f,w)\) and \(n_b=(w/f,c_b)\). Their norms squared are \(-1,+1\) and their inner product is zero. The induced metric is \(-d\tau^2+R_b^2d\Omega^2\) on each side.""")
consequence('158 161',r"""The exterior radial geodesic equation is \(\ddot R_b+f'/2=0\) with conserved \(f\dot T=c_b\). The interior comoving line is also geodesic. Thus the proper-time entry of the boundary extrinsic curvature is zero on both sides. Its angular part is \(R_b\,n_b(R_b)\) times the unit sphere metric. The outward unit normal derivative of areal radius is \(c_b\) outside and \(a^{-1}\partial_\chi(a\sin\chi)=c_b\) inside. Both fundamental forms agree, so the joined Einstein equations require no thin shell of stress.""")

section('The cost of the exterior stress')
school()
consequence('161 162',r"""During contraction some of the mass enclosed by the star moves out of the accounting for its interior. The total mass seen far away stays constant. One can check the balance using the work done by the radial pressure. This is a moving boundary through a static exterior profile.""")
graduate()
tested('162',r"""In the order \(T,r,\theta,\varphi\), where the last two entries are angles on the unit sphere, the mixed Einstein tensor satisfies
\[
 \mathcal G^T{}_T=\mathcal G^r{}_r=\frac{rf'+f-1}{r^2},\qquad
 \mathcal G^\theta{}_\theta=\mathcal G^\varphi{}_\varphi=\frac{f''}{2}+\frac{f'}r .
\]
All off-diagonal entries vanish. Substitution of the exterior metric yields
\[
 \kappa T^\mu{}_\nu=\frac{3Q}{r^6}\operatorname{diag}(-1,-1,2,2).
\]
The density \(\rho_e=3Q/(\kappa r^6)\) gives radial pressure \(p_r=-\rho_e\) and angular pressure \(p_t=2\rho_e\). Radial conservation reduces to \(p_r'+2(p_r-p_t)/r=0\), since \(\rho_e+p_r=0\).""")
consequence('158 161 162',r"""The time-radial block is proportional to the metric, so its flux \(T(V,n_b)\) vanishes. Its normal stress is \(-3Q/(\kappa R_b^6)=-3B/(\kappa a^6)=p\), exactly the interior pressure. For the enclosed mass \(m_{{\rm enc},b}\) at the moving edge and fixed total mass length \(M\),
\[
 Gm_{{\rm enc},b}=M-\frac{Q}{2R_b^3},\qquad
 \frac{d m_{{\rm enc},b}}{d\tau}=-4\pi R_b^2p\,\dot R_b .
\]
The normal stress mismatch with vacuum would be nonzero for \(B>0\). The boundary match is part of the solution.""")
level('A local interpretation and its limit')
consequence('162 166',r"""For a purely magnetic nonlinear field take \(X=F_{\mu\nu}F^{\mu\nu}/4=P^2/(2r^4)\) and Lagrangian \(-\rho(X)=-\alpha X^{3/2}\), with magnetic flux parameter \(P\). Its algebraic pressures are \(-\rho\) and \(2X\rho_X-\rho=2\rho\). Choosing \(\alpha(P^2/2)^{3/2}=3Q/\kappa\) gives this exterior stress. Here \(X\) is a field invariant, unrelated to the shift.""")
assume(r"""A microscopic magnetic source, its boundary current and a quantum derivation of the exterior from the two scalar sectors are \textbf{NOT COMPUTED}. The solution above uses the effective stress itself.""")

section('Testing a surface of any shape')
school()
consequence('159 163 165',r"""A distorted trapped surface might evade a test made only on round spheres. Label every outgoing light front by a time that increases from one front to the next. A closed surface must touch a front with the earliest label on that surface. At this point the outgoing front is expanding. The signs required for a trapped surface would make the label bend down, contradicting a minimum.""")
graduate()
define(r"""An optical function \(U\) has null gradient. Choose it so that \(\nabla U=-\alpha k\), with \(k\) future outgoing radial null and \(\alpha>0\). For a smooth compact spacelike two-surface \(\mathcal S_2\) without boundary, use an orthonormal tangent basis \(e_1,e_2\). Its mean curvature vector is \(\mathcal H=\sum_i(\nabla_{e_i} e_i)^\perp\). The expansion along a future null normal \(\ell\) is \(-g(\ell,\mathcal H)\) by differentiating orthogonality.""")
consequence('163 165',r"""In the normal plane expand \(\mathcal H\) in the two independent future null normals. Their inner product is strictly negative. If both expansions are negative, the inner products with \(\mathcal H\) are positive, so both coefficients are negative. Thus \(\mathcal H\) is past timelike. Assume first that a minimum of \(U|_{\mathcal S_2}\) occurs at a regular point with \(R>0\). The tangent vectors lie in the null level. Each is an angular vector plus a multiple of \(k\). Their angular parts form an orthonormal basis. Since \(g(\nabla U,\nabla U)=0\), the Hessian annihilates \(k\). For a metric with angular block \(R^2d\Omega^2\), differentiating that block gives the angular Hessian \(g(\nabla U,\nabla R)/R\) times the angular metric. Thus
\[
 \Delta_{\mathcal S_2} U
  =\operatorname{tr}_{\mathcal S_2}\nabla^2U+g(\nabla U,\mathcal H)
  =-\frac{2\alpha k(R)}R+g(\nabla U,\mathcal H) .
\]
Here \(\Delta_{\mathcal S_2}\) is the trace of the intrinsic Hessian. Its value at a minimum is nonnegative.""")
consequence('159 163 164',r"""Where \(k(R)>0\), the first term is negative. For a future trapped surface the second is also negative, since the gradient is past null and \(\mathcal H\) past timelike. This contradiction excludes the minimum. The argument needs a single outgoing label valid across the entire surface. The next section constructs it and treats the two places where differentiability needs care.""")

section('A global outgoing light label')
school()
consequence('161 163 164 165',r"""A light front crossing the star's edge needs the same label inside and outside. We calibrate the two clocks along the edge. No outgoing light ray stalls there. The center requires a separate test because a radius has a sharp point at zero.""")
graduate()
consequence('158 161 164 165',r"""Outside use the retarded time \(U=T-r_*(r)\), where \(dr_*/dr=1/f\). Then \(\nabla U=-(f^{-1},1)\) in \(T,r\) coordinates and the future outgoing generator increases \(r\). Inside define \(d\eta=d\tau/a\) and \(U=F(\eta-\chi)\). This \(\eta\) is the conformal time of the new star. Choose \(F\) by
\[
 F(\eta(\tau)-\chi_b)=T(\tau)-r_*(R_b(\tau)).
\]
The periodic continuation keeps \(L\le a\le4L\), hence \(\eta\) spans the real line. On the boundary
\[
 V(U)=\frac{c_b-w}{f}=\frac1{c_b+w},\quad
 n_b(U)=\frac{w-c_b}{f}=-\frac1{c_b+w},\quad
 F'=\frac a{c_b+w}>0.
\]
The inequality uses \(f=c_b^2-w^2>0\). Values and first derivatives match. Inside, \(k=\partial_\tau+a^{-1}\partial_\chi\) satisfies \(k(R)=\dot a\sin\chi+\cos\chi>0\) by the compactness bound.""")
consequence('161 163 165',r"""\textbf{At the join.} Use coordinates normal to the timelike boundary. Equality of the two fundamental forms makes the metric continuously differentiable there. The optical label is continuously differentiable and piecewise smooth. Its two limiting Hessians agree on the tangent space to a null level. Both annihilate the common null generator and have the same angular part because \(R,\nabla R,\nabla U\) agree. At a surface minimum every tangent lies in that level. The second-order Taylor expansions on the two sides therefore give the same restricted trace, and the negative trace contradiction still applies.""")
consequence('163 165',r"""\textbf{At the center.} Use regular spatial coordinates with radial distance \(\chi\) in the unit three-sphere metric. Along a surface curve leaving the center with nonzero spacelike tangent, write the conformal time component as \(v\) and spatial speed as \(d\). Then \(|v|<d\). The forward derivative of \(\eta-\chi\) is \(v-d<0\). Since \(F'>0\), the label decreases. A minimum cannot occur here either. This excludes every smooth compact future trapped two-surface in the stated joined model.""")

section('What is established and what is assumed')
school()
consequence('158 159 160 164',r"""In the original dust model the outgoing expansion changes sign. In the modified example the source changes before this happens. The distinction matters. A different quantum description of the very same distances and light fronts could never reverse the signs in this graph.""")
figure('collapse-rays','158 159',r"""\textbf{The unmodified Oppenheimer--Snyder boundary. Checks 158 and 159.} For \(\chi_b=\pi/6\), the two scaled expansions are \(-v\pm\sqrt3\), with \(v=\tan(\eta/2)\). The shaded interval shown after \(v=\sqrt3\) has two negative expansions. The graph stops at \(v=3\) while the collapse continues.""",r"""
\begin{tikzpicture}[x=3.85cm,y=.55cm,font=\sffamily\small]
\fill[sand]({sqrt(3)},-5)rectangle(3,2);
\foreach \y in {-4,-2,0,2}{\draw[slate!25](0,\y)--(3,\y);\node[left]at(0,\y){\y};}
\draw[slate](0,2)--(0,-5)--(3,-5);
\foreach \x in {0,1,2,3}{\node[below]at(\x,-5){\x};}
\draw[ink,thin](0,0)--(3,0);
\draw[sea,very thick](0,{sqrt(3)})--(3,{sqrt(3)-3});
\draw[rust,very thick](0,{-sqrt(3)})--(3,{-sqrt(3)-3});
\fill[ink]({sqrt(3)},0)circle(2.3pt);
\node[sea]at(.83,1.56){Outgoing};
\node[rust]at(.66,-3.39){Ingoing};
\node[ink]at(2.37,1.05){Both negative};
\node[ink]at(1.68,-.8){\(\sqrt3\)};
\node[slate]at(1.5,-6.4){Contraction speed \(v\)};
\end{tikzpicture}""")
graduate()
consequence('153 155 156 157 158 162 166',r"""There are three distinct claims. Causal commutativity is exact for the local even observables on each smooth globally hyperbolic metric. A self-consistent signed mean source evolves the classical metric for the specified class of smooth data. The joined star is an effective Einstein solution with a confined interior contribution and an assumed exterior material. Its homogeneous scalar has zero outward normal derivative. The joined stress is conserved across the interface. These statements do not construct a global quantum state with that interface.""")
assume(r"""The negative source violates the ordinary positive-energy interpretation. Stability, a microscopic boundary law, nonlinear measurement consistency and causal response of the coupled quantum state to interventions are \textbf{NOT COMPUTED}. No universal particle basis or conserved Hamiltonian is assumed on a general spacetime. The result does not eliminate trapping from the original dust solution or from arbitrary spacetimes.""")

section('Verification record')
school()
source('Local execution record, 24 December 2026','Six implementations of checks 153--166',r"""The programs compare exact integers after clearing denominators. A second symbolic route differentiates the two metrics. The counts describe the amount of arithmetic. The arguments using arbitrary functions, causal support and minima are mathematical deductions or explicit inputs.""")
collapse_topics=['Quadratic observables and commuting inputs','Pair ladder and energy spacing',
  'Common subtraction and relative kernels','Local conservation and projections',
  'Metric momentum and Bianchi system','Closed interior and source balance',
  'Dust contraction and the two expansions','Two turning points and accelerations',
  'Boundary motion, normals and pressure work','Exterior tensor and normal stress',
  'Optical Hessian and tangent planes','Peak compactness and parameter interval',
  'Matching the optical label','Magnetic stresses and scale dependence']
table([('Check','Subject','Comparisons per run')]+
      [(str(n),collapse_topics[n-153],str(counts['rust'][n])) for n in range(153,167)],
      [computed([n]) for n in range(153,167)])
graduate()
source('Calculation snapshot '+collapse_commit,'Local execution of checks 1--166',r"""Each of Rust, C, C++, Python, Ruby and Wolfram Language completed \textbf{"""+format(sum(counts['rust'][n] for n in range(153,167)),',')+r"""} new component comparisons and \textbf{"""+format(sum(counts['rust'][n] for n in range(1,167)),',')+r"""} in total. These six runs evaluate the same arithmetic instructions. Independent Wolfram calculations include polynomial operators, the Einstein tensors, the exact dust history and the joined optical slopes. The local calculation snapshot is
\par \texttt{"""+collapse_commit+r"""}.""")
source('Calculation boundaries','Checks 153, 157, 163 and 165',r"""Check 153 tests algebraic cancellation at zero pairing. Finite propagation is an input. Check 157 tests the pointwise derivative and principal matrix. Smooth Cauchy existence and uniqueness are inputs. Checks 163 and 165 test angular contractions and optical slopes. Compactness of a candidate surface and the differential test at a minimum enter the proof separately. No numerical time integrator was used.""")

section('Provenance and reproduction')
school()
source('Owner request, 24 December 2026','Local derivation and two owner-supplied pointers',r"""The question supplied J. Robert Oppenheimer and Hartland Snyder, \emph{On Continued Gravitational Contraction}, \href{https://link.aps.org/doi/10.1103/PhysRev.56.455}{DOI 10.1103/PhysRev.56.455}, and a \href{https://en.wikipedia.org/wiki/Oppenheimer\%E2\%80\%93Snyder_model}{model overview}. I did not open either link or search for sources. I used the closed homogeneous dust model as the starting assumption and derived the signs and matching conditions directly. The alternative source and exterior are proposals. Historical originality is unverified.""")
graduate()
level('Conventions')
define(r"""The two signs on a quantum state label independent fields. The signs on \(\theta_\pm\) label outward and inward light. \(T_{\mu\nu}\) denotes stress and \(T\) the exterior time coordinate. \(R\) in the Cauchy equations is the spatial curvature scalar. From section 7 it is areal radius. \(M\) is a length, \(m_{\rm enc}\) a physical enclosed mass, and \(Q\) an exterior metric coefficient. The dust parameter \(\eta\) is fixed by the cycloid. In the new interior its counterpart is defined by integrating \(d\tau/a\). \(v\) denotes the normal derivative of the scalar in sections 5--6, a tangent component in section 14 and the plotted contraction speed only in section 15.""")
level('Commands on the configured Mac')
source('Project calculation procedure','CMake, Cargo and the direct local Wolfram kernel',r"""Run the first two commands from the project root for the full calculation. Each implementation has a verification function taking a path to the arithmetic stream. The remaining commands reproduce the Rust run separately.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                'python checks/program.py /tmp/context-instructions','cd checks/rust',
                '/Users/nsh/.cargo/bin/cargo build --offline',
                '/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions','cd ../..']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Local execution procedure','Verification and standalone Rust instructions')))
level('Corrections and review')
source('Local verification and review','Calculation corrections and independent reviewers',r"""I split a large input literal for the C++ parser, fixed a factor of four in an auxiliary compactness test and isolated the three scalar symbol entries from earlier matrix variables. I reran the corrected checks. Review clarified the momentum sign, frame convention, turning-point test, total boundary flux and distinction between marginal and trapped spheres. In the activity record compare the assignments and replies for /root/causal\_terms on terminology and /root/causal\_audit and /root/causal\_master on the two editions and their evidence.""")

collapse_study=body[:]

# A single response law applied to the volume energy and spherical mass.
body=[]
section('Can both geometries avoid trapping?')
school()
consequence('167 168',r"""\textbf{No, if the original geometries are kept.} Flash light both inward and outward from a sphere. If both flashes immediately illuminate smaller spheres everywhere, the sphere is future trapped. This happens inside the Schwarzschild black hole and in a sufficiently late stage of the collapsing dust star. A different name for time cannot turn either shrinking area into a growing one.""")
consequence('171 172 174 175 176 177 178 179',r"""\textbf{Yes, for two different models.} Give a very crowded region less gravitating energy per particle. In the static model the mass is spread out. In the moving star, negative pressure reduces the mass inside the falling surface. Both changes can keep the outward flash expanding. An additional argument rules out trapping even on distorted surfaces.""")
graduate()
level('What changes')
assume(r"""Keep \(G_{\mu\nu}=8\pi G T_{\mu\nu}\), where \(G_{\mu\nu}\) is the Einstein tensor, \(G>0\) is Newton's constant and \(T_{\mu\nu}\) is stress-energy. Use light speed and reduced Planck constant one, signature \((-+++)\) and zero cosmological constant. Let \(M>0\) be the asymptotic mass in length units. Its energy is \(M/G\). The areal radius \(r\) gives area \(4\pi r^2\).""")
consequence('169 170 171 173 174 176',r"""I propose a bounded energy spectrum for a volume cell and separately postulate how its density response acts on spherical mass. Write \(b>0\) for the resulting core scale and \(s=\sin\chi_b\) for the comoving size of the star, \(0<s<1\). The same peak compactness controls both examples. A sufficient range for a strictly static core and a star with two distinct turning radii is
\[
 \boxed{\displaystyle s^2<\frac{4M}{3\sqrt3\,b}<1.}
\]
An explicit choice is \(b=M,\ s=1/2\). This interval is sharp for two distinct turns with strictly expanding outgoing spheres everywhere.""")
level('Scope')
assume(r"""\textbf{Unification remains open.} The metric here is classical. A covariant continuum quantum theory at all energies with a dynamical quantum metric, a generally valid local observable algebra and the proposed source is \textbf{NOT COMPUTED}. The geometric results are conditional on the source. They do not require that such a quantum theory exist.""")

section('Schwarzschild in a chart across the horizon')
school()
consequence('167',r"""At twice the mass length an outward flash on the future horizon initially keeps its area. At one mass length that flash and an inward flash both lose area. One such sphere suffices to disprove the claim that the original black hole has no trapped surfaces.""")
graduate()
define(r"""Write \(d\Omega^2=d\vartheta^2+\sin^2\vartheta\,d\varphi^2\) for the metric of a unit sphere. For a future null normal \(k\) to a round sphere, define its expansion by
\[
 \theta_k=\frac{k(4\pi r^2)}{4\pi r^2}=\frac{2k(r)}r.
\]
""")
consequence('167',r"""Only signs matter here. Multiplying \(k\) by a positive function multiplies \(\theta_k\) by that function. Strict trapping requires both signs to be negative. A sphere with zero outgoing and negative ingoing expansion is marginally outer trapped.""")
assume(r"""Use the Schwarzschild solution in ingoing coordinates \((v,r)\), oriented toward the future black-hole region. With \(f_0=1-2M/r\),
\[
 ds^2=-f_0\,dv^2+2\,dv\,dr+r^2d\Omega^2 .
\]""")
tested('167',r"""The radial block has determinant \(-1\) even at \(r=2M\). Take \(\ell=\partial_v+(f_0/2)\partial_r\) and \(n=-\partial_r\). Both are future null by continuation from the exterior, with \(g(\ell,n)=-1\). Direct differentiation gives
\[
 r\theta_\ell=f_0,\qquad r\theta_n=-2,\qquad
 \frac{r^2}{2}\theta_\ell\theta_n=\frac{2M}r-1.
\]
At \(r=M\) the two scaled expansions are \((-1,-2)\). Every round sphere with \(0<r<2M\) in this future interior is strictly trapped.""")
consequence('167 179',r"""The exterior \(r>2M\) already has a timelike time translation. The integral argument below excludes closed future trapped surfaces lying entirely there. The ingoing calculation concerns the future interior. It does not assign the same time orientation to the white-hole region of the maximal extension. Discarding the interior would change the spacetime under study.""")

section('The Oppenheimer–Snyder crossing')
school()
consequence('168',r"""Make the star from pressureless dust falling together. A spherical layer carries a fixed mass. Its radius shrinks until outgoing light stops gaining area, then begins losing area. In the example below this happens before the final collapse and at finite density.""")
graduate()
assume(r"""Use the homogeneous interior from rest with proper time \(\tau\), scale \(a\), \(0\le\chi\le\chi_b<\pi/2\), \(s=\sin\chi_b>0\), \(A>0\) and dots denoting \(d/d\tau\). The local radius is \(r=a\sin\chi\), the surface radius is \(R=as\), and \(\kappa=8\pi G\).
\[
 ds^2=-d\tau^2+a^2(d\chi^2+\sin^2\chi\,d\Omega^2),
 \qquad \kappa\rho_{\rm dust}=3A/a^3,\quad \dot a^2=A/a-1.
\]
Join to vacuum with \(2M=As^3\). Choose the collapsing branch.""")
tested('168',r"""With \(k_\pm=\partial_\tau\pm a^{-1}\partial_\chi\) the normalization is now \(g(k_+,k_-)=-2\). For \(r>0\),
\[
 r\theta_\pm=2(\dot a\sin\chi\pm\cos\chi),\qquad
 \frac{r^2}{4}\theta_+\theta_-=\frac{A\sin^2\chi}{a}-1 .
\]
The ingoing sign is negative. At the surface \(\dot R^2=2M/R-s^2\), and the outgoing sign is negative precisely for \(R<2M\) during collapse. The normalization accounts for the different factor in the product on the Schwarzschild side.""")
level('A finite-time witness')
consequence('168',r"""Set \(a=A(1+\cos\eta)/2\), \(d\tau=a\,d\eta\) with \(0\le\eta<\pi\). Then \(\dot a=-\tan(\eta/2)\). For \(\chi_b=\pi/6\), the surface starts at \(8M\), reaches \(2M\) at \(\eta=2\pi/3\), and reaches \(M\) at \(a=A/8\). There
\[
 R\theta_\pm=-\sqrt7\pm\sqrt3 <0 .
\]
The strict signs persist on nearby interior shells. Any shell with fixed \(0<\chi\le\chi_b\) crosses at \(a=A\sin^2\chi>0\). No argument about the endpoint \(a=0\) is needed.""")

section('A different rule for counting energy')
school()
consequence('169 170',r"""In a fixed box the first particles add nearly their ordinary rest energy when the box is dilute. Each further particle adds less as the box fills. There is no last rung on the ladder. The energy approaches a ceiling set by the box volume. This is a proposed rule and has no experimental validation here.""")
graduate()
assume(r"""Fix a physical cell volume \(V>0\), a rest energy \(\mu>0\) and a density scale \(\rho_*>0\). Let \(|j\rangle,\ j=0,1,\ldots\), be orthonormal number states, \(N|j\rangle=j|j\rangle\). Replace the single-mode ladder weights by
\[
 \Phi_V(j)=\frac{j}{[1+(\mu j/(V\rho_*))^{2/3}]^{3/2}},\qquad
 B_V|j\rangle=\sqrt{\Phi_V(j)}\,|j-1\rangle
\]
for \(j>0\), with \(B_V|0\rangle=0\) and adjoint \(B_V^\dagger\). Postulate the cell Hamiltonian \(H_V=\mu B_V^\dagger B_V\). The label \(V\) is external to the single-cell operator algebra.""")
tested('169 170',r"""Application to a number state gives
\[
 [N,B_V^\dagger]=B_V^\dagger,\quad
 [B_V,B_V^\dagger]=\Phi_V(N+1)-\Phi_V(N),\quad
 H_V|j\rangle=V F(D)|j\rangle ,
\]
where \(D=\mu j/V\) and \(F(D)=D[1+(D/\rho_*)^{2/3}]^{-3/2}\). Therefore \(H_V\) has nonnegative eigenvalues bounded above by \(V\rho_*\). It remains possible to write the same ladder as a number-dependent weighting of an ordinary bosonic shift.""")
level('What sort of locality follows?')
consequence('169 181',r"""For distinct tensor factors, \([B_V\otimes I,I\otimes B_{V'}^\dagger]=0\), where \(I\) is an identity. This is commutation on distinct tensor factors of a slice. Their states may still be entangled. Spacelike commutation for arbitrary relativistic spacetime regions would also require compatible local dynamics and refinement of the cells.""")
assume(r"""No invariant cell partition, continuum Hamiltonian, universal particle definition or relativistic propagation law for these operators is supplied. In particular the finite-volume spectrum does not prove high-energy consistency.""")

section('Pressure follows from the cell spectrum')
school()
consequence('170 181',r"""Keep the particle count fixed while compressing the cell. In this model the energy ceiling falls with the volume. Compressing the cell can lower its energy. That is the sign of negative pressure. The falling pressure also makes small compressions a serious stability problem.""")
graduate()
tested('170',r"""Write \(x=(D/\rho_*)^{2/3}\) and use a prime on \(F\) for \(d/dD\). At fixed occupation, \(V\partial_V D=-D\), hence
\[
 F'=(1+x)^{-5/2},\qquad
 P=-\partial_V[VF(D)]=DF'-F=-F\frac{x}{1+x}.
\]
The low-density ratio \(F/D\) tends to one. At large \(D\), \(F\to\rho_*\) and \(P\to-\rho_*\). For finite \(D>0\), \(F+P=DF'>0\).""")
figure('trap-response','170 181',r"""\textbf{Energy and pressure. Checks 170 and 181.} The horizontal variable is \(x=(D/\rho_*)^{2/3}\). Both curves use the same vertical scale. Negative pressure here coexists with a positive energy density.""",r"""
\begin{tikzpicture}[x=1.6cm,y=1.85cm,font=\sffamily\small]
\foreach \y in {-1,-0.5,0,0.5,1}{\draw[slate!22](0,\y)--(8,\y);\node[left]at(0,\y){\y};}
\draw[slate](0,-1)--(0,1);\draw[slate](0,0)--(8,0);
\foreach \x in {0,2,4,6,8}{\node[below]at(\x,-1){\x};}
\draw[sea,very thick,domain=0:8,samples=100]plot(\x,{(\x/(1+\x))^1.5});
\draw[rust,very thick,domain=0:8,samples=100]plot(\x,{-(\x/(1+\x))^2.5});
\node[above,sea]at(4,.72){Energy $F/\rho_*$};
\node[below,rust]at(4,-.6){Pressure $P/\rho_*$};
\node[below]at(4,-1.25){Density parameter $x$};
\end{tikzpicture}""")
assume(r"""Use \(F\) and \(P\) as the smooth density and pressure only for a homogeneous state with sharply specified bare density. The use of this equation of state for gravity is an additional input.""")
consequence('170 181',r"""Since \(F\) is nonlinear, a mixture can have a mean energy density different from \(F\) of its mean bare density. The eight-cell example below exhibits the same averaging problem.""")

section('One law for two spherical sources')
school()
consequence('171 172',r"""At the moving edge, the material outside must supply the pressure felt inside. The same energy rule fixes both pressures once we specify how a sphere encloses mass. The static material has different stresses along and across a radius. Treating the exterior as empty would spoil the match.""")
graduate()
define(r"""Keep the total mass \(m=M/G\) constant. In spherical symmetry let \(M_{\rm enc}(r)\) be an enclosed mass in length units, \(1-2M_{\rm enc}/r=\nabla r\cdot\nabla r\), and set \(C(r)=2M_{\rm enc}(r)/r\). Write \(V_r=4\pi r^3/3\) for the volume formed from the areal radius. It need not be the proper volume of a spatial ball.""")
assume(r"""For the static solution postulate a mean bare energy density \(D_r=M/(G V_r)\) and enclosed mass length \(M_{\rm enc}=G V_r F(D_r)\). This is a spherical prescription using enclosed data. \(D_r\) is neither the local static density nor a claim about the proper rest mass of the star. For the moving homogeneous interior use \(D=D_R\) everywhere at a given proper time. Require the static radial metric to be reciprocal to the absolute time coefficient.""")
tested('171',r"""A prime on \(M_{\rm enc}\) denotes \(d/dr\). In the static metric with \(f=1-C\), \(ds^2=-f\,dT^2+dr^2/f+r^2d\Omega^2\), Einstein's equations give the density \(\rho_e\), radial pressure \(p_r\) and tangential pressure \(p_t\). For any twice differentiable \(F\), using \(rD_r'=-3D_r\),
\[
 \rho_e=\frac{M_{\rm enc}'}{4\pi G r^2}=F-D_r F',\qquad
 p_r=-\rho_e,\qquad p_t=-\frac{M_{\rm enc}''}{8\pi G r}
 =-\rho_e-\frac32 D_r^2 F'' .
\]
The stress obeys \(p_r'+2(p_r-p_t)/r=0\). The omitted static acceleration term has coefficient \(\rho_e+p_r=0\).""")
consequence('170 171 175',r"""\textbf{The matching identity.} At any possible boundary radius \(R\),
\[
 \boxed{p_r(R)=D_R F'(D_R)-F(D_R)=P(D_R).}
\]
It follows from a volume derivative on one side and a mass derivative on the other. No separately adjusted pressure function is needed. This does not derive the static mass postulate from the cell operators.""")

section('A regular alternative to Schwarzschild')
school()
consequence('172 173',r"""In vacuum one can move inward while the enclosed mass stays fixed. In the alternative, moving inward eventually leaves most of the mass outside. Compactness peaks on a particular sphere and falls to zero toward the center. A sufficiently broad distribution keeps the peak below one.""")
graduate()
tested('171 172 173',r"""Put \(b^3=3M/(4\pi G\rho_*)\), \(W=r^2+b^2\). Since \((D_r/\rho_*)^{2/3}=b^2/r^2\), the spherical response gives
\[
 M_{\rm enc}=\frac{Mr^3}{W^{3/2}},\qquad C=\frac{2Mr^2}{W^{3/2}},\qquad
 f=1-C,\qquad C'=\frac{2Mr(2b^2-r^2)}{W^{5/2}} .
\]
The exact mixed Einstein tensor is \(\kappa\,\mathrm{diag}(-\rho_e,-\rho_e,p_t,p_t)\), where
\[
 \kappa\rho_e=\frac{6Mb^2}{W^{5/2}},\qquad
 p_t=\rho_e\frac{3r^2-2b^2}{2W},\qquad
 \rho_e+p_t=\frac{5r^2\rho_e}{2W}\ge0 .
\]
This stress is nonzero at finite radius. The asymptotic mass agrees with Schwarzschild because \(M_{\rm enc}\to M\). At the center \(C/r^2\to 2M/b^3\). The spatial metric in Cartesian coordinates \(X^i\) is \(\delta_{ij}+[C/(fr^2)]X_iX_j\). The bracket is smooth in \(r^2\) near zero, and the time coefficient is smooth there too.""")
consequence('173',r"""The only positive maximum is at \(r=\sqrt2\,b\). Its value is
\[
 C_{\rm pk}=\frac{4M}{3\sqrt3\,b}.
\]
For \(b>4M/(3\sqrt3)\) the Killing vector \(\partial_T\) is timelike everywhere. Equality gives a double zero of \(f\). In an ingoing chart the corresponding outgoing expansion vanishes. The strict proof below uses \(f>0\).""")
level('Exclusion beyond round spheres')
consequence('173 179',r"""For a compact spacelike two-surface \(S\) without boundary let \(\mathcal H\) be the trace of its normal second fundamental form, \(\sum_i(\nabla_{e_i}e_i)^\perp\) in an orthonormal tangent basis. Differentiating orthogonality gives \(\theta_k=-g(k,\mathcal H)\). If both future expansions are negative, \(\mathcal H\) is past timelike. For the future timelike Killing field \(K=\partial_T\), tracing the Killing equation yields \(\mathrm{div}_S K^\top=g(K,\mathcal H)>0\). Its integral must vanish. Thus no such \(S\) exists.""")

section('A collapsing star with the same exterior')
school()
consequence('168 170 174',r"""The dust star fell faster as its radius decreased. Here the pressure changes the motion. At small radii the gravitational effect of negative pressure can reverse the fall. We must check both the speed and the acceleration, especially where the speed is zero.""")
graduate()
assume(r"""Use the closed homogeneous interior metric with \(R=as\), density \(\rho=F(D_R)\), pressure \(P=P(D_R)\), \(D_R=3M/(4\pi G R^3)\). The surface is comoving. The source is isotropic inside, anisotropic outside. From now on \(W_R=R^2+b^2\).""")
tested('170 172 174',r"""The source and the independent normal and spatial Einstein equations are
\[
 \kappa\rho=\frac{6M}{W_R^{3/2}},\qquad
 P=-\rho\,\frac{b^2}{W_R},\qquad
 \kappa\rho=\frac{3(1+\dot a^2)}{a^2},\qquad
 \kappa P=-\frac{1+\dot a^2+2a\ddot a}{a^2}.
\]
Substitution and the zero mixed entries give
\[
 \boxed{\dot R^2=C(R)-s^2,\qquad
 \ddot R=\frac{C'(R)}2=\frac{MR(2b^2-R^2)}{W_R^{5/2}}.}
\]
The spatial equation fixes the acceleration even at rest. Differentiating only the first integral at rest would give no information.""")
level('Four constraints and spatial evolution')
consequence('171 172 174',r"""With the spatial metric \(q_{ij}=a^2\gamma_{ij}\), unit three-sphere metric \(\gamma\), unit lapse and zero shift, use \(K_{ij}=\dot q_{ij}/2=Hq_{ij}\) with \(H=\dot a/a\). The Hamiltonian constraint reads \(6(a^{-2}+H^2)=2\kappa\rho\). All three momentum constraints read \(-2\nabla_i H=0\) with zero matter flux. The six spatial equations reduce by symmetry to
\[
 \partial_\tau K_{ij}=(\dot a^2+a\ddot a)\gamma_{ij}
 =\left[-2-\dot a^2+\tfrac{\kappa}{2}a^2(\rho-P)\right]\gamma_{ij}.
\]
These equations use spherical symmetry. The exterior tensor includes both angular entries.""")
tested('171 174',r"""Conservation gives \(\dot\rho+3H(\rho+P)=0\) and \(\frac{d}{d\tau}M_{\rm enc}(R)=-4\pi G R^2 P\dot R\), with the dot here denoting differentiation along the edge. During contraction \(P<0\) and \(\dot R<0\), so the enclosed mass decreases. The asymptotic mass parameter stays fixed.""")

section('The join carries no thin shell')
school()
consequence('171 175',r"""Match three things at the moving boundary. The clocks and sphere areas must agree. The way the boundary bends must agree. Finally both materials must exert the same normal pressure with no net energy flux through the surface. A jump in density can remain.""")
graduate()
define(r"""Let \(c_b=\cos\chi_b=\sqrt{1-s^2}\), \(w=\dot R\), and evaluate \(f=1-C\) on the surface. Use a single outward normal on both sides. The boundary proper time is \(\tau\). Write \(V\) here for the boundary tangent in the radial plane, distinct from cell volume, and \(n_b\) for the unit normal.""")
tested('174 175',r"""Where \(f>0\) we have \(f+w^2=c_b^2\). The outside components in \((T,r)\) and the inside components in \((\tau,\chi)\) are
\[
 V_e=(c_b/f,w),\quad n_e=(w/f,c_b),\qquad
 V_i=(1,0),\quad n_i=(0,1/a).
\]
They have squared norms \(-1,+1\) and zero mutual inner product. Both first fundamental forms equal \(-d\tau^2+R^2d\Omega^2\). With the convention \(g(\nabla_X n_b,Y)\), the angular eigenvalues of the second fundamental form are \(n_b(r)/R=c_b/R\) on both sides.""")
consequence('174 175',r"""The comoving trajectory inside is geodesic because the lapse is one with zero shift. Outside \(f\dot T=c_b\) and \(\ddot R+f'/2=0\), including at turns. These solve the radial geodesic equations. Thus the time component of the second fundamental form vanishes on both sides and the angular cross terms vanish by symmetry. The two forms agree, so Gaussian normal coordinates give a continuously differentiable metric across the join. Curvature can jump.""")
level('Stress balance')
consequence('171 172 175',r"""The exterior radial stress tensor on the time-radius plane equals \(-\rho_e g\) restricted to that plane. Therefore \(T_e(V_e,n_e)=0\) and \(T_e(n_e,n_e)=-\rho_e=P\). The interior perfect fluid has those same two contractions. There is no angular flux, so the normal flux vector has no jump. This gives distributional conservation with no surface layer.""")
assume(r"""This check concerns the effective metrics and stresses. A microscopic process realizing the moving interface in a single quantum state is \textbf{NOT COMPUTED}.""")

section('One bounce is early and one is late')
school()
consequence('173 174 176 177',r"""Read the graph from right to left during contraction. A star turns where its curve meets the lower dashed line. It first becomes marginal if it reaches the upper line. The rust curve crosses the upper line before it can turn. The teal curve turns without ever reaching it.""")
graduate()
consequence('173 174 176',r"""The compactness tends to zero at both ends of \(0<R<\infty\). Its single peak separates a rising from a falling branch. If \(s^2<C_{\rm pk}\), the level \(s^2\) cuts the curve twice. At the inner root \(R_-\), \(\ddot R>0\). At the outer \(R_+\), \(\ddot R<0\). Each root is simple, so the travel time \(\int_{R_-}^{R_+} dR/\sqrt{C(R)-s^2}\) is finite. The smooth acceleration law preserves \(\dot R^2-C(R)\) and extends the motion periodically by time reversal. Equality \(s^2=C_{\rm pk}\) gives a static radius.""")
figure('trap-branches','167 168 173 174 176 177',r"""\textbf{Compactness during contraction. Checks 167, 168, 173, 174, 176 and 177.} Here \(s=1/2\). The gray dust boundary follows the Schwarzschild compactness. Motion requires compactness at or above the turning level. The scale is truncated above \(1.7\).""",r"""
\begin{tikzpicture}[x=1.55cm,y=2.66cm,font=\sffamily\small]
\fill[sand](0,1)rectangle(8.4,1.7);
\foreach \y in {0,.25,.5,1,1.5}{\draw[slate!18](0,\y)--(8.4,\y);\node[left]at(0,\y){\y};}
\draw[ink](0,1.7)--(0,0)--(8.4,0);
\foreach \x in {0,1,2,3,4,5,6,7,8}{\node[below]at(\x,0){\x};}
\draw[dashed,slate](0,.25)--(8.4,.25);\draw[ink](0,1)--(8.4,1);
\draw[slate,thick,densely dotted,domain=1.18:8.35,samples=120]plot(\x,{2/\x});
\draw[rust,very thick,domain=0:8.35,samples=200]plot(\x,{2*\x*\x/((\x*\x+.25)^1.5)});
\draw[sea,very thick,domain=0:8.35,samples=200]plot(\x,{2*\x*\x/((\x*\x+1)^1.5)});
\node[sea,fill=white,inner sep=1pt]at(1.7,.52){$b=M$};
\node[rust]at(2.9,1.44){$b=M/2$};\draw[rust,->](2.13,1.42)--(1.12,1.35);
\node[slate]at(3.6,.89){Dust};\draw[slate,->](3.27,.87)--(2.59,.78);
\node[above left,ink]at(8.4,1){Marginal $C=1$};
\node[below left,slate]at(8.4,.25){Turn};
\node[below]at(4.2,-.18){Boundary radius $R/M$};
\node[rotate=90]at(-.85,.88){Compactness $C$};
\end{tikzpicture}""")
tested('176 177',r"""At \(s=1/2,\ b=M\) one has \(1/4<4/(3\sqrt3)<1\), \(M/4<R_-<M/2\), \(7M<R_+<8M\). With \(b=M/2\), \(C(M)=16/(5\sqrt5)>1\). On the falling branch the latter star passes a trapped sphere before its bounce. These examples have the same \(M,s\) and different starting radii and sources. The late case uses the regular ingoing chart through the first horizon. No complete cyclic exterior is assumed in that case.""")

section('Why checking round spheres is insufficient')
school()
consequence('177 178 179',r"""A flattened or wrinkled surface could extend through several layers of the star and several times at once. To test it, label every outgoing light front. The earliest label on the proposed closed surface determines a point of contact. We will show that the surface would have to bend in two incompatible ways there.""")
graduate()
tested('174 177',r"""Assume \(s^2<C_{\rm pk}<1\) and put \(z=\sin\chi/s\) inside. Since \(\dot R^2+s^2=C(R)\),
\[
 \cos^2\chi-\dot a^2\sin^2\chi=1-z^2 C(R)>0 .
\]
Thus the future outgoing derivative \(\dot a\sin\chi+\cos\chi\) is positive and the ingoing one is negative, including on re-expansion. Outside \(f>0\) gives the same signs. This proves the round test only.""")
level('One label across both regions')
consequence('174 175 176 178',r"""Use the complete periodic motion. Define the exterior retarded time \(U=T-r_*(r)\) with \(dr_*/dr=1/f\). In the interior define \(d\eta=d\tau/a\) and \(U=L(\eta-\chi)\). Fix the increasing function \(L\) by
\[
 L(\eta(\tau)-\chi_b)=T(\tau)-r_*(R(\tau)).
\]
The scale factor has positive lower and finite upper bounds, so \(\eta\) covers the real line. Since \(f=c_b^2-w^2>0\),
\[
 V_e(U)=\frac{c_b-w}{f}=\frac1{c_b+w},\qquad
 n_e(U)=-\frac1{c_b+w},\qquad L'=\frac{a}{c_b+w}>0 .
\]
The tangential and normal derivatives agree. The gradients on both sides are null, with \(k=-\nabla U\) future outgoing and \(k(r)>0\) off the center.""")
level('Regularity at the join')
consequence('175 178',r"""Near the join the label is continuously differentiable and piecewise smooth. In the common normal coordinates, tangential differentiation of the matched first derivatives leaves only a possible Hessian jump \(\alpha\,n_b^\flat\otimes n_b^\flat\), where the flat symbol means the metric dual. Differentiating the null equation on both sides forces the jump to annihilate \(\nabla U\). Since \(n_b(U)\ne0\), \(\alpha=0\). Thus the second derivatives needed at contact agree.""")

section('A proof for a surface of any shape')
school()
consequence('177 178 179',r"""Imagine sliding an outgoing light front up to its first contact with a proposed trapped surface. At this contact its time label must have a minimum on the surface. The front expands, while both light directions normal to a trapped surface contract. The resulting curvature would make the label curve downward on average. At a minimum that is impossible.""")
graduate()
define(r"""Let \(S\) be a smooth compact spacelike two-surface without boundary in the joined spacetime. Let \(\Delta_S\) denote the intrinsic trace of the Hessian and \(\mathcal H=\sum_{i=1}^2(\nabla_{e_i}e_i)^\perp\) for orthonormal tangent vectors \(e_i\).""")
consequence('177 178 179',r"""Assume \(S\) is strictly future trapped. Then \(\mathcal H\) is past timelike since its inner products with both future null normals are positive. Continuity and compactness give a minimum of \(U|_S\). Away from \(r=0\) the tangent plane lies in the null level. Its orthonormal basis consists of two orthonormal angular directions plus multiples of \(k=-\nabla U\). These multiples drop out of the Hessian because differentiating \((\nabla U)^2=0\) gives \(\nabla^2 U(k,\cdot)=0\). For any angular unit vector \(e\), differentiating the angular metric \(r^2d\Omega^2\) gives
\[
 \nabla^2U(e,e)=\frac{g(\nabla U,\nabla r)}r=-\frac{k(r)}r .
\]
Consequently, at the supposed minimum,
\[
 \boxed{\displaystyle
 0\le\Delta_S U=-\frac{2k(r)}r+g(\nabla U,\mathcal H)<0 .}
\]
The first term is strictly negative. The second is negative because a past null vector and a past timelike vector have negative inner product. This contradiction includes contact on the join.""")
level('Why the center cannot hide a minimum')
consequence('178 179',r"""At the center \(U\) is continuous with a radial cusp. Use regular spatial coordinates in the conformal interior. Choose a regular curve on \(S\) leaving the center. Its nonzero spacelike tangent has conformal time derivative \(v_0\) and spatial speed \(d_0>|v_0|\). The one-sided derivative of \(\eta-\chi\) is \(v_0-d_0<0\). Since \(L'>0\), the label decreases along that curve. The minimum cannot occur here. This excludes every smooth closed strictly future trapped surface in the specified joined model.""")

section('The scale problem for massive objects')
school()
consequence('168 173 180',r"""A larger dust star can start trapping light at a lower density. A rule that acts only when the density reaches one very high value therefore cannot protect stars of every mass. The adjustable core size in these examples carries real physical consequences.""")
graduate()
tested('168 173 180',r"""At the original boundary crossing \(R=2M\), \(\kappa D_R=3/(4M^2)\). For the modified law, eliminate \(b\) in favor of the cap using \(b^3=3M/(4\pi G\rho_*)\). This gives
\[
 C_{\rm pk}^3=\frac{256\pi G\rho_* M^2}{243\sqrt3}.
\]
The peak grows without bound as \(M\) grows at fixed \(\rho_*\). Taking \(b=M\) at every mass requires \(\rho_*(M)=3/(4\pi G M^2)\). Such dependence on the total mass is an extra global assumption. It is not a prediction of a universal local cell rule.""")
figure('trap-phase','173 174 176 177 180',r"""\textbf{Two thresholds. Checks 173, 174, 176, 177 and 180.} The interior of the teal region has two simple turns and strictly positive outgoing expansion. Above one there is a trapped interval on contraction. The dot uses \(s=1/2,\ b=M\).""",r"""
\begin{tikzpicture}[x=11.7cm,y=3.1cm,font=\sffamily\small]
\fill[mist](0,0)--(0,1)--(1,1)plot[domain=1:0,samples=100](\x,{\x*\x})--cycle;
\fill[sand](0,1)rectangle(1,1.4);
\draw[ink](0,1.4)--(0,0)--(1,0);
\draw[ink](0,1)--(1,1);
\draw[sea,very thick,domain=0:1,samples=80]plot(\x,{\x*\x});
\foreach \x in {0,0.25,0.5,0.75,1}{\node[below]at(\x,0){\x};}
\foreach \y in {0,0.5,1,1.4}{\node[left]at(0,\y){\y};}
\node[rust]at(.5,1.2){Trapping before the bounce};
\node[sea]at(.29,.55){Two turns without trapping};
\node[slate]at(.80,.2){No real motion};
\node[sea,rotate=24]at(.79,.52){$C_{\rm pk}=s^2$};
\fill[ink](.5,{4/(3*sqrt(3))})circle(2.4pt);
\node[left,ink]at(.49,{4/(3*sqrt(3))}){Example};
\node[rotate=90]at(-.098,.7){Peak compactness};
\node[below]at(.5,-.12){Comoving size $s$};
\end{tikzpicture}""")
consequence('173 174 176 177',r"""At \(C_{\rm pk}=1\) contraction encounters a marginal boundary sphere. Strict trapping requires two negative expansions. At \(C_{\rm pk}=s^2\) there is just one equilibrium radius. The open inequalities keep these limiting cases distinct.""")

section('A stability test the proposal fails')
school()
consequence('170 181',r"""If a small patch is squeezed, ordinary positive sound speed lets pressure push back. Here the pressure falls. The assumed smooth fluid would amplify small density disturbances. This is a failure of the proposed material model even though the exact spherical motions solve the equations.""")
graduate()
tested('170 181',r"""Treat the response as a local barotropic fluid, meaning pressure is determined by density alone. The derivative controlling the squared sound speed in the local rest frame is
\[
 c_s^2=\frac{dP}{dF}=\frac{DF''}{F'}=-\frac{5x}{3(1+x)}<0\quad(D>0).
\]
The local acoustic principal part is unstable. The exact homogeneous trajectory cannot establish stability against such fluctuations.""")
level('Why changing the interpolation alone fails')
consequence('170 171 181',r"""Consider any twice differentiable increasing \(F\) with \(F'>0\) for all \(D>0\), finite saturation density, and the same pressure law \(P=DF'-F\). If \(c_s^2\ge0\) everywhere then \(F''\ge0\) everywhere. At any \(D_0>0\) we obtain
\[
 F(D)\ge F(D_0)+F'(D_0)(D-D_0),\qquad D\ge D_0 .
\]
This contradicts the finite cap. Thus the entire class fails the everywhere nonnegative sound-speed test under those assumptions. Extra degrees of freedom or a different closure would need their own dynamics and analysis.""")
level('Why independence of cells is insufficient')
consequence('169 170 181',r"""Give eight equal cells of volume \(V\) the same total particle count in two arrangements. At density \(D=\rho_*\) in each, their energy is \(8VF(D)\). In one full cell at \(8D\) and seven empty cells it is \(VF(8D)\). Choose \(V\) so \(D V/\mu\) is an integer. Then
\[
 8F(\rho_*)=\frac{8\rho_*}{2^{3/2}}>
 F(8\rho_*)=\frac{8\rho_*}{5^{3/2}}.
\]
The coarse number alone loses this distinction. This demonstrates the need for more state information when changing resolution. It does not rule out every continuum theory.""")
consequence('167 168 173 176 177 178 179',r"""The changed sources admit these two geometries without trapped surfaces. Reproducing the original metrics and their ordinary null geometry would retain their trapped spheres.""")

section('Origins and limits of the calculation')
school()
source('Request and supplied references','Two starting geometries and the requested comparison',r"""The starting examples are the Schwarzschild black hole and the collapsing star described in the question. The supplied pointers are J. Robert Oppenheimer and Hartland Snyder, \emph{On Continued Gravitational Contraction}, \href{https://link.aps.org/doi/10.1103/PhysRev.56.455}{DOI 10.1103/PhysRev.56.455}, and the \href{https://en.wikipedia.org/wiki/Oppenheimer\%E2\%80\%93Snyder_model}{model overview}. I did not retrieve these links or search for prior work. The dust equations and Schwarzschild metric are explicit starting inputs. The signs were derived here. Historical originality is unverified.""")
graduate()
level('Dependence of each conclusion')
consequence('167 168 169 170 171',r"""The geometric obstruction uses only the two original metrics and the usual definition of expansion. The modified oscillator and its spectrum are postulates. Differentiation at fixed occupation gives a pressure. Using the same function on a mean spherical density is a separate, nonlocal modeling choice.""")
consequence('172 173 174 175 176 177 178 179 180 181',r"""The Einstein tensors, stress balance, turning conditions and optical derivatives follow for those inputs. The nonexistence proof adds compactness, the divergence theorem and the differential test at a minimum. The sound-speed obstruction assumes a one-variable local fluid. It is independent of the optical proof. The scale calculation distinguishes one adjustable family from a single theory with fixed constants.""")
level('Verification')
source('Local exact arithmetic at '+trapping_commit,'Checks 167--181 in six implementations',r"""Each of Rust, C, C++, Python, Ruby and Wolfram Language executed """+format(sum(counts['rust'][i] for i in range(167,182)),',')+r""" new integer comparisons using a common instruction stream. Separate symbolic calculations differentiate the geometry and spectrum. No time integrator or fit is used. The computation identifier is\par \texttt{"""+trapping_commit+r"""}. It is a local snapshot of calculation inputs and outputs. It does not certify publication.""")
source('Execution on the configured Mac','Local reproduction from the project directory',r"""In the project root run \texttt{source my-venv/bin/activate} and \texttt{DIRECT\_WOLFRAM\_KERNEL=1 make verify}. The counts measure arithmetic comparisons, not independent experiments or a machine proof of the global arguments.""")
trapping_study=body[:]
body=[]

section('Provenance of the two trapping tests')
school()
source('Research request','Schwarzschild and Oppenheimer–Snyder comparison',r"""The problem asks whether both outgoing and ingoing flashes of light can be kept from shrinking together. The starting metrics are inputs. The energy rule and its application to a whole sphere are hypotheses. Neither is attributed to the authors of the original collapse model.""")
consequence('167 168 173 176 177 178 179',r"""The original examples contain trapped spheres. The alternative examples avoid closed future trapped surfaces under a strict size bound and different sources. The calculations separate a geometric result from a proposed physical explanation.""")
graduate()
level('Definitions and conventions')
define(r"""Use signature \((-+++)\), light speed and reduced Planck constant one, zero cosmological constant, Newton constant \(G\) and \(\kappa=8\pi G\). The fixed total mass \(m\) gives mass length \(M=Gm\). A sphere of area \(4\pi r^2\) has areal radius \(r\), enclosed mass length \(M_{\rm enc}\) given by \(1-2M_{\rm enc}/r=(\nabla r)^2\), and compactness \(C=2M_{\rm enc}/r\). The material boundary is \(R=a\sin\chi_b\) for scale factor \(a\) and angle \(0<\chi_b<\pi/2\). Let \(s=\sin\chi_b\). A dot denotes a proper time derivative.""")
tested('167 168',r"""For a future null normal \(k\) on a sphere the expansion is \(2k(r)/r\). Use \(+,-\) for outgoing and ingoing. The Schwarzschild future interior has \((r\theta_+,r\theta_-)=(1-2M/r,-2)\) with null inner product \(-1\). The dust star with constant \(A=2M/s^3>0\), \(\dot a^2=A/a-1\), has surface values \(R\theta_\pm=2(\dot a s\pm\cos\chi_b)\) with inner product \(-2\). Both examples have two negative signs at radius \(M\) on the collapsing side. Positive rescalings preserve these signs.""")
level('The two extra assumptions')
assume(r"""The cell energy is \(V F(D)\) with density \(D=\mu j/V\), volume \(V\), occupation \(j\), particle rest energy \(\mu\), cap \(\rho_*>0\), and \(F(D)=D[1+(D/\rho_*)^{2/3}]^{-3/2}\). Its ladder has squared lowering weight \(V F(D)/\mu\). Independently assign \(M_{\rm enc}(r)=G V_r F(M/(G V_r))\) for \(V_r=4\pi r^3/3\). Use an exterior static metric with time coefficient \(-(1-C)\) and radial coefficient \(1/(1-C)\). For the homogeneous star evaluate \(F\) at \(D_R=M/(G V_R)\).""")

section('Derivation and evidence boundaries')
school()
consequence('170 171 174 175',r"""The surface of the star must move consistently with the matter on both sides. Matching just its radius misses the pressure. The pressure computed from the changing volume equals the radial pressure computed from the changing enclosed mass.""")
graduate()
assume(r"""Use the complete periodic extension of the modified star. Assume a continuously differentiable joined metric with smooth pieces. Continuity of curvature is not assumed.""")
tested('170 171 172 173',r"""Primes mean derivatives with respect to the argument. Let \(b^3=3M/(4\pi G\rho_*)\), \(D_r=M/(G V_r)\). The exterior density and radial pressure are \(\rho_e=M_{\rm enc}'/(4\pi G r^2)=F-D_r F'\) and \(p_r=-\rho_e\). The interior pressure \(P=D_R F'-F\) equals \(p_r(R)\). The static profile is
\[
 C(r)=\frac{2Mr^2}{(r^2+b^2)^{3/2}},\qquad
 C_{\rm pk}=C(\sqrt2 b)=\frac{4M}{3\sqrt3 b}.
\]""")
consequence('174 175 176 177 178 179',r"""The boundary obeys \(\dot R^2=C(R)-s^2\) and \(\ddot R=C'(R)/2\). Under \(s^2<C_{\rm pk}<1\) the two roots are simple. The timelike Killing field excludes closed trapped surfaces in the wholly static solution. For the matched solution the outgoing light label \(U\) is continuous through the center, twice differentiable across the join and has future outgoing \(k=-\nabla U\) off the center. A minimum on a candidate trapped surface is impossible at the center because the radial cusp decreases along a spacelike curve. Elsewhere the intrinsic Laplacian at contact equals \(-2k(r)/r+g(\nabla U,\mathcal H)<0\), with \(\mathcal H\) the past timelike trace of the normal second fundamental form. A minimum requires a nonnegative trace. This compactness argument is analytic.""")
level('Two falsification tests')
consequence('170 180 181',r"""At fixed cap, \(C_{\rm pk}^3=256\pi G\rho_* M^2/(243\sqrt3)\) grows with mass. The local fluid has \(dP/dF=-5x/[3(1+x)]<0\) at \(x=(D/\rho_*)^{2/3}>0\). Any bounded increasing twice differentiable response on the entire interval \(0<D<\infty\) with positive derivative and \(P=DF'-F\) must have \(F''<0\) somewhere, since a positive nondecreasing derivative would preclude boundedness.""")
assume(r"""Quantum gravity at all energies, a covariant continuum limit, a microscopic interface and a stable effective material are \textbf{NOT COMPUTED}. Numerical samples cannot prove the global geometric theorems.""")

section('Calculation register')
school()
source('Local comparison counts','One component equality per comparison',r"""Every row identifies a group of exact arithmetic comparisons. All six implementations returned the same counts. They share the instructions, so agreement can detect interpreter mistakes while missing a common error in the question being tested.""")
graduate()
trap_topics=['Schwarzschild null vectors and area rates','Dust trajectory and crossing','Cell ladders and commuting tensor factors',
             'Energy derivatives and pressure','Mean density and radial balance','Static Einstein tensor and stresses',
             'Core limit and peak compactness','Interior Einstein evolution and constraints','Boundary geometry and flux',
             'Two turns and a trapped counterexample','Outgoing sign on interior spheres','Optical derivatives at the join',
             'Null plane and Killing contractions','Fixed cap versus mass scaling','Compressibility and redistribution']
table([('Check','Subject','Per implementation')]+
      [(str(i),trap_topics[i-167],format(counts['rust'][i],',')) for i in range(167,182)],
      [computed([i]) for i in range(167,182)])
level('What the programs actually test')
source('Run record at '+trapping_commit,'Exact six-language comparison and separate symbolic assertions',r"""The new rows sum to \textbf{"""+format(sum(counts['rust'][i] for i in range(167,182)),',')+r"""} comparisons per implementation. The full run gives \textbf{"""+format(sum(counts['rust'][i] for i in range(1,182)),',')+r"""} per implementation. These counts exclude the additional symbolic assertions. The common program checks integer identities after clearing denominators. In check 169 the top truncated state is omitted from the commutator comparison. It is only a finite matrix test. Checks 178 and 179 test local contractions. They do not enumerate surfaces.""")
source('Wolfram Language verification','Separate expressions for checks 167--181',r"""A separate symbolic path differentiates the area, cell energy and mass law, computes Einstein tensors from the metric, evaluates the junction conditions, and checks exact signs and limits. The turning-point argument uses first integrals. No numerical time integration was required.""")

section('Reproduction and source history')
school()
source('Question supplied by the owner','Two links supplied with the problem',r"""The historical pointers were J. Robert Oppenheimer and Hartland Snyder, \emph{On Continued Gravitational Contraction}, \href{https://link.aps.org/doi/10.1103/PhysRev.56.455}{DOI 10.1103/PhysRev.56.455}, and the \href{https://en.wikipedia.org/wiki/Oppenheimer\%E2\%80\%93Snyder_model}{model overview}. Neither link was opened. No literature search or priority claim was made. The model and calculations are conditional derivations from the stated inputs.""")
graduate()
level('Identity and scope')
source('Local deterministic calculation snapshot '+trapping_commit,'Twelve registered inputs and output paths',r"""The following local calculation identifier binds the arithmetic emitter, six implementations, CMake and Cargo metadata, the verification procedure and the six output blocks.\par \texttt{"""+trapping_commit+r"""}\par The identifier uses a fixed author and timestamp so the build can reconstruct it. The ledger records SHA-256 digests separately. This identifier records calculations and makes no assertion about GitHub publication.""")
level('Commands on the configured Mac')
source('Local verification commands','Run from the project root in the given order',r"""The first two commands execute all implementations. The next six reproduce the Rust run separately using the same instruction stream. The last command checks the ledger and registered files. Use a fresh temporary directory for the instruction stream.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust', '/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"', 'cd ../..', 'make check']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Direct commands for verification')))
level('Review history')
source('Independent review assignments','Activity record for the trapping study',r"""The terminology review corrected a matrix diagonal label and clarified the static center calculation. The six implementations were rerun. Match assignments and replies in the activity record for /root/trapping\_terms, /root/trapping\_paper, /root/trapping\_record and /root/trapping\_master. Review separated assumptions from deductions and clarified which parts of the light-front argument apply at the center and at the join.""")
trapping_record=body[:]
# The elastic model has its own material, field and occupation assumptions.
body=[]
section('Two tests for a collapsing star')
school()
consequence('183 187 188 189 190',r"""Can a very heavy star stop shrinking before it traps light? Can small ripples travel through its material without growing faster and faster at shorter wavelengths? \textbf{Both tests have a positive answer in a charged elastic model.} The charge grows with the amount of matter. Rigidity supplies the restoring force for ripples. These are separate mechanisms.""")
consequence('184 185 186 187 190 191',r"""The example has a regular center, a moving surface and an electric field outside. It can be static or repeatedly contract and expand. Its maximum compactness stays below the trapping threshold for arbitrarily large masses. A separate argument covers distorted surfaces.""")
graduate()
level('Scope of the result')
define(r"""Use signature \((-+++)\), light speed and reduced Planck constant one, Newton constant \(G>0\), \(\kappa=8\pi G\) and zero cosmological constant. The fixed total mass \(m>0\) gives mass length \(M=Gm\). Use geometrized electric charge \(Q\) in length units. The areal radius \(r\) gives area \(4\pi r^2\). Define enclosed mass length \(M_{\rm enc}\) and compactness \(C\) by \(1-C=(\nabla r)^2,\ C=2M_{\rm enc}/r\).""")
assume(r"""Retain \(G_{\mu\nu}=\kappa T_{\mu\nu}\). Use a surface charge with a fixed ratio \(\lambda=Q/M>1\), no interior electric field, and a homogeneous solid in isotropic strain. Fix a dimensionless amplitude \(0\le e\le1/10\). The charge, constitutive law and boundary conditions specify a restricted class of initial data.""")
consequence('187 188 189 190 191',r"""On this family, with \(c_L,c_T\) the longitudinal and transverse speeds measured in the material frame,
\[
 \boxed{\quad C\le\lambda^{-2}<1,\qquad
 1/12\le c_L^2\le 1/2,\qquad c_T^2=3/4.\quad}
\]
The speed test concerns the principal part, the terms with the most derivatives. A global stability theorem for the moving star is \textbf{NOT COMPUTED}.""")
assume(r"""An all-energy relativistic quantum theory of matter and dynamical geometry is \textbf{NOT COMPUTED}. The proposed occupation spectrum specifies a collective mode. The spacetime and elastic equations below are classical.""")

section('What the quantum rule changes')
school()
consequence('182 183 184',r"""Suppose one more particle also adds charge. The field outside the sphere needs energy. Assign the remaining share to the inside. The energy added inside by the next particle now depends on how many are already there and on the radius. This is a proposed rule for counting energy.""")
graduate()
define(r"""At fixed surface radius \(R>0\) let \(|j\rangle\), \(j=0,1,\ldots\), be orthonormal number states. Write \(\widehat N|j\rangle=j|j\rangle\). A quantum has asymptotic energy \(\mu>0\). Set \(M_j=G\mu j,\ Q_j=\lambda M_j,\ u=\lambda^2G\mu/R\), and \(x_j=uj\). In a selected sector \(j=N\ge1\) write \(M=M_N,\ Q=Q_N,\ x=x_N\).""")
assume(r"""Choose a weighted lowering operator \(B\) with \(\Phi(0)=0,\ B|0\rangle=0\) and, for \(j>0\),
\[
 B|j\rangle=\sqrt{\Phi(j)}\,|j-1\rangle,\quad
 \Phi(j)=j h(uj),\quad h(x)=1-x/2+\big[\max(0,x-6/5)\big]^3 .
\]
The collective interior energy is \(H_{\rm in}=\mu B^\dagger B\). On the orbit, its eigenvalue at \(j=N\) is the enclosed mass length \(M_{\rm enc}(R)\) divided by \(G\). The cubic extension is arbitrary.""")
tested('182',r"""On finite linear combinations the ladder obeys
\[
 [\widehat N,B]=-B,\quad [B,B^\dagger]=\Phi(\widehat N+1)-\Phi(\widehat N).
\]
Below the join of the two pieces \(h\ge2/5\). Above it the minimum of \(2/5-y/2+y^3\), \(y=x-6/5\ge0\), occurs at \(y=1/\sqrt6\) and is positive. The two pieces agree through the second derivative.""")
consequence('182 184 187',r"""The occupied level has \(uN\le11/10\), so its energy never samples the cubic term. The commutator also probes the next level, which can be above the join. Where \(uj\le6/5\), the proposed eigenvalue satisfies
\[
 \mu\Phi(j)=\mu j-\frac{Q_j^2}{2GR},\qquad
 \mu\Phi(j)+\frac{Q_j^2}{2GR}=\mu j .
\]
Adding the exterior energy cancels the quadratic shift exactly. The spectrum alone supplies no new interaction of the total energy in this sector.""")

section('From energy to pressure')
school()
consequence('182 183 184',r"""As the star shrinks at fixed charge, more energy belongs to the outside field. The inside energy falls. Its change with volume gives a negative pressure, or tension. The field pulls in the radial direction by exactly the same amount at the surface.""")
graduate()
define(r"""Set \(b=Q^2/M\), \(x=b/R\), \(V=4\pi R^3/3\), \(D=M/(GV)\). Thus \(x=\lambda^2G\mu N/R\). Here \(b\) is a length set by the charge, \(V\) the Euclidean volume computed from areal radius, and \(D\) an energy density parameter. Use \(x\le6/5\) throughout the material construction.""")
assume(r"""Assign the isotropic solid the density \(\rho=H_{\rm in}(N)/V\). This matches a homogeneous gravitational mass integral. It is an additional map from the collective level to the stress tensor.""")
tested('183',r"""Differentiate at fixed \(M,Q\), using \(dD/dR=-3D/R,\ dx/dR=-x/R\). Then
\[
 \rho=D(1-x/2),\qquad P=-\frac{d(V\rho)}{dV}
 =-\frac{Dx}{6}=-\frac{Q^2}{8\pi G R^4},
\]
\[
 W=\rho+P=D(1-2x/3),\quad \rho+3P=D(1-x),\quad
 \frac{dP}{d\rho}=-\frac{2x}{3(3-2x)} .
\]
\(W\) is the enthalpy per volume. In the stated range \(dP/d\rho<0\) for \(x>0\). This is the bulk slope before adding shear.""")
level('Proper volume and local strain')
consequence('183 185',r"""For a closed homogeneous ball with scale factor \(a\), angular radius \(\chi_b\), \(s=\sin\chi_b\), \(R=as\), its proper volume is
\[
 V_{\rm p}=4\pi a^3\int_0^{\chi_b}\sin^2\chi\,d\chi = J V,\qquad
 J=\frac{3(\chi_b-s\cos\chi_b)}{2s^3}.
\]
At proper number density \(n=N/V_{\rm p}\), use \(D=\mu J n\), \(x=b(4\pi J n/(3N))^{1/3}\). Hold \(J,N,b\) fixed under local strains. Then \(n\rho_n=W\) and \(P=n\rho_n-\rho\). The constitutive parameters carry information about the whole ball.""")

section('What produces the outside geometry')
school()
consequence('183 184 190',r"""The field between the star and infinity carries a positive share of the energy. A sphere just outside the star encloses less mass than a much larger sphere. The field also changes the metric in the region light must traverse.""")
graduate()
assume(r"""For \(r\ge R\) take a radial Maxwell field \(F_{Tr}=Q/r^2=-F_{rT}\) with no other components, exterior time \(T\) and unit sphere metric \(d\Omega^2\). Use the normalization
\[
 \kappa T^\mu{}_\nu=2(F^{\mu\alpha}F_{\nu\alpha}
 -\delta^\mu_\nu F^{\alpha\beta}F_{\alpha\beta}/4).
\]
Take the asymptotically flat exterior
\[
 ds^2=-f(r)dT^2+dr^2/f(r)+r^2 d\Omega^2,\qquad
 f(r)=1-2M/r+Q^2/r^2 .
\]""")
tested('184',r"""The sourceless radial equation is \(\partial_r(r^2 F^{Tr})=0\). Direct curvature and stress calculations give
\[
 G^\mu{}_\nu=\frac{Q^2}{r^4}\operatorname{diag}(-1,-1,1,1)
 =\kappa T^\mu{}_\nu.
\]
For example the time and radial entries equal \((rf'+f-1)/r^2\), the angular ones \(f''/2+f'/r\). A prime here means \(d/dr\).""")
consequence('182 183 184',r"""Since \(1-2M_{\rm enc}(r)/r=f(r)\), the enclosed mass length and the field energy outside the edge are
\[
 M_{\rm enc}(r)=M-Q^2/(2r),\quad \frac{M-M_{\rm enc}(R)}{G}
 =\int_R^\infty\frac{Q^2}{8\pi G r^4}4\pi r^2\,dr
 =\frac{Q^2}{2GR}.
\]
At the join \(M_{\rm enc}(R)=GV\rho\). The exterior radial pressure is \(P\) there. Only the region \(r\ge R>0\) is used. The central region belongs to the solid.""")
consequence('184 190',r"""In the neutral limit the exterior is Schwarzschild. A charge satisfying \(Q>M\) changes it to a portion of the overcharged Reissner--Nordstrom metric. The construction cannot remove a trapped sphere while keeping its metric and null expansions fixed.""")

section('Evolution inside the star')
school()
consequence('183 185 187',r"""The pressure and density together control acceleration. The star accelerates inward when its radius exceeds \(b\) and outward when it falls below \(b\). At a stop the acceleration equation decides which way the star moves next.""")
graduate()
assume(r"""Use proper time \(\tau\) and a closed homogeneous interior. Put \(0\le\chi\le\chi_b<\pi/2\), \(s=\sin\chi_b>0\), \(r=a\sin\chi\), \(R=as\) and
\[
 ds^2=-d\tau^2+a(\tau)^2(d\chi^2+\sin^2\chi\,d\Omega^2).
\]
A dot denotes \(d/d\tau\). In the isotropic background \(T^\mu{}_\nu=\operatorname{diag}(-\rho,P,P,P)\).""")
tested('183 185',r"""Write \(H=\dot a/a\), and \(C(R)=2M/R-Q^2/R^2\). The independent time and spatial equations are
\[
 3(H^2+a^{-2})=\kappa\rho,\qquad
 -(2\ddot a/a+H^2+a^{-2})=\kappa P .
\]
Substitution gives
\[
 \boxed{\dot R^2=C(R)-s^2,\qquad
 \ddot R=-M/R^2+Q^2/R^3=-f'(R)/2.}
\]
The second equation holds also at rest. It gives \(d(\dot R^2+s^2-C(R))/d\tau=0\). Energy conservation reads \(\dot\rho+3H(\rho+P)=0\).""")
level('All four constraints within this symmetry')
consequence('183 185',r"""With unit lapse and zero shift let \(\gamma_{ij}=a^2\bar\gamma_{ij}\) for the unit three-sphere metric \(\bar\gamma\), and choose \(K_{ij}=\dot\gamma_{ij}/2\). The Hamiltonian constraint is \(6(a^{-2}+H^2)=2\kappa\rho\). The three momentum constraints read \(\nabla_j(-2H\delta^j_i)=0\) with the spatial metric connection. Spatial evolution gives
\[
 \dot K_{ij}=(\dot a^2+a\ddot a)\bar\gamma_{ij}
 =[-2-\dot a^2+\kappa a^2(\rho-P)/2]\bar\gamma_{ij}.
\]
Symmetry relates the spatial components. The general inhomogeneous initial value problem is \textbf{NOT COMPUTED}.""")

section('The moving electric surface')
school()
consequence('183 184 185 186',r"""The electric field jumps at the surface. This requires charge there. The interior tension balances the field stress so the gravitational matching needs no additional mass sheet. The carrier of the surface charge is an assumption about the material.""")
graduate()
define(r"""Let \(c_b=\cos\chi_b>0,\ v=\dot R\). Evaluate \(f\) at \(R\). The surface tangent \(t\) and outward unit normal \(\nu\), in coordinates \((T,r)\) outside and \((\tau,\chi)\) inside, are
\[
 t_+=(c_b/f,v),\quad \nu_+=(v/f,c_b),\qquad
 t_-=(1,0),\quad \nu_-=(0,1/a).
\]""")
tested('185 186 190',r"""Since \(f+v^2=c_b^2\) and \(f>0\), the pairs are orthonormal with timelike \(t\). The induced metric on both sides is \(-d\tau^2+R^2d\Omega^2\). The angular component of the second fundamental form in a unit direction is \(\nu(r)/R=c_b/R\). For the exterior worldline the acceleration components are
\[
 -c_b f'v/f^2+f't^T v/f=0,\qquad
 -f'/2+ff'(t^T)^2/2-f'v^2/(2f)=0.
\]
The interior line is comoving and geodesic. The proper-time curvature is therefore zero on both sides, so the fundamental forms agree.""")
tested('183 184 186',r"""The Maxwell stress in the radial time plane is \(-Q^2 g/(8\pi G R^4)\). On each side \(T(t,\nu)=0,\ T(\nu,\nu)=P\). Thus the total stress has no distributional divergence at the edge. The exterior measurement \(F(t,\nu)=Q/R^2\) and the interior zero field require geometrized surface charge density \(Q/(4\pi R^2)\) with constant total \(Q\).""")
assume(r"""Use this surface current without a separate surface stress tensor, with a continuously differentiable joined metric that is smooth on each side. A microscopic realization and a stability analysis of charge transport on this ideal boundary are \textbf{NOT COMPUTED}.""")

section('An exact bounce with a static limit')
school()
consequence('185 187 190',r"""Imagine following the star from its smallest size through one expansion and one contraction. It returns to the same radius and speed. Reducing the amplitude to zero gives a star at rest. Both versions have a positive minimum radius.""")
graduate()
define(r"""Choose \(s^2=(1-e^2)/\lambda^2\), where \(0\le e\le1/10\). Use phase \(\psi\) increasing with proper time. Put \(\tau=0\) at the small turning radius.""")
tested('185 187 190',r"""For every real phase,
\[
 R=\frac{M}{s^2}(1-e\cos\psi),\quad
 \tau=\frac{M}{s^3}(\psi-e\sin\psi),\quad \frac{d\tau}{d\psi}=\frac{R}{s}>0.
\]
Differentiating verifies both equations of motion. The orbit also satisfies
\[
 (\lambda\dot R)^2+(x-1)^2=e^2,\qquad
 R_{\min}=\frac{b}{1+e},\quad R_{\max}=\frac{b}{1-e}.
\]
A full cycle from one bounce to the next takes \(2\pi M/s^3\) in proper time for \(e>0\). At \(e=0\), \(R=b\) is static.""")
figure('elastic-orbit','185 187',r"""\textbf{Two motions. Checks 185 and 187.} The horizontal coordinate is phase in turns. Its rate varies with radius. The vertical axis is radius divided by \(b\). The plotted cases have \(e=0\) and \(e=1/10\).""",r"""
\begin{tikzpicture}[x=6.4cm,y=12cm,font=\small\sffamily]
\fill[mist] (0,.90909) rectangle (2,1.11111);
\foreach \y/\lab in {.90909/{10/11},1/{1},1.11111/{10/9}}{
\draw[slate!32] (0,\y)--(2,\y);\node[left] at (0,\y){$\lab$};}
\draw[ink] (0,1.15)--(0,.87)--(2,.87);
\foreach \x in {0,0.5,1,1.5,2}{\draw[ink](\x,.87)--++(0,-.008)node[below]{\x};}
\draw[slate,thick,dashed](0,1)--(2,1);
\draw[sea,very thick,domain=0:2,samples=161]plot(\x,{(1-.1*cos(360*\x))/.99});
\node[sea,above] at (.5,1.112){Oscillating};
\node[slate,above] at (1,1){Static};
\node[rotate=90]at(-.18,1){$R/b$};\node at(1,.80){Phase $\psi/(2\pi)$};
\end{tikzpicture}""")
consequence('185 187',r"""At fixed \(M,Q\) the derivative of the radial force at \(b\) is \(-M/b^3\). Its linearization has a restoring sign. Finite amplitudes above compare constrained data with different \(s\). Stability under arbitrary perturbations remains open.""")

section('Why rigidity can change the sign')
school()
consequence('183 188 189',r"""A ripple that compresses along one direction also changes the shape of a little cube. A solid resists this change of shape. Uniform expansion stretches all three sides equally and costs no shear energy. This lets us change the ripple equation while retaining the same homogeneous motion.""")
graduate()
assume(r"""Describe material positions by three scalar labels \(X^A\) constant along material worldlines. The reference metric \(h_{AB}\) is that of the unit three-sphere in these coordinates. Define the positive strain matrix in a material orthonormal frame by
\[
 B^A{}_B=g^{\alpha\beta}\partial_\alpha X^A\partial_\beta X^C h_{CB},
 \quad n=n_0\sqrt{\det B},\quad \bar B=B/(\det B)^{1/3}.
\]
Here \(B^A{}_B\) denotes strain, distinct from the ladder \(B\). Choose \(n_0\) so the integral of \(n\) over the comoving ball is \(N\). Postulate the matter Lagrangian per proper four-volume
\[
 \mathcal L=-\rho(n)-\frac{\mathcal S(n)}4\operatorname{tr}[(\bar B-I)^2],
 \qquad \mathcal S=3W/4,\qquad W=n\rho_n.
\]
\(\mathcal S\) is a shear modulus. This is a local material law in a fixed sector, specified near its isotropic trajectory.""")
consequence('183 185 188',r"""On the comoving background \(B^A{}_B=a^{-2}\delta^A_B\), so \(\bar B=I\). The squared difference and its first variation vanish. The isotropic density, pressure and metric equations are unchanged. The second variation need not vanish.""")
level('Local plane disturbance')
tested('183 188',r"""Freeze the coefficients at an event in a rest frame. Perturb the material labels by \(\boldsymbol{\xi}=(\xi_1,\xi_2,\xi_3)\) with spatial dependence only along local coordinate \(z_1\). Write \(p_i=\partial_1\xi_i,\ w_i=\partial_t\xi_i\), with \(t\) local inertial time. Take the local labels proportional to \(z_i+\xi_i\). Through degree two in derivatives,
\[
 n/n_{\rm bg}=1+p_1-|w|^2/2,\qquad
 \operatorname{tr}[(\bar B-I)^2]=8p_1^2/3+2(p_2^2+p_3^2).
\]
The background density is \(n_{\rm bg}\). Rotation of the spatial axes allows an arbitrary propagation direction.""")

section('The sound speeds throughout a cycle')
school()
consequence('183 188 189',r"""A negative squared speed makes shorter waves grow more rapidly. The chosen rigidity lifts the longitudinal squared speed above zero throughout the cycle. The other two waves are transverse, like waves in a stretched string. All three speeds are below light speed.""")
graduate()
tested('183 188 189',r"""Let \(K=n^2\rho_{nn}=W\,dP/d\rho\) be the bulk modulus. The quadratic terms with two derivatives give
\[
 2\mathcal L_2=W|w|^2-(K+4\mathcal S/3)p_1^2-\mathcal S(p_2^2+p_3^2).
\]
If \(\mathcal S=0\), the negative bulk slope gives a negative longitudinal squared speed. With the specified shear, the kinetic coefficient is positive, \(W/D\ge4/15\). For local wave number \(k\) and frequency \(\omega\), each polarization obeys \(\omega^2=c_i^2 k^2\) at leading order, with
\[
 c_T^2=\mathcal S/W=3/4,\qquad c_L^2=1-\frac{2x}{3(3-2x)}.
\]""")
figure('elastic-waves','183 187 188 189',r"""\textbf{A direct comparison. Checks 183, 187, 188 and 189.} The shaded strip marks the whole orbit for \(e=1/10\). At \(x=9/8\) longitudinal stiffness reaches zero. A larger excursion reaching \(x=23/20\) fails the test.""",r"""
\begin{tikzpicture}[x=39cm,y=1.75cm,font=\small\sffamily]
\fill[mist] (.9,-1.15) rectangle (1.10,1);
\foreach \y in {-1,-0.5,0,0.5,1}{\draw[slate!25](.86,\y)--(1.16,\y);\node[left]at(.86,\y){\y};}
\draw[ink](.86,1)--(.86,-1.15)--(1.16,-1.15);\draw[ink](.86,0)--(1.16,0);
\foreach \x in {.9,1,1.1,1.15}{\draw[ink](\x,-1.15)--++(0,-.05)node[below]{\x};}
\draw[slate,dashed,thick](.86,.75)--(1.16,.75);
\draw[sea,very thick,domain=.86:1.15,samples=90]plot(\x,{1-2*\x/(3*(3-2*\x))});
\draw[rust,very thick,domain=.86:1.15,samples=90]plot(\x,{-2*\x/(3*(3-2*\x))});
\node[slate,above]at(1.04,.75){Transverse};
\node[sea,above]at(1.061,.27){Longitudinal};
\node[rust,below]at(.928,-.68){Fluid slope};
\fill[ink](1.125,0)circle(1.8pt);
\node[ink,above]at(1.131,.014){$9/8$};
\node[rotate=90]at(.830,0){Squared speed};
\node at(1.01,-1.68){Inverse radius $x=b/R$};
\end{tikzpicture}""")
consequence('183 187 188 189',r"""For \(9/10\le x\le11/10\) the decreasing \(c_L^2\) lies between \(1/12\) and \(1/2\). This removes the negative short-wave eigenvalue. The bulk modulus remains negative. Boundary modes, slow gravitational modes, periodic amplification and nonlinear stability are \textbf{NOT COMPUTED}.""")

section('A compactness bound independent of mass')
school()
consequence('182 187 190',r"""Doubling the particle count doubles the mass, the charge and both turning radii. The ratio of enclosed mass to radius stays bounded. The mechanism works because the star becomes larger with its mass. It does not allow arbitrarily much mass to fit in a fixed small sphere.""")
graduate()
tested('184 185 187 190',r"""For exterior \(r\), complete the square with \(y=b/r\),
\[
 C(r)=\frac{2M}{r}-\frac{Q^2}{r^2}
 =\lambda^{-2}[1-(1-y)^2]\le\lambda^{-2}.
\]
The largest possible value occurs at \(r=b\). In the interior \(z=\sin\chi/s\in[0,1]\) and
\[
 (\nabla r)^2=\cos^2\chi-\dot a^2\sin^2\chi=1-z^2 C(R)
 \ge 1-\lambda^{-2}>0 .
\]
Both expressions are unchanged by \((r,M,Q)\mapsto(Lr,LM,LQ)\) for \(L>0\) with the corresponding rescaling of \(a,R,\tau\). The occupation model realizes an unbounded discrete sequence \(M=G\mu N\).""")
figure('elastic-scale','184 187 190',r"""\textbf{A fixed margin. Checks 184, 187 and 190.} The plot uses \(\lambda=5/4\), \(e=1/10\) and \(s^2=396/625\). The peak is \(16/25\) and the gap to unity is \(9/25\). Only the part to the right of the instantaneous edge is exterior.""",r"""
\begin{tikzpicture}[x=3.55cm,y=4cm,font=\small\sffamily]
\fill[mist](1.42045,0)rectangle(1.73611,1);
\draw[ink](1.25,1.07)--(1.25,0)--(4.77,0);
\draw[rust,thick](1.25,1)--(4.77,1)node[left,below]{Marginal $C=1$};
\draw[slate,dashed](1.25,.64)--(4.77,.64);
\foreach \y in {0,0.32,0.64,1}{\node[left]at(1.25,\y){\y};}
\foreach \x in {1.5,2,2.5,3,3.5,4,4.5}{\draw[ink](\x,0)--++(0,-.023)node[below]{\x};}
\draw[sea,very thick,domain=1.42045:4.76,samples=100]plot(\x,{2/\x-25/(16*\x*\x)});
\fill[sea](1.5625,.64)circle(2pt);
\node[sea,above]at(2.25,.65){Peak $16/25$};
\node[slate] at(3.05,.23){Exterior compactness};
\draw[slate,->] (3.05,.30)--(3.05,.475);
\node[rotate=90]at(1.5625,.31){Edge motion};
\node[rotate=90]at(.90,.5){Compactness $C$};
\node at(3,-.22){Radius $r/M$};
\end{tikzpicture}""")
consequence('183 187 190',r"""At fixed phase, \(\lambda\) and \(e\), the density \(\rho\) scales as \(M^{-2}\). This is a low density mechanism for large objects. The assumptions do not impose a universal density threshold. At \(\lambda=1\) the strict compactness margin is lost.""")

section('From round spheres to arbitrary shapes')
school()
consequence('185 186 187 190 191',r"""All round spheres allow an outward light flash to spread. To check a bent surface too, label the outgoing wavefronts in order. A proposed closed trapped surface has an earliest label. At that contact its geometry would force the label to bend downward, contradicting a minimum.""")
graduate()
define(r"""A strictly future trapped surface \(S\) is a smooth compact spacelike two-surface without boundary with both future null expansions negative. On round spheres the expansion of a future null normal \(k\) is \(2k(r)/r\). Use the complete periodic solution, or its static limit.""")
consequence('185 186 187 190 191',r"""Outgoing radial rays increase \(r\). Indeed \(\cos\chi>|\dot a|\sin\chi\) by the interior radial norm. Outside \(f>0\). Define exterior retarded time \(U=T-r_*(r)\) by \(dr_*/dr=1/f\) and interior conformal time \(d\eta=d\tau/a\). Across the edge choose
\[
 U=L(\eta-\chi),\qquad
 L(\eta(\tau)-\chi_b)=T(\tau)-r_*(R(\tau)).
\]
The scale factor is bounded above and away from zero, so \(\eta\) covers the real line. The edge derivative \(dU/d\tau=1/(c_b+v)>0\) follows from the matching, since \(f=c_b^2-v^2>0\). Thus \(L\) exists at every required argument and \(L'=a/(c_b+v)>0\).""")
consequence('186 190 191',r"""On both sides \(\nu(U)=-1/(c_b+v)\) in the outward unit normal direction, and angular derivatives vanish. Thus \(U\) is continuously differentiable across the join. Off the center \(k=-\nabla U\) is future outgoing null with \(k(r)>0\). In fact \(U\) is twice differentiable across the join. Tangential differentiation of its matched gradient leaves only a possible Hessian jump \(\alpha\,\nu^\flat\otimes\nu^\flat\) with \(\nu^\flat=g(\nu,\cdot)\). Differentiating \((\nabla U)^2=0\) shows this jump annihilates \(\nabla U\). Since \(\nu(U)\ne0\), \(\alpha=0\).""")

section('The minimum cannot exist')
school()
consequence('190 191',r"""A minimum is like the bottom of a bowl. The sum of the two principal curvatures of the graph of the light label there must be nonnegative. Outward expansion and strict trapping would make that sum negative. Even the center cannot provide the missing minimum.""")
graduate()
define(r"""Let \(\mathcal H=\sum_{i=1}^2(\nabla_{e_i}e_i)^\perp\) in an orthonormal tangent frame of \(S\). The superscript denotes normal projection. For any future null normal \(\ell\) the expansion is \(-g(\mathcal H,\ell)\). Let \(\Delta_S\) be the intrinsic trace of the Hessian.""")
consequence('190 191',r"""Strict trapping makes \(\mathcal H\) past timelike in this convention. Compactness and continuity give a minimum of \(U|_S\). At a minimum away from the center \(k=-\nabla U\) is normal to \(S\). Tangent vectors in \(k^\perp\) differ from their angular projections only by multiples of \(k\), and the projections remain orthonormal. The Hessian annihilates \(k\) by the null identity. For a unit angular vector \(E\), spherical symmetry gives \(\nabla^2 U(E,E)=g(\nabla U,\nabla r)/r\) by differentiating the angular metric \(r^2d\Omega^2\). Thus
\[
 0\le\Delta_S U=\operatorname{tr}_S\nabla^2 U+g(\nabla U,\mathcal H)
 =-\frac{2k(r)}r+g(\nabla U,\mathcal H)<0.
\]
The last inner product is negative because its two arguments are past null and past timelike. The matching of second derivatives allows contact on the edge.""")
level('The cusp at the center')
consequence('187 190 191',r"""At the center use regular spatial normal coordinates \(y\) on the unit three-sphere, so \(\chi=|y|\) nearby. Along a spacelike surface curve with nonzero tangent through the center, \(|\eta'|<|y'|\), where primes now mean curve derivatives. The right derivative of \(\eta-\chi\) is \(\eta'-|y'|<0\). Since \(L'>0\), the label decreases. This excludes a central minimum as well. Hence the specified joined spacetime contains no smooth closed strictly future trapped surface, of any shape.""")

section('What would falsify the proposal?')
school()
consequence('182 183 187 189 190',r"""Remove the charge and the support disappears. Increase the oscillation too much and the longitudinal restoring force changes sign. These are two different failure tests. Good behavior on a chosen set of stars does not settle how a general quantum state gravitates.""")
graduate()
level('Three controls')
consequence('167 168 183 184 185 187 190',r"""\textbf{Neutral matter.} Setting \(Q=0\) in the background equations gives \(P=0,\ \dot R^2=2M/R-s^2\). During contraction the two future radial area rates at the edge have the signs of \(\dot R\pm\cos\chi_b\). Both are negative once \(R<2M\). The exact neutral Oppenheimer--Snyder collapse and the Schwarzschild future interior retain their trapped spheres. In the latter, in ingoing coordinates, write \(v_{\rm in}\) for advanced time. The null normals \(\partial_{v_{\rm in}}+(1-2M/r)\partial_r/2,-\partial_r\) give \(r\) times the expansions \((1-2M/r,-2)\).""")
consequence('183 187 188 189',r"""\textbf{Amplitude.} With this shear law the high frequency threshold is \(x=9/8\), or \(e=1/8\) at the small turn. At \(e=3/20\) the orbit reaches \(x=23/20\), where \(c_L^2<0\). A bound on compactness alone cannot secure material stability.""")
consequence('182',r"""\textbf{Locality.} At fixed \(R\) on the quadratic branch, \(\Phi(j+2)-2\Phi(j+1)+\Phi(j)=-u\) when all three levels are on the branch. For \(u(i+j)\le6/5\), treating two independent occupations \(i,j\) as one gives \(\Phi(i+j)-\Phi(i)-\Phi(j)=-uij\). This rules out an additive decomposition into these independent energies. The complete exterior energy cancels the difference on this branch. Neither test constructs a spacelike local operator algebra.""")
level('Unification remains open')
assume(r"""A covariant continuum limit of the modified ladder, spacelike commutation of interacting observables, derivation of the shear and charge from quantum dynamics, general quantum constraints, evolution on arbitrary spacetimes, and validity at every energy are \textbf{NOT COMPUTED}. An unbounded mass range refers to distinct large stars. It says nothing by itself about arbitrarily large local momenta.""")
assume(r"""The input geometries are the standard spherical vacuum and closed dust examples specified in the problem. The charged material and collective spectrum are proposals. No literature search was performed and no historical priority is claimed.""")
elastic_study=body[:]
body=[]
section('Provenance of the charged model')
school()
source('Research question and local derivation','Scope of the requested calculation',r"""The two tests concern growing small ripples and trapping at large masses. The calculation changes the material. It assumes a charged boundary and a solid interior. No web search was made. Historical priority and empirical realism were not assessed.""")
consequence('183 187 188 189 190 191',r"""In this family the extra rigidity restores short waves, and the growth of charge with mass keeps outgoing flashes expanding. Neither mechanism follows from the number of quanta alone.""")
graduate()
define(r"""Use signature \((-+++)\), light speed and reduced Planck constant one, \(G\) Newton's constant and zero cosmological constant. Take \(G_{\alpha\beta}=8\pi G T_{\alpha\beta}\). Radii \(r,R\) are areal, \(R\) at the edge. \(M\) and \(Q\) are mass length and charge length, \(M/G\) is the constant total mass \(m\). The compactness \(C=2M_{\rm enc}/r=1-(\nabla r)^2\) uses enclosed mass length \(M_{\rm enc}\).""")
level('Where the free choices enter')
assume(r"""Select \(N\) identical quanta of asymptotic energy \(\mu>0\), \(M=G\mu N,\ Q=\lambda M,\ \lambda>1,\ b=Q^2/M,\ x=b/R\). For integer \(j>0\) the collective ladder lowers \(|j\rangle\) to \(|j-1\rangle\) with weight \(\sqrt{\Phi(j)}\), annihilating the vacuum. Put \(u=\lambda^2G\mu/R\) and
\[
 \Phi(j)=j[1-uj/2+\max(0,uj-6/5)^3].
\]
Adopt the collective interior energy \(\mu\Phi(N)\). Put the charge on an ideal surface with no separate surface stress. The exterior is a radial Maxwell field and the interior has zero electric field.""")
tested('182 183 184',r"""On \(x\le6/5\), adding the exterior energy \(Q^2/(2GR)\) gives \(\mu N\). While three consecutive levels remain on the quadratic branch their second difference in units of \(\mu\) is \(-u\). Using \(V=4\pi R^3/3,\ D=M/(GV)\) gives \(\rho=D(1-x/2)\), \(P=-d(V\rho)/dV=-Dx/6\) at fixed \(N\). These are gravitational volume and density assignments.""")
assume(r"""The cubic extension, surface charge, material law and selection of the allowed amplitude are postulates. A local interacting quantum field algebra, a stable microscopic boundary and an all-energy unification are \textbf{NOT COMPUTED}.""")

section('Geometric derivation and tests')
school()
consequence('184 185 186 187 190 191',r"""The test checks the motion in both directions, including the stops. It compares pressures and geometry across the moving edge. A minimum argument then treats surfaces that could bend across that edge.""")
graduate()
define(r"""Inside use proper time \(\tau\), scale factor \(a\), \(r=a\sin\chi\), \(0\le\chi\le\chi_b<\pi/2,\ s=\sin\chi_b>0,\ R=as\). A dot is \(d/d\tau\). The unit sphere metric is \(d\Omega^2\). Outside use static time \(T\).""")
assume(r"""Take the interior metric \(-d\tau^2+a^2(d\chi^2+\sin^2\chi\,d\Omega^2)\) and the exterior \(-f\,dT^2+dr^2/f+r^2d\Omega^2\), \(f=1-2M/r+Q^2/r^2\), with \(F_{Tr}=Q/r^2\). Take a continuously differentiable join with smooth pieces and the complete oscillating or static extension.""")
tested('183 184 185 186',r"""The exterior mixed Einstein tensor is \(Q^2r^{-4}\operatorname{diag}(-1,-1,1,1)\). The interior time and spatial equations give
\[
 \dot R^2=2M/R-Q^2/R^2-s^2,\quad
 \ddot R=-M/R^2+Q^2/R^3.
\]
The three momentum constraints vanish by homogeneity. Both radial pressures equal \(-Q^2/(8\pi G R^4)\) and mixed normal fluxes vanish. The angular component of the second fundamental form in a unit direction is \(\cos\chi_b/R\) on each side and the four-acceleration of the edge vanishes on each side, even when \(\ddot R\ne0\).""")
consequence('185 187 190',r"""Choose \(0\le e\le1/10,\ s^2=(1-e^2)/\lambda^2\). With real phase \(\psi\), direct substitution of \(R=M(1-e\cos\psi)/s^2,\ \tau=M(\psi-e\sin\psi)/s^3\) gives \(1-e\le x\le1+e\). Outside \(C=\lambda^{-2}[1-(1-b/r)^2]\). Inside \(C=(\sin\chi/s)^2 C(R)\). The resulting bound \(C\le\lambda^{-2}<1\) is independent of mass.""")
consequence('186 187 190 191',r"""Continue retarded time \(U=T-\int dr/f\) inside as an increasing function of \(\int d\tau/a-\chi\) by matching on the edge. Tangent and normal derivatives are \(\pm1/(\cos\chi_b+\dot R)\). The null identity forces the remaining normal Hessian jump to vanish. A central minimum is excluded by the radial cusp along any spacelike tangent. Elsewhere at a minimum on a closed strictly future trapped surface, \(k=-\nabla U\) is future outgoing, \(k(r)>0\). Angular projection gives intrinsic Laplacian \(-2k(r)/r+g(\nabla U,\mathcal H)<0\), since \(\mathcal H\), the tangent trace of the normal vector \((\nabla_X Y)^\perp\) for tangent \(X,Y\), is past timelike. This contradicts a minimum. This step is analytic.""")

section('Material derivation and limitations')
school()
consequence('183 188 189',r"""The pressure alone has the wrong response. Adding a resistance to distortion changes the travel speeds of ripples. The tests concern the fastest local response and leave open the behavior of the whole boundary over many cycles.""")
graduate()
assume(r"""Let proper number density \(n\) follow the volume strain in a fixed sector. Use \(D=\mu J n,\ x=b(4\pi J n/(3N))^{1/3}\), with \(J=3(\chi_b-s\cos\chi_b)/(2s^3)\) the ratio of proper to areal volume. Let \(B\) be the matrix of spacetime inner products of the gradients of comoving labels in an orthonormal material frame, with \(B\) a positive scalar multiple of the identity on the isotropically strained background. Set \(n=n_0\sqrt{\det B}\) with fixed normalization \(n_0\). Take the Lagrangian per proper four-volume
\[
 -\rho(n)-\mathcal S\operatorname{tr}[(B/(\det B)^{1/3}-I)^2]/4,\qquad
 \mathcal S=3W/4,\quad W=\rho+P.
\]""")
tested('183 187 188 189',r"""For background \(B=h^2 I,\ h>0\), let \(p,w\) be the axis-one and time derivatives of a plane label perturbation in a local rest frame, each divided by \(h\). The second order principal terms are
\[
 \tfrac12[W|w|^2-(n^2\rho_{nn}+4\mathcal S/3)p_1^2-\mathcal S(p_2^2+p_3^2)] .
\]
On the orbit \(W/D\ge4/15\). The transverse squared speed is \(3/4\) and the longitudinal one \(1-2x/[3(3-2x)]\) lies in \([1/12,1/2]\). The bulk slope is negative. The longitudinal speed reaches zero at \(x=9/8\), with negative squared speed for \(9/8<x\le6/5\) on this branch.""")
level('Evidence boundaries')
consequence('182 183 187 189 190',r"""Three tests limit the interpretation. The quadratic change cancels in total energy. Holding \(\lambda\) and \(e\) fixed makes the size grow with the mass and density fall as \(M^{-2}\) at fixed phase. Increasing \(e\) to \(3/20\) reaches \(x=23/20\), with a negative longitudinal squared speed. The positive result is conditional on the chosen material and data.""")
assume(r"""Long-wave growth, parametric resonance, nonlinear stability, a derivation of elasticity from the quantum rule, general spacetime evolution and causal quantum gravity at arbitrary energy are \textbf{NOT COMPUTED}.""")

level('Review and publication status')
source('Independent reviews','Activity record',r"""Match the assignments and replies for /root/elastic\_terms, /root/elastic\_paper, /root/elastic\_record and /root/elastic\_master. Initial review corrected the scaling annotation for check 185 and led to explicit connection and acoustic determinant tests. All six runs were repeated. Review also distinguished four-acceleration from radius acceleration and the occupied energy from neighboring levels.""")
source('Publication preflight','Local Git diagnostic for refs/heads/main',r"""The session disabled network access. The preflight could not resolve github.com, and automatic approval review rejected a network-enabled retry. The Mac launcher checks remote contents and the exact GitHub result before recording success. Local checks alone cannot establish a push.""")

section('Reproducing the calculations')
school()
source('Local calculation record','Interpretation of the six arithmetic runs',r"""The six runs share one stream of integer operations. Matching counts can reveal differences between interpreters. An error in the shared question could survive all six. A separate symbolic calculation differentiates the metrics and the material action. The global argument uses the resulting identities.""")
graduate()
elastic_topics=['Collective energy and level differences','Pressure and enthalpy','Exterior curvature and radial field','Interior equations and constraints','Moving edge and field jump','Orbit, turns and static limit','Strain and shear variation','Acoustic eigenvalues and margins','Mass scaling and compactness','Null derivatives and screen trace']
table([('Check','Subject','Per run')]+[(str(i),elastic_topics[i-182],format(counts['rust'][i],',')) for i in range(182,192)],[computed([i]) for i in range(182,192)])
source('Local verification at '+elastic_commit,'Run totals and calculation identity',r"""Rust, C, C++, Python, Ruby and Wolfram Language each performed \textbf{"""+format(sum(counts['rust'][i] for i in range(182,192)),',')+r"""} new comparisons and \textbf{"""+format(sum(counts['rust'][i] for i in range(1,192)),',')+r"""} in total. Additional symbolic assertions are excluded. No numerical integration was needed. The local calculation commit uses fixed identity and time to bind the twelve calculation and output paths. It does not confirm publication.\par \texttt{"""+elastic_commit+r"""}""")
level('Commands on the configured Mac')
source('Reproduction procedure','Run in the project root',r"""The second command builds and executes all six programs. The next six reproduce Rust separately with Cargo in offline mode. The final command validates documents and evidence.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"','cd ../..','make check']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Reproduction of local verification')))
elastic_record=body[:]

# Neutral matter in comoving coordinates. Each displayed bound is kept with
# the hypotheses it needs. The quantum test is a separate reduced model.
body=[]
section('Can a neutral star rebound safely?')
school()
consequence('192 193 195 196 197 199 200 204 205',r"""\textbf{Yes, for a particular material.} A neutral ball can shrink, rebound and settle without enclosing a trapped surface anywhere in its future. On a trapped surface, both inward and outward light fronts start shrinking in area. The total mass stays fixed. The material pushes along the surfaces of its spherical layers. I choose how that stress responds to compression and motion. A proof must also show that faster and slower layers never overtake each other.""")
consequence('192 199 204',r"""In one example each moving layer loses \(1/\mathrm e\) of its initial radius, about 37 percent, before it turns. The mass has no upper limit in this family. A more massive member starts with a correspondingly larger radius.""")
graduate()
level('Precise scope')
assume(r"""Use classical Einstein gravity \(G_{\mu\nu}=8\pi G T_{\mu\nu}\) with zero cosmological constant, Newton constant \(G>0\), signature \((-+++)\), light speed and reduced Planck constant one. No charge, electric field or rotation is present. The matter consists of comoving spherical layers with a prescribed relaxed radius and a dissipative tangential pressure. This is a phenomenological assumption.""")
consequence('192 193 194 195 196 197 198 199 200 205',r"""\textbf{Theorem.} For the stress law and small initial data specified below, the future spherical solution exists for all central proper times. The equilibrium is nonlinearly asymptotically stable for radial perturbations at fixed material profile in a scaled \(C^1\) norm. The boundary joins to a Schwarzschild exterior. Fix the total mass \(m>0\) and set \(M=Gm\). With \(\xi\) the fixed fraction inside a marked layer and \(R\) its areal radius,
\[
 \boxed{\quad R_x/L\ge13/16,\qquad 2M\xi/R\le4/15\quad}
\]
inside, where \(x\) labels a layer and \(L\) is the relaxed surface radius. No smooth compact strictly future trapped two-surface without boundary exists in this future region. The surface itself need not be spherical.""")
consequence('192 196 201 202 203',r"""The damped quantum mode needs noise. For the proposed one-mode dynamics the stationary Gaussian position distribution extends beyond the small-data displacement bound. A neutral Schwarzschild black hole also supplies a direct obstruction to a universal claim that keeps all Einstein geometries.""")
assume(r"""A microscopic derivation, stability against nonspherical matter or metric perturbations, and a quantum-gravity unification valid at every energy are \textbf{NOT COMPUTED}.""")

section('What replaces the electric force?')
school()
consequence('192 193 195',r"""Give each material layer a preferred radius. When displaced it tends to return. Motion is damped. Sliding one layer past another would spoil the description, so the actual radii must remain in order throughout the motion.""")
graduate()
define(r"""Take \(0\le x\le1\), with relaxed radius \(Lx\), \(L>0\). A dot and prime denote partial derivatives with respect to central proper time \(t\) and \(x\) at fixed \(t\), respectively. Use
\[
 g=-N^2dt^2+A^2dx^2+R^2d\Omega^2,\qquad
 D=N^{-1}\partial_t,\quad E=A^{-1}\partial_x .
\]
\(d\Omega^2\) is the unit sphere metric, \(N(t,0)=1\), and \(4\pi R^2\) is the area. Define \(U=DR,\ \Gamma=ER>0,\ J=R'/L\), and \(2M\xi/R=1+U^2-\Gamma^2\). Use the continuous central limits of ratios.""")
assume(r"""Fix a smooth positive material profile \(a(x)\), even at the center, and set \(L=Gm/a(1)\). Use the fixed material label \(\xi=x^3a(x)/a(1)\). Thus \(\xi(0)=0,\ \xi(1)=1\) and \(M\xi=Lx^3a(x)\). Set
\[
 0<a\le1/8,\qquad |a'/(2a)|\le1/4,\qquad
 \omega=\sqrt a/L,\quad Z=R/(Lx),\quad V=U/(x\sqrt a).
\]
Here \(\omega^2=M\xi/(Lx)^3\). Assume zero radial pressure and zero comoving energy flux. For energy density \(\rho\) and equal tangential principal pressures \(p_\perp\) use the orthonormal components
\[
 T_{\hat\mu\hat\nu}=\operatorname{diag}(\rho,0,p_\perp,p_\perp),\quad
 F=Z^{-2}-(Z-1)-2V,\qquad
 \boxed{\ \frac{p_\perp}{\rho}=\frac{x^2aZF}{2\Gamma^2}\ }.
\]""")
consequence('193 194 195',r"""This law was designed by solving the radial force equation for the stress that gives a critically damped motion. It explicitly contains the support needed to oppose gravity. The term proportional to \(-2V\) damps the motion. The engineering of this response is the central limitation of the example.""")

section('Einstein equations without a slow-motion limit')
school()
consequence('193 194',r"""Gravity must see the correct energy density and pressure in every direction. A radial equation alone cannot check this. The following calculation keeps the clock rate and the changing radial distance between layers separate.""")
graduate()
define(r"""Let \(c=E\log N\) be the signed radial component of the comoving four-acceleration, \(d=D\log A\) the radial expansion rate, \(\kappa=8\pi G\) and \(H_{ij}\) the Hessian of \(R\) on the time and radial plane in the orthonormal frame \((D,E)\).""")
tested('193 194',r"""Direct evaluation of the metric connection and curvature gives
\[
 H_{00}=DU-c\Gamma,\qquad H_{01}=D\Gamma-cU,\qquad H_{11}=E\Gamma-dU,
 \qquad K=Dd+d^2-Ec-c^2 ,
\]
where \(K\) is half the scalar curvature of the radial time metric. The nontrivial orthonormal Einstein components are
\[
 \begin{aligned}
 G_{00}&=2M\xi/R^3-2H_{11}/R,& G_{01}&=-2H_{01}/R,\\
 G_{11}&=-2M\xi/R^3-2H_{00}/R,&
 G_{22}=G_{33}&=(H_{11}-H_{00})/R-K .
 \end{aligned}
\]
Apart from \(G_{10}=G_{01}\), the remaining off-diagonal entries vanish. The time component is the Hamiltonian constraint and the three time-space components give the momentum constraints in this frame.""")
consequence('193 194',r"""The radial pressure equation and the radial momentum equation become
\[
 DU=-M\xi/R^2+c\Gamma,\qquad D\Gamma=cU.
\]
They preserve the mass inside each marked layer. Differentiating \(2M\xi=R(1+U^2-\Gamma^2)\) gives \(D(M\xi)=0\). From \(D R'=U'+(N'/N)U\) and \(A=R'/\Gamma\) one gets \(d=U'/R'\). The lapse term is essential. Differentiating \(\Gamma^2=1+U^2-2M\xi/R\) in \(x\) now gives
\[
 H_{11}=M\xi/R^2-\frac{M\xi'}{RR'},\qquad
 \kappa\rho=\frac{2M\xi'}{R^2R'} .
\]
No division by \(U\) was used. These equations apply at a turning point.""")

section('The angular equation closes the system')
school()
consequence('193 194 195',r"""Pressure along each curved layer changes its radial motion. The pressure also changes how clocks at neighboring layers compare. Both effects must come from the same stress.""")
graduate()
tested('193 194',r"""From \(d=U'/R'\) and \(N'/N=cR'/\Gamma\),
\[
 Dd+d^2=\frac{(DU)'}{R'}+\frac{c}{\Gamma}(DU-Ud),\qquad
 \Gamma\Gamma'=UU'-M\xi'/R+M\xi R'/R^2.
\]
Substitute \(DU=-M\xi/R^2+c\Gamma\) in the first equation. The \(c'\) term cancels \(Ec\), and the \(c^2\) terms cancel. This leaves
\[
 K=\frac{2M\xi}{R^3}-\frac{M\xi'}{R^2R'}-\frac{cM\xi'}{\Gamma RR'},\qquad
 G_{22}=G_{33}=\frac{cM\xi'}{\Gamma RR'}.
\]
Consequently the angular equation \(\kappa p_\perp=G_{22}\) requires \(2p_\perp/\rho=cR/\Gamma\). The conservation equations agree,
\[
 c\rho=2\Gamma p_\perp/R,\qquad D\rho+d\rho+2U(\rho+p_\perp)/R=0 .
\]""")
level('The force and the clocks')
consequence('192 193 194 195',r"""The chosen pressure and the clock equation supply
\[
 c=\frac{xaF}{L\Gamma},\qquad
 \partial_x\log N=\frac{xaFJ}{\Gamma^2},\qquad
 DU=\frac{xa}{L}(1-Z-2V).
\]
In particular \(F=1\) at \(Z=1,V=0\), so the equilibrium is supported by nonzero tangential pressure away from the center. The radial pressure is zero right up to the free edge.""")
define(r"""Use dimensionless local proper phase \(s\) with \(Ds=\omega,\ s(0,x)=0\). A subscript \(s\) denotes differentiation on one material line. Write \(Z_{|x}\) for a derivative at fixed \(s\). A prime continues to mean a derivative at fixed \(t\).""")
tested('192 195',r"""The full nonlinear substitution reduces the motion on each layer to
\[
 Z_s=V,\qquad V_s=1-Z-2V,\qquad
 \Gamma^2=1+x^2a(V^2-2/Z).
\]
The clock and radial distance equations are still coupled.""")

section('Exact motion and an estimate for the tails')
school()
consequence('192 195 196',r"""The initial displacement and speed can vary with the layer. Each displacement fades according to its own clock. The next step is to prove that their spatial variations also fade on one shared time slice.""")
graduate()
define(r"""Prescribe smooth center-even functions \(p(x)=Z(0,x)-1\) and \(q(x)=V(0,x)\). Here \(p\) is an initial displacement. The pressure has the subscript \(\perp\). Use the norm
\[
 \delta=\max_{[0,1]}\max\{|p|,|q|,|p'|,|q'|\}\le1/32 .
\]
The norm here and below is the maximum over the two functions and their first spatial derivatives.""")
tested('192',r"""The unique solution in phase and the exact energy identity are
\[
 Z=1+[p+(p+q)s]e^{-s},\qquad
 V=[q-(p+q)s]e^{-s},\qquad
 \partial_s[(Z-1)^2+V^2]=-4V^2.
\]
For \(s\ge0\) write \(E_0(s)=(1+2s)e^{-s}\). The absolute values of \(Z-1,V,Z_{|x},V_{|x}\) are each bounded by \(\delta E_0(s)\).""")
consequence('192 196',r"""Two useful bounds are \(E_0(s)\le2\) and \(sE_0(s)\le2\). The first uses \(e^s\ge1+s\). For the second use the cubic lower bound for the exponential and the identity
\[
 2(1+s+s^2/2+s^3/6)-s(1+2s)
 =2+\frac{s}{12}\big[(2s-3)^2+3\big]\ge0.
\]
Thus \(15/16\le Z\le17/16\) and \(|V|\le1/16\). Since \(x^2a\le1/8\),
\[
 16/25<11/15\le\Gamma^2\le 1+1/2048<36/25,\qquad
 1/2<256/289-3/16\le F\le256/225+3/16<3/2 .
\]
These are uniform bounds in local phase. They do not yet exclude crossing.""")

section('Synchronizing the layers')
school()
consequence('192 195 196',r"""Two clocks can separate farther and farther in their readings. What matters for layer crossing is the clock difference multiplied by a speed that decays. A cancellation makes that product controllable.""")
graduate()
define(r"""Let \(B=\partial_xs|_t\) and \(k=a'/(2a)\). The scaled areal-radius derivative is \(J=Z+x Z_{|x}+xVB\). The variable \(B\) is a field of derivatives, evaluated below as a function of \(s,x\).""")
tested('192 195',r"""Differentiate \(s_t=\omega N\) across layers and divide by \(s_t\). The lapse and radial metric give
\[
 B_s=k+\frac{xaF}{\Gamma^2}(Z+x Z_{|x}+xVB),
 \qquad \frac{\Gamma_s}{\Gamma}=\frac{x^2aVF}{\Gamma^2}.
\]
The coefficient of \(B\) is exactly the logarithmic derivative of \(\Gamma\). With \(B(0,x)=0\), integration gives
\[
 \boxed{\ B(s,x)=\Gamma(s,x)\int_0^s
 \left[\frac{k}{\Gamma}+\frac{xaF(Z+xZ_{|x})}{\Gamma^3}\right]\!(u,x)\,du.\ }
\]""")
consequence('192 195 196',r"""Construct \(s(t,x)\) by solving the scalar initial value problem in space,
\[
 \partial_xs=B(s,x),\quad s(t,0)=\omega(0)t.
\]
Indeed, the integral is smooth on finite phase intervals. Since \(|Z+xZ_{|x}|\le9/8\),
\[
 |B|\le\frac{6/5}{4/5}\left(\frac14+
 \frac18\frac32\frac98\frac{25}{16}\right)s
 =\frac{3561}{4096}s<s\quad(s>0).
\]
At \(s=0\) both sides of the non-strict bound vanish. Integration of \(|\partial_x\log s|\le1\) for \(t>0\) yields
\[
 \mathrm e^{-1}\omega(0)t\le s(t,x)\le \mathrm e\,\omega(0)t.
\]
The solution extends to the whole interval. Differentiating in \(t\) gives \(\partial_xs_t=B_s s_t\). Hence \(s_t>0\). Taking \(N=s_t/\omega\) recovers the required lapse with \(N(t,0)=1\). This proves existence and uniqueness in the stated comoving gauge.""")

section('A nonlinear stability proof')
school()
consequence('192 195 196 197',r"""Even after allowing the clocks to drift, adjacent layers keep at least thirteen sixteenths of their relaxed separation in areal radius. The estimate works for arbitrary sufficiently small smooth radial changes of both position and velocity. No term in the Einstein equations was dropped.""")
graduate()
consequence('192 195 196',r"""For every central time \(t\ge0\),
\[
 |J-1|\le\delta(2+s)E_0(s)\le6\delta,\qquad
 \boxed{13/16\le J\le19/16}.
\]
In particular \(R'>0\), so no shell crossing occurs. Also \(0\le p_\perp/\rho\le1275/8192<1/6\). Since \(M\xi'=Lx^2(3a+xa')\) and \(|a'|\le a/2\), the density is positive. With zero radial pressure, the energy density dominates each absolute principal pressure.""")
consequence('192 195 196 197',r"""For a common \(t\), \(Z'=Z_{|x}+VB\) and \(V'=V_{|x}+(1-Z-2V)B\). In the same maximum norm as for the initial data,
\[
 \|(Z-1,V)(t)\|_{C^1}
 \le\delta\sup_{s\ge \omega(0)t/\mathrm e}(1+3s)(1+2s)e^{-s}
 \le 8\delta .
\]
The supremum tends to zero. This proves Lyapunov stability and attraction at fixed \(a,L\) for the nonlinear radial initial value problem. The time scale grows with \(L\).""")
figure('neutral-spacing','192 195 196 197',r"""\textbf{Guaranteed spacing. Checks 192, 195, 196 and 197.} The shaded envelope is \(1\pm(2+s)(1+2s)e^{-s}/32\) on each layer. The dashed line is the coarser uniform lower bound for the full star.""",r"""
\begin{tikzpicture}[x=1.53cm,y=8cm,font=\small\sffamily]
\fill[mist] plot[domain=0:8,samples=101](\x,{1+(2+\x)*(1+2*\x)*exp(-\x)/32})
 -- plot[domain=8:0,samples=101](\x,{1-(2+\x)*(1+2*\x)*exp(-\x)/32})--cycle;
\draw[ink](0,1.18)--(0,.76)--(8,.76);
\foreach \x in {0,2,4,6,8}{\draw[ink](\x,.76)--++(0,-.012)node[below]{\x};}
\foreach \y/\lab in {.8125/{13/16},1/{1},1.125/{9/8}}{\node[left]at(0,\y){$\lab$};}
\draw[slate,dotted](0,1)--(8,1);
\draw[rust,dashed](0,.8125)--(8,.8125);
\foreach \sgn in {1,-1}{\draw[sea,thick,domain=0:8,samples=101]plot(\x,{1+\sgn*(2+\x)*(1+2*\x)*exp(-\x)/32});}
\node[sea] at (5.9,1.11){Allowed spacing};
\node[rust,above]at(5.9,.8125){Uniform lower bound};
\node[rotate=90]at(-.87,.975){$J=R'/L$};
\node at(4,.64){Local phase $s$};
\end{tikzpicture}""")

section('What converges in spacetime?')
school()
consequence('193 195 196 197',r"""The estimate also controls density and physical distance. No layer is squeezed into zero volume. The center remains regular and time continues to advance everywhere. The equilibrium is a neutral ball held up by tangential pressure.""")
graduate()
tested('193 195 197',r"""Set \(C=2M\xi/R\), and denote equilibrium values by the subscript \(0\) on \(\Gamma_0,\rho_0,N_0\). Then
\[
 \Gamma_0=\sqrt{1-2x^2a},\qquad
 \rho=\frac{3a+xa'}{4\pi G L^2 Z^2J}=\frac{\rho_0}{Z^2J},\qquad
 \Gamma^2-\Gamma_0^2=x^2a[V^2+2(Z-1)/Z].
\]
The identities
\[
 Z^2J-1=(Z-1)(Z+1)J+J-1,\quad
 \frac{J}{\Gamma}-\frac1{\Gamma_0}
 =\frac{J-1}{\Gamma}+
 \frac{\Gamma_0^2-\Gamma^2}{\Gamma\Gamma_0(\Gamma+\Gamma_0)}
\]
show uniform convergence of \(\rho\) and \(A/L=J/\Gamma\) to their static values as the displacement and its spatial derivative decay.""")
consequence('193 194 195 196 197',r"""The bounded ratios keep \(0\le\partial_x\log N<1/2\), hence \(1\le N\le\exp(1/2)\). The lapse converges uniformly, since its logarithmic derivative converges uniformly to \(xa/(1-2x^2a)\) and its central normalization is fixed. The same substitutions give convergence of \(p_\perp\). In particular, the initial profile \(a(x)\) need not be constant.""")
level('Center and regularity')
consequence('193 195 196 197',r"""Smooth even data make \(B\) odd under reflection through the center, so the phase is even by uniqueness. Then \(R\) is odd, \(\Gamma=1+O(x^2)\), \(A(t,0)=R'(t,0)>0\) and \(p_\perp=O(x^2)\). The ratio \(M\xi/R^3=a/(L^2 Z^3)\) remains bounded. The directional stress thus extends regularly to the center. The estimates concern the named norm and observables, with no claim about every higher derivative.""")

section('A finite collapse beyond the small-data bound')
school()
consequence('192 195 204',r"""Give every layer an inward speed proportional to its relaxed radius. The layers reach their smallest size at the same reading of their own dimensionless clocks. They need not stop simultaneously according to the central clock.""")
graduate()
define(r"""Take \(a=1/8,\ p=0,\ q=-1\). This finite pulse lies outside the preceding small-data neighborhood. Write \(\mathrm e=\exp(1)\).""")
tested('192 204',r"""The exact solution gives \(Z=1-se^{-s},\ V=(s-1)e^{-s}\). The minimum \(Z=1-1/\mathrm e>5/8\) occurs at \(s=1\). Thus \(-1\le V\le\mathrm e^{-2}<1/7\), \(3/5\le\Gamma^2\le1\), and \(0<F<5\).""")
figure('neutral-pulse','192 195 199 204',r"""\textbf{An inward pulse. Checks 192, 195, 199 and 204.} Radius is measured in units of the relaxed radius. The lower curve gives the surface compactness \(1/(4Z)\) at its own phase. The minimum radius remains above the horizon radius.""",r"""
\begin{tikzpicture}[x=1.55cm,y=3.8cm,font=\small\sffamily]
\draw[ink](0,1.12)--(0,.05)--(8,.05);
\foreach \x in {0,1,2,4,6,8}{\draw[ink](\x,.05)--++(0,-.025)node[below]{\x};}
\foreach \y in {.25,.50,.75,1}{\draw[slate!25](0,\y)--(8,\y);\node[left]at(0,\y){\y};}
\draw[slate,dashed](1,.05)--(1,.63212);
\draw[sea,very thick,domain=0:8,samples=161]plot(\x,{1-\x*exp(-\x)});
\draw[rust,very thick,domain=0:8,samples=161]plot(\x,{.25/(1-\x*exp(-\x))});
\fill[sea](1,.63212)circle(2pt);
\node[sea,above]at(1.15,.685){Turn};
\node[sea]at(5.9,.85){Radius ratio $Z$};
\node[rust]at(5.9,.40){Surface compactness};
\node at(4,-.19){Local phase $s$};
\end{tikzpicture}""")
consequence('192 195 199 204',r"""Here \(k=Z_{|x}=0\). The clock integral gives \(0\le B\le(5/8)(5/3)^{3/2}s<3s/2\) for \(s>0\). Before the bounce, \(x|VB|\le3s(1-s)/2\le3/8\), hence \(J\ge1/4\). Afterwards \(VB\ge0\), so \(J\ge5/8\). The same spatial construction extends to all future times. The pulse satisfies
\[
 C\le2/5,\qquad 0\le p_\perp/\rho\le25/48 .
\]
Since \(sV\to0\), the spacing also returns to one.""")

section('The Schwarzschild exterior')
school()
consequence('193 194 198 199 204',r"""The outside is the ordinary vacuum field of a neutral sphere. There is no electric field and no extra material sheet at the edge. The exterior begins outside the radius where the Schwarzschild horizon would be. It does not include the vacuum black hole interior.""")
graduate()
define(r"""The total mass \(m=M/G\) and its length \(M=La(1)\) are constants. At the boundary \(R_b=R(t,1)\) use the proper time \(\tau\) of the edge. In the exterior \(r\ge R_b\) put \(f=1-2M/r\) and
\[
 g=-f\,dT^2+dr^2/f+r^2d\Omega^2.
\]""")
tested('193 198 199',r"""The exterior Ricci tensor is zero. At the boundary write \(U,\Gamma,c\) for the interior values there, so \(f=\Gamma^2-U^2\). With \(dR_b/d\tau=U\), the exterior unit tangent and outward unit normal in \((T,r)\) components are
\[
 u=(\Gamma/f,U),\qquad n=(U/f,\Gamma).
\]
They have squared norms \(-1,1\) and inner product zero. Using \(D\Gamma=cU,\ DU=c\Gamma-M/R_b^2\) gives \(\nabla_u u=c n\) in exterior coordinates. The same acceleration holds on the inside.""")
consequence('193 194 198 199 204',r"""The induced metric is \(-d\tau^2+R_b^2 d\Omega^2\). With the convention \(K_b(X,Y)=g(\nabla_X n,Y)\), the independent entries in an orthonormal frame of the boundary are \(-c,\Gamma/R_b,\Gamma/R_b\) on either side. These agree also at rest. The normal flux and radial pressure are zero. In normal coordinates the induced metric and its first normal derivative therefore match. This yields a continuously differentiable metric with smooth pieces and no surface stress term. A density jump is allowed.""")
level('No upper mass in this family')
consequence('195 196 197 199 204',r"""For \(Z\ge15/16\), interior compactness obeys \(C=2x^2a/Z\le4/15\). For the finite pulse the bound is \(2/5\). Outside, \(2M/r\) decreases with \(r\). Any \(M>0\) can be obtained with \(L=M/a(1)\). Comparing different stars by scaling \(L,t,R,M\) together preserves all dimensionless bounds. Density at fixed phase scales as \(L^{-2}\). This mechanism works even at low density for large objects.""")

section('Which mass is constant?')
school()
consequence('193 198 199 205',r"""\textbf{The total mass \(m\) stays constant.} Every sphere centered on the star in the vacuum exterior surrounds the entire star. A sphere halfway through the material surrounds only part of it. Follow a marked layer as it moves. In this model its share of the total never changes. Comparing different layers is a different experiment.""")
graduate()
level('Constant total mass and the density constraint')
tested('193 194 198 199 205',r"""Let \(M=Gm=La(1)\). In the vacuum exterior, \(f=1-2M/r\) gives
\[
 \frac r2(1-f)=M,\qquad \frac{d}{dr}\left[\frac r2(1-f)\right]
 =\frac{1-f-r\,df/dr}{2}=0 .
\]
At the surface \(R_b(t)\), the same identity gives \(R_b(1-f(R_b))/2=M\), even during motion. Inside, the Hamiltonian constraint and zero radial pressure give
\[
 4\pi G\rho R^2 R'=M\xi',\qquad D(M\xi)=0,\qquad
 \int_0^1 4\pi G\rho R^2 R'\,dx=M .
\]
The integral uses the areal radius differential. Dividing this integral by \(G\) gives the gravitational mass \(m\), which need not equal a proper-volume integral of rest energy.""")
consequence('193 197 203 205',r"""Setting \(\xi=1\) on every interior sphere would force \(\rho=0\) wherever \(R,R'>0\). Regularity at the center requires \(R(1+U^2-\Gamma^2)/2\to0\), whereas the proposed substitution would keep it equal to \(M>0\). An everywhere identical positive enclosed mass is incompatible with a smooth filled ball under these equations.""")
level('Oppenheimer--Snyder dust with the same fixed total')
define(r"""Compare a closed dust interior with metric \(-d\tau^2+b_{\rm d}^2(d\chi^2+\sin^2\chi\,d\Omega^2)\), edge \(0<\chi_b<\pi/2\), proper time \(\tau\), areal radius \(R=b_{\rm d}\sin\chi\) and initial scale \(b_0\) at rest. Here \(v_{\rm d}=db_{\rm d}/d\tau\).""")
consequence('193 205 206',r"""Dust has zero pressure and comoving flux. Each shell preserves \(R(1+U^2-\Gamma^2)/2\). Here \(U=v_{\rm d}\sin\chi\) and \(\Gamma=\cos\chi\), so comparison with rest gives \(b_{\rm d}(1+v_{\rm d}^2)=b_0\).""")
tested('206',r"""On the collapsing branch \(v_{\rm d}=-\sqrt{b_0/b_{\rm d}-1}\). Thus
\[
 \frac R2(1+v_{\rm d}^2\sin^2\chi-\cos^2\chi)
 =\frac{b_0}2\sin^3\chi
 = M\left(\frac{\sin\chi}{\sin\chi_b}\right)^3,\quad
 M=\frac{b_0}2\sin^3\chi_b .
\]
Neither the total nor any marked shell's share depends on the instantaneous scale. At \(\chi=\chi_b=\pi/6,\ b_{\rm d}=b_0/8\) one has \(R=M\). Along the future null normals \(\partial_\tau\pm b_{\rm d}^{-1}\partial_\chi\), the fractional area rates satisfy
\[
 R\theta_\pm=2(v_{\rm d}\sin\chi_b\pm\cos\chi_b)=-\sqrt7\pm\sqrt3<0 .
\]""")
consequence('192 195 199 204 205 206',r"""The dust sphere is trapped with constant mass. In the rebounding solution the tangential stress changes the motion while preserving the same total mass.""")

section('Trapped surfaces of any shape')
school()
consequence('195 198 199 200 204',r"""Every outgoing spherical light flash spreads, but a bent surface might cross many different layers. To test it, assign an increasing time label to the outgoing light fronts. A closed surface has an earliest label. If the surface were trapped, its label would have to bend downward there, which is impossible at a minimum.""")
graduate()
define(r"""A strictly future trapped surface is a compact smooth spacelike two-surface without boundary whose two future null expansions are everywhere negative. Work in the future development from the initial ball and a spacelike exterior continuation. Set \(u_{\rm ret}=T-r_*(r)\) outside, with \(dr_*/dr=1/f\).""")
consequence('193 195 196 198 199 200 204',r"""Outgoing rays expand since \(\Gamma>|U|\) and \((D+E)R=U+\Gamma>0\). The exterior also has \(f>0\). Inside follow \(dt/dx=A/N\) out to the boundary and assign the exterior label there. Every ray exits in finite central time because \(J,\Gamma^{-1}\) are bounded and \(N\ge1\). For the pulse use \(J=Z+xVB\) and bounded \(sV\). Smooth dependence on starting time has a positive derivative, the exponential of the integral of \(\partial_t(A/N)\) over the ray. At the edge
\[
 u(u_{\rm ret})=1/(\Gamma+U),\qquad n(u_{\rm ret})=-1/(\Gamma+U).
\]
The derivatives from inside agree by continuity along the edge and the outgoing null equation. Thus \(k_{\rm out}=-\nabla u_{\rm ret}\) is future outgoing null off the center. Tangential differentiation leaves only a possible Hessian jump proportional to \(n^\flat\otimes n^\flat\), with \(n^\flat=g(n,\cdot)\). The null equation forces this jump to annihilate \(\nabla u_{\rm ret}\). Its normal component is nonzero, so the jump vanishes.""")
consequence('198 199 200',r"""At an off-center minimum on a candidate surface \(S\), \(k_{\rm out}\) is normal. Let \(\mathcal H\) be the tangent trace of \((\nabla_XY)^\perp\). Strict trapping makes it past timelike because the expansion of a future null normal \(\ell\) is \(-g(\ell,\mathcal H)\). Tangent vectors differ from their angular projections by multiples of \(k_{\rm out}\), which the Hessian annihilates. Tracing the angular derivatives of \(r^2d\Omega^2\) with \(r=R\) inside gives
\[
 0\le\Delta_S u_{\rm ret}=-2k_{\rm out}(r)/r+g(\nabla u_{\rm ret},\mathcal H)<0.
\]
At the center, in a local inertial frame \((t_c,y)\), the label has leading change \(b_c(dt_c-|dy|)\) with \(b_c>0\), by outgoing transport and regularity. A spacelike tangent has \(|dt_c|<|dy|\). The label decreases along it. A minimum is impossible there too.""")

section('Testing a modified quantum evolution')
school()
consequence('192 201 202',r"""A classical ripple can die away entirely. A quantum oscillator has two observables that cannot both be squeezed to a point. Simply damping both operators would change their commutator. An open quantum evolution can reproduce the means, but it introduces fluctuations.""")
graduate()
assume(r"""Try a bosonic mode for one layer, with dimensionless quadratures \(Q,P\), \([Q,P]=iI\), and \(b=(Q+iP)/\sqrt2\). Identify only the means with \(Z-1\) and \(Z-1+V\), respectively. This canonical choice and its normalization are postulates. The time variable is the local phase \(s\).""")
tested('192 201',r"""For \(X=(Q,P)^{\mathsf T}\) the desired mean drift is
\[
 A_q=\begin{pmatrix}-1&1\\0&-1\end{pmatrix},\qquad
 S_s=e^{-s}\begin{pmatrix}1&s\\0&1\end{pmatrix},\qquad
 \Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
It satisfies \(S_s\Omega S_s^{\mathsf T}=e^{-2s}\Omega\). Therefore \(X\mapsto S_s X\) alone cannot be a unitary Heisenberg evolution of the canonical pair for \(s>0\). Unitary conjugation preserves the central commutator.""")
level('Keep the bosonic ladder and modify its dynamics')
assume(r"""Take a Gaussian open evolution with Hamiltonian \(P^2/2\) and loss operator \(\sqrt2\,b\). Its adjoint generator on an observable \(O\) is
\[
 \mathcal L^*(O)=i[P^2/2,O]+2b^\dagger O b-b^\dagger b O-O b^\dagger b .
\]
The reduced evolution allows an environment. No microscopic reservoir has been derived from the gravitational system.""")
tested('201 202',r"""For symmetrized centered covariance \(\Sigma_{ij}=\langle\{\Delta X_i,\Delta X_j\}\rangle/2\), where \(\Delta X_i=X_i-\langle X_i\rangle\),
\[
 \frac{d\langle X\rangle}{ds}=A_q\langle X\rangle,\qquad
 \frac{d\Sigma}{ds}=A_q\Sigma+\Sigma A_q^{\mathsf T}+I .
\]
The identity term is the diffusion. The adjoint evolution of a product generally differs from the product of the separately evolved operators.""")

section('The cost of damping a quantum mode')
school()
consequence('201 202',r"""The mean can return to equilibrium even while measurements remain spread out. The classical proof needs every layer to stay inside a narrow range. A good equation for the average cannot guarantee that.""")
graduate()
tested('201 202',r"""Solving the matrix equation gives
\[
 \Sigma_*=\frac14\begin{pmatrix}3&1\\1&2\end{pmatrix},\quad
 Y_s=\int_0^s S_u S_u^{\mathsf T}\,du=\Sigma_*-S_s\Sigma_* S_s^{\mathsf T},
 \qquad \Sigma(s)=S_s\Sigma(0)S_s^{\mathsf T}+Y_s .
\]
The stationary determinant is \(5/16>1/4\). The noise obeys the composition law \(Y_{s+t}=Y_s+S_sY_t S_s^{\mathsf T}\). The Gaussian positivity matrix satisfies
\[
 Y_s+\tfrac i2(\Omega-S_s\Omega S_s^{\mathsf T})
 =\int_0^s S_u(I+i\Omega)S_u^{\mathsf T}du\succeq0
\]
because \(I+i\Omega\) has eigenvalues zero and two.""")
figure('neutral-noise','201 202',r"""\textbf{Damping and noise. Checks 201 and 202.} The shrinking area factor is \(e^{-2s}\). The added position variance is \((Y_s)_{11}=3/4-e^{-2s}(3+2s+2s^2)/4\). The two dimensionless quantities have different meanings.""",r"""
\begin{tikzpicture}[x=3cm,y=3.6cm,font=\small\sffamily]
\draw[ink](0,1.08)--(0,0)--(4,0);
\foreach \x in {0,1,2,3,4}{\draw[ink](\x,0)--++(0,-.025)node[below]{\x};}
\foreach \y in {.25,.5,.75,1}{\draw[slate!20](0,\y)--(4,\y);\node[left]at(0,\y){\y};}
\draw[slate,dashed](0,.75)--(4,.75);
\draw[rust,very thick,domain=0:4,samples=101]plot(\x,{exp(-2*\x)});
\draw[sea,very thick,domain=0:4,samples=101]plot(\x,{.75-exp(-2*\x)*(3+2*\x+2*\x*\x)/4});
\node[sea,above]at(2.85,.77){Added variance};
\node[rust]at(1.62,.22){Area factor};
\node at(2,-.24){Local phase $s$};
\end{tikzpicture}""")
consequence('192 196 201 202',r"""For this normalization a stationary Gaussian has position variance \(3/4\). A variable supported on \([-1/16,1/16]\) has variance at most \(1/256\). Even the stationary second moment rules out that support. Rescaling a nondegenerate Gaussian changes its width but never gives compact support. A theorem for classical means therefore cannot establish a quantum prohibition of trapping.""")
assume(r"""A quantum metric, common constraint algebra and causal local field evolution on overlapping spacetime regions are \textbf{NOT COMPUTED}.""")

section('A neutral counterexample to universality')
school()
consequence('199 203',r"""Our material changes which part of the Schwarzschild geometry occurs. If the ordinary black hole interior is retained, a sphere there can still trap light. At the same fraction of the horizon radius, the curvature can be made arbitrarily small by increasing the mass.""")
graduate()
define(r"""Take the future Schwarzschild interior with mass length \(M>0\). In ingoing coordinates \((v,r)\) use
\[
 g=-f\,dv^2+2\,dv\,dr+r^2d\Omega^2,\qquad
 f=1-2M/r,\quad
 \ell=\partial_v+(f/2)\partial_r,\quad n_{\rm in}=-\partial_r.
\]
For a radial null normal \(w\), define \(\theta_w=2w(r)/r\), the fractional rate of change of the area.""")
tested('203',r"""The two normals are future null and \(g(\ell,n_{\rm in})=-1\). At \(r=M\),
\[
 (r\theta_\ell,r\theta_{n_{\rm in}})=(-1,-2),\qquad
 R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta}
 =\left.\frac{48M^2}{r^6}\right|_{r=M}=\frac{48}{M^4}.
\]
Both signs persist under changes of absolute size less than one in each scaled expansion with this choice of normalization.""")
consequence('199 200 203',r"""Consequently no theory can both retain these spheres with those small errors for arbitrarily large \(M\) and exclude every strictly trapped surface. This conditional contradiction does not forbid a theory that changes the permitted states or their evolution before the relevant spheres occur. The neutral construction avoids the region through its matter law. A rule activated only above a high local curvature scale would have to explain how the low-curvature initial evolution changes.""")
level('Limits of the construction')
consequence('192 195 196 197 199 200 201 202 203 204',r"""The exact classical result is future stability in the stated radial norm and exclusion of all shapes of closed strictly future trapped surfaces in that family. The one-mode quantum evolution reproduces a drift and fails the sharp support test. The classical proof applies to arbitrarily large neutral masses in the family.""")
assume(r"""General nonlinear stability, a covariant quantum source for the stress law, and unification at all energies remain \textbf{NOT COMPUTED}. No literature search was performed. No priority claim is made.""")
neutral_study=body[:]

body=[]
section('Provenance of the neutral construction')
school()
source('Question and derivation history','Neutral gravity and stability request',r"""The task was to remove electric support, test nonlinear stability and decide whether the result could apply at all energies. The following model is a proposed material law. No web or literature search was performed. A charge-free example and a universal theory have different proof requirements.""")
consequence('193 205 206',r"""The total mass stays fixed. Each marked layer encloses the same share as it moves. A falling ball of dust also keeps its total mass, yet both inward and outward light fronts can shrink.""")
consequence('192 193 194 195 196 197',r"""The material resists compression and damps motion. Each layer has its own clock. Controlling the change of clock readings from one layer to the next keeps each pair of distinct layers in order, with a lower bound on the fraction of their relaxed separation in areal radius.""")
graduate()
define(r"""Use light speed and reduced Planck constant one, signature \((-+++)\), zero cosmological constant, Newton constant \(G\) and \(\kappa=8\pi G\). Central proper time is \(t\). The metric is \(-N^2dt^2+A^2dx^2+R^2d\Omega^2\), with central lapse \(N(t,0)=1\), unit sphere metric \(d\Omega^2\), areal radius \(R\) and comoving label \(x\in[0,1]\). Set \(D=N^{-1}\partial_t,\ E=A^{-1}\partial_x,\ U=DR,\ \Gamma=ER>0\). A prime means \(\partial_x\) at fixed \(t\). Use smooth limits at the center for the quotients below.""")
assume(r"""Give the material relaxed radius \(Lx,\ L>0\), constant total mass \(m>0\), mass length \(M=Gm=La(1)\) and fixed fractional label \(\xi=x^3a(x)/a(1)\), with \(0<a\le1/8,\ |a'/(2a)|\le1/4\). Use smooth center-even profiles. With \(Z=R/(Lx)\), \(V=U/(x\sqrt a)\), density \(\rho\), tangential pressure \(p_\perp\), zero radial pressure and no flux, prescribe
\[
 F=Z^{-2}-(Z-1)-2V,\qquad
 p_\perp/\rho=x^2 a Z F/(2\Gamma^2).
\]
This formula is engineered to produce a damped radial response. The matter has no charge or electromagnetic field.""")
tested('193 194 195 205',r"""The orthonormal Einstein equations for stress \(\operatorname{diag}(\rho,0,p_\perp,p_\perp)\) give, with \(c=E\log N\),
\[
 \begin{aligned}
 \Gamma^2&=1+U^2-2M\xi/R,& \kappa\rho&=2M\xi'/(R^2R'),\\
 DU&=-M\xi/R^2+c\Gamma,& D\Gamma&=cU,\qquad cR=2\Gamma p_\perp/\rho.
 \end{aligned}
\]
The last pressure relation checks the angular equation separately. The normal and mixed components include the four constraints. No series approximation in velocity is used.""")

consequence('193 197 199 205',r"""The mass check keeps \(m\) fixed in time and space. In Schwarzschild vacuum \(r(1-f)/2=M\) at every \(r\), with \(f=1-2M/r\). Each moving layer keeps \(D(M\xi)=0\). Integrating \(4\pi G\rho R^2R'=M\xi'\) gives \(M\) from center to edge. Setting \(\xi=1\) everywhere forces zero density away from the center and contradicts the regular central limit for \(M>0\).""")
tested('206',r"""In Oppenheimer--Snyder dust take scale \(b_{\rm d}\), initial scale \(b_0\) at rest, polar coordinate \(\chi\) and edge \(\chi_b\). For proper time \(\tau\), \(db_{\rm d}/d\tau=-\sqrt{b_0/b_{\rm d}-1}\). A sphere at \(R=b_{\rm d}\sin\chi\) has enclosed mass length \(b_0\sin^3\chi/2\), fixed along the motion. At \(\chi=\chi_b=\pi/6,\ b_{\rm d}=b_0/8\), \(R=M=b_0/16\). The fractional area rates along \(\partial_\tau\pm b_{\rm d}^{-1}\partial_\chi\), multiplied by \(R\), equal \(-\sqrt7\pm\sqrt3<0\).""")

section('Clock and stability estimates')
school()
consequence('192 195 196 197 204',r"""After a small disturbance the areal-radius difference between two layers stays at least thirteen sixteenths of their relaxed difference. A separate example with a large inward kick keeps at least one quarter of that difference.""")
graduate()
define(r"""Use local phase \(Ds=\sqrt a/L,\ s(0,x)=0\), and \(p=Z(0,x)-1,\ q=V(0,x)\). Write \(B=\partial_xs|_t,\ J=R'/L,\ Z_{|x}=\partial_xZ|_s\). Set \(\delta=\max_x\max(|p|,|q|,|p'|,|q'|)\).""")
tested('192 195',r"""The exact solution of \(Z_s=V,\ V_s=1-Z-2V\) is \(Z=1+[p+(p+q)s]e^{-s}\), \(V=[q-(p+q)s]e^{-s}\). Using \(N'/N=xaFJ/\Gamma^2\) and \(J=Z+x Z_{|x}+xVB\) gives
\[
 \partial_s(B/\Gamma)=\frac{a'}{2a\Gamma}+
 \frac{xaF(Z+x Z_{|x})}{\Gamma^3},\qquad B(0,x)=0.
\]""")
consequence('192 195 196 197',r"""For \(\delta\le1/32\), \(H=(1+2s)e^{-s}\) bounds each of \(|Z-1|,|V|,|Z_{|x}|,|V_{|x}|\) after multiplication by \(\delta\). Both \(H,sH\le2\). Hence \(15/16\le Z\le17/16,\ 4/5<\Gamma<6/5,\ 1/2<F<3/2\). The integral gives \(|B|\le(3561/4096)s\). The spatial clock equation \(s'=B\) with \(s(t,0)=t\sqrt{a(0)}/L\) therefore extends to every \(x\), with \(s\ge s(t,0)/\mathrm e\). The time derivative is positive by the spatial variational equation.""")
consequence('192 195 196 197',r"""Now \(|J-1|\le6\delta\). The maximum of the scaled displacement \(Z-1\), velocity \(V\) and their first spatial derivatives in absolute value is bounded by \(\delta\sup_{s\ge s(t,0)/\mathrm e}(1+3s)H\le8\delta\), tending to zero. This is nonlinear asymptotic stability at fixed \(a,L\) under radial perturbations. The identity \(\kappa\rho=2(3a+xa')/(L^2Z^2J)\) also gives uniform density convergence.""")
consequence('192 195 204',r"""For \(a=1/8,\ p=0,\ q=-1\), \(Z=1-se^{-s}\ge1-1/\mathrm e>5/8\). Here \(3/5\le\Gamma^2\le1,\ 0<F<5,\ 0\le B\le3s/2\). For \(0\le s\le1\), \(x|VB|\le3s(1-s)/2\le3/8\). Later \(VB\ge0\). Thus \(J\ge1/4\) for this finite pulse.""")

section('Exterior, trapping and quantum test')
school()
consequence('198 199 200 201 202 203 204',r"""The neutral star stays outside the trapping threshold. The Schwarzschild black hole in the comparison still contains trapped spheres. A damped oscillator can reproduce the mean motion of one layer, but its quantum uncertainty prevents a sharp bound on that layer by this argument.""")
graduate()
consequence('193 194 198 199 204',r"""Join at \(x=1\) to the vacuum Schwarzschild metric \(-f\,dT^2+dr^2/f+r^2d\Omega^2\), \(M=La(1)\), \(f=1-2M/r\). At \(r=R(t,1)\) the tangent and normal have components \((\Gamma/f,U),(U/f,\Gamma)\) in \((T,r)\). Both sides have equal induced metric and extrinsic curvature entries \(-c,\Gamma/r,\Gamma/r\) in a unit frame with outward normal. No thin shell is needed. Inside \(2M\xi/R=2x^2a/Z\le4/15\) for small data and at most \(2/5\) for the pulse. Outside \(2M/r\) decreases. The bounds hold for every \(L>0\).""")
consequence('195 196 198 199 200 204',r"""Extend \(u_{\rm ret}=T-\int dr/f\) inside along outgoing rays \(dt/dx=A/N\). Bounded travel time and positive time derivative give a label everywhere. At the join tangent and outward normal derivatives are \(1/(\Gamma+U),-1/(\Gamma+U)\). The differentiated null equation removes the possible normal Hessian jump. At an off-center minimum on a smooth closed strictly future trapped surface, \(k_{\rm out}=-\nabla u_{\rm ret}\) is future outgoing with \(k_{\rm out}(r)>0\), where \(r=R\) inside. Projecting the tangent plane onto the angular plane gives intrinsic Laplacian \(-2k_{\rm out}(r)/r+g(\nabla u_{\rm ret},\mathcal H)<0\), since the tangent trace \(\mathcal H\) of the normal second derivative is past timelike. This contradicts minimality. At the center the radial cusp decreases along a spacelike tangent. The proof is analytic.""")
tested('203',r"""As a separate control, in the Schwarzschild future interior at \(r=M\), the two area expansions multiplied by \(r\) equal \((-1,-2)\) for the ingoing-coordinate null pair \((\partial_v+f\partial_r/2,-\partial_r)\) with advanced time \(v\). The squared Riemann tensor is \(48/M^4\). Retaining these signs is incompatible with universal exclusion.""")
assume(r"""For one layer use canonical \([Q,P]=iI\), means \(Z-1,Z-1+V\), Hamiltonian \(P^2/2\) and loss operator \(Q+iP\) in local phase.""")
tested('201 202',r"""The mean propagator is \(e^{-s}\left(\begin{smallmatrix}1&s\\0&1\end{smallmatrix}\right)\). Its determinant \(e^{-2s}\) would shrink the canonical commutator acting alone. Quantum diffusion \(I\) gives stationary symmetrized covariance \(\left(\begin{smallmatrix}3&1\\1&2\end{smallmatrix}\right)/4\). Its position variance exceeds \(1/256\), the maximum for support in \([-1/16,1/16]\).""")
assume(r"""Microscopic stress, general nonlinear stability and all-energy quantum gravity are \textbf{NOT COMPUTED}.""")

section('Calculation register and review')
school()
source('Local execution and comparison','Six-language run procedure',r"""The same integer instructions ran in six languages. Agreement tests implementation consistency. A separate symbolic calculation checks the geometry and the quantum mode. The estimates for every time and mass depend on analytic reasoning.""")
graduate()
neutral_topics=['Proper phase and tail bounds','Time and radial Einstein equations','Angular equation and conservation','Clock integrating factor','Uniform rational bounds','Density and metric convergence','Schwarzschild boundary matching','Compactness and mass scaling','Null Hessian and screen trace','Canonical drift and commutator','Diffusion and stationary covariance','Neutral black hole counterexample','Finite inward pulse','Constant total and shell fractions','Constant mass in collapsing dust']
table([('Check','Subject','Per run')]+[(str(i),neutral_topics[i-192],format(counts['rust'][i],',')) for i in range(192,207)],[computed([i]) for i in range(192,207)])
source('Local calculation at '+neutral_commit,'Twelve source and output paths with fixed identity and date',r"""Rust, C, C++, Python, Ruby and Wolfram Language each completed \textbf{"""+format(sum(counts['rust'][i] for i in range(192,207)),',')+r"""} new comparisons, bringing the full suite to \textbf{"""+format(sum(counts['rust'][i] for i in range(1,207)),',')+r"""} comparisons per language. The local calculation commit is\par \texttt{"""+neutral_commit+r"""}\par It identifies inputs and results independently of GitHub publication.""")
source('Separate symbolic checks','Checks 192--206',r"""The symbolic path computes Einstein components from the connection with arbitrary spherical metric functions. It contracts the Schwarzschild Riemann tensor directly. The ladder test uses an eight-state block of twelve-state matrices to avoid endpoint artifacts. The exact oscillator moment identities also follow from the canonical commutator. No numerical time integrator was used.""")
level('Corrections and scope')
source('Independent reviewers','Activity record for the neutral study',r"""Match assignments and replies for /root/neutral\_terms, /root/neutral\_paper, /root/neutral\_record and /root/neutral\_master. The source review corrected the cleared clock coefficient to \(3561/4096\), separated the finite-pulse counts and included the lapse cancellation explicitly. All six runs were repeated. Review separated displacement from velocity, aligned the ray notation, specified an off-center minimum and corrected the operator product statement. No literature search was made.""")

source('Notation revision','Total mass and enclosed fractions',r"""Review distinguished mass from mass length and restricted the exterior claim to centered spheres. The total is now \(m\), its length is \(M=Gm\), and an enclosed quantity carries the subscript \({\rm enc}\) or the explicit fraction \(\xi\). A symbolic test caught stale names during the revision. The corrected expressions passed the complete rerun.""")

section('Reproduction and publication')
school()
source('Local workflow','Inventory and verification stages',r"""The calculation identifier describes the inputs and recorded results. A local Git tree identifies the exact files prepared for publication. Only a separate successful comparison with GitHub can establish what reached the remote branch.""")
graduate()
level('Run the checks on the configured Mac')
source('Local reproduction','Commands from the project root',r"""The second command runs all six implementations using the installed Wolfram kernel. The next six commands separately reproduce the Rust run. The final commands validate and compile the editions and test local staging.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"','cd ../..','make check','make build',
                'scripts/Publish-and-Verify.command --preflight']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Local verification commands')))
level('Publication command')
source('Publisher behavior','Mac launcher and temporary validation tag',r"""On the networked Mac, run \texttt{scripts/Publish-and-Verify.command} from the project root to request publication. The launcher checks the base, runs the publisher for a recognized base, and compares the reported commit, remote contents and GitHub Actions result. A changed, unrecognized tip triggers a read-only comparison. The staging test alone makes no GitHub request.""")
source('Local incident record','Inventory check and network diagnosis',r"""The first inventory change named ten neutral files before generation. This interrupted the local launcher. I restored the prior complete set, tested its staging, and prepared the new edition separately. Using the selected Python interpreter in the clean staging clone removed a dependency on a writable global package cache. The session reported disabled network access and Git could not resolve github.com during the initial remote check. This record makes no claim of remote publication.""")
neutral_record=body[:]

# A prescribed material in a fixed foliation. The stress law and the
# restrictions on data are explicit before the stability claim.
body=[]
section('What survives a nonspherical disturbance?')
school()
consequence('207 208 209 210 211 214 215 216',r"""\textbf{A conditional stability theorem.} Keep the total mass fixed. Allow all six entries of the spatial geometry to change inside a neutral star, with bumps facing any direction. I prescribe stresses that make those changes die away. A modified rule for adding quanta supplies the initial changes and reproduces their evolution in the mean.""")
consequence('212 213 216',r"""The proof also tests tilted, bent surfaces. An auxiliary clock assigns a time to every event. At the earliest clock reading on a closed surface, the surface cannot bend the way a trapped surface must.""")
consequence('217 218 219',r"""A separate test fails. Preparing an equal mixture before computing gravity gives a different energy density from averaging the two separate answers. Increasing the number of quanta also cannot increase the energy without limit while keeping the same isolated total and leaving all other energies unchanged.""")
graduate()
level('Scope of the theorem')
assume(r"""Use four dimensions, signature \((-+++)\), \(c=\hbar=1\), Newton constant \(G>0\), \(\kappa=8\pi G\), zero cosmological constant and the Einstein equation \(G_{\mu\nu}=\kappa T_{\mu\nu}\). Choose any constant physical mass \(m>0\). Write \(M=Gm\) and \(L=8M\). There is no electric field. Fix the lapse, zero shift, static exterior and spatial stress law given below.""")
consequence('208 211 212 213 214 215 216',r"""For smooth, sufficiently small initial changes of the spatial metric and its time derivative supported in a fixed interior annulus, the constrained solution in this model exists for all future coordinate times. The perturbation may depend on all three spatial coordinates. In a scaled spatial \(C^2\) norm it converges to zero. With the prescribed stresses and constrained density and flux, all ten Einstein equations hold classically on each smooth side and distributionally across the join. It admits no smooth compact spacelike two-surface without boundary with both future expansions nonpositive.""")
assume(r"""An independently derived relativistic material, stability for arbitrary exterior radiation and matter, and quantum gravity at all energies are \textbf{NOT COMPUTED}. The result concerns one engineered class of equations.""")

section('One fixed mass and a regular background')
school()
consequence('211',r"""All spheres centered on the star outside its surface enclose the same total mass. Inside the star, density is constant at equilibrium. Sideways pressure supports the layers. Changing the mass selects a different star with a proportionally different radius.""")
graduate()
define(r"""Use the areal radius \(r\), so a round sphere has area \(4\pi r^2\). Let \(d\Omega^2\) denote the unit sphere metric. Define proper radius \(\ell\) from the center and static time \(t\) normalized at infinity. Write \(N\) for the lapse and \(h_0\) for the static spatial metric. Set
\[
 g_0=-N^2dt^2+h_0,\qquad h_0=d\ell^2+r^2d\Omega^2,\qquad
 \frac{dr}{d\ell}=\sqrt F .
\]
For \(0\le r\le L\) and \(r\ge L\), respectively, take
\[
 \begin{array}{lll}
 F=1-r^2/(4L^2), & N=(3/4)^{3/4}F^{-1/4} & \text{inside},\\
 F=1-2M/r, & N=\sqrt F & \text{outside}.
 \end{array}
\]""")
tested('211',r"""The exterior Einstein tensor vanishes. There \(r(1-F)/2=M=Gm\) independently of \(r,t\). In an orthonormal rest frame the interior Einstein tensor divided by \(\kappa\) is \(\mathrm{diag}(\rho_0,0,p_0,p_0)\), with
\[
 \kappa\rho_0=3/(4L^2),\qquad
 p_0/\rho_0=r^2/(16L^2F)\le1/12 .
\]
For example the density follows from \((1-F-r\,dF/dr)/r^2\), and the radial pressure from \((F-1)/r^2+2F(dN/dr)/(rN)=0\).""")
consequence('211',r"""Both sides give \(F=3/4\), \(N=\sqrt{3/4}\) and equal \(N_\ell=\sqrt F\,dN/dr\) at the edge. Thus \(g_0\) is continuously differentiable in proper radius with smooth pieces and no singular surface stress. At the center \(F=1+O(r^2)\) and \(N\) is even. Throughout, \(N_\ell\ge0\), \(r_\ell\ge\sqrt{3}/2\). Perturbations below vanish near the center and the join.""")

section('A bounded replacement for bosonic creation')
school()
consequence('207 210 218',r"""Record every excitation by adding one of two letters to the front of a word. The empty word is the vacuum. Longer words remain allowed indefinitely. Writing a letter always has the same strength. Two possible orders can produce different words.""")
graduate()
assume(r"""At each fixed material position and for each of six independent components use a copy of the Hilbert space with orthonormal basis \(|w\rangle\) indexed by all finite words on \(1,2\), including \(\varnothing\). This is unsymmetrized Fock space. The two species within one copy encode a pair of real observables. Use tensor products for different copies. This replaces the symmetric bosonic ladder.""")
define(r"""For letters \(i=1,2\) define left creation \(C_i|w\rangle=|iw\rangle\), annihilation \(C_i^*\) by removing a matching first letter and giving zero otherwise, and \(X_i=(C_i+C_i^*)/2\). Write \(I\) for the identity and \(\Pi_0=|\varnothing\rangle\langle\varnothing|\).""")
tested('207 210',r"""Acting on the basis gives
\[
 C_i^*C_j=\delta_{ij}I,\qquad
 \sum_i C_i C_i^*=I-\Pi_0,\qquad
 [C_i^*,C_j]=\delta_{ij}I-C_j C_i^* .
\]
Every \(C_i\) is an isometry. For real \(a=(a_1,a_2)\), the squared norm of \(\sum a_i C_i\) is \(|a|^2\). Taking the Hermitian part yields \(\|\sum a_i X_i\|\le|a|\). With \(\varepsilon=1/64\), each scaled reading \(\varepsilon X_i\) has spectrum in \([-\varepsilon,\varepsilon]\) on the full word space, uniformly for inputs of any length. The pair has no assumed joint classical distribution. Indeed \(4[X_1,X_2]|\varnothing\rangle=|12\rangle-|21\rangle\).""")
level('What commutes')
consequence('207 209',r"""On the union of finite tensor products, observables with disjoint sets of copy labels commute by the tensor product rule. This persists under norm limits. Independent local channels preserve the support labels. A fixed spatial position traces a timelike worldline since the lapse is positive and shift zero. Distinct spatial sites therefore suffice for spacelike commutativity of these site observables.""")
assume(r"""A covariant propagating field, exchange symmetry for observed particles, and spacelike commutation of quantized gravitational observables are \textbf{NOT COMPUTED}.""")

section('Damping without an unbounded position tail')
school()
consequence('207 208 209 210',r"""The first real reading plays the role of displacement. The second plays the role of velocity. Their averages follow a damped spring. Bounding the measuring operators themselves keeps each individual reading bounded too. This does not require a sharp value for both readings in one experiment.""")
graduate()
define(r"""In dimensionless time \(s=t/L\), set
\[
 A_{\rm d}=\begin{pmatrix}0&1\\-1&-2\end{pmatrix},\qquad
 S_s=e^{-s}\begin{pmatrix}1+s&s\\-s&1-s\end{pmatrix}.
\]
Use the Euclidean norm for pairs and its induced operator norm for matrices.""")
tested('208',r"""The initial matrix is \(I\), \(S'_s=A_{\rm d}S_s\) and \(S_s S_v=S_{s+v}\). For a solution \(y'=A_{\rm d}y\), \(d|y|^2/ds=-4y_2^2\). With \(B_s=e^s S_s\), the trace and determinant of \(B_s^{\mathsf T}B_s\) are \(2+4s^2,1\). Its larger eigenvalue gives the sharp contraction bound
\[
 \boxed{\ \|S_s\|=d(s)=e^{-s}(\sqrt{1+s^2}+s)\le1\ } .
\]
Indeed \(d'(s)/d(s)=-1+1/\sqrt{1+s^2}\le0\) for \(s\ge0\), and \(d(s)\to0\).""")
figure('tensor-decay','208 218',r"""\textbf{Two distinct bounds.} The upper curve is the largest possible ratio of final to initial pair norm. The lower curve is the survival probability of a specific one-letter input, \(e^{-2s}[(1+s)^2+s^2]\). Checks 208 and 218.""",r"""
\begin{tikzpicture}[x=1.60cm,y=3cm,font=\sffamily\small]
\foreach \y in {0,.25,.5,.75,1}{\draw[slate!22](0,\y)--(8,\y);\node[left] at(0,\y){\y};}
\foreach \x in {0,2,4,6,8}{\node[below] at(\x,0){\x};}
\draw[ink](0,1.03)--(0,0)--(8,0);
\draw[sea,very thick,domain=0:8,samples=120]plot(\x,{exp(-\x)*(sqrt(1+\x*\x)+\x)});
\draw[rust,very thick,domain=0:8,samples=120]plot(\x,{exp(-2*\x)*(1+2*\x+2*\x*\x)});
\node[sea,right] at (2.35,.65){Pair norm bound};
\node[rust,right] at (.08,.13){One-letter survival};
\node[below] at (4,-.14){Time \(s=t/L\)};
\end{tikzpicture}""")

section('A positive channel on the entire word space')
school()
consequence('207 208 209',r"""Damping two averages is easy to write down. A quantum rule must also preserve probabilities if a second, untouched system is entangled with the first. The construction below embeds a state in a larger space without changing its norm and then ignores the extra system.""")
graduate()
define(r"""At fixed \(s\ge0\), let \(T_i=\sum_j(S_s)_{ij} C_j\), \(T_w=T_{i_1}\cdots T_{i_k}\) for word \(w=i_1\ldots i_k\), and \(T_\varnothing=I\). Write \(C_w\) in the same order. Put \(\Delta=(I-\sum T_iT_i^*)^{1/2}\).""")
consequence('207 208 209',r"""On nonempty words split off the first letter. Then \(\sum T_i T_i^*\) acts by \(S_s^{\mathsf T}S_s\) on this letter and by identity on the suffix. It annihilates the vacuum. Thus the square root exists. Define
\[
 V_s \psi=\sum_w |w\rangle\otimes\Delta T_w^* \psi .
\]
The sum of the squared summand norms up to length \(k\) is
\[
 \langle \psi,(I-\sum_{|w|=k+1}T_wT_w^*)\psi\rangle .
\]
This follows by expanding \(\Delta^2\), which cancels successive lengths. The remainder is zero for \(\psi\) supported through length \(k\). Finite words span a dense subspace, so the isometry extends to the entire Hilbert space.""")
consequence('207 208 209',r"""Removing the first letter gives \((C_i^*\otimes I)V_s=V_s T_i^*\). The map on bounded observables
\[
 \Phi_s(B)=V_s^*(B\otimes I)V_s,\qquad
 \Phi_s(C_u C_w^*)=T_u T_w^*
\]
is unital and completely positive. Positivity at every matrix size follows by tensoring the isometry with a finite identity. It is normal by the displayed dilation. In particular \(\Phi_s(X_i)=\sum_j(S_s)_{ij}X_j\).""")
consequence('207 208 209',r"""Composition on the displayed monomials substitutes the product of the two real matrices, hence gives \(\Phi_{s+v}\). Their span contains the matrix units \(C_u\Pi_0 C_w^*\). Finite matrix compressions converge strongly with a uniform norm bound, so normality gives the same identity on all bounded observables. At zero the map is the identity. Independent finite products are consistent under adding identity factors.""")

section('How the quantum state supplies six modes')
school()
consequence('207 208 209 210 214',r"""A symmetric three by three matrix has three diagonal entries and three independent off-diagonal entries. Give each of these six directions its own copy of the two readings. Their initial averages may be chosen independently in a small disk. They may vary smoothly across the star.""")
graduate()
define(r"""Use the open annulus \(L/4<r<3L/4\). Fix a smooth \(h_0\)-orthonormal spatial frame there, for example by orthonormalizing a Cartesian frame. Use the induced time-independent Frobenius-orthonormal basis \(E_\alpha\), \(\alpha=1,\dots,6\), of symmetric endomorphisms. For a state \(\omega\), define
\[
 (Q_\alpha,P_\alpha)=\varepsilon\,\omega\big(\Phi_s(X_1),\Phi_s(X_2)\big)_\alpha,\qquad
 \varepsilon=1/64,\qquad Q=\sum_\alpha Q_\alpha E_\alpha,\quad
 P=\sum_\alpha P_\alpha E_\alpha .
\]
Here the expectation is taken component by component in the indicated site and copy. \(Q,P\) are classical symmetric endomorphisms. A field of states is required to have smooth initial means supported in a compact subset of the annulus. Extend the means by zero elsewhere.""")
tested('207 208 209 210',r"""Each pair solves \(Q_{\alpha,s}=P_\alpha,\ P_{\alpha,s}=-Q_\alpha-2P_\alpha\). To prepare a pair of means \(\varepsilon y\), \(|y|\le1/2\), put
\[
 u=\frac{2y}{1+\sqrt{1-4|y|^2}},\qquad
 |\zeta\rangle=\frac{|\varnothing\rangle+u_1|1\rangle+u_2|2\rangle}{\sqrt{1+|u|^2}}.
\]
Direct evaluation gives \(\langle X_i\rangle=u_i/(1+|u|^2)=y_i\). Independent product states exist by specifying compatible states on all finite sets of copies. This prepares every sufficiently small smooth pair of tensor fields.""")
consequence('207 208 209 210 216',r"""Arbitrarily high occupation adds no tail to the spectrum of these readings. The norm estimate controls the mean at each position, but imposes no bound on spatial derivatives for an arbitrary preparation. The stability theorem below requires small derivatives as well.""")
assume(r"""The site labels and time follow the chosen foliation. This local open evolution has no wave propagation between sites. No continuum quantum stress tensor has been inferred from the site algebra.""")

section('A nonlinear metric with an invertible response')
school()
consequence('208 210 214',r"""A small change in a reading can stretch the geometry in one direction and compress it in another. Including a square keeps all spatial lengths positive. We must still be able to recover the readings from the geometry near equilibrium.""")
graduate()
assume(r"""Prescribe the mean spatial metric and its time derivative by the following local response, with a dot denoting \(\partial_t\) and \(h_0 B\) the bilinear form \(h_0(\cdot,B\cdot)\).
\[
 g=-N^2dt^2+h,\quad H=h_0^{-1}h=I+Q+Q^2,\qquad
 L\dot h=h_0\mathcal D_Q(P),\qquad
 \mathcal D_Q(Y)=Y+QY+YQ .
\]
The basis, lapse and reference metric are prescribed structures. The physical metric is a classical function of means.""")
tested('214',r"""Completing the square gives \(H=3I/4+(Q+I/2)^2\). In an \(h_0\)-orthonormal eigenbasis with eigenvalues \(q_i\) of \(Q\), \(\mathcal D_Q\) multiplies entry \(ij\) by \(1+q_i+q_j\). If \(\|Q\|_{\rm op}\le1/4\) all these factors are at least \(1/2\). The branch through equilibrium is
\[
 Q=\tfrac12(\sqrt{4H-3I}-I),\qquad
 P=\mathcal D_Q^{-1}(Lh_0^{-1}\dot h).
\]
The square root is the positive matrix root. The convergent binomial series near identity makes this inversion smooth even at repeated eigenvalues.""")
tested('208 214',r"""The quantum means satisfy \(Q_s=P,\ P_s=-Q-2P\). Differentiating the response gives a target acceleration expressed only in \(h,\dot h\) and the fixed background,
\[
 \mathcal A=\frac{h_0}{L^2}\left[\mathcal D_Q(-Q-2P)+2P^2\right].
\]
The order of matrix factors matters. The two terms from differentiating \(QP+PQ\) that contain \(P^2\) add. Conversely \(\ddot h=\mathcal A\) gives the same two first-order equations by invertibility.""")
consequence('210 214 216',r"""Every sufficiently small smooth pair \(h-h_0,\dot h\) with the stated support gives a small \(Q,P\) by this inverse. All six independent components are allowed. The velocity and displacement data can be prepared simultaneously as means.""")

section('Einstein evolution and the four constraints')
school()
consequence('214 215',r"""Six equations determine the six accelerations. Four more give the density and three components of momentum. I choose a stress response that cancels part of the Einstein evolution. This is a strong assumption about matter and is the reason the remaining equations can be solved exactly.""")
graduate()
define(r"""Use the sign of curvature for which \(R_{\mu\nu}=\partial_\lambda\Gamma^\lambda_{\mu\nu}-\partial_\nu\Gamma^\lambda_{\mu\lambda}+\cdots\). Let \(\mathcal B_{ij}\) be the spatial Einstein tensor evaluated from the metric and its derivatives at the event with \(\partial_t^2 h\) set to zero. Keep all other derivatives unchanged. Write \(\mathcal R_h X=X-h\,\mathrm{tr}_h X\), where \(\mathrm{tr}_h X=h^{ij}X_{ij}\).""")
tested('215',r"""Vary only \(\partial_t^2 h\) by \(X\). In spatially orthonormal coordinates the second-derivative part of Ricci gives
\[
 \delta R_{00}=-\mathrm{tr}_h X/2,\quad \delta R_{0i}=0,\quad
 \delta R_{ij}=X_{ij}/(2N^2),\quad \delta R=\mathrm{tr}_h X/N^2 .
\]
Here the subscript \(0\) denotes time coordinate \(t\). Thus \(\delta G_{0\mu}=0\), and exactly
\[
 G_{ij}=\mathcal B_{ij}+\mathcal R_h(\ddot h)_{ij}/(2N^2),\qquad
 \mathcal R_h^{-1}Y=Y-\tfrac12 h\,\mathrm{tr}_h Y .
\]""")
assume(r"""\textbf{Spatial stress law.} Before evolution prescribe
\[
 \kappa T_{ij}=\mathcal B_{ij}+\mathcal R_h(\mathcal A)_{ij}/(2N^2).
\]
This law contains spatial curvature, the reference structure and the target acceleration function. It has no unknown second time derivative.""")
consequence('211 214 215',r"""Subtract the equations. Trace reversal forces \(\ddot h=\mathcal A\). For the unit normal \(n=N^{-1}\partial_t\), set \(\kappa\rho=G(n,n)\) and \(\kappa j_i=-G(n,\partial_i)\) on each slice. These are the four constraints, independent of accelerations. Together with the stresses they define the complete source. Conservation follows from \(\nabla^\mu G_{\mu\nu}=0\) and the unaltered join. Density and flux are reconstructed, with no independent matter initial data. The constraints hold by construction at all times.""")

section('Nonlinear stability in three spatial dimensions')
school()
consequence('208 211 214 215 216',r"""One bump can face north, another east, and each can change its shape. A single decay estimate controls them all, including their spatial slopes and curvatures. It works because the selected stress response removes propagation from the equation for these disturbances.""")
graduate()
define(r"""For a tensor pair \(Y=(Q,P)\), let \(\nabla^h_0\) be the spatial connection of \(h_0\) and use its pointwise Euclidean tensor norms. Put
\[
 \|Y\|_{2,L}=\max_{0\le j\le2}\sup_{\rm space} L^j |(\nabla^h_0)^jY|,\qquad
 \delta=\|Y(0)\|_{2,L} .
\]
Take \(\delta<1/128\) and reduce it further as needed for the strict geometric bounds below. The data are smooth and supported inside the stated annulus.""")
consequence('208 210 214 215 216',r"""The solution is \(Y(t)=S_{t/L}Y(0)\). The matrix acts on the pair index only. It commutes with spatial covariant differentiation. Therefore
\[
 \boxed{\ \|Y(t)\|_{2,L}\le d(t/L)\delta\le\delta,\qquad d(t/L)\longrightarrow0.\ }
\]
The inverse chart never fails, and the support does not expand. The explicit solution exists and is unique in the chosen gauge and branch. These conclusions hold for all central directions and all future times.""")
consequence('208 214 216',r"""For the spatial metric write \(H-I=Q+Q^2\). Its order zero, scaled first and scaled second derivative bounds are \(u+u^2,\ u+2u^2,\ u+4u^2\), respectively, where \(u=d(t/L)\delta\). This follows from the product rule and submultiplicativity. The same rule applied to \(\mathcal D_Q(P)\) gives a bound \(u+8u^2\) through order two. The smooth inverse near equilibrium bounds initial \(\delta\) by a constant times the initial scaled metric and velocity norm. These estimates establish nonlinear Lyapunov stability and attraction in that norm.""")
consequence('211 214 215 216',r"""Spatial derivatives through order two and the required time and mixed derivatives converge uniformly. Consequently the curvature and constrained stress converge uniformly on the annulus. The exterior stays exactly Schwarzschild with the same mass \(m\). For each larger mass the time scale \(L\) increases, with unchanged dimensionless estimates.""")

section('A material energy test')
school()
consequence('211 214 215 216',r"""A deliberately chosen stress might require a negative energy density. Here the background has more energy density than pressure by a definite amount. Small changes preserve a gap even when the measuring observer moves.""")
graduate()
define(r"""Use the positive background metric \(b=N^2dt^2+h_0\) to measure errors, and write \(T_0\) for the static stress. The dominant energy test is \(T(v,w)\ge0\) for all future causal vectors \(v,w\). On the annulus normalize nonzero vectors to unit positive time component in the static orthonormal frame.""")
consequence('211 214 215 216',r"""Since \(H\ge3I/4\), the spatial parts of normalized causal vectors have norm at most \(2/\sqrt3<2\). The background tangential pressure is at most \(\rho_0/12\). For any such pair,
\[
 T_0(v,w)\ge\rho_0(1-4/12)=2\rho_0/3,\qquad
 |(T-T_0)(v,w)|\le5\|T-T_0\|_b .
\]
The second estimate uses the product of the two \(b\)-lengths, each at most \(\sqrt5\). Thus \(\|T-T_0\|_b\le\rho_0/12\) suffices for \(T(v,w)\ge\rho_0/4\).""")
consequence('208 211 214 215 216',r"""The stress is a smooth expression in the metric, inverse and derivatives through order two. In scaled coordinates the closed annulus is compact and \(\kappa L^2\rho_0=3/4\). The uniform estimates, including \(\mathcal A\), imply that the stated stress error holds for all \(t\) for some sufficiently small positive \(\delta\), independent of \(m\). Outside the support the original energy condition applies. At the edge take each one-sided limit. There is no distributional surface source.""")
level('What has been assumed')
assume(r"""The energy test supplies no microscopic justification for the stress. Sound propagation, an independent constitutive law for density and flux, and stability under changes to the stress response are \textbf{NOT COMPUTED}. The exact reduction relies on the prescribed spatial derivative terms.""")

section('A clock that excludes trapped surfaces')
school()
consequence('211 212 213',r"""Give every event a clock reading that decreases with distance at fixed time. Any closed surface has a lowest reading. Two independent directions in its tangent plane cannot both point radially. The angular direction forces the clock to bend down, contradicting a minimum on a trapped surface.""")
graduate()
define(r"""Put \(\sigma=1/2\), and away from the center define
\[
 \tau=t-\sigma\int_0^\ell \frac{du}{N(u)},\quad
 D=\ker d\tau,\quad \gamma_0=g_0|_D,\qquad W=\frac{\sigma r_\ell}{Nr}>0 .
\]
Let \(B_0=\nabla^2_{g_0}\tau|_D\).""")
tested('211 212',r"""The background gradient is past timelike, with squared norm \(-(1-\sigma^2)/N^2\). In \((t,\ell)\) the Hessian block is
\[
 \begin{pmatrix}
 \sigma N_\ell&-N_\ell/N\\
 -N_\ell/N&\sigma N_\ell/N^2
 \end{pmatrix}.
\]
The radial vector \(\partial_\ell+(\sigma/N)\partial_t\) has squared length \(1-\sigma^2\). The angular entries follow by differentiating \(r^2d\Omega^2\). The three eigenvalues in the \(\gamma_0\) metric are
\[
 -\sigma N_\ell/N^2,\quad -W,\quad -W.
\]
The first is nonpositive. The trace on every \(\gamma_0\)-orthonormal two-plane is at most \(-W\) since the squared angular projection lengths of an orthonormal pair sum to \(1+z^2\ge1\), where \(z\) is the absolute radial component of the unit plane normal.""")
figure('tensor-slice','211 212 213',r"""\textbf{Worst plane.} For a unit plane normal with absolute radial component \(z\), the angular contribution to minus the trace in units of \(W\) is \(1+z^2\). The radial contribution is nonnegative. Checks 211--213.""",r"""
\begin{tikzpicture}[x=10cm,y=2.1cm,font=\sffamily\small]
\foreach \y in {1,1.5,2}{\draw[slate!25](0,\y)--(1,\y);\node[left] at (0,\y){\y};}
\draw[ink](0,2.1)--(0,.85)--(1,.85);
\foreach \x in {0,.25,.5,.75,1}{\node[below] at (\x,.85){\x};}
\draw[sea,very thick,domain=0:1,samples=50]plot(\x,{1+\x*\x});
\node[sea] at (.29,1.68){Angular contribution};
\node at (.5,.38){Absolute radial component \(z\)};
\end{tikzpicture}""")

section('A bound for arbitrary perturbation shapes')
school()
consequence('212 213 216',r"""The clock test still works if the metric and its first derivatives change a little. No symmetry of the test surface or the perturbed geometry is needed. This step tests the entire future geometry, so it must be combined with control of the evolution.""")
graduate()
define(r"""Let \(\gamma=g|_D\) and \(B=\nabla_g^2\tau|_D\). Require the gradient to stay past timelike, and the bilinear operator bounds
\[
 \|\gamma-\gamma_0\|_{\gamma_0}\le1/4,\qquad
 \|B-B_0\|_{\gamma_0}\le W/4 .
\]""")
consequence('212 213',r"""On any two-plane in \(D\), diagonalize the restricted \(\gamma\) in a \(\gamma_0\)-orthonormal basis. The two eigenvalues lie between \(3/4\) and \(5/4\). Both background diagonal Hessian entries are nonpositive. Dividing by these eigenvalues gives
\[
 \mathrm{tr}_{\gamma,\rm plane} B
 \le -W/(5/4)+2(W/4)/(3/4)=-2W/15 .
\]""")
level('Sufficient conditions in the annulus')
consequence('211 212 213 214 216',r"""Write \(e=g-g_0\) and \(\nabla^0\) for the spacetime connection of \(g_0\). Suppose \(\|e\|_b\le1/16,\ L\|\nabla^0 e\|_b\le1/64\) in operator norms. On \(D\), \(b\le(5/3)\gamma_0\), giving metric error at most \(5/48\). The positive restriction ensures the normal stays timelike, oriented by \(\partial_t\tau=1\). The inverse metric norm is at most \(16/15\). The connection difference formula has three terms of magnitude at most \(\|\nabla^0 e\|_b\), each multiplied by half the inverse. Since \(|d\tau|_b=\sqrt5/(2N)\),
\[
 \|B-B_0\|_{\gamma_0}
 \le\frac{\sqrt5}{2N}\frac32\frac{16}{15}\frac53\frac1{64L}
 =\frac{\sqrt5}{48NL}
 \le \frac{\sqrt5}{12}W<W/4 .
\]
Here \(r\le L\) and \(r_\ell\ge1/2\). Smooth background coefficients on the scaled annulus and the uniform metric bounds ensure both hypotheses for sufficiently small initial data. Elsewhere the errors vanish.""")

section('The minimum argument, including the center')
school()
consequence('211 212 213',r"""A smooth surface can pass through the center of the star or cross into the empty exterior. Neither case provides a place to hide the earliest clock reading. This closes the argument for surfaces of any shape.""")
graduate()
define(r"""For a smooth compact spacelike two-surface \(\mathcal S\) without boundary let \(\mathcal H\) be the trace of the normal projection of \(\nabla_XY\) for tangent fields \(X,Y\). A future null normal \(k\) has expansion \(\theta_k=-g(k,\mathcal H)\). A weakly future trapped surface has both future expansions nonpositive everywhere, including the case that both vanish.""")
consequence('212 213',r"""If both signs are nonpositive then \(\mathcal H\) is past causal or zero. At an off-center minimum of \(\tau|_{\mathcal S}\), the tangent plane lies in \(D\). Take the intrinsic Laplacian with the positive trace of second derivatives convention. The Gauss formula gives
\[
 0\le\Delta_{\mathcal S}\tau
 =\mathrm{tr}_{T\mathcal S}\nabla^2_g\tau+
 g(\nabla_g\tau,\mathcal H)\le-2W/15<0 ,
\]
a contradiction. At the join, \(N\) is continuously differentiable in \(\ell\), so \(\tau\) is twice continuously differentiable. The connection is continuous and the calculation remains valid.""")
consequence('211 212 213',r"""At the center take a smooth surface curve with a nonzero tangent. In regular Cartesian coordinates its spatial velocity has norm \(v>0\) because the tangent is spacelike. The two one-sided changes per unit positive curve parameter, using the two orientations, are
\[
 \pm t'-\sigma v/N(0).
\]
Their minimum is negative. Thus the center cannot minimize the clock either. Compactness and continuity require a minimum somewhere. No such surface exists.""")
consequence('211 212 213 216',r"""This argument allows any metric satisfying the stated inequalities throughout the future, with the regular center and matching conditions above. The evolution proof supplies such a metric only in the specified model. No conclusion about a surface with positive second expansion follows from this test.""")

section('A direct test with mixed states')
school()
consequence('210 214 217 219',r"""Take a fair coin and use it to choose either sign of a disturbance. Ordinary quantum expectations average the two results. Computing a square after averaging the signs instead gives zero. The discrepancy occurs both in the chosen geometry and in the gravitational constraint.""")
graduate()
define(r"""For two preparations \(\omega_\pm\) write \(\bar\omega=(\omega_++\omega_-)/2\). An affine readout returns the arithmetic mean on this mixture. Expectation of any state-independent observable is affine by linearity. Work in the same coordinates and foliation for both preparations.""")
tested('210 214 217',r"""Take one diagonal component, with \(P=0\) and \(Q\) equal to \(\pm a\) in that component on a smooth plateau, \(0<a\le1/128\). Multiply by a smooth cutoff elsewhere. The response \(f(q)=1+q+q^2\) gives
\[
 \tfrac12[f(a)+f(-a)]-f(0)=a^2 .
\]
At \(a=1/128\) the gap is \(1/16384\). For membership in the small derivative neighborhood take \(a\) sufficiently small. This particular metric cannot be a fixed observable's expectation on all mixtures.""")
level('An obstruction even for an affine metric')
tested('210 214 215 219',r"""Now give the two preparations identical initial \(Q=0\) throughout space, and \(P=\pm aI\) on an interior plateau, tapered smoothly to zero. At that instant the metric, lapse and intrinsic curvature agree. With \(K=\dot h/(2N)\) one has \(K_\pm=\pm a h_0/(2NL)\). The mixture has zero mean velocity. Using the scalar curvature \(R^{(3)}\) of \(h\),
\[
 G(n,n)=\tfrac12[R^{(3)}+(\mathrm{tr}_h K)^2-\mathrm{tr}((h^{-1}K)^2)] .
\]
Thus the mean of the endpoint values exceeds the value for the mean initial data by
\[
 \boxed{\ \tfrac12(G_+(n,n)+G_-(n,n))-G_{\rm mix}(n,n)
       =3a^2/(4N^2L^2)>0 .\ }
\]
The result uses only the initial data, so replacing \(I+Q+Q^2\) by \(I+Q\) leaves this second discrepancy unchanged.""")

section('What the constraint rules out')
school()
consequence('211 215 217 219',r"""Opposite velocities contribute equally to the local energy density in the constraint. Averaging the velocities first removes this contribution. For every nonzero speed the results differ, even though total mass stays fixed.""")
graduate()
consequence('215 217 219',r"""\textbf{Conditional impossibility.} Suppose the two velocity preparations and their equal mixture are allowed, their intrinsic data agree, extrinsic curvature is read affinely, and the density on this slice is the expectation of one common observable. If the ordinary Hamiltonian constraint is applied to the mean geometry in each state, it cannot hold in all three states. The density side has zero mixture gap. The geometric side has a strictly positive one. The normal and the spatial two-jets agree, so no change of normalization or intrinsic curvature is involved.""")
figure('tensor-mixture','217 219',r"""\textbf{Mixture gap.} For probabilities \(p,1-p\), the magnitude of the mean velocity divided by \(a\) is \(|2p-1|\). The normalized values are \(1\) and \((2p-1)^2\). After subtracting the common intrinsic term, the vertical unit for \(\kappa\) times normal energy density is \(3a^2/(4N^2L^2)\). Checks 217 and 219.""",r"""
\begin{tikzpicture}[x=11cm,y=3.2cm,font=\sffamily\small]
\foreach \y in {0,.5,1}{\draw[slate!25](0,\y)--(1,\y);\node[left] at (0,\y){\y};}
\draw[ink](0,1.12)--(0,0)--(1,0);
\foreach \x in {0,.25,.5,.75,1}{\node[below] at(\x,0){\x};}
\draw[rust,very thick](0,1)--(1,1);
\draw[sea,very thick,domain=0:1,samples=60]plot(\x,{\x*\x});
\node[rust] at (.32,.89){Average of both densities};
\node[sea] at (.40,.43){Density at mean velocity};
\node at (.5,-.23){Magnitude of mean velocity / \(a\)};
\end{tikzpicture}""")
consequence('214 215 217 219',r"""The engineered model uses a nonlinear reconstructed density, so the common-observable hypothesis fails. The discrepancy is a variance. An operator constraint could retain second moments or metric correlations. The calculation does not exclude such theories.""")
assume(r"""Physical state selection, a quantum constraint algebra with consistent evolution, and the dynamics of those correlations are \textbf{NOT COMPUTED}.""")

section('Occupation number and physical energy')
school()
consequence('207 208 209 218',r"""There is no longest word. That does not make a fixed-mass star an unlimited supply of energy. If adding a letter costs energy, something else must pay for it. Even the open channel loses some of the energy of a single letter.""")
graduate()
define(r"""Let \(\mathcal N|w\rangle=|w|\,|w\rangle\) and test a proposed positive energy \(K_{\rm word}=\nu\mathcal N\), with fixed \(\nu>0\). Use the finite word span for commutators. This tests a possible energy identification independently of the clock used by the channel.""")
tested('207 208 209 218',r"""One has \([\mathcal N,C_i]=C_i\). On initial state \(|1\rangle\) the channel can leave at most one letter, by the prefix construction. The probability of one remaining letter is
\[
 \langle 1|\Phi_s(I-\Pi_0)|1\rangle
 =(S_s^{\mathsf T}S_s)_{11}=e^{-2s}[(1+s)^2+s^2].
\]
Its derivative is \(-4s^2 e^{-2s}\). The energy of this copy decreases strictly for \(s>0\). An isolated unitary dynamics commuting with this energy would keep it constant.""")
consequence('207 209 211 218',r"""Every exact word state has zero initial \(X_i\) means because the two terms change length. The mean metric can therefore remain static at any word length. If the total energy is required to be \(m=E_{\rm rest}+\nu |w|\) with \(E_{\rm rest}\) bounded below independently of length, then \(|w|\le(m-\inf E_{\rm rest})/\nu\). Unlimited occupation and that energy accounting cannot both apply in one fixed mass sector. This conditional argument makes no assumption that a gravitational energy always splits this way.""")
level('Verdict')
consequence('207 208 209 210 211 213 214 215 216 217 218 219',r"""The bounded operators and six-mode dynamics give a nonspherical stability theorem for a specified response, with a constant-mass exterior. The constraints are classical identities for a reconstructed source. The mixture and energy tests show why extending these results to a unified quantum theory requires additional physics.""")
assume(r"""No covariant energy reservoir, universal quantum stress law, or all-energy quantum gravity has been established. General nonlinear stability outside the stated class is \textbf{NOT COMPUTED}. No literature search or claim of priority was made.""")
tensor_study=body[:]

body=[]
section('Provenance of the proposed dynamics')
school()
source('Research objective','Fixed mass and modified second quantization',r"""The aim was to test nonspherical stability and quantum gravity at every energy while holding total mass fixed. I derived a model with bounded creation operators and chose a stress response. No web or literature search was performed. No historical priority is claimed.""")
consequence('207 208 209 210 211 214',r"""A quantum excitation adds one letter to a word. A pair of bounded readings supplies motion in each of six independent directions of the spatial metric. The surrounding vacuum keeps the same total mass.""")
graduate()
assume(r"""Use four dimensions, signature \((-+++)\), light speed and reduced Planck constant one, Newton constant \(G>0\), zero cosmological constant and \(G_{\mu\nu}=\kappa T_{\mu\nu}\), \(\kappa=8\pi G\). Physical mass \(m>0\) and length \(M=Gm\) are constant. Set \(L=8M,\ s=t/L\ge0\). At each fixed position and for each component use an independent tensor factor with orthonormal basis all finite words on two letters.""")
tested('207 208 210',r"""Let \(C_i\) prepend letter \(i\), and \(X_i=(C_i+C_i^*)/2\). Then \(C_i^*C_j=\delta_{ij}I\), \(\|X_i\|\le1\), and disjoint factors commute. A normalized superposition with amplitudes proportional to \((1,u_1,u_2)\) on vacuum and one-letter words gives means \(u/(1+|u|^2)\) for real \(u\). This prepares every vector \(y\) with \(|y|\le1/2\) using \(u=2y/(1+\sqrt{1-4|y|^2})\).""")
consequence('207 208 209',r"""Set
\[
 S_s=e^{-s}\begin{pmatrix}1+s&s\\-s&1-s\end{pmatrix},\qquad
 \|S_s\|=d(s)=e^{-s}(\sqrt{1+s^2}+s)\le1 .
\]
Use \(T_i=\sum_j(S_s)_{ij}C_j\), products \(T_w\) in word order, empty product \(I\) and \(\Delta=(I-\sum_i T_i T_i^*)^{1/2}\). The sum inside the defect acts by \(S_s^{\mathsf T}S_s\) on the first letter. The map \(V\psi=\sum_w |w\rangle\otimes\Delta T_w^*\psi\) is an isometry. Expanding \(\Delta^2\) telescopes through each finite input length and density gives the extension. Removing a first letter gives \(V^*(C_i\otimes I)V=T_i\). The unital completely positive channel \(B\mapsto V^*(B\otimes I)V\) composes by matrix multiplication on \(C_vC_w^*\). Their span contains every matrix unit by sandwiching \(I-\sum_i C_i C_i^*\) between word shifts and their adjoints. Normality extends the law to all bounded observables.""")

section('Geometric and material assumptions')
school()
consequence('208 211 214 215 216',r"""The rule for stress was chosen to produce a damped response. The proof allows bumps in every spatial direction within a band inside the star. The star is unchanged outside that band, including its edge and exterior.""")
graduate()
define(r"""Use proper radius \(\ell\), sphere area \(4\pi r^2\) and unit sphere metric \(d\Omega^2\). Set \(g_0=-N^2dt^2+h_0\), \(h_0=d\ell^2+r^2d\Omega^2\), \(r_\ell=\sqrt F\). For \(r\le L\), \(F=1-r^2/(4L^2)\), \(N=(3/4)^{3/4}F^{-1/4}\). Outside take \(F=1-2M/r\) and \(N=\sqrt F\).""")
tested('211',r"""The lapse and its proper derivative match, as do \(r,r_\ell\). The exterior is vacuum with \(r(1-F)/2=M\). The interior rest density satisfies \(\kappa\rho_0=3/(4L^2)\), with zero radial pressure and tangential pressure ratio \(r^2/(16L^2F)\le1/12\).""")
assume(r"""Use the two channel means divided by 64 as components of symmetric endomorphisms \(Q,P\) in a time-independent orthonormal tensor basis. Require smooth initial means compactly supported in \(L/4<r<3L/4\). Keep lapse \(N\) and zero shift. Set
\[
 h=h_0(I+Q+Q^2),\quad
 \mathcal D_Q Y=Y+QY+YQ,\quad
 \mathcal A=h_0[\mathcal D_Q(-Q-2P)+2P^2]/L^2 .
\]
Define velocity by \(L\partial_t h=h_0\mathcal D_Q(P)\). Prescribe the spatial stress times \(\kappa\) as the spatial Einstein tensor with \(\partial_t^2h\) replaced by \(\mathcal A\), keeping the other derivatives.""")
consequence('208 210 214 215 216',r"""A change \(X\) in that acceleration changes \(G_{ij}\) by \((X-h\,\mathrm{tr}_h X)/(2N^2)\), invertible in three dimensions, and leaves \(G_{0\mu}\) fixed. Thus \(\partial_t^2h=\mathcal A\). Assign \(T_{0\mu}=G_{0\mu}/\kappa\), so the constraints hold by definition. For \(\|Q\|<1/4\) the factors \(1+q_i+q_j\) for eigenvalues \(q_i\) are positive. Differentiating the velocity and inverting the response gives \(Q_s=P,\ P_s=-Q-2P\). Each spatial derivative through order two contracts by at most \(d(s)\to0\), since \(S_s\) is spatially constant. Smooth inversion and the product rule give nonlinear stability near equilibrium in the spatial \(C^2\) norm with each derivative scaled by \(L\).""")

section('The geometric test and the two failures')
school()
consequence('212 213 217 218 219',r"""The clock test rules out a closed surface on which both future light fronts fail to grow. The quantum test finds a mismatch between averaging before and after computing local energy density at fixed total mass. Counting letters also fails as a conserved energy for the open dynamics.""")
graduate()
consequence('211 212 213 216',r"""Let \(\tau=t-\int_0^\ell du/(2N(u))\), \(D=\ker d\tau\) and \(W=r_\ell/(2Nr)>0\) for \(r>0\). On \(D\) the background Hessian has eigenvalues \(-N_\ell/(2N^2),-W,-W\). In the induced background norm, metric and Hessian errors at most \(1/4,W/4\) give a perturbed two-plane trace at most \(-4W/5+2W/3=-2W/15\). These strict margins follow for all times from sufficiently small initial data on the compact scaled annulus. At the clock minimum on a smooth compact spacelike two-surface without boundary the intrinsic Laplacian is this trace plus the inner product of the past timelike gradient with the traced normal curvature vector. Nonpositive future expansions make that vector past causal or zero. This contradicts a nonnegative Laplacian. The center cusp lowers the clock along one orientation of a spacelike tangent. The join is continuously differentiable with twice differentiable clock.""")
tested('214 217 219',r"""For sufficiently small \(a>0\), mix two states with equal probabilities. For diagonal displacements \(\pm a\) the mean of the two metric factors \(1\pm a+a^2\) exceeds the factor at the mean by \(a^2\). At identical intrinsic data \(Q=0\) and opposite velocity \(P=\pm aI\) on an interior plateau, \(K=\partial_t h/(2N)=\pm a h_0/(2NL)\). The quadratic contribution \(((\mathrm{tr}_h K)^2-\mathrm{tr}((h^{-1}K)^2))/2\) to the normal Einstein tensor is \(3a^2/(4N^2L^2)\), zero for the equal mixture's mean velocity. Thus a density that preserves probabilistic mixtures and the classical constraint on mean geometry cannot both hold for all three states.""")
tested('207 208 209 218',r"""A word of length \(j\) assigned energy \(\nu j\), \(\nu>0\), gains \(\nu\) per letter. The input word \(1\) survives in the one-letter sector with probability \(e^{-2s}[(1+s)^2+s^2]\), of derivative \(-4s^2e^{-2s}\). This is energy loss. Holding \(m=E_{\rm rest}+\nu j\) fixed bounds \(j\) if the remaining energy \(E_{\rm rest}\) is bounded below.""")
assume(r"""A quantum source with dynamical correlations, all-energy unification and stability under unrestricted initial data are \textbf{NOT COMPUTED}.""")

section('Evidence and reproducibility')
school()
source('Local calculation log','Six implementations and symbolic checks',r"""Six programs read identical integer instructions. Agreement can catch implementation errors. The proof for infinitely many words and every future time is analytic. Checking a finite number of examples cannot supply it.""")
graduate()
tensor_topics=['Word shifts and disjoint copies','Damped propagator','Dilation and prefix cancellation','Preparation of small means','Neutral static background','Clock Hessian and planes','Metric and trace margins','Metric and time derivatives','Einstein acceleration terms','Derivative and energy bounds','Metric mixture gap','Letter energy and survival','Hamiltonian mixture gap']
table([('Check','Test','Per run')]+[(str(i),tensor_topics[i-207],format(counts['rust'][i],',')) for i in range(207,220)],[computed([i]) for i in range(207,220)])
source('Local calculation '+tensor_commit,'Input and output commit',r"""Rust, C, C++, Python, Ruby and Wolfram Language each performed \textbf{"""+format(sum(counts['rust'][i] for i in range(207,220)),',')+r"""} new comparisons and \textbf{"""+format(sum(counts['rust'][i] for i in range(1,220)),',')+r"""} in the complete run. The deterministic local commit for the twelve calculation paths is\par \texttt{"""+tensor_commit+r"""}""")
source('Independent symbolic execution','Checks 207 through 219',r"""The Wolfram program also derives the static Einstein tensor, projects the Hessian and computes the spatial acceleration terms independently. It checks the velocity gap with a time-dependent spatial scale and a static radial lapse. Finite prefix tests use words through length three. All time formulas are exact. No numerical integrator was used.""")
source('Review record','Activity assignments and responses',r"""Match /root/tensor\_terms for terminology and /root/tensor\_paper, /root/tensor\_record and /root/tensor\_master for text and ledger review. Review led to explicit suffix tests, direct mixed Ricci terms, a widened cone bound and a more precise statement of the velocity test. The six programs ran again. Review clarified the density units, join regularity and velocity definition. The graph uses the magnitude of the mean velocity, since averaging speeds would erase the sign difference.""")

section('Run and publication record')
school()
source('Publication distinction','Local and remote verification',r"""A local calculation identifier fixes the inputs and results. A separate Git tree describes every prepared project file. Only a successful GitHub comparison can identify an updated remote branch.""")
graduate()
level('From the configured Mac project root')
source('Local execution','Commands for the configured toolchain',r"""Activate the project environment. Run all six interpreters with the installed local Wolfram kernel. To inspect Rust separately, generate the identical integer stream, build the Cargo package offline and pass that stream to the executable. Then check and build the editions and test local staging.""")
for command in ['source my-venv/bin/activate',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"','cd ../..','make check','make build',
                'scripts/Publish-and-Verify.command --preflight']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Local verification commands')))
level('Publication to main')
source('Local publication script','Validation of the proposed tree and remote commit',r"""Run \texttt{scripts/Publish-and-Verify.command} on the networked Mac. The normal path publishes from an isolated clone, checks the exact candidate using a temporary validation tag and compares the reported commit and registered files with GitHub. The preflight option only tests local staging. The initial remote query in this session could not resolve github.com. No successful remote update is inferred from a local check.""")
level('Limits of the evidence')
source('Method and scope','Reproducibility record',r"""The computed entries bind each argument to checks of its algebraic components. The estimates for general data include mathematical reasoning beyond the sampled cases. The spatial response, the tensor copies and the rule for reading geometry from means are postulates. Independent text review checks the internal record and does not confer external peer review.""")
tensor_record=body[:]


body=[]
section('Which correlations does gravity need?')
school()
consequence('221 222 223 233',r"""\textbf{Keep the outcomes together.} At one point, space can stretch in two directions together, or stretch in one and contract in the other. Each direction separately can have identical statistics in both cases. Gravity distinguishes them. My rule keeps the entire joint outcome until after computing the gravitational field. It recovers the missing effect of opposite velocities, even when their average is zero.""")
consequence('224 225 226 227 228 229 230',r"""I let waves travel anywhere in space. A specially chosen stress makes small disturbances die away. It keeps the total mass fixed and permits any direction or shape of disturbance within a stated size limit. For each mass I choose a corresponding size for the star.""")
consequence('231 232 234',r"""A second test sets a limit. Under a time-independent unitary evolution with a finite energy band, a fixed bounded observable in a fixed state cannot give a nonzero signal that decays exponentially forever.""")
graduate()
level('Results and hypotheses')
assume(r"""Use four spacetime dimensions, signature \((-+++)\), \(c_{\rm light}=\hbar=1\), Newton constant \(G>0\), \(\kappa=8\pi G\), zero cosmological constant and \(G_{\mu\nu}=\kappa T_{\mu\nu}\). Keep physical mass \(m>0\) and length \(M=Gm\) constant. Put \(L=8M\). The source is neutral. Choose a preferred slicing and the spatial stress law below.""")
consequence('220 221 222 223 224 225 226 227 228 229 230 233',r"""The model has an exact joint readout of all nonlinear functions, global evolution for smooth finite weighted data and nonlinear asymptotic stability near a smooth star. All six spatial metric entries and their velocities can vary. The four constraints define density and flux separately for each outcome. No closed weakly future trapped surface occurs for sufficiently small data.""")
assume(r"""The quantum input feeds a classical history. Independent matter evolution, stability of general Einstein matter systems and quantum gravity at all energies are \textbf{NOT COMPUTED}. The energy obstruction below applies to specified hypotheses.""")

section('Changing the creation and measurement rules')
school()
consequence('220 221',r"""Imagine a string of letters. Adding a quantum puts a letter in front. There are two ways to examine the first letter. One distinguishes the letters. The other distinguishes the symmetric and antisymmetric superpositions of the letters. A single instrument reports two signs, each with reduced precision. Its four possible results have nonnegative probabilities that sum to one.""")
graduate()
assume(r"""For each of finitely many input modes take a copy of unsymmetrized Fock space with orthonormal basis all finite words on \(1,2\), including the empty word. Use their tensor product. The bounded left creation operation \(C_i|w\rangle=|iw\rangle\) replaces the bosonic ladder. Its adjoint deletes a matching first letter and returns zero otherwise. There is no limit on word length.""")
define(r"""Put \(Z=C_1C_1^*-C_2C_2^*\) and \(X=C_1C_2^*+C_2C_1^*\). On a fixed suffix the two nonempty basis states are \(|1w\rangle,|2w\rangle\). Use \(I\) for the identity on the indicated space. For \(u,v\in\{-1,1\}\), \(\lambda,\mu\ge0\), \(\lambda^2+\mu^2=1\), set
\[
 E_{uv}=\tfrac14(I+\lambda uZ+\mu vX).
\]""")
tested('220 221',r"""On that pair \(Z=\mathrm{diag}(1,-1)\) and \(X\) swaps the two vectors. They anticommute, with \([Z,X]_{12}=2\). The signed combination in \(4E_{uv}-I\) squares to \(I\). Hence the eigenvalues of the effect are \(0,1/2\). On the vacuum each effect is \(1/4\). Summing the four effects gives \(I\). Their moments with weights \(u,v,uv\) are \(\lambda Z,\mu X,0\), respectively.""")
consequence('220 221',r"""These positive operators define a joint measurement of two unsharp observables when both coefficients are positive. Their marginal operators need not commute. Distinct tensor factors commute. This algebra alone establishes no relativistic locality for the resulting gravitational histories.""")

section('A single joint outcome for an entire history')
school()
consequence('220 221 225 227',r"""Draw the signs once. Use the same draw for the initial shape, motion, density and later measurements. Averaging each ingredient separately would lose the connection between them. Drawing new signs at every time would also break this connection.""")
graduate()
assume(r"""Write \(\omega\) for the list of sign pairs and \(E_\omega\) for the corresponding product effect over modes. Assign each \(\omega\) a full smooth initial data pair for the wave equation below. Allow arbitrary assignments satisfying its bounds. The initial state is a positive trace-one operator \(\varrho\), possibly entangled. The outcome weight is \(p_\omega=\mathrm{Tr}(\varrho E_\omega)\).""")
define(r"""Evolve each data set deterministically. For a scalar function \(F_\omega\) of the outcome label, including history components at several spacetime points, use
\[
 {\cal J}(F)=\sum_\omega E_\omega F_\omega,\qquad
 V\psi=\sum_\omega|\omega\rangle\otimes E_\omega^{1/2}\psi .
\]
Here \(|\omega\rangle\) are orthonormal labels and \(\psi\) is an input vector.""")
consequence('220 221',r"""The sum of product effects is the identity, so \(V\) is an isometry. Compression of \(\mathrm{diag}(F_\omega)\otimes I\) by \(V\) gives \({\cal J}(F)\). This is a unital completely positive map because the same compression with an extra identity preserves positivity at every matrix size. Its expectation is the ordinary weighted sum, affine in \(\varrho\).""")
tested('220 221',r"""On the nonempty block \({\cal J}(u^2)-{\cal J}(u)^2=(1-\lambda^2)I\). The map is generally nonmultiplicative. Use \({\cal J}(F H)\) to keep the joint outcome in a product, where \(H\) is any second history function.""")
assume(r"""This prescription is a quantum measurement followed by classical evolution. Interference between different output histories and feedback into the input state are \textbf{NOT COMPUTED}.""")

section('Restoring the missing term in the constraint')
school()
consequence('221 222',r"""Two equally likely opposite velocities average to zero. Their squares are both positive. The missing term is the average of a square in the isotropic example. For general distortions the correction can have either sign.""")
graduate()
define(r"""At one slice with common intrinsic spatial metric \(h\), lapse \(N>0\), zero shift and unit future normal \(n=N^{-1}\partial_t\), use \(K=\partial_t h/(2N)\). Put \(A=h^{-1}K\), \(D(A)=[(\mathrm{tr}\,A)^2-\mathrm{tr}(A^2)]/2\). Write \(\mathbb E\) for the joint expectation, \(\bar A=\mathbb E A\) and \(B=A-\bar A\).""")
assume(r"""Use the Gauss relation in an orthonormal frame with time axis \(n\). For spatial indices the spacetime sections are \(R^{(4)}_{ijij}=R^{(3)}_{ijij}+K_{ii}K_{jj}-K_{ij}^2\).""")
tested('222',r"""In \(2G(n,n)=2\mathrm{Ric}(n,n)+R^{(4)}\) the time sections cancel by the timelike sign. Summing the spatial sections gives the Hamiltonian constraint \(\kappa T(n,n)=G(n,n)=R^{(3)}(h)/2+D(A)\), with spatial scalar curvature \(R^{(3)}\).""")
tested('221 222',r"""Expanding the quadratic polynomial cancels both cross terms since \(\mathbb E B=0\). Thus
\[
 \boxed{\ \mathbb E G(n,n)=R^{(3)}(h)/2+D(\bar A)+\mathbb E D(B).\ }
\]
For two values \(A_1,A_2\) with probabilities \(p,1-p\), the correction is \(p(1-p)D(A_1-A_2)\). This calculation retains all covariance terms that enter \(D\).""")
tested('222',r"""For equal probabilities, take \(A_\pm=\pm aI/(2NL)\) with dimensionless \(a>0\). Both endpoints and the correlated mixture have the same kinetic term
\[
 \mathbb E D(A)=\mathbb E D(B)=\frac{3a^2}{4N^2L^2},\qquad D(\bar A)=0 .
\]
The right side of the constraint uses the same outcome weights. This recovers the entire term lost by averaging velocities first.""")
consequence('221 222 227',r"""The identity is for the expectation of the constraint evaluated in each history. It does not identify this result with the classical constraint of a single mean spacetime.""")

section('Two states that look the same one mode at a time')
school()
consequence('222 223',r"""Consider two switches, one for each direction at a point, with positive sensitivity \(\lambda\). Each is equally likely to point up or down. Switches that usually agree give a positive contribution to the density. Switches that usually disagree give a negative contribution. Testing just one switch cannot reveal the sign.""")
graduate()
define(r"""Choose two active first letters with fixed suffixes suppressed. Here \(|ij\rangle=|i\rangle\otimes|j\rangle\) labels distinct modes. Use Bell vectors \(\Phi=(|11\rangle+|22\rangle)/\sqrt2\) and \(\Psi=(|12\rangle+|21\rangle)/\sqrt2\). Denote the two signs from each mode by \(u_i,v_i\), \(i=1,2\). Let \(\eta=1\) for \(\Phi\) and \(-1\) for \(\Psi\).""")
tested('220 223',r"""Both Bell vectors have one-mode reduced states equal to \(I/2\). The \(Z\otimes Z\) correlation is \(\eta\), and the \(X\otimes X\) correlation is one. Direct multiplication gives
\[
 p_\omega=\frac{1+\eta\lambda^2u_1u_2+\mu^2v_1v_2}{16}.
\]
For \(A=a\,\mathrm{diag}(u_1,u_2,0)/(2NL)\) at the same initial metric, \(\mathbb E A=0\) and \(4N^2L^2\mathbb E D(A)/a^2=\eta\lambda^2\). The signs differ for \(\lambda>0\). Smooth initial velocities can realize these values on a plateau in an orthonormal frame.""")
figure('correlation-bell','220 222 223',r"""\textbf{Opposite signs.} The vertical coordinate is the kinetic term in units of \(a^2/(4N^2L^2)\). The horizontal coordinate is the sensitivity to the first letter. The difference detects a correlation. Checks 220, 222 and 223.""",r"""
\begin{tikzpicture}[x=10cm,y=1.95cm,font=\sffamily\small]
\foreach \y in {-1,-.5,0,.5,1}{\draw[slate!20](0,\y)--(1,\y);\node[left] at (0,\y){\y};}
\draw[ink](0,-1)--(0,1);\draw[slate](0,0)--(1,0);
\foreach \x in {0,.25,.5,.75,1}{\node[below] at(\x,-1){\x};}
\draw[sea,very thick,domain=0:1,samples=90]plot(\x,{\x*\x});
\draw[rust,very thick,domain=0:1,samples=90]plot(\x,{-\x*\x});
\node[sea] at (.27,.74){Equal letters \(\Phi\)};
\node[rust] at (.27,-.74){Opposite letters \(\Psi\)};
\node at (.5,-1.42){Sensitivity \(\lambda\)};
\end{tikzpicture}""")

section('Why a covariance alone is insufficient')
school()
consequence('222 233',r"""Two dice can have the same average and spread for a fluctuation \(\chi\). One can give a value of \(1+\chi\) much closer to zero. Dividing by the square of \(1+\chi\) magnifies that difference. A fluctuating geometry introduces precisely such divisions.""")
graduate()
define(r"""Use a scalar fluctuation at a point. Let \(h=(1+\chi)h_*\) and \(\partial_t h=a h_*/L\) with fixed positive definite \(h_*\) and common lapse \(N\). Compare two laws for \(\chi\), with \(0<d<1/2\). Law A gives \(\pm d\) equally. Law B gives \(0,2d,-2d\) with weights \(6/8,1/8,1/8\). Compare only the kinetic part of the constraint.""")
tested('220 221 222 233',r"""Group three independent vacuum signs into sets of six, one and one outcomes to realize law B. Both laws have the same first three moments \(0,d^2,0\). Divide the kinetic term by \(3a^2/(4N^2L^2)\), with \(a>0\). The result is \(f(\chi)=(1+\chi)^{-2}\). Direct subtraction gives
\[
 \mathbb E_{\rm B} f-\mathbb E_{\rm A} f
 =\frac{3d^4(5-15d^2+4d^4)}{(1-d^2)^2(1-4d^2)^2}>0 .
\]
The numerator factor in parentheses exceeds \(5-15/4>0\). A rule given just these metric moments and the common velocity cannot reproduce both results.""")
figure('correlation-moments','222 233',r"""\textbf{Mean normalized kinetic term.} Both laws start at one in the zero-spread limit. Law B assigns weight closer to the singular factor at \(\chi=-1\). Checks 222 and 233.""",r"""
\begin{tikzpicture}[x=24cm,y=1.03cm,font=\sffamily\small]
\foreach \y in {1,2,3,4}{\draw[slate!25](0,\y)--(.4,\y);\node[left] at (0,\y){\y};}
\draw[ink](0,4.3)--(0,.7)--(.4,.7);
\foreach \x in {0,.1,.2,.3,.4}{\node[below] at(\x,.7){\x};}
\draw[sea,very thick,domain=0:.4,samples=100]plot(\x,{(1+\x*\x)/(1-\x*\x)^2});
\draw[rust,very thick,domain=0:.4,samples=100]plot(\x,{.75+.25*(1+4*\x*\x)/(1-4*\x*\x)^2});
\node[sea] at (.315,1.05){A};
\node[rust] at (.31,2.55){B};
\node at (.2,-.11){Spread \(d\)};
\end{tikzpicture}""")

section('A smooth neutral background with constant mass')
school()
consequence('224',r"""The density is highest in the center and falls toward zero in a diffuse atmosphere. There is no sharp edge. The star has a single gravitational mass measured from far away. The atmosphere supplies a small positive density even where a traveling disturbance reaches large distances.""")
graduate()
define(r"""Let \(x\in\mathbb R^3\) be Cartesian spatial coordinates, \(y=x/L\), \(s=t/L\), \(r=|y|\), \(w=\sqrt{1+r^2}\), \(u_0=1/(16w)\), \(b=1+u_0\), \(N=(1-u_0)/b\). Write \(I\) for the Euclidean spatial metric and take \(g_0=-N^2dt^2+b^4 dx\cdot dx\). Here \(r\) is dimensionless and isotropic. It is not an areal radius.""")
tested('224 228',r"""The static orthonormal density and three equal pressures are
\[
 \kappa L^2\rho_0=\frac{12}{16 w^5 b^5},\qquad
 \frac{p_0}{\rho_0}=\frac{u_0}{3(1-u_0)}\le\frac1{45}.
\]
To derive them let \(h_0=b^4 I\). The density is \(-4b^{-5}\Delta_y b/(\kappa L^2)\). For the spatial stress insert \(h_0\) into
\[
 G_{ij}=\mathrm{Ric}_{ij}(h_0)-\tfrac12(h_0)_{ij}R^{(3)}
 +N^{-1}[(h_0)_{ij}\Delta_{h_0}N-(\nabla^2_{h_0}N)_{ij}].
\]
For any radial function its Euclidean Hessian entries along radial and transverse axes are \(f''\) and \(f'/r\) in the \(y\) variables. Substitution gives the same pressure in all three directions and \(p_0'=-(\rho_0+p_0)N'/N\). The functions extend smoothly through zero.""")
consequence('224 226 227',r"""The mass length at spatial infinity is the Arnowitt--Deser--Misner surface integral. For this conformal metric its integrand \(\partial_j h_{ij}-\partial_i h_{jj}\) is \(-2\partial_i b^4\). Integrating against the outward unit normal with factor \(1/(16\pi)\) gives \(-L\lim_{r\to\infty} r^2(b^4)'/2=L/8=M\). A metric correction whose first spatial derivatives are \(O(w^{-5})\) contributes zero. Thus \(m\) stays constant.""")

section('Nonlinear coordinates for all six metric entries')
school()
consequence('227',r"""Lengths must stay positive, although a wave can swing through any real value. For one length factor \(z>0\), use the wave coordinate \(z-1/z\). This increases from minus infinity to plus infinity. The matrix version also handles distortions that change direction as they move.""")
graduate()
define(r"""Keep \(N\) fixed and shift zero. For a positive spatial metric \(h\), set \(H=b^{-4}h\), \(S=\sqrt H\), \(R=S^{-1}\), \(Q=S-R\), \(P=\partial_s Q\). Matrix entries use the fixed Cartesian frame. Derivatives with subscript \(s\) hold \(y\) fixed. The square roots are positive matrix roots.""")
tested('227',r"""For any real symmetric \(Q\) the inverse is
\[
 S=(Q+\sqrt{Q^2+4I})/2,\qquad H=S^2 .
\]
On each eigenvalue this is the positive root of \(z^2-qz-1=0\). Conversely \(S\) commutes with \(Q=S-S^{-1}\). The formulas therefore work also for repeated eigenvalues. Smoothness of the square root at positive matrices follows by inverting \(B\mapsto SB+BS\), whose factors in an eigenbasis are \(z_i+z_j>0\).""")
tested('227',r"""Write \(B=S_s\), \(C=S_{ss}\) and \({\cal D}(V)=V+RVR\). Differentiating \(RS=I\) gives \(R_s=-RBR\), hence
\[
 H_s=SB+BS,\qquad P={\cal D}(B),\qquad
 P_s={\cal D}(C)-2RBRBR,\qquad H_{ss}=SC+CS+2B^2 .
\]
The factors of \({\cal D}\) are \(1+1/(z_i z_j)>0\). No interchange of \(B\) and \(S\) was used.""")
consequence('227',r"""Both the metric and its first derivative can be specified freely within positivity and the stated regularity. The inverse transformation is unique at every finite amplitude. At \(Q=0\), \(S=I\) and \(H_s=P\).""")

section('Wave evolution and all ten field equations')
school()
consequence('225 227',r"""A ripple now travels between neighboring points. I design the six stresses to make that wave equation hold. The four remaining equations then determine how much energy and momentum the material must have. This construction leaves no independent choice of material density.""")
graduate()
assume(r"""Use wave speed \(c=1/4\) in the chosen coordinates. Define \(F=c^2\Delta_y Q-2P-Q\). Compute \(B={\cal D}^{-1}P\), \(C_*={\cal D}^{-1}(F+2RBRBR)\), and the desired acceleration
\[
 {\cal A}=\frac{b^4}{L^2}(SC_*+C_*S+2B^2).
\]
Define \(T_{ij}\) by evaluating \(G_{ij}/\kappa\) with just \(\partial_t^2h\) replaced by \({\cal A}\). Keep spatial and mixed derivatives unchanged. This is a prescribed derivative-dependent stress, with no unknown second time derivative.""")
tested('227',r"""Change the acceleration by a tensor \(Y\) while fixing all other derivatives. The second-derivative terms in Ricci change by \(-\mathrm{tr}_hY/2,0,Y_{ij}/(2N^2)\) in the \(00,0i,ij\) slots. Thus
\[
 \delta G_{0\mu}=0,\qquad
 2N^2\delta G_{ij}=Y_{ij}-h_{ij}\mathrm{tr}_hY .
\]
Here \(\mathrm{tr}_hY=h^{ij}Y_{ij}\). The spatial map has inverse \(W\mapsto W-h\,\mathrm{tr}_h W/2\).""")
consequence('225 227',r"""Subtracting the prescribed spatial stresses forces \(\partial_t^2 h={\cal A}\), equivalently \(Q_s=P,\ P_s=F\). On every slice impose \(\kappa T_{0\mu}=G_{0\mu}\). These four constraints use no second time derivatives. All ten field equations hold and the contracted Bianchi identity gives covariant conservation in each history.""")
consequence('221 222 227',r"""In particular \({\cal J}(G_{\mu\nu}-\kappa T_{\mu\nu})=0\). When the normal, inverse metric or connection enters a calculation, evaluate that entire expression in one history before applying \({\cal J}\). The constraints are identities for a reconstructed source.""")

section('Evolution of the full correlation hierarchy')
school()
consequence('221 225 226',r"""After removing a common decay factor, each wave behaves like a vibrating string in three dimensions. One formula transports every initial pattern. To find a correlation at two later events, apply the formula to each event using the very same initial pattern.""")
graduate()
tested('225',r"""Set \(U=e^s Q\). Then \(U_{ss}=c^2\Delta_y U\), \(U(0)=Q(0)\), \(U_s(0)=P(0)+Q(0)\). At Fourier vector \(\xi\) the column \((\widehat U,\widehat U_s)\) advances by
\[
 {\cal U}(s,k)=
 \begin{pmatrix}\cos ks&\sin(ks)/k\\-k\sin ks&\cos ks\end{pmatrix},
 \qquad k=c|\xi| .
\]
The upper right entry at zero frequency is \(s\). These matrices compose by adding times and preserve the oscillator energy \(k^2|\widehat U|^2+|\widehat U_s|^2\).""")
consequence('225 226',r"""For initial fields \(f=U(0)\), \(g=U_s(0)\) the solution is also \(\partial_s[s\,{\cal M}_{cs} f]+s\,{\cal M}_{cs} g\), where \({\cal M}_a\) averages on a sphere of radius \(a\) about \(y\). Angular integration of a plane wave gives \(\sin(a|\xi|)/(a|\xi|)\), reproducing both Fourier entries. This proves finite propagation and existence. The oscillator solution gives uniqueness in the stated energy space.""")
consequence('221 225',r"""Let \(D_s\) denote the resulting linear evolution of \(Y=(Q,P)\), including the exponential factor. With \(\widetilde Y=Y-\mathbb E Y\), the joint centered moments obey
\[
 \mathbb E\bigotimes_{j=1}^q\widetilde Y(s_j)
 =\left(\bigotimes_{j=1}^q D_{s_j}\right)\mathbb E[\widetilde Y(0)^{\otimes q}] .
\]
For two real components this reads \(D_s\,\mathrm{Cov}(Y(0))D_v^{\mathsf T}\) at times \(s,v\). It follows by multilinearity of the finite sum. For nonlinear geometry use the exact outcome formula, with no moment expansion or convergence assumption.""")

section('A global weighted stability estimate')
school()
consequence('225 226',r"""Disturbances must fade in the distant atmosphere. The weight gives more importance to errors farther away. Outward travel can increase the weighted wave energy, but damping wins at the chosen speed. No assumption about the angular pattern enters the estimate.""")
graduate()
define(r"""Write \(W=w^5\), \(\|f\|_{j,W}^2=\sum_{|\alpha|\le j}\int_{\mathbb R^3} W^2|\partial_y^\alpha f|^2\,d^3y\), using Euclidean component norms and spatial multi-indices \(\alpha\). Take smooth initial data with \(\delta_0=\|Q(0)\|_{4,W}+\|P(0)\|_{3,W}<\infty\). For \(U=e^sQ\) put
\[
 E=\tfrac12(\|U_s\|_{3,W}^2+c^2\|\nabla U\|_{3,W}^2).
\]""")
consequence('225 226',r"""For \(V=\partial^\alpha U\) differentiate its energy and integrate by parts. The interior wave terms cancel. Its derivative is
\[
 -2c^2\int W^2 V_s\,\nabla\log W\cdot\nabla V\,d^3y
\]
with component contractions understood. Since \(|\nabla\log W|=5r/(1+r^2)\le5/2\), the inequality \(2|ab|\le a^2+b^2\) gives \(E'\le5cE\). First use compactly supported smooth data. Smooth radial cutoffs tending to one approximate finite data in both weighted norms, and the estimate on differences passes to the limit.""")
consequence('225 226',r"""Thus \(\sqrt{E(s)}\le e^{5s/8}\sqrt{E(0)}\). The missing zero-order term obeys \(\|U(s)\|_{0,W}\le\|U(0)\|_{0,W}+\int_0^s\sqrt{2E(v)}\,dv\). Integrating this exponential and returning to \(Q,P\) gives a universal constant \(C_0\) with
\[
 \boxed{\ \|Q(s)\|_{4,W}+\|P(s)\|_{3,W}\le C_0 e^{-3s/8}\delta_0 .\ }
\]
The powers are independent of mass in scaled coordinates. This is a bound on all future times, with no frequency cutoff.""")

section('Nonlinear stability on the entire spatial slice')
school()
consequence('224 225 226 227 228',r"""A bound on the wave must control the actual lengths, velocities and curvatures. The conversion is smooth even when two principal lengths coincide. Small data stay small, and arbitrarily large finite data eventually enter the small neighborhood. A large initial wave need not be physically acceptable along the way.""")
graduate()
consequence('225 226 227',r"""For any component \(f\), the supremum of \(W f\) is bounded by a constant times \(\|f\|_{2,W}\). Indeed derivatives of \(W\) through order two are bounded by constants times \(W\). Apply Fourier inversion to \(W f\) and Cauchy--Schwarz with \((1+|\xi|^2)^{-1}\), square integrable in three dimensions. Apply the bound to two spatial derivatives of \(Q\), one of \(P\), and use \(P_s=c^2\Delta Q-2P-Q\). All spacetime derivatives of \(Q\) through order two obey the same weighted decay.""")
consequence('226 227',r"""The inverse metric map is smooth on each bounded set of \(Q\) with eigenvalues of \(H\) uniformly separated from zero. The chain rule bounds first derivatives by a constant times first derivatives of \(Q\), and second derivatives by a constant times \(|\partial^2Q|+|\partial Q|^2\). Consequently
\[
 \max_{j\le2}\sup_y W\,|\partial_{s,y}^{\,j}(h-h_0)|
 \le C(\delta_0)e^{-3s/8}\delta_0 .
\]
The constant is bounded on bounded intervals of \(\delta_0\). For \(j=0\) use the mean value theorem. Products involving derivatives of \(b\) have bounded coefficients.""")
consequence('225 226 227',r"""Near \(H=I\) the initial norm is equivalent to \(\|h-h_0\|_{4,W}+\|h_s\|_{3,W}\). Differentiate the smooth maps in both directions. In each product put a highest derivative in weighted \(L^2\) and the others in supremum norms. Through order four the latter use at most two derivatives of the metric, and through order three at most one of its velocity. This gives Lyapunov stability and convergence for the nonlinear metric equations in a fixed slicing.""")
assume(r"""Independent changes of the lapse, dynamics of material fields and radiative vacuum Einstein evolution are \textbf{NOT COMPUTED}.""")

section('Energy density and signal speed')
school()
consequence('224 226 228',r"""The background density gets small far from the center. An error bound that is uniform in space would eventually be too large. The weight in the wave estimate makes the error decrease at least as fast as the density itself.""")
graduate()
consequence('224 226 227 228',r"""Choose \(\delta_0\) sufficiently small that \(I/2\le h\le2I\) everywhere, possible since \(1\le b^4\le(17/16)^4<2\). In the Euclidean norm on scaled spacetime components, the smooth dependence of \(L^2 G_{\mu\nu}\) on the metric and its scaled derivatives through order two gives
\[
 \kappa L^2\|T-T_0\|\le C_1 e^{-3s/8} \delta_0/W,\qquad
 \kappa L^2\rho_0=3/(4b^5 W).
\]
Here \(T_0\) is the static stress. Use the background spacetime orthonormal frame with the Euclidean norm on four vector components and its induced bilinear operator norm on stresses. The change of frame and its inverse are uniformly bounded. Reduce \(\delta_0\) to ensure \(\|T-T_0\|\le\rho_0/10\).""")
consequence('224 228',r"""For nonzero future causal vectors \(v_1,v_2\) normalize the background orthonormal time components to one. The spatial components in that frame have norm at most \(\sqrt{2b^4}<2\). Hence
\[
 T(v_1,v_2)\ge\rho_0(1-4/45-5/10)=37\rho_0/90 .
\]
This is the dominant energy condition. A coordinate ray with speed \(1/4\) has squared interval per unit \(dt^2\) at most \(-(15/17)^2+2/16<0\). The wave domain is inside the metric light cone for these small data.""")
figure('correlation-wave','225 226 228',r"""\textbf{Competing rates.} The curves give dimensionless decay factors, each starting at one. The weighted estimate allows for outward propagation. It gives a bound with a separate constant, not a measured waveform. Checks 225, 226 and 228.""",r"""
\begin{tikzpicture}[x=1.25cm,y=3cm,font=\sffamily\small]
\foreach \y in {0,.25,.5,.75,1}{\draw[slate!20](0,\y)--(9,\y);\node[left] at(0,\y){\y};}
\draw[ink](0,1)--(0,0)--(9,0);
\foreach \x in {0,2,4,6,8}{\node[below] at(\x,0){\x};}
\draw[sea,very thick,domain=0:9,samples=100]plot(\x,{exp(-.375*\x)});
\draw[rust,very thick,domain=0:9,samples=100]plot(\x,{exp(-\x)});
\node[sea] at (5.8,.84){Weighted bound \(e^{-3s/8}\)};
\node[rust] at (5.8,.62){Damping factor \(e^{-s}\)};
\node at (4.5,-.26){Scaled time \(s=t/L\)};
\end{tikzpicture}""")

section('A clock for surfaces of arbitrary shape')
school()
consequence('229 230',r"""A smooth clock runs forward in time and reads earlier farther from the center. Every closed surface has a point with the earliest clock reading. At this point one tangent direction must run across a sphere around the center. Its curvature supplies a strict sign even if the other direction points outward.""")
graduate()
consequence('224 229 230',r"""Set \(\tau=t-Lw/2\). Its level planes in the tangent space are graphs of \(a=y\cdot v/(2w)\), where the spacetime tangent is \((a,v)\) in \((t,x)\) coordinates. They are spacelike in \(g_0\) since their induced form is \(b^4|v|^2-N^2a^2\). Thus \(\nabla\tau\) is past timelike. Write \({\cal B}_0=\nabla^2_{g_0}\tau\).""")
tested('224 229',r"""For \(|v|=1\) the ordinary second derivative times \(Lw\) is \(-[1-(y\cdot v/w)^2]/2\). Also
\[
 Lw|\nabla_x\log b|\le1/16,\qquad Lw|\nabla_x\log N|\le32/255.
\]
With Euclidean gradients \(l=\nabla_x\log N\), \(d_b=\nabla_x\log b\), the time and spatial connection terms \(\Gamma((a,v),(a,v))\) are
\[
 2a\,l\cdot v,\qquad a^2N^2 b^{-4}l+2(2v(d_b\cdot v)-d_b).
\]
The reflected vector in parentheses has length \(|d_b|\). Contracting with \(d\tau\) gives absolute scaled error at most \((9/8)(32/255)+1/16<5/24\).""")
consequence('224 229 230',r"""In any two-plane on the graph take Euclidean orthonormal spatial projections, one perpendicular to \(y\). Their lifts are orthogonal for \(g_0\). For the first \(a=0\), so the scaled Hessian is at most \(-7/16\). For the other it is at most \(5/24\), with squared length at least \(3b^4/4\). The induced trace obeys
\[
 Lw\,\mathrm{tr}_{\rm plane} {\cal B}_0\le
 b^{-4}[-7/16+(4/3)(5/24)]=-23/(144b^4)\le-23/288 .
\]
At \(y=0\) either direction can be first.""")

section('The minimum argument survives the waves')
school()
consequence('226 229 230',r"""The clock test has a margin of safety. The waves change the metric and its first derivatives by a sufficiently small amount everywhere, even at great distance. At the earliest point on a trapped surface the clock would have to bend downward. At a minimum it cannot.""")
graduate()
consequence('226 227 229 230',r"""The projected unit vectors on the clock graph have bounded spacetime components. Their induced Gram matrix at equilibrium has eigenvalues at least \(3/4\). The metric perturbation is \(O(\delta_0 w^{-5})\), so this matrix stays positive with uniformly bounded inverse. The same holds on the full graph and \(\nabla_g\tau\) stays past timelike. The connection difference is bounded by \(C \delta_0 w^{-5}/L\) by the inverse metric identity and the first derivative bound. The scaled background Hessian is uniformly bounded on the graph by the preceding estimates and polarization.""")
consequence('226 229 230',r"""The change of the scaled trace is thus at most \(C' \delta_0 w^{-4}\), including the change of the inverse Gram matrix. Reduce \(\delta_0\) so this is at most \(1/24\). Every induced two-plane trace then satisfies
\[
 Lw\,\mathrm{tr}_{\rm plane}\nabla_g^2\tau\le-11/288<0 .
\]""")
define(r"""Let \(\Sigma\) be a smooth compact spacelike two-surface without boundary. Its mean curvature vector \({\cal H}\) is the trace of the normal component of \(\nabla_XY\) for tangent vectors. The expansion for future null normal \(k\) is \(\theta_k=-g(k,{\cal H})\). A weakly future trapped surface has both expansions nonpositive.""")
consequence('229 230',r"""For future null normals \(k_\pm\) normalized by \(g(k_+,k_-)=-1\), \({\cal H}=\theta_- k_++\theta_+ k_-\) is then past causal or zero. At a minimum of \(\tau|_\Sigma\), the tangent plane lies on the graph. Taking the intrinsic Laplacian gives
\[
 0\le\Delta_\Sigma\tau=\mathrm{tr}_{T\Sigma}\nabla_g^2\tau+
 g(\nabla_g\tau,{\cal H})<0 .
\]
This contradiction excludes all such surfaces in every sufficiently small history.""")

section('Occupation, frequency and a fixed energy budget')
school()
consequence('220 225 231 232 234',r"""Adding letters, making ripples finer and increasing physical energy are different operations. A page can carry arbitrarily many letters in this model. If each letter has the same positive cost and the remaining energy has a lower bound, the number that can be paid for is finite.""")
graduate()
tested('225 226 231',r"""The propagator exists for every finite frequency. For spatial wavenumber \(\ell\), \(\partial_{y_1}^4\sin(\ell y_1)=\ell^4\sin(\ell y_1)\). Multiplying by a fixed smooth cutoff equal to one on a cube gives a fourth derivative with local \(L^2\) norm growing as \(\ell^4\) at fixed amplitude. The smallness assumption is not uniform in that amplitude at high frequency.""")
consequence('220 232',r"""For the energy budget suppose each letter adds \(\nu>0\) to the energy, and the remaining contribution is bounded below by \(E_{\min}\). Then \(m=E_{\rm rest}+\nu j\) forces the length \(j\le(m-E_{\min})/\nu\). A fixed mass and unlimited occupation can coexist kinematically because the readout is insensitive to the suffix. This does not furnish an energy law for that suffix.""")
level('A closed system and an internal clock')
consequence('221 226 231 234',r"""Unitary conjugation preserves operator norm. The finite-outcome map for any fixed family of profiles sends each decaying bounded wave component to an operator tending to zero in norm. Pick a nonzero initial velocity readout on one diagonal entry. Thus that entire operator trajectory cannot be a unitary conjugation on that input space. In a sector where the Hamiltonian itself is \(mI\), ordinary external time evolution contributes only a common phase.""")
assume(r"""For a different test let a system and clock have additive nonnegative energies totaling \(m\), with no interaction contribution. For a finite sum of paired eigenstates use a clock bra whose amplitude at clock energy \(m-E\) is proportional to \(e^{i(m-E)t}\) with constant modulus.""")
tested('232 234',r"""Removing the common phase gives \(e^{-iEt}\) at system energy \(E\). This allows relative motion while \(0\le E\le m\). The next test treats any unitary subsystem evolution with that spectral bound.""")

section('An obstruction even for a single preparation')
school()
consequence('231 234',r"""Suppose a measuring device responds at first and its signal then falls at least exponentially forever. For a fixed bounded observable and time-independent unitary evolution with energies in a finite band, this cannot be exact. The argument still applies when we demand agreement for just one prepared state.""")
graduate()
define(r"""Let the self-adjoint generator \(H_c\) have spectrum in \([0,m]\). For a fixed bounded observable \(A_c\) and normalized state vector \(\psi\) define \(F(z)=\langle\psi,e^{iH_c z} A_c e^{-iH_c z}\psi\rangle\) using an inner product linear in its second argument. A fixed offset can be absorbed into \(A_c\).""")
consequence('231 234',r"""The bounded spectrum of the generator makes \(F\) entire by the exponential series. In the upper half-plane \(f(z)=e^{imz}F(z)\) is bounded by \(\|A_c\|\), since \(e^{iH_c z}\) and \(e^{i(mI-H_c)z}\) are contractions. For a nonzero signal choose \(\eta>0\) with \(f(i\eta)\ne0\), and \(C>\|A_c\|\). Set
\[
 h_c(\zeta)= f\big(i\eta(1+\zeta)/(1-\zeta)\big)/C .
\]
On the disk \(|h_c|\le1\). For radii \(r_c<1\) avoiding zeros on the circle, the angular mean of \(\log |h_c|\) is at least \(\log |h_c(0)|\). Indeed remove the finitely many interior zeros by factors \(r_c(\zeta-a)/(r_c^2-\bar a\zeta)\) of boundary modulus one and center modulus \(|a|/r_c\). The remaining log modulus is harmonic and has its center value as its average.""")
consequence('234',r"""Apply Fatou's inequality to the nonnegative negative logarithm along such radii tending to one. The boundary substitution \(t=-\eta\cot(\theta/2)\) gives
\[
 \int_{\mathbb R}\log\frac C{|F(t)|}\frac{\eta\,dt}{\pi(t^2+\eta^2)}
 \le-\log |h_c(0)|<\infty .
\]
If \(|F(t)|\le C'e^{-\alpha t}\) at all sufficiently late positive times with \(\alpha>0\), the integrand dominates a positive multiple of \(1/t\). Contradiction.""")
consequence('226 231 232 234',r"""\textbf{Verdict.} The wave bound has \(\alpha=3/(8L)\). Exact nonzero damping contradicts this closed finite-band realization. Neither the energy split nor the bounded generator follows from fixed gravitational mass alone. Other quantum dynamics remain possible.""")
assume(r"""General nonlinear stability and all-energy quantum gravity are \textbf{NOT COMPUTED}.""")
correlation_study=body[:]

body=[]
section('Provenance of the correlation rule')
school()
source('Research objective','Constant total mass and correlations',r"""I tested whether joint quantum probabilities can repair missing terms in Einstein's constraints and support a stability theorem. I chose a joint measurement of two signs per mode. No web or literature search was used. No historical priority is claimed.""")
consequence('220 221 222 223 233',r"""Two directions of stretching at one point can have identical individual statistics yet different joint signs. Use their full joint probabilities when multiplying quantities. This restores the square of a motion whose average is zero.""")
graduate()
assume(r"""Use signature \((-+++)\), four dimensions, light speed and reduced Planck constant one, \(G>0\), \(\kappa=8\pi G\), \(G_{\mu\nu}=\kappa T_{\mu\nu}\) and zero cosmological constant. The neutral mass \(m>0\) is constant, \(M=Gm\) and \(L=8M\). Evolve gravity classically for each outcome. Use a finite tensor product of word spaces, each with orthonormal basis all finite words on two letters. Creation \(C_i\) prepends letter \(i\).""")
tested('220 221',r"""On each fixed suffix let \(Z=\mathrm{diag}(1,-1)\) distinguish first letters and \(X\) swap them. Both annihilate the empty word. For two signs \(u,v\), the effects \(E_{uv}=(I+\lambda u Z+\mu v X)/4\) with real \(\lambda,\mu\ge0\), \(\lambda^2+\mu^2=1\) sum to identity and are positive by anticommutation. For the list \(\omega\) of signs use the product effect \(E_\omega\). For scalar outcome values \(F_\omega\), set \({\cal J}(F)=\sum E_\omega F_\omega\). This is diagonal compression by the isometry \(\psi\mapsto\sum|\omega\rangle\otimes E_\omega^{1/2}\psi\) with orthonormal labels.""")
tested('222 223',r"""For lapse \(N\), zero shift, spatial metric \(h\), set \(A=h^{-1}\partial_t h/(2N)\). The kinetic term \(D(A)=[(\mathrm{tr}\,A)^2-\mathrm{tr}(A^2)]/2\) in the normal Einstein tensor gains \(\mathbb E D(A-\mathbb E A)\) over the value at the mean. Expectations use the state probabilities of \(E_\omega\). For equal opposite \(A=\pm aI/(2NL)\) the gain is \(3a^2/(4N^2L^2)\). For \(A=a\,\mathrm{diag}(u_1,u_2,0)/(2NL)\), using \(|ij\rangle=|i\rangle\otimes|j\rangle\) across modes, the Bell states \((|11\rangle+|22\rangle)/\sqrt2\) and \((|12\rangle+|21\rangle)/\sqrt2\) give opposite means of \(D\), respectively \(\pm\lambda^2a^2/(4N^2L^2)\).""")
tested('233',r"""If \(h=(1+\chi)h_*\), \(\partial_t h=a h_*/L\), the kinetic factor includes \((1+\chi)^{-2}\). Compare equal \(\pm d\) with \(0,\pm2d\) weighted \(6,1,1\) in eighths. Both have moments \(0,d^2,0\). For \(0<d<1/2\) the second average of the factor exceeds the first by \(3d^4(5-15d^2+4d^4)/[(1-d^2)^2(1-4d^2)^2]\).""")

section('Provenance of the nonlinear dynamics')
school()
consequence('224 225 226 227',r"""For every possible result I set a shape and velocity everywhere in space. Waves transport them, and the same measurement outcomes appear at all times. The matter response was designed to produce these waves. The total mass stays fixed by the distant field.""")
graduate()
define(r"""Set \(y=x/L,\ s=t/L,\ w=\sqrt{1+|y|^2},\ u_0=1/(16w),\ b=1+u_0,\ N=(1-u_0)/b\). Here \(x\) is Cartesian position. Take \(g=-N^2dt^2+h_{ij}dx^idx^j\), \(H=b^{-4}h=S^2\), with \(S\) positive, \(Q=S-S^{-1}\), \(P=Q_s\).""")
tested('224 227',r"""The equilibrium \(Q=P=0\) gives density \(\kappa L^2\rho_0=3/(4 b^5 w^5)\) and pressure \(p_0=\rho_0 u_0/[3(1-u_0)]\). Its mass length at infinity is \(-L\lim_{r\to\infty}r^2\partial_r b^4/2=L/8\) for \(r=|y|\). The inverse is \(S=(Q+\sqrt{Q^2+4I})/2\). For \(R=S^{-1}\), \(B=S_s\), \(C=S_{ss}\), one has \(P=B+RBR\), \(P_s=C+RCR-2RBRBR\), \(H_{ss}=SC+CS+2B^2\).""")
assume(r"""Evaluate \(\kappa T_{ij}\) as \(G_{ij}\) with \(\partial_t^2h\) replaced by \(b^4H_{ss}/L^2\) computed with \(P_s=\Delta_y Q/16-2P-Q\). Take \(\kappa T_{0\mu}=G_{0\mu}\) on each slice.""")
consequence('221 225 227',r"""An acceleration change \(Y\) leaves \(G_{0\mu}\) unchanged and changes \(2N^2G_{ij}\) by \(Y-h\,\mathrm{tr}_h Y\), invertible in three dimensions. The maps \(C\mapsto SC+CS\) and \(C\mapsto C+RCR\) have strictly positive factors in an eigenbasis of \(S\). Invertibility forces the prescribed wave law. Thus all ten field equations hold in each history. Applying \({\cal J}\) to each residual gives zero. Density and flux are reconstructed.""")
consequence('225 226',r"""The field \(U=e^sQ\) solves \(U_{ss}=\Delta_y U/16\). Fourier modes oscillate at \(|\xi|/4\) for spatial frequency \(\xi\). The zero frequency evolves linearly in \(s\). The linear map on \((Q,P)\) acts on every argument of a joint moment by multilinearity.""")

section('Stability and absence of trapping')
school()
consequence('226 227 228 229 230',r"""The wave estimate includes extra weight far away. This keeps weak disturbances smaller than the increasingly thin atmosphere. A smooth clock then excludes any closed surface on which both future light fronts have nonpositive expansion.""")
graduate()
consequence('225 226 227',r"""For \(s\ge0\) and smooth initial \(Q,P\) on \(\mathbb R^3\) use the finite norm \(\delta_0\) given by the sum of spatial \(L^2\) norms with weight \(W=w^5\) multiplying the fields and their derivatives through orders four and three respectively. Take \(E\) to be half the sum of squares of these weighted norms for \(U_s,\nabla_y U/4\) through order three. Integration by parts produces only the weight flux, with \(|\nabla\log W|\le5/2\). Hence \(E'\le5E/4\). Integrate \(U_s\) to control \(U\). Restoring \(e^{-s}\) bounds the evolved data norm by \(C_0 e^{-3s/8}\delta_0\), for a constant \(C_0\). Weighted derivatives of \(Q\) through spacetime order two are bounded pointwise by the same rate up to a constant, by spatial Sobolev embedding and the wave equation. Smooth matrix inversion transfers the estimate to \(h-b^4I\) with a constant depending on \(\delta_0\). The mass integral is unchanged.""")
consequence('224 226 227 228',r"""For small \(\delta_0\), \(I/2\le h\le2I\). Stress errors are bounded by \(\rho_0/10\) in bilinear operator norm in a static orthonormal frame by smoothness and the same weight. Future causal vectors normalized to time component one have spatial norm below two. The paired stress is at least \((1-4/45-5/10)\rho_0>0\). Coordinate speed \(1/4\) lies within the metric light cone.""")
consequence('226 229 230',r"""For the clock \(\tau=t-Lw/2\) the tangent graph has time component \(y\cdot v/(2w)\) for spatial vector \(v\). In each tangent two-plane choose orthonormal spatial projections with one perpendicular to \(y\). The Hessian of the clock scaled by \(Lw\) has background upper bounds \(-7/16,5/24\) on their lifts. Their squared lengths are \(b^4\) and at least \(3b^4/4\). Thus the induced scaled trace is at most \(-23/288\). The metric and connection estimates limit its change to \(1/24\) for sufficiently small data. At the minimum on a smooth compact spacelike two-surface without boundary, the intrinsic Laplacian is this unscaled trace plus the inner product of the past timelike gradient with the traced normal curvature vector. Nonpositive future expansions make that vector past causal or zero. The Laplacian would be negative, a contradiction.""")

section('The energy test and its scope')
school()
consequence('231 232 234',r"""We do not assume that word length measures energy. If a clock and the measured system share a fixed total and each has nonnegative energy, the system has a limited energy range. Exact exponential fading of a nonzero bounded signal conflicts with this closed-system interpretation.""")
graduate()
consequence('220 225 226 231 232',r"""At fixed amplitude the peak magnitude of the fourth spatial derivative of a localized sine grows as the fourth power of frequency on its plateau. The wave result has no frequency cutoff but restricts initial derivatives for the geometric guarantees. If \(m=\nu j+E_{\rm rest}\), \(\nu>0\), \(E_{\rm rest}\ge E_{\min}\), then \(j\le(m-E_{\min})/\nu\) for word length \(j\). The suffix can be arbitrarily long only if this energy accounting is relaxed. Unitary conjugation preserves operator norm, so a nonzero operator tending to zero in norm cannot be such a conjugation.""")
assume(r"""As a separate hypothesis use a clock and system with additive nonnegative energies totaling \(m\). At system energy \(E\) the clock bra supplies a phase \(e^{i(m-E)t}\).""")
consequence('231 232 234',r"""Remove the common phase. Use an inner product linear in the second argument. Let the resulting time-independent self-adjoint generator \(H_c\) have spectrum in \([0,m]\). For a normalized state \(\psi\) and bounded observable \(A_c\), the signal \(F(z)=\langle\psi,e^{iH_c z} A_c e^{-iH_c z}\psi\rangle\) is entire. In the upper half-plane \(e^{imz}F(z)\) is bounded by \(\|A_c\|\) because both exponentials after distributing the phase are contractions.""")
consequence('226 231 234',r"""If \(F\) is nonzero, take \(\eta>0\) with \(F(i\eta)\ne0\) and \(C>\|A_c\|\). Map the disk to the upper half-plane by \(z=i\eta(1+\zeta)/(1-\zeta)\) and set \(f=e^{imz}F(z)/C\). The circular mean of \(\log|f|\) is at least \(\log|f(0)|\) by removing interior zeros with factors of unit modulus on the circle and using harmonic averaging. Fatou's inequality for \(-\log|f|\) gives a finite integral of \(\log(C/|F(t)|)\) against \(\eta\,dt/[\pi(t^2+\eta^2)]\). A positive-time exponential bound on the signal forces a divergent logarithmic tail. The wave rate \(3/(8L)\) is therefore impossible for a nonzero signal of a fixed bounded observable under this clock hypothesis.""")
assume(r"""Fixed gravitational mass alone does not impose the clock hypothesis. A dynamical quantum metric, a universal energy law and general nonlinear stability with independent matter are \textbf{NOT COMPUTED}.""")

section('Checks, corrections and review')
school()
source('Verification procedure','Local six-language run',r"""Each program evaluated the same sequence of exact arithmetic instructions. Separate symbolic calculations checked key identities. Finite examples can expose mistakes in formulas. The global conclusions also require the mathematical arguments.""")
graduate()
correlation_topics=['First-letter effects','Joint compression and vacuum','Constraint covariance','Bell distributions','Static geometry and mass','Wave and moment transport','Weighted flux estimate','Matrix jets and Einstein tensor','Density and signal margins','Clock Hessian','Minimum and trace margin','Frequency and operator norm','Fixed energy bound','Higher metric moments','Clock phases and logarithm']
table([('Check','Calculation','Per run')]+[(str(i),correlation_topics[i-220],format(counts['rust'][i],',')) for i in range(220,235)],[computed([i]) for i in range(220,235)])
source('Local calculation '+correlation_commit,'Inputs and results',r"""Each of Rust, C, C++, Python, Ruby and Wolfram Language recorded \textbf{"""+format(sum(counts['rust'][i] for i in range(220,235)),',')+r"""} new comparisons and \textbf{"""+format(sum(counts['rust'][i] for i in range(1,235)),',')+r"""} in total. The deterministic calculation commit for twelve paths is\par \texttt{"""+correlation_commit+r"""}""")
source('Correction record','Local development and independent review',r"""I replaced an oversized instruction literal by checked multiplication and split a symbolic contraction test into the modulus identity and the sign of the exponent. Review clarified the Bell normalization and speed assumption. The code now checks the vacuum separately and derives the energy bound from the remainder floor. Review also clarified the limits of the plotted statistic and the fixed observable hypothesis. A separate curvature contraction was added. Review clarified the relevant covariances and the nine arithmetic samples. All six programs ran again.""")
source('Activity record','Reviewer assignments and replies',r"""Match /root/correlation\_terms for terminology and /root/correlation\_paper, /root/correlation\_record and /root/correlation\_master for independent text and ledger review. This is internal review.""")

section('Reproducing the calculation')
school()
source('Local verification','Purpose of the commands',r"""The first calculation runs all six implementations. The short Rust sequence shows how to run that implementation by itself. A local comparison of files cannot confirm publication to a remote server.""")
graduate()
level('Configured Mac')
source('Local toolchain','Project environment and exact arithmetic',r"""Start in the configured project root. The stream generator emits integer operations and comparisons. Each language implements the same verifier. The installed Wolfram kernel also checks the analytic expressions independently. No numerical time integrator was used.""")
for command in ['source my-venv/bin/activate','make check',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"','cd ../..','make check','make build',
                'scripts/Publish-and-Verify.command --preflight']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Local verification commands')))
level('Publication')
source('Git transport','Remote branch and comparison',r"""The initial attempt to read GitHub main failed during name resolution for github.com. The normal \texttt{scripts/Publish-and-Verify.command} invocation stages only the registered paths, requests validation of the exact candidate and checks the remote commit and files. A local preflight or calculation identifier is insufficient evidence of a push.""")
level('Interpretation')
source('Model choices','Limits of the evidence',r"""The measurement, initial profile assignments, background, slicing and stress response are postulates. The proofs use an explicit solution and inequalities for continuous variables. Comparison counts refer to individual arithmetic components. They cannot validate the postulates as physical laws.""")
correlation_record=body[:]


body=[]
section('Can the gravitational field itself be quantum?')
school()
consequence('235 238 239 240 241 248',r"""\textbf{Yes, in a restricted model.} One gravitational wave changes the length of a closed spatial direction. I represent that length by a positive operator. The wave and its rate of change do not commute. They act directly on quantum states. No initial measurement chooses a classical spacetime.""")
consequence('237 238 243 244 246',r"""A wave quantum costs energy. A boundary clock gives up exactly that amount when the quantum is created. Keeping the total fixed has a cost of its own. Two field operators can fail to commute even at points too far apart for light to travel between them.""")
graduate()
level('Results and scope')
assume(r"""Use four dimensions, signature \((-+++)\), light speed and reduced Planck constant one, Newton constant \(G>0\), zero cosmological constant and no electric charge. Impose two commuting spacelike symmetries and a single polarization. Compactify the axial direction with period \(\ell\), set \(g=G/\ell\), and fix the conical mass \(m>0\) with \(4gm<1\). The mass length \(M=Gm\) satisfies \(4M<\ell\). Allow an axial defect. Its auxiliary energy supplies a clock.""")
consequence('235 236 237 238 239 240 241 242 247',r"""I first reduce the Einstein and scalar equations. I quantize the remaining gravitational amplitude and matter together, using a projected creation rule and an explicit order for products. The reduced equations hold as operator identities. The diagonal metric components and their inverses are bounded at each positive radius. I prove uniform nonlinear stability estimates within that model.""")
consequence('237 244 246',r"""The mass is constant. It is the boundary charge of a conical end with a compact direction. This changes the boundary conditions from an isolated star with three noncompact spatial directions. The restricted generator is bounded, and a direct spacelike commutator rules out exact locality for these observables.""")
assume(r"""Stability for arbitrary four-dimensional perturbations, an unrestricted quantum constraint algebra and unification at all energies are \textbf{NOT COMPUTED}. No claim of historical priority is made.""")

section('An exact reduction of the Einstein equations')
school()
consequence('235 236',r"""Imagine a circular tube with its ends identified. The tube has two closed directions. One can stretch as the other shrinks. Their product fixes the area. The changing ratio is a gravitational wave. Additional scalar waves have their own initial data and contribute to the geometry.""")
graduate()
define(r"""Let \(T\) be auxiliary time, \(R>0\) the area coordinate, \(\theta\) an angle of period \(2\pi\) and \(z\) a coordinate of period \(\ell\). For real functions of \(T,R\) take
\[
 ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2 .
\]
The orbit area is \(2\pi\ell R\). Let \(q=(\psi,\chi,\sigma,\rho)\). Only the last three entries are matter. Each is a massless scalar multiplied by \(\sqrt{4\pi G}\).""")
assume(r"""Use the trace-reversed Einstein equation \(\mathrm{Ric}_{ab}=2\sum_{u=\chi,\sigma,\rho}\partial_a u\,\partial_b u\) and the scalar wave equations. The defect at \(R=0\) is a boundary condition. We impose the bulk equations at \(R>0\).""")
tested('235 236',r"""The equations for every component follow from the system
\[
 q_{TT}=q_{RR}+R^{-1}q_R,\qquad
 \gamma_R=R(|q_T|^2+|q_R|^2),\qquad \gamma_T=2R\,q_T\cdot q_R .
\]
Indeed the scalar divergence uses \(\sqrt{|\det{\bf g}|}\,{\bf g}^{RR}=R\) and its negative in time, where \({\bf g}\) denotes the spacetime metric. The wave equation gives \(\gamma_{RR}-\gamma_{TT}=|q_T|^2-|q_R|^2\). Substitution in Ricci cancels the gravitational terms and leaves precisely the three matter dyads. Each wave contributes additively.""")
consequence('235 236',r"""Differentiating \(\gamma_R\) in time and \(\gamma_T\) in radius gives the same result. Two normal projections of the field equations determine the radial and time derivatives of \(\gamma\). The other two momentum projections vanish by symmetry.""")

section('Where the constant mass resides')
school()
consequence('235 237 240',r"""A very large circle has less circumference than a flat circle at the same proper distance. The missing angle determines one mass for the whole space. The energy used to generate waves adds in a different way. The two quantities are related by an exponential.""")
graduate()
assume(r"""Take \(\psi\to0\), \(\gamma\to\gamma_\infty\) at large radius. Use the angle deficit divided by \(8\pi g\) as the mass convention. Introduce a boundary degree of freedom with nonnegative auxiliary energy \(p\) and impose \(\gamma(0)=4gp\). This is a proposed clock and defect model, with no derivation of a material string core.""")
tested('235 237 240',r"""The circumference divided by the large proper radius tends to \(2\pi e^{-\gamma_\infty}\). With auxiliary wave energy \(H=\int_0^\infty R(|q_T|^2+|q_R|^2)\,dR/(4g)\), integration yields
\[
 E=p+H,\qquad \gamma_\infty=4gE,\qquad
 m=\frac{1-e^{-4gE}}{4g},\qquad E=\frac{-\log(1-4gm)}{4g}.
\]
All histories in a sector have the same \(E\). Increasing the allowed mass without bound requires changing \(\ell\) across the family, for example \(\ell=8Gm\). At fixed \(\ell\) the mass is bounded.""")
figure('metric-mass','237 240',r"""\textbf{Two energy scales.} The horizontal axis gives total auxiliary energy in units of \(1/(4g)\). The vertical coordinate \(4gm\) approaches one from below. Each point is a different sector. Checks 237 and 240.""",r"""
\begin{tikzpicture}[x=2cm,y=3.5cm,font=\sffamily\small]
\foreach \y in {0,.25,.5,.75,1}{\draw[slate!22](0,\y)--(5,\y);\node[left] at(0,\y){\y};}
\draw[ink](0,1.06)--(0,0)--(5,0);
\foreach \x in {0,1,2,3,4,5}{\node[below] at(\x,0){\x};}
\draw[rust,dashed](0,1)--(5,1);
\draw[sea,very thick,domain=0:5,samples=100]plot(\x,{1-exp(-\x)});
\node[sea] at (3.25,.61){\(4gm=1-e^{-4gE}\)};
\node at (2.5,-.24){Total \(4gE\)};
\end{tikzpicture}""")

section('Which waves are quantized?')
school()
consequence('235 236 240',r"""Pair the gravitational wave with one scalar wave. Two more scalar waves make a second pair. The members of each pair are the real and imaginary parts of a single complex wave. Keeping one sign of frequency ties the members together. Each mode then contributes its frequency times the squared magnitude of its amplitude to the wave energy.""")
graduate()
assume(r"""Restrict to positive-frequency complex pairs \(F_0=\psi+i\chi\) and \(F_1=\sigma+i\rho\). This selects a subspace of classical data. Independent opposite-frequency modes are omitted. Normalize the amplitudes \(a_j(k)\), \(j=0,1\), by
\[
 F_j(T,R)=\sqrt{2g}\int_0^\infty J_0(kR)e^{-ikT}a_j(k)\,dk .
\]
Here \(k>0\) is radial wavenumber and \(J_\nu\) denotes the Bessel function of the first kind of order \(\nu\). Initially use smooth amplitudes supported away from both zero and infinity.""")
tested('236 240',r"""The Bessel equation gives the radial wave equation. A time derivative multiplies the kernel by \(-ik\). A radial derivative replaces \(J_0\) by \(-kJ_1\). The finite normalization identity for either \(\nu=0,1\) is
\[
 \int_0^R rJ_\nu(kr)^2\,dr
 =\frac{R^2}{2}[J_\nu(kR)^2-J_{\nu-1}(kR)J_{\nu+1}(kR)] .
\]""")
assume(r"""Use Fourier Plancherel on the plane with the unitary normalization \(1/(2\pi)\).""")
consequence('236 240',r"""Angular harmonics of orders zero and one reduce this identity to the isometries \(f\mapsto\int k J_\nu(kR) f(k)\,dk\) from \(L^2(k\,dk)\) to \(L^2(R\,dR)\). Indeed integration over the momentum angle gives \(2\pi i^\nu J_\nu(kR)\) times the spatial angular harmonic. Each derivative contributes \(2g\int k|a_j|^2dk\). Thus \(H=\sum_j\int k|a_j|^2dk\). No single plane wave was assigned a finite norm.""")

section('Second quantization with a boundary clock')
school()
consequence('237 238 239 248',r"""A creation operation adds a wave quantum and subtracts its energy from the clock. If a proposed operation exceeds either the available energy or a separate allowance for long waves, it gives zero. Reversing an allowed operation restores the clock energy.""")
graduate()
assume(r"""Start with symmetric Fock space over \(L^2((0,\infty),dk;\mathbb C^2)\) and a clock with measure \(dp\) on \(p>0\). On an occupation configuration \((k_i,j_i)\) let \(H=\sum_i k_i\). Change variable from \(p\) to \(E=p+H\) with Jacobian one. Select the direct integral fibre at the prescribed \(E\). The fibre norm is conditional. A delta function in total energy has no finite norm in the ambient space.""")
define(r"""Fix \(B\ge1\) and use the diagonal projection \(P\) on wave Fock space defined by
\[
 H<E,\qquad C=\sum_i\sqrt{k_i/E}\le B .
\]
On \({\cal K}=P{\cal F}\) put \(p=EI-H\). Here \({\cal F}\) is wave Fock space and \(I\) denotes the appropriate identity. The second restriction is a new postulate to control soft quanta of small \(k\).""")
tested('238 239 248',r"""For ordinary bosonic annihilation \(a(f)\) smeared by a two-component test function \(f\), define \(b(f)=P a(f)P\), \(b^\dagger(f)=P a^\dagger(f)P\). The admissible set is closed under removal. On finite-particle vectors in \({\cal K}\)
\[
 [b(f),b^\dagger(h)]=\langle f,h\rangle I-P a(f)(I-P)a^\dagger(h)P .
\]
The inner product is linear in \(h\). In the energy representation adding wavenumber \(k\) increases \(H\) by \(k\) and decreases \(p\) by \(k\). Thus it preserves \(p+H\) on the fibre.""")
consequence('237 238 241',r"""Choose relative clock phase \(e^{ipT}\). Removing \(e^{iET}\) leaves the unitary \(e^{-iHT}\). Ordinary evolution by \(mI\) alone gives just a common phase. The clock prescription defines the time used here.""")

section('Why introduce a soft allowance?')
school()
consequence('238 239 243',r"""Energy alone limits the cost of the waves, but a large number of very inexpensive quanta can build up a large change in the logarithm of length. The extra rule charges more for a low frequency relative to its energy. The number of quanta can still grow without bound.""")
graduate()
consequence('239 243',r"""Temporarily remove the soft restriction on \(C\). Fix \(R>0\), \(T=0\), and \(0<\epsilon<E\) with \(\epsilon R\le1\). On each disjoint band \(I_j=[\epsilon4^{-j}/2,\epsilon4^{-j}]\), \(j\ge1\), use the normalized constant packet in channel zero. Prepare \((|N_j\rangle+|N_j-1\rangle)/\sqrt2\) per packet, where
\[
 N_j=\left\lfloor\frac{4^j}{4j^2}\right\rfloor .
\]
Take finite products through \(j=J\). Every component has energy at most \(\epsilon\sum_{j\ge1}1/(4j^2)=\epsilon\pi^2/24<E\). The inequality \(4^j\ge4j^2\) follows by induction. The floor therefore leaves at least half the unrounded value.""")
consequence('239 241 243 244',r"""The mean lowering amplitude is \(\sqrt{N_j}/2\). Since \(J_0(kR)\ge3/4\), each band contributes at least \(3\sqrt{2g}\sqrt{N_j|I_j|}/8\) to the real field with the normalization above. But \(\sqrt{N_j|I_j|}\ge\sqrt\epsilon/(4j)\). The means grow without limit as \(J\) increases. This refutes a uniform absolute field bound under the energy cut alone.""")
consequence('238 239',r"""With the new restriction one may still place \(n\ge2\) particles in a packet supported below \(E/n^2\). Then \(H<E/n\) and \(C\le1\). No fixed maximum particle number was introduced.""")
figure('metric-budget','238 239 243',r"""\textbf{Cost per quantum.} For fraction \(x=k/E\), energy uses \(x\) and the additional sum uses \(\sqrt{x}\). Checks 238, 239 and 243.""",r"""
\begin{tikzpicture}[x=8.6cm,y=2.65cm,font=\sffamily\small]
\foreach \y in {0,.5,1}{\draw[slate!20](0,\y)--(1,\y);\node[left] at (0,\y){\y};}
\draw[ink](0,1)--(0,0)--(1,0);
\foreach \x in {0,.25,.5,.75,1}{\node[below] at(\x,0){\x};}
\draw[sea,very thick,domain=0:1,samples=100]plot({\x*\x},\x);
\draw[rust,very thick](0,0)--(1,1);
\node[sea] at (.14,.84){\(\sqrt{x}\)};
\node[rust] at (.81,.24){\(x\)};
\end{tikzpicture}""")

section('A gravitational operator and its momentum')
school()
consequence('239 241',r"""The quantum operator \(\psi\) measures the logarithm of the axial length relative to its reference value. A second operator gives the rate of change of that logarithm times a known factor. Even in the empty state, interchanging their order changes the result. A random choice of two classical numbers could never do that.""")
graduate()
define(r"""Use the same wave integral with \(a_j(k)\) replaced by the projected annihilation distribution \(b_j(k)\). All kernels now have \(0<k<E\). Set \(\psi=(F_0+F_0^\dagger)/2\), \(\chi=(F_0-F_0^\dagger)/(2i)\) and define \(\sigma,\rho\) from \(F_1\) in the same way. Use the reduced momentum convention \(\Pi_\psi=R\psi_T/(2g)\). This is the velocity momentum of the real wave before imposing the pairing restriction. We do not assume an unprojected canonical commutator.""")
consequence('236 238 239',r"""For a unit vector \(\xi\), the occupation formula gives \(\sum_j\int\sqrt{k/E}\,\|b_j(k)\xi\|^2dk=\langle C\rangle_\xi\le B\). Angular averaging gives \(|J_0|\le1\). Weighted Cauchy--Schwarz and \(\int_0^E\sqrt{E/k}\,dk=2E\) yield
\[
 \|\psi\|\le\|F_0\|\le 2\sqrt{gEB}=:D .
\]
The same bound times \(E^n\) controls a derivative of total order \(n\), using the angular integral for spatial derivatives. This defines bounded fields on the whole fibre.""")
tested('238 239 241 244',r"""Every single quantum below \(E\) fits. In the vacuum \(\Omega\), only lowering after raising contributes to a two-point function. Hence
\[
 \langle\Omega,[\psi(T,R),\Pi_\psi(T,R)]\Omega\rangle
 =\frac{iR}{2}\int_0^E kJ_0(kR)^2\,dk\ne0 .
\]
The integral is positive near zero frequency for every \(R>0\). The actual axial length is \(\ell e^\psi\). Commutation of that bounded positive length with the momentum would also imply commutation of its logarithm by functional calculus.""")

section('Solving the quantum radial and time constraints')
school()
consequence('236 238 240',r"""The wave contributes energy at each radius and carries it between radii. I use an operator square for the local energy. Its integral plus the clock contribution has exactly the same value far away for every quantum state in the sector.""")
graduate()
assume(r"""Choose the following operator order after reduction. Put \(A_j=\partial_T F_j\), \(D_j=\partial_R F_j\), and define
\[
 {\cal U}=R\sum_j(A_j^\dagger A_j+D_j^\dagger D_j),\qquad
 {\cal V}=R\sum_j(A_j^\dagger D_j+D_j^\dagger A_j).
\]
This is a choice of normal order for the paired fields. It agrees with the complex norm and flux for commuting classical amplitudes.""")
tested('236 238 240',r"""The wave equation implies \(A_{j,T}=D_{j,R}+D_j/R\), \(D_{j,T}=A_{j,R}\). The product rule in the displayed order gives \(\partial_T{\cal U}=\partial_R{\cal V}\). In particular \({\cal U}\pm{\cal V}=R\sum_j(A_j\pm D_j)^\dagger(A_j\pm D_j)\ge0\). Define
\[
 \Gamma(T,R)=4g(EI-H)+\int_0^R{\cal U}(T,r)\,dr .
\]
As the flux starts at zero and \(H\) is constant in relative time, \(\Gamma_R={\cal U}\) and \(\Gamma_T={\cal V}\).""")
consequence('236 237 238 239 240',r"""For each \(\xi\) apply the two radial isometries to the vector-valued functions \(b_j(k)\xi\). Removal stays inside the fibre. Thus
\[
 \int_0^\infty\langle\xi,{\cal U}\xi\rangle\,dR
 =4g\sum_j\int k\|b_j(k)\xi\|^2dk=4g\langle\xi,H\xi\rangle .
\]
Polarization and positivity give \(0\le\Gamma\le4gE I\). The increasing integral tends strongly to \(4gH\), since the bounded positive tail squared is at most \(4gE\) times the tail. Thus \(\Gamma_\infty=4gE I\) and the mass operator is \(mI\).""")

section('Positive lengths and operator ordering')
school()
consequence('239 240 241 247',r"""The model assigns a positive length to every spatial direction. Products of the operators need care. Differentiating a product means inserting the derivative in each position. Putting it only at the two ends can change the answer.""")
graduate()
define(r"""Reconstruct the diagonal metric using the indicated exponentials of self-adjoint operators,
\[
 {\bf g}_{TT}=-e^{2(\Gamma-\psi)},\quad
 {\bf g}_{RR}=e^{2(\Gamma-\psi)},\quad
 {\bf g}_{\theta\theta}=R^2 e^{-2\psi},\quad {\bf g}_{zz}=e^{2\psi}.
\]
Each exponential of a difference is evaluated as a single function of that difference.""")
consequence('237 239 240 241',r"""After removing the angular coordinate factor \(R^2\), the positive magnitudes and their inverses have norm at most \(e^{8gE+2D}\). The product of the angular and axial components is exactly \(R^2 I\). At large \(R\) the bound on \(F_0\) can retain \(|J_0(kR)|^2\) in the integrable weight \(\sqrt{E/k}\). For fixed \(k>0\) this Bessel function tends to zero by its angular integral, after changing variable to the cosine and using Fourier decay for integrable functions. Dominated convergence therefore gives \(\psi\to0\) in norm. The conical limit is consistent with the boundary charge.""")
tested('247',r"""For a differentiable operator \(X\) with derivative \(Y\), the identity
\[
 \tfrac32(X^2Y+YX^2)-(X^3)'=\tfrac12[X,[X,Y]]
\]
has a nonzero right side for \(X=\mathrm{diag}(1,-1)\) and \(Y\) the two-state swap. This example tests a proposed order of factors in the chain rule. A specific quantum Einstein anomaly is outside this calculation.""")
assume(r"""The operator equations are the ordered, symmetry-reduced equations. Equality to a separately quantized four-dimensional Einstein tensor, and closure of an unreduced algebra of four local gauge constraints, are \textbf{NOT COMPUTED}.""")

section('Nonlinear stability for arbitrary states on the fibre')
school()
consequence('239 240 242',r"""I compare two full sets of wave amplitudes and follow them for any length of time. The distance between the waves is unchanged. The nonlinear change in the reconstructed geometry stays bounded by a constant times the initial difference. The waves need not die away.""")
graduate()
define(r"""Write \({\cal A}\xi=(b_j(k)\xi)_j\), an operator into vector-valued functions of \(k\). For any such map \(Z\), let \(\|Z\|_h\) and \(\|Z\|_c\) be its operator norms into \(L^2\) with weights \(k\) and \(\sqrt{k/E}\), respectively. Compare maps \({\cal A},\widetilde{\cal A}\) on a common space with output supported in \(0<k<E\). Use energies \(H={\cal A}^* k{\cal A}\) in quadratic form notation and \(\widetilde H\). Both maps obey the same bounds \(\sqrt E,\sqrt B\). Denote the two norms of their difference by \(d_h,d_c\).""")
consequence('236 238 239 240 241 242',r"""Evolve both maps by multiplication by \(e^{-ikT}\), preserving both difference norms. For the projected annihilators this is Heisenberg evolution because removal lowers \(H\) by \(k\). For general maps we only estimate the reconstruction under this phase law. The field estimate gives \(\|\delta\psi\|\le2\sqrt{gE}\,d_c\). Let \(Z_R\) map a vector to both derivative fields on radii above \(R\), with measure \(r\,dr\) and both species included. The radial isometries give
\[
 \|Z_R\|\le2\sqrt{gE},\quad \|\delta Z_R\|\le2\sqrt g\,d_h,\qquad
 \Gamma=4gE I-Z_R^*Z_R.
\]
Subtract the two squares, changing one factor at a time. Then \(\|\delta\Gamma\|\le8g\sqrt E\,d_h\). The weaker constant \(16g\sqrt E\) also follows by estimating the clock and interior terms separately.""")
consequence('239 240 242',r"""For bounded self-adjoint \(X,Y\), integrate the derivative of \(e^{(1-v)X}e^{vY}\) from zero to one. The exponential difference is at most \(e^{\max(\|X\|,\|Y\|)}\|X-Y\|\). Each normalized metric magnitude and its inverse therefore differs by at most
\[
 e^{8gE+2D}\big(16g\sqrt E\,d_h+4\sqrt{gE}\,d_c\big)
\]
for all \(T,R\). These are conditional estimates on admissible input maps, with fixed \(g,E,B\).""")

section('What is stable and what can still change?')
school()
consequence('239 240 242 248',r"""The gravitational and matter modes both draw from the clock. Suppose each of two quanta costs more than half the available energy but less than the whole amount. Either fits alone. They cannot fit together. The order of removing one and adding the other matters.""")
graduate()
consequence('238 239 240 242',r"""Within the given dynamics, any two density operators \(\varrho_1,\varrho_2\) on the fibre retain their trace distance under unitary evolution. Indeed conjugation leaves singular values unchanged. For every normalized metric magnitude \(O\) just bounded, if \(\|A\|_1=\mathrm{Tr}\sqrt{A^\dagger A}\), trace duality gives
\[
 |\mathrm{Tr}[(\varrho_1-\varrho_2)O(T,R)]|
 \le e^{8gE+2D}\|\varrho_1-\varrho_2\|_1 .
\]
Together with the previous estimate this controls changes in preparations and wave amplitudes. The constants need not be uniform as the mass approaches its upper limit or \(B\) grows.""")
level('A matter and gravity commutator')
tested('238 248',r"""Take normalized packets \(f,h\) in channels zero and one, each supported in \(E/2<k<E\). Write \(|f\rangle=b^\dagger(f)\Omega\) and likewise for \(h\). The two-particle state is forbidden. Orthogonality and the vacuum rule give
\[
 [b(f),b^\dagger(h)]|f\rangle=-|h\rangle .
\]
The first order of operations attempts a forbidden creation. The other removes \(f\) first and frees the required amount. This is the effect of projection onto a common energy sector.""")
assume(r"""No matter scattering amplitude is inferred from that commutator. Formation of the defect, evolution out of cylindrical symmetry, a second gravitational polarization and general nonlinear stability for independent four-dimensional initial data are \textbf{NOT COMPUTED}.""")

section('A spacelike commutator that survives')
school()
consequence('235 241 244',r"""The vacuum gives a direct test of locality. Choose different cylindrical orbits and leave too little time for light to travel between them. The two orders of the field operators give different vacuum averages. This is a failure of exact spacelike commutativity for the proposed field.""")
graduate()
tested('235 238 241 244',r"""Use radii \(0<R<S\), a positive delay \(t<S-R\), and \(ES\le1\). The two orbits are spacelike separated in the classical cylindrical ansatz since causal curves satisfy \(|dR|\le|dT|\). The one-particle contribution gives
\[
 \langle\Omega,[\psi(0,R),\psi(t,S)]\Omega\rangle
 =ig\int_0^E J_0(kR)J_0(kS)\sin(kt)\,dk .
\]""")
consequence('236 241 244',r"""The angular mean of \(\cos(x\cos\theta)\) equals \(J_0(x)\). Expand the cosine and keep the constant Fourier term \(\binom{2j}{j}/4^j\) of \(\cos^{2j}\theta\). The resulting coefficient of \(x^{2j}\) is \((-1)^j/[4^j(j!)^2]\). For \(0\le x\le1\), \(\cos v\ge1-v^2/2\) gives \(J_0(x)\ge1-x^2/4\ge3/4\). Integrating the cosine bound gives \(\sin x\ge x-x^3/6\ge x/2\). Therefore
\[
 \boxed{\ |\langle\Omega,[\psi(0,R),\psi(t,S)]\Omega\rangle|
 \ge 9gE^2t/64>0 .\ }
\]
Commuting positive axial metric components would have commuting logarithms. This test therefore also rules out commutativity of those components.""")
figure('metric-locality','241 244',r"""\textbf{A strict lower bound.} Divide the commutator magnitude by \(gE\). The plotted bound holds for \(ER=1/4,\ ES=1\) and \(0<Et<3/4\). The dashed line marks null separation. Checks 241 and 244.""",r"""
\begin{tikzpicture}[x=12cm,y=24cm,font=\sffamily\small]
\foreach \y in {0,.05,.10}{\draw[slate!22](0,\y)--(.75,\y);\node[left] at(0,\y){\y};}
\draw[ink](0,.12)--(0,0)--(.75,0);
\foreach \x in {0,.25,.5,.75}{\node[below] at(\x,0){\x};}
\draw[sea,very thick](0,0)--(.75,.10546875);
\draw[rust,dashed](.75,0)--(.75,.119);
\filldraw[fill=white,draw=sea](.75,.10546875) circle(2pt);
\node[sea] at (.20,.083){\(9Et/64\)};
\node at (.375,-.031){Delay \(Et\)};
\end{tikzpicture}""")

section('Why changing the weights cannot restore locality')
school()
consequence('239 241 244 246',r"""A finite energy band forces strong smoothness in time. If the commutator vanished for an open time interval for every pair of distinct radii, it would vanish for all times for each pair. Bringing the radii together would then erase the quantum effect we calculated.""")
graduate()
assume(r"""Consider a time-independent bounded self-adjoint generator \(H\), bounded observables \(A_R\) depending continuously on \(R>0\) in operator norm, and \(A_R(t)=e^{iHt}A_R e^{-iHt}\). Require \([A_R,A_S(t)]=0\) whenever \(|t|<|R-S|\).""")
consequence('241 244 246',r"""For fixed distinct radii, each matrix element of
\[
 [A_R,e^{iHz}A_S e^{-iHz}]
\]
is analytic on the entire complex plane. Indeed the power series for the two exponentials converge in norm, or one can bound the \(n\)th iterated commutator with \(H\) by \((2\|H\|)^n\|A_S\|\). Vanishing on the stated open real interval forces every coefficient of the Taylor series at zero to vanish. Thus the commutator is zero at every time.""")
consequence('239 241 246',r"""Send \(S\) to \(R\) at fixed real time. Norm continuity gives \([A_R,A_R(t)]=0\). Differentiating at zero yields
\[
 [A_R,i[H,A_R]]=0 .
\]
For \(A_R=\psi(0,R)\) the derivative bound supplies continuity and the vacuum momentum calculation contradicts this identity. Changing the weights cannot restore locality while preserving these hypotheses and the nonzero commutator with the time derivative.""")
level('Limits of the obstruction')
consequence('237 238 244 246',r"""The hypothesis \(0\le H\le E I\) here comes from the nonnegative clock energy and the additive auxiliary energy split. Constant physical mass by itself need not imply it. The argument concerns continuous families of bounded orbit observables. It proves no impossibility theorem for unbounded fields, different clocks or other notions of localization.""")

section('A geometric test and the remaining limits')
school()
consequence('235 245',r"""Classically an outgoing radial flash increases the product of the two orbit lengths. There is a stronger test for a surface that bends around the cylinder. At its earliest outgoing clock reading, the surface cannot have both future light fronts shrinking. The proof needs a smooth spacetime outside the axis.""")
graduate()
define(r"""In any classical metric of the stated form, put \(u=T-R\) and \(c_*=\gamma-\psi\). For a smooth compact spacelike two-surface without boundary let \({\cal H}\) denote the trace of the normal part of \(\nabla_XY\) on tangents. A weakly future trapped surface has \(-{\bf g}(k,{\cal H})\le0\) for both future null normals \(k\).""")
consequence('235 245',r"""The gradient \(\nabla u=-e^{-2c_*}(\partial_T+\partial_R)\) is past null. Its Hessian annihilates this gradient by differentiation of the null norm. Any spacelike two-plane in \(\ker du\) projects invertibly onto the two orbit directions since the discarded direction is null. Adding multiples of that null direction changes neither the induced metric nor the restricted Hessian. Their trace is therefore
\[
 \mathrm{tr}_{\rm plane}\nabla^2u
 =-e^{-2c_*}(\partial_T+\partial_R)\log R=-e^{-2c_*}/R .
\]
Here \(R\) is the orbit area factor. At the minimum of \(u\) on the surface the tangent plane lies in the kernel. If both expansions were nonpositive, \({\cal H}\) would be past causal or zero by decomposition in the two future null normals. The intrinsic Laplacian would then be at most this negative trace, contradicting a minimum. This excludes such weakly trapped classical surfaces entirely in \(R>0\).""")
assume(r"""A quantum definition and exclusion of trapped surfaces, removal of the axial defect, and consequences for spherical collapse are \textbf{NOT COMPUTED}.""")
level('Verdict')
consequence('235 237 238 239 240 241 242 244 246 247',r"""The gravitational degree of freedom is quantum. The mass stays fixed and the reduced evolution is stable in explicit norms. Exact spacelike commutativity fails. The construction supplies neither general nonlinear stability nor a relativistic quantum theory of gravity at every energy.""")
metric_study=body[:]

body=[]
section('Provenance of the gravitational reduction')
school()
source('Problem statement','Requested fixed mass and quantum gravity',r"""I sought a model where the length of a spatial direction is itself a quantum observable. I chose a cylindrical geometry and a boundary clock. These choices restrict the physical problem. No web or literature search was performed. I make no historical priority claim.""")
consequence('235 236 237',r"""The spacetime has two closed directions. Their area is fixed by the radius, but a gravitational wave can stretch one direction and shorten the other. Distant circles measure one total mass through their missing angle.""")
graduate()
assume(r"""Use signature \((-+++)\), light speed and reduced Planck constant one, Newton constant \(G>0\), zero cosmological constant and no electric charge. Let \(T\) be auxiliary time, \(R>0\) the area coordinate, and \(\theta,z\) periodic with periods \(2\pi,\ell\). Write \(g=G/\ell\) and keep \(m>0,\ 4gm<1\) fixed. Define the mass length \(M=Gm\). Put
\[
 ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2.
\]
Use the trace-reversed Einstein equation with source \(2\sum_{u=\chi,\sigma,\rho}du\otimes du\), where each \(u\) is a massless scalar multiplied by \(\sqrt{4\pi G}\).""")
tested('235 236',r"""For \(q=(\psi,\chi,\sigma,\rho)\) take \(q_{TT}=q_{RR}+q_R/R\), \(\gamma_R=R(|q_T|^2+|q_R|^2)\), \(\gamma_T=2R\,q_T\cdot q_R\). Substitution gives the required Ricci tensor, and the two mixed derivatives of \(\gamma\) agree.""")
assume(r"""Choose an axial defect with clock energy \(p\ge0\), \(\gamma(0)=4gp\). Define conical mass by the asymptotic deficit angle divided by \(8\pi g\).""")
consequence('235 237 240',r"""With \(H=\int_0^\infty\gamma_R\,dR/(4g)\), set \(E=p+H\). For vanishing asymptotic \(\psi\), \(\gamma_\infty=4gE\) gives \(m=(1-e^{-4gE})/(4g)\). This is an end with one compact direction and a mass ceiling at fixed \(\ell\).""")

section('Provenance of the quantum rule')
school()
consequence('237 238 239 243 248',r"""The clock gives up energy when a wave quantum appears. A separate allowance limits the combined effect of low frequencies while permitting arbitrarily many quanta. All states have the same mass. The clock and waves divide the auxiliary energy between them.""")
graduate()
assume(r"""Retain two positive-frequency complex pairs \(F_0=\psi+i\chi\), \(F_1=\sigma+i\rho\). Use symmetric Fock space over two copies of \(L^2(dk)\), \(k>0\). The energy \(H=\sum k_i\) counts all wave modes. Include clock measure \(dp\) for \(p>0\) and fix a fibre of \(E=p+H\) by this linear change of variable. Define the projection \(P\) by
\[
 H<E,\qquad C=\sum_i\sqrt{k_i/E}\le B,\qquad B\ge1 .
\]
Use \(e^{ipT}\) as relative clock phase.""")
consequence('237 238 241',r"""Removing \(e^{iET}\) leaves \(e^{-iHT}\) since \(p=E-H\).""")
tested('238 248',r"""For the ordinary annihilator \(a(f)\) on a packet \(f\), put \(b(f)=P a(f)P\). Removal remains allowed. On finite-particle vectors in the retained space, with \(I\) the identity on the indicated space (full Fock space in \(I-P\)),
\[
 [b(f),b^\dagger(h)]=\langle f,h\rangle I-P a(f)(I-P)a^\dagger(h)P .
\]
For normalized packets in different channels supported above \(E/2\) and below \(E\), this commutator sends the single \(f\) state to minus the single \(h\) state. Both cannot be created together.""")
consequence('238 239 243 244',r"""To see the need for a soft bound, omit \(C\le B\). Take bands \([\epsilon4^{-j}/2,\epsilon4^{-j}]\), \(j=1,\ldots,J\), with \(0<\epsilon<E\) and \(\epsilon R\le1\). In channel zero use normalized constant packets and superpose occupations \(n_j=\lfloor4^j/(4j^2)\rfloor\) and \(n_j-1\) with equal positive amplitudes. Energy stays below \(\epsilon\pi^2/24\). The lowering expectation is \(\sqrt{n_j}/2\). At \(T=0\), the real field with kernel \(\sqrt{2g}J_0(kR)\) receives a positive contribution at least \(3\sqrt{2g\epsilon}/(32j)\). The harmonic sum diverges. With the cut one can still put \(n\) quanta below \(E/n^2\).""")

section('Provenance of the metric and stability bound')
school()
consequence('236 239 240 241 242',r"""I form the gravitational length directly from wave operators. At each radius I subtract the exterior wave contribution from a constant to control one metric exponent. A separate estimate controls the wave itself. The bound holds at every time without requiring the waves to fade away.""")
graduate()
define(r"""Use the Bessel function \(J_\nu\) of order \(\nu\), the projected annihilation distribution \(b_j(k)\), and set
\[
 F_j=\sqrt{2g}\int_0^E J_0(kR)e^{-ikT}b_j(k)\,dk .
\]
Real and imaginary parts mean \((F+F^\dagger)/2\) and \((F-F^\dagger)/(2i)\). Set \(A_j=F_{j,T}\), \(D_j=F_{j,R}\). Adopt the ordered density \({\cal U}=R\sum(A_j^\dagger A_j+D_j^\dagger D_j)\) and flux \({\cal V}=R\sum(A_j^\dagger D_j+D_j^\dagger A_j)\).""")
assume(r"""Use the radial Fourier isometries of orders zero and one with measures \(k\,dk\) and \(R\,dR\). Exponentiate each bounded self-adjoint exponent as a whole.""")
consequence('236 237 238 239 240',r"""The Bessel equation gives the radial wave law, implying \({\cal U}_T={\cal V}_R\). The isometries give \(\int_0^\infty{\cal U}\,dR=4gH\). Thus \(\Gamma=4g(EI-H)+\int_0^R{\cal U}\,dr\) obeys both reduced constraints and tends strongly to \(4gE I\). Weighted Cauchy--Schwarz gives \(\|\psi\|^2\le2gB\int_0^E J_0(kR)^2\sqrt{E/k}\,dk\). The integral tends to zero by dominated convergence since \(J_0\) is bounded by one and decays at infinity. Thus the boundary mass is \(mI\).""")
consequence('239 240 242',r"""On a common space compare the maps supported in \(0<k<E\), \(\xi\mapsto(b_j(k)\xi)_j\) in the two weighted \(L^2\) operator norms with weights \(k,\sqrt{k/E}\). Their norms are at most \(\sqrt E,\sqrt B\). Write \(d_h,d_c\) for norms of the difference. The prescribed phases \(e^{-ikT}\) preserve both. Weighted Cauchy--Schwarz gives \(\|\psi\|\le D=2\sqrt{gEB}\), \(\|\delta\psi\|\le2\sqrt{gE}d_c\). The derivative map on radii above \(R\) has norm at most \(2\sqrt{gE}\) and changes by at most \(2\sqrt g d_h\). Subtracting its operator squares gives \(\|\delta\Gamma\|\le8g\sqrt E d_h\).""")
consequence('239 240 242',r"""For each normalized metric magnitude, removing the angular \(R^2\) factor, integrate the exponential difference along \(e^{(1-v)X}e^{vY}\) for its two exponents \(X,Y\). The uniform change is at most \(e^{8gE+2D}(16g\sqrt E\,d_h+4\sqrt{gE}\,d_c)\).""")

section('Locality, ordering and geometric limits')
school()
consequence('241 244 246',r"""Reversing a product of operators can change its vacuum average. For a wave and its momentum this is a quantum effect. For two fields outside light contact it violates spacelike commutativity.""")
graduate()
tested('238 239 241 244',r"""For the vacuum \(\Omega\) and reduced momentum \(\Pi=R\psi_T/(2g)\), the expected equal-event commutator is \(iR\int_0^E kJ_0(kR)^2dk/2\ne0\). For \(0<R<S\), \(ES\le1\), and \(0<t<S-R\), the expected commutator of \(\psi(0,R)\) with \(\psi(t,S)\) is
\[
 ig\int_0^E J_0(kR)J_0(kS)\sin(kt)\,dk .
\]
Angular averaging of the cosine yields \(J_0(x)\ge1-x^2/4\). For \(0\le x\le1\), \(\sin x\ge x/2\). The magnitude is at least \(9gE^2t/64\).""")
consequence('239 241 244 246',r"""With bounded \(H\), the relative time evolution of a bounded operator extends analytically to all complex times by the exponential series. If every pair of distinct radii had an open spacelike interval of commutativity, each pair would commute at all times. Taking the radii together by norm continuity and differentiating would contradict the momentum commutator.""")
tested('247',r"""For \(Y=X'\) the difference \(\tfrac32(X^2Y+YX^2)-(X^3)'\) is \([X,[X,Y]]/2\). Reduction followed by ordering therefore needs its own justification before identification with a quantized four-dimensional tensor.""")
consequence('235 245',r"""For the classical metric, the null clock \(T-R\) has Hessian annihilating its gradient. Any spacelike two-plane tangent to a level of that clock projects invertibly onto the orbit directions since the kernel of projection there is null. The Hessian trace is \(-e^{-2(\gamma-\psi)}/R\) from the area factor \(R\). Use the trace of the normal part of \(\nabla_X Y\) as mean curvature vector. If both future expansions are nonpositive it is past causal or zero. At a minimum on a compact spacelike surface without boundary the tangent plane lies in the clock level. The intrinsic Laplacian is the negative trace value plus a nonpositive inner product, a contradiction away from the axis.""")
assume(r"""A smooth replacement for the defect, a quantum trapped-surface theorem, general stability and unification at all energies are \textbf{NOT COMPUTED}.""")

section('Execution and independent review')
school()
source('Local arithmetic record','Procedure',r"""All six programs evaluated the same exact integer instructions. Independent symbolic calculations tested key equations. The proofs also use continuous mathematics. A finite test cannot establish a result for every state by itself.""")
graduate()
metric_topics=['Cylindrical Einstein equations','Wave and flux identities','Conical mass','Projected creation rule','Soft allowance','Radial energy integral','Vacuum and momentum','Nonlinear stability estimates','Soft packet sequence','Spacelike lower bound','Null screen trace','Time analyticity','Ordering test','Two species and one budget']
table([('Check','Test','Per run')]+[(str(i),metric_topics[i-235],format(counts['rust'][i],',')) for i in range(235,249)],[computed([i]) for i in range(235,249)])
source('Evidence '+metric_commit,'Local input and result commit',r"""Rust, C, C++, Python, Ruby and Wolfram Language each recorded \textbf{"""+format(sum(counts['rust'][i] for i in range(235,249)),',')+r"""} new comparisons and \textbf{"""+format(sum(counts['rust'][i] for i in range(1,249)),',')+r"""} in total. The deterministic identifier for the twelve calculation paths is\par \texttt{"""+metric_commit+r"""}""")
source('Review corrections','Arithmetic and symbolic scope',r"""The initial examples reached only one budget. I added independent boundary cases, the projected two-species test, the null screen contraction and finite Bessel norm checks. I checked the angular series coefficients and simplified the screen trace over a common denominator. Review led to tests of trace duality and of the condition that each packet cost lies between half and all the available energy. All six programs ran again.""")
source('Reviewer assignments','Conversation activity record',r"""Match /root/metric\_terms for terminology and /root/metric\_paper, /root/metric\_record and /root/metric\_master for text and ledger review. Review also clarified the logarithmic rate, soft allowance, energy split, operator domains, the full identity in the discarded projection, dependence on every distinct pair of radii and restriction of tangent planes to a null level. These are internal reviews.""")

section('Reproduction and interpretation')
school()
source('Local execution','Purpose',r"""The full verification runs all six programs. The additional Rust commands show how to repeat one implementation. The local preflight compares every registered file without contacting the remote server.""")
graduate()
level('Configured Mac')
source('Toolchain','Exact arithmetic and symbolic evaluation',r"""Start at the project root. Use the installed local Wolfram kernel and the project Python environment. The generator emits integer instructions. The Wolfram program additionally derives the four-dimensional Ricci tensor and evaluates symbolic identities. No numerical time integration was used.""")
for command in ['source my-venv/bin/activate','make check',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"','cd ../..','make check','make build',
                'scripts/Publish-and-Verify.command --preflight']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Local verification commands')))
level('Evidence boundaries')
source('Verification scope','Program versus proof',r"""The finite integer tests include 31 sets of local metric derivatives and a projected two-mode space. The symbolic tests include Bessel coefficients through degree twenty, the derivative of each finite radial norm and the trace under an arbitrary invertible screen projection. Infinite-space isometries, functional calculus and the analytic identity principle enter the proofs separately.""")
level('Publication')
source('Git transport','Remote verification',r"""The initial query for main failed to resolve github.com. On a networked Mac the standard \texttt{scripts/Publish-and-Verify.command} stages registered paths, requests validation on the exact candidate and checks the remote files. Local success alone does not establish a remote update.""")
metric_record=body[:]


body=[]
section('Which gravitational observables commute?')
school()
consequence('249 250 253 254 261 262',r"""A gravitational wave changes the length of a closed direction in space. I give that wave and each matter wave its own quantum oscillator at every frequency. Adding a quantum debits the clock by the same energy. At one fixed mass \(m\), different states can have arbitrarily large wave energy. Each state evolves with conserved wave energy.""")
consequence('253 256 257 262',r"""The wave operators commute when a light signal cannot travel between their regions. The logarithm of the absolute radial scale fails this test. Its value depends on all the energy farther out. Taking the difference of two radial potentials cancels the shared exterior contribution.""")
graduate()
level('Results and price')
consequence('249 250 253 254 255 256 257 261 262',r"""In a polarized cylindrical reduction I construct a fixed-mass representation with an unbounded, positive generator of relative time. I prove exact spacelike commutativity for the independent waves, their Weyl operators and spectral functions of individual smeared waves. I give a separate obstruction for the absolute radial potential imposed by the constraint.""")
consequence('258 259 260',r"""A weighted trace estimate controls nonlinear orbit observables uniformly in time. A classical estimate controls the normalized metric under large or small changes of data within the reduction. Both estimates have explicit hypotheses.""")
assume(r"""The clock can acquire arbitrarily negative auxiliary momentum. It enters an axial boundary condition. The mass is a conical charge in a space with a compact direction. General nonlinear stability, a local algebra for the full metric and a four-dimensional quantum gravity theory valid at all energies are \textbf{NOT COMPUTED}.""")

section('The geometry and the meaning of fixed mass')
school()
consequence('254 255 261',r"""Imagine a cylinder with the ends joined. A wave can stretch the long direction and shorten the circumference. At great distance the circumference per unit proper radius determines the missing angle and therefore the total mass.""")
graduate()
assume(r"""Set the speed of light and reduced Planck constant to one. Use Newton constant \(G>0\), vanishing cosmological constant and no electric charge. Let \(T\) denote time, \(R>0\) the area radius and \(\theta,z\) coordinates of periods \(2\pi,\ell\). Write \(g=G/\ell\), \(M=Gm\), \(0<4gm<1\). Require a single gravitational polarization and symmetry in the two periodic directions.""")
define(r"""Take the metric and four real waves
\[
 ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2,\qquad
 q=(\psi,\chi,\sigma,\rho).
\]
Here \(\psi\) is gravitational. The other entries are massless scalars scaled by \(\sqrt{4\pi G}\). A subscript denotes a derivative.""")
tested('254 255',r"""The radial wave equation and the two radial and time constraint equations are
\[
 q_{TT}=q_{RR}+q_R/R,\qquad
 \gamma_R=R(|q_T|^2+|q_R|^2),\qquad \gamma_T=2R\,q_T\cdot q_R .
\]
The two derivatives of \(\gamma\) are compatible by the wave equation. Substitution in the full classical Ricci tensor gives \(2\sum_{u=\chi,\sigma,\rho}du\otimes du\). The scalar divergence reduces to the radial wave equation since the inverse radial coefficient times the volume density is \(R\).""")
consequence('254 261',r"""For \(\psi\to0\) and \(\gamma\to4gE\) at infinity, circumference over proper radius tends to \(2\pi e^{-4gE}\). Define mass by dividing the angle deficit by \(8\pi g\). Thus
\[
 m=(1-e^{-4gE})/(4g),\qquad E=-\log(1-4gm)/(4g).
\]
Neither \(m\) nor \(E\) depends on position or time.""")

section('A clock that does not cut off wave energy')
school()
consequence('249 261',r"""With a nonnegative clock balance, the waves could never cost more than the total. Let the balance go below zero. Every time a quantum appears the clock pays exactly its energy. The total stays fixed. The clock now has no lowest balance.""")
graduate()
assume(r"""Use bosonic Fock space \({\cal F}\) over \({\cal L}=L^2((0,\infty),dk;\mathbb C^4)\). Each wavenumber \(k>0\) contributes frequency \(k\). The wave energy \(H=d\Gamma(k)\) is multiplication by \(\sum_i k_i\) on each particle sector. Here \(d\Gamma\) denotes addition of a one-particle operator. Give the clock momentum \(p\) Lebesgue measure on the entire real line. Postulate \(\gamma(T,0)=4gp\) at the axis.""")
consequence('249 261',r"""Changing variables to \(E=p+H\) on each configuration has unit Jacobian. The enlarged space decomposes as \(L^2(\mathbb R,dE;{\cal F})\). Choose the fibre \({\cal F}\) at the prescribed value of \(E\), with \(p=EI-H\) and identity \(I\). No normalized delta function is required. Removing the common factor \(e^{iET}\) from \(e^{ipT}\) leaves \(e^{-iHT}\). A single packet supported above any proposed upper bound disproves that bound on \(H\).""")
consequence('249 261',r"""For a smooth classical wave at the axis, circumference over proper radius tends to \(2\pi e^{-4gp}\). A negative balance gives an angle excess. An acceptable material source for such a defect is \textbf{NOT COMPUTED}.""")
figure('wave-clock','249 261',r"""\textbf{Fixed total.} The line \(p/E=1-H/E\) continues below zero. Shading marks a negative clock balance. Checks 249 and 261.""",r"""
\begin{tikzpicture}[font=\sffamily\small,x=3.2cm,y=1cm]
\fill[sand](1,-2) rectangle (3,0);
\foreach \y in {-2,-1,0,1}{\draw[slate!25](0,\y)--(3,\y);\node[left] at (0,\y){\y};}
\draw[ink](0,1.15)--(0,-2.12);\draw[ink](0,0)--(3,0);
\foreach \x in {1,2,3}{\node[above] at (\x,0){\x};}
\draw[very thick,sea,-{Stealth}](0,1)--(3,-2);
\node at (.52,-1.3){\(p/E\)};\node at (2.7,.81){\(H/E\)};
\node[rust] at (1.35,-1.6){\(p<0\)};
\end{tikzpicture}""")

section('Second quantization at fixed total charge')
school()
consequence('249 250 253',r"""Each creation adds a wave and shifts the same clock. Different waves can still be created in either order. Annihilating a wave reverses the shift. Each of the four waves now has independent initial data.""")
graduate()
define(r"""On the enlarged space let \(S_s|p\rangle=|p+s\rangle\) denote momentum translation in generalized eigenstate notation. For independent creation distributions \(a_j^\dagger(k)\), \(j=0,1,2,3\), use
\[
 b_j^\dagger(k)=a_j^\dagger(k)S_{-k},\qquad
 b_j(k)=S_k a_j(k).
\]
Take \(j=0\) for gravity. Interpret kernels after smearing, initially on finite particle vectors with smooth wave functions of compact wavenumber support.""")
tested('249 250',r"""A creation changes \((H,p)\) by \((k,-k)\), so it preserves each fibre. There the operators are ordinary bosonic ladders. The translations multiply to \(S_{k-l}\), the identity on the support of the delta function. Hence
\[
 [b_i(k),b_j^\dagger(l)]=\delta_{ij}\delta(k-l)I,\qquad
 [b_i(k),b_j(l)]=0 .
\]
The first delta is Kronecker's, the second Dirac's. For one mode, differentiation of a polynomial after multiplication by its variable gives one extra copy of the polynomial. Independent variables commute.""")
consequence('249 250 261',r"""The modification is the simultaneous clock shift required of a physical creation operator. On a fixed fibre it recovers the usual canonical commutation relations with no occupation projection. Wave evolution uses relative time. The boundary mass operator \(mI\) alone generates only a common phase.""")

section('Independent real fields and their domains')
school()
consequence('250 254 259 262',r"""A point value of a quantum field can be singular. I average the field over a smooth ring of nonzero thickness before forming a length. The light travel test uses the whole region occupied by each average.""")
graduate()
define(r"""Denote the order-zero Bessel function by \(J_0\). Write the quantum waves as distributions
\[
 q_j(T,R)=\sqrt g\int_0^\infty J_0(kR)
  \big(e^{-ikT}b_j(k)+e^{ikT}b_j^\dagger(k)\big)\,dk .
\]
For a smooth real \(h\) compactly supported in \(R>0\) put \(q_j(T,h)=\int h(R)q_j(T,R)R\,dR\). In channel \(j\) set
\[
 f_T(k)=\sqrt g\,e^{ikT}\int_0^\infty R h(R)J_0(kR)\,dR .
\]
With the inner product linear in its second argument this is \(Q(f_T)=b(f_T)+b^\dagger(f_T)\), where annihilation is antilinear.""")
consequence('250 254 259',r"""The Bessel equation gives the wave law. The kernel is bounded near \(k=0\) by its angular integral. Integrating the radial operator \(R^{-1}\partial_R R\partial_R\) twice by parts transfers it to \(h\) and supplies a factor \(-k^2\). Repetition gives rapid decay, so \(f_T\in{\cal L}\) with constant norm. The same applies to time derivatives.""")
assume(r"""Use the standard Fock representation in which real fields \(Q(f)\) are self-adjoint after closure and their unitary exponentials obey the Weyl relations. Use the radial Fourier isometry \(a\mapsto\int_0^\infty k J_\nu(kR)a(k)\,dk\) from \(L^2(k\,dk)\) to \(L^2(R\,dR)\) for orders \(\nu=0,1\).""")
consequence('250 254 262',r"""With \(\Pi_j=R q_{j,T}/(2g)\) the equal-time commutator is \(i\delta_{ij}\delta(R-S)I\) for \(q_i(T,R),\Pi_j(T,S)\). The two contractions give \(2ig\int_0^\infty kJ_0(kR)J_0(kS)\,dk\) before the momentum factor for equal channels. The order-zero isometry gives the delta function.""")

section('A spacelike zero without a frequency cutoff')
school()
consequence('251 252 253 262',r"""Each ring contains many points. Even the closest two points on the rings are farther apart than light could travel during the delay. I show that every direction in an angular average gives zero in the part that determines the commutator.""")
graduate()
define(r"""For \(0<R<S\), delay \(t\) and regulator \(\epsilon>0\), let
\[
 K_\epsilon=\int_0^\infty e^{-(\epsilon-it)k}J_0(kR)J_0(kS)\,dk,\qquad
 d^2=(S-R)^2+2RS(1-\cos\phi).
\]
""")
consequence('250 251 262',r"""The two ladder contractions give opposite phases \(e^{ikt},e^{-ikt}\), whose difference is \(2i\sin(kt)\). The equal-channel commutator in the order \((0,R),(t,S)\) is \(2igI\) times the distributional limit of \({\rm Im}\,K_\epsilon\).""")
consequence('251 252 253',r"""Represent each \(J_0\) as the angular average of a plane wave. Average first over a common rotation of the two radius vectors with relative angle \(\phi\). Their difference has length \(d\), giving \(J_0(kd)\). For \({\rm Re}\,s>0\) its Laplace transform is \((s^2+d^2)^{-1/2}\), positive at real \(s>0\). Indeed for real \(s>d\) termwise integration of the Bessel series gives coefficients \((-1)^j\binom{2j}{j}/4^j\) in \(d^2/s^2\) after extracting \(1/s\). The binomial sum extends to the right half-plane by analyticity. Thus
\[
 K_\epsilon=\frac1{2\pi}\int_0^{2\pi}
 \frac{d\phi}{\sqrt{d^2+(\epsilon-it)^2}} .
\]""")
consequence('252 253 262',r"""For \(|t|<S-R\) put \(\Delta=(S-R)^2-t^2>0\). The real part of the radicand is at least \(\Delta\). Compare the inverse square root there with its value on the real axis. Along the vertical segment the derivative has magnitude at most \(1/(2\Delta^{3/2})\). The segment length is \(2\epsilon|t|\). This gives the bound
\[
 |{\rm Im}\,K_\epsilon|\le\epsilon|t|\Delta^{-3/2}
 \quad\Longrightarrow\quad [q_i(0,R),q_j(t,S)]=0 .
\]
This is a distributional zero on the open spacelike region. Compactly supported tests inside it have a common positive gap. Independent channels commute by construction.""")

section('Why the matter partner must change too')
school()
consequence('250 251 253 262',r"""A single oscillator has two complementary quantities, like position and momentum. Assigning them to gravity and matter would link the fields even on separated rings. Giving each wave a complete oscillator removes this link.""")
graduate()
define(r"""For comparison use a paired complex field \(F=\sqrt{2g}\int_0^\infty J_0(kR)e^{-ikT}b_0(k)\,dk\), with real and imaginary parts \(X=(F+F^\dagger)/2\) and \(Y=(F-F^\dagger)/(2i)\).""")
tested('250 251 253',r"""Now \([X(0,R),Y(0,S)]\) is \(igI\) times the \emph{real} part of the limiting kernel at zero delay. Both contractions enter with the same sign. For \(0<R<S\),
\[
 \frac1{2\pi}\int_0^{2\pi}\frac{d\phi}{d}
 \ \ge\ \frac1{R+S}>0 .
\]
The result persists for nonnegative, nonzero tests on separated rings. Simply lifting a cutoff on paired waves fails. Independent real oscillators remove this mixed term.""")
consequence('250 253 262',r"""The radial causal bound follows from the metric since \(|dR|\le |dT|\) on causal curves. For real smeared waves with spacelike separated supports the symplectic form \(2\,{\rm Im}\langle f,h\rangle\) is zero. The Weyl unitaries \(e^{ixQ(f)},e^{iyQ(h)}\) therefore commute for all real \(x,y\). Their spectral projections commute as well. This gives strong commutativity even for unbounded functions of the two individual fields.""")
figure('wave-cone','251 253 262',r"""\textbf{Where the proof applies.} The axes show the second radius and delay in units of the first radius. The shaded open regions have spacelike separation. The dashed null lines are excluded. Checks 251, 253 and 262.""",r"""
\begin{tikzpicture}[x=4.1cm,y=1.4cm,font=\sffamily\small]
\fill[mist] (0,-1)--(1,0)--(0,1)--cycle;
\fill[mist] (2,-1)--(1,0)--(2,1)--cycle;
\draw[ink](0,-1.08)--(0,1.1);\draw[ink](0,0)--(2.06,0);
\draw[rust,dashed](0,1)--(2,-1) (0,-1)--(2,1);
\foreach \y in {-1,0,1}{\node[left] at (0,\y){\y};}
\fill[ink](1,0) circle(1.6pt);
\node[below] at (1,-.12){\(1\)};\node[right] at (2,0){\(2\)};
\node[sea] at (1.72,.29){zero};\node[sea] at (.28,.29){zero};
\node at (1,1){Delay \(t/R\)};\node at (1,-1){Radius \(S/R\)};
\end{tikzpicture}""")

section('The two constraints as quantum forms')
school()
consequence('254 255 261',r"""The waves change the radial scale through their energy and the flow of that energy. I subtract the vacuum contribution from a product of fields before bringing their points together. The rate of change of energy inside a ring is fixed by the flow across its edge.""")
graduate()
assume(r"""Use normal ordering relative to the empty wave state, indicated by colons in formulas. Work with matrix elements between finite sums of symmetrized products of smooth rapidly decreasing one-particle profiles on \([0,\infty)\). Define quadratic forms
\[
 U=R\sum_j :\!(q_{j,T}^2+q_{j,R}^2)\!:,\qquad
 V=R\sum_j :\!(q_{j,T}q_{j,R}+q_{j,R}q_{j,T})\!: .
\]
All identities for \(U,V\) and the potential below concern these forms. No product of two arbitrary forms is assumed.""")
consequence('254 255',r"""Each matrix element is a finite sum of products of smooth ordinary wave solutions or their derivatives. Differentiating gives \(U_T=V_R\) by the wave law, with \(V(T,0)=0\). For each wave the two derivative transforms have kernels \(-ikJ_0\) and \(-kJ_1\) with time phase for annihilation. The two radial Fourier isometries make their squared integrals finite, and products are integrable by Cauchy--Schwarz.""")
consequence('250 254 255',r"""For two annihilations, radial integration identifies the two frequencies and gives weights \(-k\) and \(+k\) from time and radius. They cancel, as do two creations. The mixed terms give \(+k\) twice for each of the two orders. Thus
\[
 \int_0^\infty U(T,r)\,dr=4gH,\qquad
 \Gamma(T,R)=4g(EI-H)+\int_0^R U(T,r)\,dr
            =4gEI-\int_R^\infty U(T,r)\,dr .
\]""")
consequence('254 255 261',r"""Consequently \(\Gamma_R=U,\ \Gamma_T=V\) and the limit at infinity is \(4gEI\) in matrix elements. Use the prescribed asymptotic charge \(mI\). This establishes the ordered reduced equations. Exponentiating an unsmeared distribution or proving the full quantum Einstein tensor equations is \textbf{NOT COMPUTED}.""")

section('An obstruction for the absolute radial scale')
school()
consequence('249 254 256 257',r"""At fixed total mass, the radial potential at a ring subtracts all the energy outside it. Changing a wave farther out changes the clock contribution. This gives a nonzero commutator even at equal times.""")
graduate()
define(r"""Take real smooth tests \(a,h\) of compact support in \(R>0\) with \(\max{\rm supp}\,a<\min{\rm supp}\,h\). Write \(A=\int a(R)\,dR\), \(\Gamma_a=\int a(R)\Gamma(T,R)\,dR\) and \(Q_h=\psi(T,h)\). Define a form commutator by evaluating the form with \(Q_h\) on the right vector and subtracting its evaluation with \(Q_h\) on the left vector.""")
consequence('250 254 255 256 262',r"""The rapid decay of the packet and the finite particle rule preserve the test domain under \(Q_h\). The interior integral commutes with \(Q_h\). The equal-time field commutators and their derivatives have support on the diagonal. The tests are disjoint and vacuum subtraction adds only numbers. The clock component then forces
\[
 \boxed{\ [\Gamma_a,Q_h]=-4gA[H,Q_h]=4igA\,\partial_T Q_h .\ }
\]
Indeed \(i[H,Q_h]=\partial_T Q_h\). For \(A\ne0\) and \(h\ne0\), the right side is nonzero. Acting on the vacuum the derivative creates the packet \(ik f_T\) of positive norm by radial isometry. One can test against this one-particle vector.""")
consequence('255 256 257 262',r"""This obstruction applies to any reconstruction with a central asymptotic value, the same local density, its integral \(4gH\) and the same time law. The smeared term \(\psi\) in the radial logarithm \(2(\Gamma-\psi)\) commutes with the outer packet and cannot cancel the result. The argument needs no bound on \(H\). It concerns this gravitational dressing, meaning this choice of boundary reference for the potential.""")
assume(r"""No signal transmission protocol or claim about all possible quantum metrics is inferred from this commutator.""")

section('A local alternative for relative geometry')
school()
consequence('255 256 257 262',r"""Subtract two readings of the radial potential. Their common outer tail drops out, leaving just the energy in the interval between the rings. The entire interval belongs to the observation region.""")
graduate()
consequence('254 255 256 257',r"""For the test \(a\) let \(F_a(R)=\int_0^R a(r)\,dr\). If \(A=0\), \(F_a\) has compact support. Integration by parts gives
\[
 \Gamma_a=-\int_0^\infty F_a(R)U(T,R)\,dR,\qquad
 \Gamma(T,S)-\Gamma(T,R)=\int_R^S U(T,r)\,dr .
\]
Conversely, if \(A\ne0\) the exterior commutator is nonzero. Thus \(A=0\) is necessary and sufficient for commutation with every equal-time exterior wave packet in this class.""")
consequence('250 255 257 262',r"""More generally the commutator with a wave spacelike to the support of \(F_a\) vanishes as a form. Each term from commuting the wave through the quadratic product contains a derivative of a commutator that is zero on an open region. The same reasoning works for the flux. This proves a relative-potential versus wave statement. Joint spectral commutativity of arbitrary quadratic forms is \textbf{NOT COMPUTED}.""")
figure('wave-support','256 257',r"""\textbf{Support of the energy integral.} In the first row a single potential subtracts the exterior tail. The second row shows the interval left in a difference. A packet at \(h\) lies beyond both rings. Checks 256 and 257.""",r"""
\begin{tikzpicture}[font=\sffamily\small,x=1.8cm,y=1cm]
\foreach \x/\s in {1/R,3/S,4.5/h}{\draw[slate!40,dashed](\x,.14)--(\x,2.65);\node[below]at(\x,.14){\(\s\)};}
\node[left]at(0,2){single};\node[left]at(0,.75){difference};
\foreach \y in {2,.75}{\draw[slate!40](0,\y)--(5.42,\y);}
\draw[rust,line width=4pt,-{Stealth[length=8pt]}](1,2)--(5.45,2);
\draw[sea,line width=4pt](1,.75)--(3,.75);
\draw[ink,thick](4.25,.35)rectangle(4.75,2.4);
\node[right]at(5.42,.75){radius};
\end{tikzpicture}""")

section('An exact bound for a quantum length')
school()
consequence('258 259 262',r"""The wave is the logarithm of a relative length. Exponentiating an average of that logarithm gives a positive geometric mean. A bound on this quantity must account for rare states with many quanta.""")
graduate()
define(r"""For \(h\ge0\) with \(\int Rh\,dR=1\), use the length \(\ell e^{Q(f_T)}\) and normalized orbit metric observables \(e^{\pm2Q(f_T)}\). These are exponentials of smooth averages of the logarithm. Let \(N\) count quanta and choose \(0<r<1\). For \(w\in{\cal L}\) define
\[
 u=\frac{r w}{1-r^2},\qquad C_r(w)=\frac{1+r^2}{2(1-r^2)}\|w\|^2 .
\]""")
consequence('250 258',r"""The following identity holds as a bounded form on Fock space,
\[
 r^N e^{Q(w)} r^N=e^{C_r(w)}D(u)r^{2N}D(-u),
\]
where \(D(u)=\exp(b^\dagger(u)-b(u))\) is unitary. To prove it, use exponential vectors \({\cal E}(z)=\bigoplus_{n\ge0}z^{\otimes n}/\sqrt{n!}\). Their span is dense, since successive derivatives at zero generate symmetric elementary tensors whose span is dense in each sector. The canonical commutator gives
\[
 \begin{aligned}
 D(u){\cal E}(z)&=e^{-\|u\|^2/2-\langle u,z\rangle}{\cal E}(z+u),\\
 e^{Q(w)}{\cal E}(z)&=e^{\|w\|^2/2+\langle w,z\rangle}{\cal E}(z+w).
 \end{aligned}
\]
Indeed differentiate each expression with displacement scaled by a real parameter. Annihilation has eigenvalue \(\langle w,z\rangle\) on \({\cal E}(z)\) and creation differentiates its argument.""")
consequence('258 259',r"""Since \(r^N{\cal E}(z)={\cal E}(rz)\), both sides produce the argument \(r^2z+rw\) and scalar exponent \(\|w\|^2/2+r\langle w,z\rangle\). The right side has norm exactly \(e^{C_r(w)}\) by conjugation and the vacuum eigenvalue. The form extends to all vectors because \(e^{Q(w)/2}r^N\) is closed and bounded on the dense span by the square root of this norm.""")

section('Stability for arbitrary allowed preparations')
school()
consequence('249 258 259',r"""The generator allows arbitrarily energetic waves. To control exponential lengths, this estimate instead gives more weight to sectors containing many particles. No independence of the prepared waves is needed.""")
graduate()
define(r"""Let \(\varrho_i\) be positive density matrices of trace one, with \({\rm Tr}(\varrho_i r^{-2N})<\infty\), understood by positive forms. Put
\[
 d_r=\|r^{-N}(\varrho_1-\varrho_2)r^{-N}\|_1,
 \qquad \|B\|_1={\rm Tr}\sqrt{B^\dagger B}.
\]
""")
consequence('249 258 259',r"""Each weighted density is trace class since \(r^{-N}\varrho_i^{1/2}\) has finite Hilbert--Schmidt norm, the square root of the sum of squared matrix entries in an orthonormal basis.""")
consequence('249 250 258 259',r"""The operators \(H,N\) are simultaneous multipliers. Thus \(d_r\) is conserved by unitary evolution. Pair the weighted density difference with the bounded sandwich using trace duality. Equivalently decompose each positive weighted density into rank-one terms and use the preceding form identity. For all real \(\lambda\),
\[
 \boxed{\ \sup_{T\in\mathbb R}
 |{\rm Tr}[(\varrho_1-\varrho_2)e^{\lambda Q(f_T)}]|
 \le \exp\!\left(\frac{1+r^2}{2(1-r^2)}\lambda^2\|f_0\|^2\right)d_r .\ }
\]
The trace denotes the difference of the finite expectations. The constant follows from \(\|f_T\|=\|f_0\|\). This nonlinear observable stability result has no upper frequency or total wave energy cutoff.""")
consequence('258 259',r"""Ordinary trace distance alone fails. For unit \(f\), mix the vacuum with weight \(1/n\) of the normalized coherent vector \(e^{-n^2/2}{\cal E}(nf)\), retaining vacuum weight \(1-1/n\). The trace norm change is at most \(2/n\). The change in the mean of \(e^{Q(f)}\) equals \(e^{1/2}(e^{2n}-1)/n\), which diverges. This follows by taking the exponential-vector inner product, \(\langle{\cal E}(v),{\cal E}(z)\rangle=e^{\langle v,z\rangle}\).""")

section('A large-data classical estimate')
school()
consequence('254 260 261',r"""The classical radial geometry depends nonlinearly on the energy of four waves. We can follow two sets of waves forever in the chosen coordinates. The bound on their difference depends on how large the initial data are.""")
graduate()
define(r"""Take classical amplitudes smooth on \([0,\infty)\) and rapidly decreasing with all derivatives, \(a,\tilde a\) in the wave integral, with complex conjugates in place of creation. Set
\[
 L=\max_{b=a,\tilde a}\sum_j\int|b_j|\,dk,\quad
 K=\max_{b=a,\tilde a}\left(\sum_j\int k|b_j|^2dk\right)^{1/2}.
\]
Write \(d_1,d_k\) for the corresponding norms of \(a-\tilde a\). At the same \(E\), adjust \(p\) for each history.""")
consequence('254 255 260 261',r"""Rescaling a nonzero packet allows arbitrarily large finite \(K\). Time phases preserve both norms. Angular averaging gives \(|\psi|\le2\sqrt g L\) and \(|\delta\psi|\le2\sqrt g\,d_1\). The radial isometries put the norm of the pair \((q_T,q_R)\) on the exterior with measure \(R\,dR\) at most \(2\sqrt g K\), with difference at most \(2\sqrt g\,d_k\). Subtract squared norms and apply Cauchy--Schwarz. Thus
\[
 |\gamma|\le4g(E+K^2),\qquad |\delta\gamma|\le8gK d_k .
\]
For the absolute diagonal metric entries after removing the angular factor \(R^2\), and their reciprocals, the resulting uniform difference bound is
\[
 e^{8g(E+K^2)+4\sqrt g L}\big(16gK d_k+4\sqrt g\,d_1\big).
\]
Indeed the exponents have modulus bounded by the displayed exponent, and integration along the segment between them bounds the change of exponential.""")
consequence('254 260',r"""The oscillatory integrals and their derivatives exist for all finite times for the data stated. The estimate concerns fixed coordinates on \(R>0\). It provides no regularization at the axis and no control of perturbations that break the symmetry.""")

section('How much has been unified?')
school()
consequence('249 253 256 257 258 259 262',r"""The waves can have any frequency. Their quantum operators obey the light travel test. Their energy also determines a radial potential. Comparing two radii removes a shared contribution from distant waves. The absolute radial potential still depends on those distant waves.""")
graduate()
figure('wave-stability','258 259',r"""\textbf{Cost of weakening the weight.} The vertical coordinate is \(\log\|r^N e^{Q(w)}r^N\|/\|w\|^2\) for \(w\ne0\). As \(r\) increases toward one, the weight on many-particle states weakens and the bound diverges. Checks 258 and 259.""",r"""
\begin{tikzpicture}[font=\sffamily\small,x=10cm,y=.66cm]
\foreach \y in {0,1,2,3,4,5}{\draw[slate!22](0,\y)--(.92,\y);\node[left]at(0,\y){\y};}
\draw[ink](0,5.12)--(0,0)--(.92,0);
\foreach \x in {0,.2,.4,.6,.8,.9}{\node[below]at(\x,0){\x};}
\draw[sea,very thick,domain=.001:.9,samples=100]plot(\x,{(1+\x*\x)/(2*(1-\x*\x))});
\node[sea]at(.38,3.4){\((1+r^2)/(2(1-r^2))\)};
\node at(.46,-1.2){Number weight \(r\)};
\end{tikzpicture}""")
level('Verdict')
consequence('249 254 255 256 257 259 260 261 262',r"""The sector has constant conical mass, unbounded wave energy, local quantum waves and stable smeared orbit lengths in a weighted state norm. The absolute radial logarithm fails the exterior commutator test. The clock momentum is unbounded below. Positive wave energy does not establish a lower bound for the clock.""")
assume(r"""Unrestricted nonlinear stability, an anomaly-free algebra of all four local gravitational constraints, a quantum exclusion of trapped surfaces, a positive-energy source replacing the clock defect and complete unification at all energies are \textbf{NOT COMPUTED}. The model gives no result for an isolated Schwarzschild object or spherical dust collapse.""")
wave_study=body[:]

body=[]
section('Origin of the fixed-mass representation')
school()
source('Owner request','Research goal',r"""The goal was to keep one constant mass while allowing quantum gravitational waves of every energy. I chose cylindrical symmetry, independent real waves and an auxiliary clock whose balance can be negative. No external search was used. I make no priority claim.""")
consequence('249 250 261',r"""Every quantum that appears debits the clock. A clock with no lower balance allows any wave energy. The mass is determined by the angle missing at large distance.""")
graduate()
assume(r"""Use light speed and reduced Planck constant one, Newton constant \(G>0\), no electric charge and zero cosmological constant. With time \(T\), radius \(R>0\) and periodic coordinates \((\theta,z)\) of periods \((2\pi,\ell)\), take
\[
 ds^2=e^{2(\gamma-\psi)}(-dT^2+dR^2)+R^2e^{-2\psi}d\theta^2+e^{2\psi}dz^2.
\]
Use \(g=G/\ell,\ M=Gm,\ 0<4gm<1\). Take \(\psi\to0,\ \gamma\to4gE\) as classical boundary data and \(\gamma(T,0)=4gp\). The clock momentum \(p\) ranges over the real line.""")
consequence('249 261',r"""The conical mass \(m=(1-e^{-4gE})/(4g)\) is the limiting angle deficit divided by \(8\pi g\). The constant \(E=-\log(1-4gm)/(4g)\) is split as \(p+H\). On each quantum particle sector \(H\) multiplies by \(\sum_i k_i\) for positive frequencies \(k_i\). Classically, \(p<0\) with smooth waves at the axis gives the excess angle \(2\pi(e^{-4gp}-1)\).""")
consequence('249 250',r"""Use symmetric Fock space over \(L^2((0,\infty),dk;\mathbb C^4)\) and clock measure \(dp\). Trading \(p\) for \(E\) has unit Jacobian. On a fixed fibre each creation of frequency \(k\) translates \(p\) by \(-k\). The inverse shift accompanies annihilation. The shifts cancel in the contraction, so \([b_i(k),b_j^\dagger(l)]=\delta_{ij}\delta(k-l)I\) with identity \(I\), Kronecker and Dirac deltas. The remaining phase in \(e^{ipT}/e^{iET}=e^{-iHT}\) gives an unbounded positive generator. The charge is \(mI\).""")

section('Evidence for spacelike commutativity')
school()
consequence('250 251 253 262',r"""Average over pairs of points on two rings. When light cannot connect any pair, a mathematical kernel becomes real. Its imaginary part gives the wave commutator, which therefore vanishes. An alternative that pairs gravity and matter through one oscillator uses the real part of this kernel instead, giving a nonzero imaginary commutator.""")
graduate()
define(r"""Use four independent real waves \(q_j=(\psi,\chi,\sigma,\rho)_j\), \(j=0,1,2,3\). Only \(\psi\) is gravitational. The others are massless scalars scaled by \(\sqrt{4\pi G}\). With the Bessel function \(J_0\) set
\[
 q_j(T,R)=\sqrt g\int_0^\infty J_0(kR)
 (e^{-ikT}b_j(k)+e^{ikT}b_j^\dagger(k))\,dk .
\]
Smear in \(R\,dR\) against smooth compactly supported tests away from the axis.""")
consequence('250 251 252 253 262',r"""For \(0<R<S\), \(|t|<S-R\), the commutator \([q_j(T,R),q_j(T+t,S)]\) is \(2igI\) times the imaginary part of the limit as \(\epsilon\downarrow0\) of
\[
 \int_0^\infty e^{-(\epsilon-it)k}J_0(kR)J_0(kS)\,dk
 =\frac1{2\pi}\int_0^{2\pi}\frac{d\phi}{\sqrt{d^2+(\epsilon-it)^2}},\quad
 d^2=(S-R)^2+2RS(1-\cos\phi).
\]
Average the plane wave over a common rotation and apply the Laplace transform of \(J_0(kd)\), with square root positive for positive real argument. The binomial series at large positive Laplace parameter fixes the analytic continuation.""")
consequence('250 252 253 262',r"""For \(\Delta=(S-R)^2-t^2>0\), the radicand has real part at least \(\Delta\). The derivative of the inverse square root has magnitude at most \(1/(2\Delta^{3/2})\) along the vertical segment of length \(2\epsilon|t|\) to the real axis. The imaginary part tends uniformly to zero on compact spacelike subsets. Taking instead the real and imaginary parts of the same annihilation integral with coefficient \(\sqrt{2g}\) gives a mixed equal-time commutator \(igI\) times the angular mean of \(1/d\), at least \(1/(R+S)\) for that mean. Independent species remove the term.""")

section('Evidence for the radial obstruction')
school()
consequence('254 255 256 257',r"""The absolute radial potential uses all the energy outside a ring. A difference of readings cancels their common tail. Exterior waves distinguish the two cases even when the readings are simultaneous.""")
graduate()
tested('254 255',r"""For the classical metric, \(q_{TT}=q_{RR}+q_R/R\), \(\gamma_R=R(|q_T|^2+|q_R|^2)\) and \(\gamma_T=2R q_T\cdot q_R\) give the Ricci tensor \(2\sum_{u=\chi,\sigma,\rho}du\otimes du\). The subscripts are derivatives. The symbolic test substitutes the equations after computing curvature.""")
assume(r"""Use vacuum normal ordering, indicated by colons in formulas. Work in matrix elements on finite sums of products of smooth rapidly decreasing momentum waves on \([0,\infty)\). Use the two radial Fourier isometries with kernels \(J_0,J_1\) and measures \(k\,dk,R\,dR\).""")
consequence('250 254 255 261',r"""Define \(U=R\sum_j :\!(q_{j,T}^2+q_{j,R}^2)\!:\) and \(V=R\sum_j :\!(q_{j,T}q_{j,R}+q_{j,R}q_{j,T})\!:\). The wave law gives \(U_T=V_R\), with zero flux at the axis. Integrating \(U\) cancels the two like-ladder terms by opposite time and radial signs. The mixed terms supply \(4gH\) by the isometries. Thus
\[
 \Gamma=4g(EI-H)+\int_0^R U\,dr=4gEI-\int_R^\infty U\,dr,
 \qquad \Gamma_R=U,\quad\Gamma_T=V .
\]""")
consequence('254 255 256 257 262',r"""For a compact smooth radial test \(a\), set \(A=\int a\,dR\), \(\Gamma_a=\int a\Gamma\,dR\). A simultaneous gravitational wave \(Q_h=\int Rh\psi\,dR\) with test \(h\) strictly farther out commutes with the interior integral because equal-time field commutators and their derivatives have diagonal support. Thus \([\Gamma_a,Q_h]=4igA\,\partial_T Q_h\) as a form, with derivative nonzero for \(h\ne0\) by its one-particle wave function. For \(A=0\), the primitive \(F_a(R)=\int_0^R a\,dr\) is compactly supported and \(\Gamma_a=-\int F_a U\,dR\). Each product term in the commutator vanishes for a wave spacelike to the whole support of \(F_a\), including any intervening intervals where \(a=0\) but \(F_a\ne0\).""")

section('Evidence for nonlinear stability estimates')
school()
consequence('258 259 260',r"""A rare state can make an exponential length very large. Ordinary closeness of preparations misses that possibility. The estimate gives greater weight to states with many quanta. A separate estimate compares classical waves.""")
graduate()
assume(r"""Use the self-adjoint Fock fields \(Q(f)=b^\dagger(f)+b(f)\), with inner product linear in its second argument and Weyl relations. For the gravitational channel choose \(f_T(k)=\sqrt g e^{ikT}\int Rh(R)J_0(kR)\,dR\) for a real test \(h\). Use \(N\) for particle number and \(0<r<1\).""")
consequence('250 258 259 262',r"""Radial integration by parts gives rapid decay and the phases preserve \(\|f_T\|\). Spacelike fields have commuting spectral projections by the Weyl relations. For \(w=\lambda f_T\) with real \(\lambda\), put \(u=rw/(1-r^2)\), \(C=(1+r^2)\|w\|^2/(2(1-r^2))\). With \(D(u)=e^{b^\dagger(u)-b(u)}\),
\[
 r^N e^{Q(w)}r^N=e^C D(u)r^{2N}D(-u).
\]
On the exponential vector \(\bigoplus_n z^{\otimes n}/\sqrt{n!}\) both sides give the exponential vector of \(r^2z+rw\) times \(e^{\|w\|^2/2+r\langle w,z\rangle}\). The resulting bounded form extends by density and closedness of \(e^{Q(w)/2}r^N\). Its norm is \(e^C\).""")
consequence('249 258 259',r"""For density matrices with \({\rm Tr}(\varrho_i r^{-2N})<\infty\), trace duality bounds the change of expectation by \(e^C\|r^{-N}(\varrho_1-\varrho_2)r^{-N}\|_1\) uniformly in time. Here \(\|\cdot\|_1\) is trace norm and \(N,H\) commute. Mixing the vacuum with weight \(1/n\) of a normalized coherent state of amplitude \(nf\), \(\|f\|=1\), costs at most \(2/n\) in trace norm but increases the mean of \(e^{Q(f)}\) by \(e^{1/2}(e^{2n}-1)/n\).""")
consequence('254 260 261',r"""Replace \(b_j,b_j^\dagger\) by smooth integrable classical amplitudes \(\alpha_j,\bar\alpha_j\) with rapid decay. For both data sets take \(H=\sum_j\int k|\alpha_j|^2dk\le K^2\). Use the four-component \(L^2(k\,dk)\) norm. Let \(d_k\) be that norm of the difference. Each exterior derivative pair has norm at most \(2\sqrt g K\) in \(L^2(R\,dR)\). Subtract squares at fixed \(E\) to obtain \(|\delta\gamma|\le8gK d_k\). The wave change is at most \(2\sqrt g\) times the summed \(L^1(dk)\) distance by \(|J_0|\le1\).""")

section('Calculation record and review')
school()
source('Local execution','Method',r"""The six programs check common arithmetic instructions. A separate symbolic calculation tests continuous formulas. The finite examples can expose an error. They cannot establish an identity on the entire space of quantum states.""")
graduate()
wave_topics=['Signed clock and relative time','Independent oscillator relations','Angular Laplace transform','Complex square root bound','Paired and independent channels','Real wave energy','Curvature and energy flux','Exterior commutator','Compact differences','Exponential of a field','Trace norm and smearing','Classical perturbation bound','Fixed mass and angle excess','Spacelike limit and contact term']
table([('Check','Test','Per run')]+[(str(i),wave_topics[i-249],format(counts['rust'][i],',')) for i in range(249,263)],[computed([i]) for i in range(249,263)])
source('Evidence '+wave_commit,'Local calculation paths',r"""Each of Rust, C, C++, Python, Ruby and Wolfram Language recorded \textbf{"""+format(sum(counts['rust'][i] for i in range(249,263)),',')+r"""} new comparisons and \textbf{"""+format(sum(counts['rust'][i] for i in range(1,263)),',')+r"""} overall. The deterministic calculation commit covering the twelve registered input and output paths is\par \texttt{"""+wave_commit+r"""}""")
source('Local review','Corrections',r"""I clarified the scaled angular distance, distinguished tensor examples from field contractions, corrected the clock commutator label, specified the endpoint data and replaced a scalar identity with a projector test. All six ran again. Manuscript review clarified the commutator order, the difference between contractions and commutators, classical norms, and the full support of the primitive.""")
source('Review assignments','Conversation activity',r"""Match the assignments and replies of /root/wave\_terms for terminology and /root/wave\_paper, /root/wave\_record and /root/wave\_master for the text and ledger. These are internal reviews.""")

section('Reproduction and scope')
school()
source('Local verification','Scope',r"""The record separates the computer checks from the arguments about continuous waves. No external source or search was used to establish the results.""")
graduate()
source('Verification commands','Configured Mac',r"""Start at the repository root. The full verification uses all six languages and the installed local Wolfram kernel. The additional Cargo sequence repeats the Rust run. All calculations are algebraic or symbolic. No numerical time integrator is used.""")
for command in ['source my-venv/bin/activate','make check',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"','cd ../..','make check','make build',
                'scripts/Publish-and-Verify.command --preflight']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Local verification commands')))
source('Computational evidence','Coverage',r"""Python samples the limiting square root at spacelike angular nodes. Wolfram evaluates its imaginary part symbolically on the open region. The symbolic program also evaluates the Laplace integral, Ricci tensor and coherent displacement identities. The integer checks include finite oscillator paths, disjoint tensor products and tests of energy normalization. The extension to all frequencies and states under the stated assumptions uses the mathematical arguments.""")
assume(r"""General nonlinear stability, a physical replacement for the signed clock, the unrestricted quantum constraint algebra and unification at all energies are \textbf{NOT COMPUTED}.""")
source('Transport','Publication procedure',r"""The first query failed to resolve github.com. From the project root on a networked Mac run \texttt{scripts/Publish-and-Verify.command} to publish the registered tree to main and verify the remote commit and required check. Local checks alone cannot certify publication.""")
wave_record=body[:]


body=[]
section('Can all ten metric components commute at spacelike separation?')
school()
consequence('263 264 265 266 267 268 269',r"""\textbf{Yes, as a model of quantum measurements.} I construct a four-dimensional metric that fluctuates in a ball outside a neutral mass. Inside the ball all ten independent entries can change. Outside it the metric has its usual Schwarzschild values. The mass measured at infinity stays exactly \(m\).""")
consequence('264 267 268 269',r"""A shared quantum oscillator is used twice, with a time delay. The delay is long enough for light to cross the ball. All metric entries and all inverse entries commute at spacelike separation. A later reading at the same place can fail to commute with an earlier one.""")
graduate()
level('What this construction decides')
consequence('265 266 268 269 270 273 275 276',r"""The model supplies a nonlinear operator metric with a uniform inverse bound and quantitative stability of its readings. It fails two physical tests. The time generator has no lower bound. A configuration in the support of its local field distribution violates the vacuum Hamiltonian constraint, with negative required energy density. Thus this construction fails as a quantization of Einstein gravity.""")
consequence('263 268 270 271 272',r"""I give two conditional obstructions. The first concerns a local observable evolved by a Hamiltonian obtained entirely from the metric at spatial infinity. The second concerns continuous point observables with finite vacuum excitation energy and a positive generator. They require different hypotheses.""")
assume(r"""General nonlinear stability of the Einstein initial value problem, a quantum algebra implementing all four constraints, and complete unification at all energies are \textbf{NOT COMPUTED}. The construction uses a preferred time and a prescribed spatial region. No claim of historical priority is made.""")

section('A fixed mass in four dimensions')
school()
consequence('263 267',r"""Use a distant observer's clock and a spherical radius determined by area in the reference geometry. The quantum changes will be confined to a ball well outside the Schwarzschild radius. At very large distances the geometry is unchanged.""")
graduate()
assume(r"""Set the speed of light and reduced Planck constant to one. Use Newton constant \(G>0\), constant mass \(m>0\), mass length \(M=Gm\), zero electric charge and zero cosmological constant. Work on the open exterior \(r>2M\) with static time \(t\), spatial coordinates \(x=(x^1,x^2,x^3)\), radius \(r=|x|\), and \(n=x/r\). Set \(F=1-2M/r\).""")
define(r"""Use the coframe, a basis of one-forms,
\[
 e^0=\sqrt F\,dt,\qquad e^i=dx^i+(F^{-1/2}-1)n^i\,dr,\quad
 \eta={\rm diag}(-1,1,1,1).
\]
The reference metric is \(\bar g=\eta_{ab}e^a\otimes e^b\), summed over frame labels \(0,\ldots,3\). Spatial labels run from one to three.""")
tested('263',r"""Since \(nn^{\mathsf T}\) is a projection, the spatial metric is \(\bar h_{ij}=\delta_{ij}+A n_i n_j\), with \(A=2M/(r-2M)\). This gives the vacuum Schwarzschild metric with radial coefficient \(F^{-1}\). Its Ricci tensor is zero. Using \(\partial_j n_i=(\delta_{ij}-n_i n_j)/r\) gives
\[
 n^i(\partial_j\bar h_{ij}-\partial_i\bar h_{jj})=2A/r .
\]""")
consequence('263 265',r"""The Arnowitt--Deser--Misner (ADM) mass is the limit of the integral of this expression over a coordinate sphere divided by \(16\pi G\). It is \(\lim_{r\to\infty}r A/(2G)=m\). Every metric below agrees identically on all sufficiently distant spheres, including spatial derivatives. Its asymptotic mass is \(mI\), with \(I\) the identity. No radial mass function or clock energy subtraction is used.""")

section('Where the quantum metric can fluctuate')
school()
consequence('263 267 274',r"""The ball has radius \(M\) and its center is \(10M\) from the origin. To control signals I need an upper bound on how long it takes to connect any two points in the ball. One explicit route is enough.""")
graduate()
define(r"""Let \(x_0=(10M,0,0)\), \(B=\{x:|x-x_0|<M\}\), and
\[
 w(x)=(1-|x-x_0|^2/M^2)_+^6,\qquad v_+=\max(v,0).
\]
Use a dimensionless amplitude \(0<\epsilon\le1/4\).""")
consequence('263 267 274',r"""The cutoff \(w\) is \(C^5\) across the edge. Along the straight spatial segment between two points of the ball, \(r\ge9M\) by convexity, so \(F\ge7/9\). The reference optical length, the travel time of a null path following this segment, satisfies
\[
 dt_{\rm null}^2=F^{-2}dr^2+F^{-1}(|dx|^2-dr^2)
 \le F^{-2}|dx|^2 .
\]
The segment has length at most \(2M\). Its optical length is at most \(18M/7\). Any longer time permits a timelike connection. No assertion about a shortest geodesic is needed.""")
figure('cell-domain','263 267',r"""\textbf{Location in a spatial slice.} Coordinates are in units of \(M\). The ball lies between radii \(9M\) and \(11M\). The shaded disk of radius \(2M\) is excluded. Checks 263 and 267.""",r"""
\begin{tikzpicture}[x=.8cm,y=.8cm,font=\sffamily\small]
\fill[sand](0,0)circle[radius=1.6cm];\draw[rust](0,0)circle[radius=1.6cm];
\draw[slate!55](0,0)--(11.5,0);
\fill[mist](10,0)circle[radius=.8cm];\draw[sea,thick](10,0)circle[radius=.8cm];
\fill[ink](10,0)circle(1.5pt);
\draw[ink,{Stealth}-{Stealth}](0,-2.34)--(10,-2.34);
\draw[slate!55](0,-2.1)--(0,-2.55)(10,-1.2)--(10,-2.55);
\node[fill=white]at(5,-2.34){\(10\)};
\node[rust]at(0,.58){\(r\le2M\)};
\node[sea]at(10,1.5){active ball};
\node[below]at(9,0){\(9\)};\node[below]at(11,0){\(11\)};
\end{tikzpicture}""")

section('A delayed creation rule')
school()
consequence('264 268 269',r"""An oscillator has two quantities that need not commute, like position and momentum. The rule uses one in a short time window and the other five time units later. Here one time unit is \(M\). A window has width \(M\).""")
graduate()
assume(r"""Use bosonic Fock space over \({\cal L}=L^2(\mathbb R,du;\mathbb C^{10})\) with inner product linear in the second slot. The coordinate \(u\) labels oscillators. Let \(a^\dagger(v),a(v)\) be standard creation and annihilation, with \([a(v),a^\dagger(z)]=\langle v,z\rangle I\). Use the self-adjoint fields \(Q(v)=a^\dagger(v)+a(v)\) and their Weyl unitaries \(e^{iQ(v)}\).""")
define(r"""For a real profile \(f\) supported in \([-M/2,M/2]\), let \(f_t(u)=f(u-t)\). Put \(D=5M\). Associate the following creation and field operators to the profile,
\[
 b_t^\dagger(f)=a^\dagger(f_t+i f_{t-D}),\qquad
 X_f(t)=b_t^\dagger(f)+b_t(f)=Q(f_t+i f_{t-D}),
\]
where \(b_t\) is the adjoint. The physical fields use ten profiles \(f_A\), one for each unordered frame pair \(A=(a,b)\), \(a\le b\).""")
consequence('264 268 270',r"""This changes the assignment of profiles to creation operators. The underlying Fock representation is standard. In particular \([b_t(f),b_s^\dagger(h)]=\langle f_t+i f_{t-D},h_s+i h_{s-D}\rangle I\). The two imaginary cross terms have opposite signs. Thus
\[
 [X_f(t),X_h(s)]=2i\big(\langle f_t,h_{s-D}\rangle-
                       \langle f_{t-D},h_s\rangle\big)I .
\]
Use finite particle vectors for the ladder identities and the Weyl relations for bounded functions. The choice of delay is a postulate, without an Einstein derivation.""")

section('All ten entries of the Lorentzian metric')
school()
consequence('265 266 268',r"""A symmetric four-by-four array has four diagonal and six other independent entries. I let each fluctuate, including the time and space cross terms. The sine keeps every change within a known range. The inverse is formed from the entire matrix.""")
graduate()
define(r"""Let \(S_{ab}(t)=\sin X_{f_{(a,b)}}(t)\) for \(a\le b\) and set \(S_{ba}=S_{ab}\). Write \(I_4\) for the four-dimensional Euclidean identity, and suppress tensoring numerical coefficients with \(I\). Set
\[
 B_t=I_4+S(t)/8,\qquad L(t,x)=\eta-\epsilon w(x)B_t,\qquad
 \widehat g_{\mu\nu}=e^a{}_\mu e^b{}_\nu L_{ab}.
\]
Here \(\mu,\nu\) name coordinate components. The inverse uses the dual frame and the ordinary matrix inverse of \(L\) in the joint spectral representation at one event.""")
consequence('264 265 266 268',r"""At equal time the real and imaginary windows are disjoint. All fields at that time have commuting spectral measures, so the following estimates apply to each real symmetric matrix in the joint representation. Since every entry has modulus at most one, \(\|S\|\le\|S\|_{\rm F}\le4\), where the Frobenius norm is the square root of the summed squares of entries. Therefore
\[
 \tfrac12 I_4\le B_t\le\tfrac32 I_4,\qquad
 \|L-\eta\|\le3/8,\quad \|L\|\le11/8,\quad \|L^{-1}\|\le8/5 .
\]
Indeed \(\|Lv\|\ge(1-3/8)\|v\|\). The straight deformation from \(\eta\) never becomes singular, so exactly one eigenvalue stays negative.""")
consequence('265 266 267',r"""For every frame vector \(v\), \(v^{\mathsf T}L v\le v^{\mathsf T}\eta v\). The perturbation can only widen the reference cones. Spatial slices stay spacelike because the spatial block is at least \(5I_3/8\). The norm bounds are frame bounds. The static coordinate basis becomes singular at the horizon.""")

section('Spacelike commutativity of the full matrix')
school()
consequence('264 266 267 268',r"""A light signal can cross the active ball in less than three time units. The earliest possible failure of commutation needs more than four. Elsewhere the metric is fixed. This comparison applies to every component of the metric and its inverse.""")
graduate()
assume(r"""Use spacelike separation in the reference exterior. Also consider any continuous classical metric obtained by selecting an allowed matrix at each event, with future direction given by increasing \(t\). This is a comparison of cones. It assumes no joint probability measure for the entire quantum history.""")
consequence('264 267 268',r"""Two profiles can have a nonzero inner product only if the centers of their windows differ by less than \(M\). Consequently a nonzero field commutator requires
\[
 \big|\,|s-t|-5M\,\big|<M .
\]
If both events lie in the ball and are spacelike in the reference exterior then \(|s-t|\le18M/7<4M\). The commutator vanishes for every pair of profiles. The same separation bound is necessary for spacelike separation under any of the allowed classical cone choices since a reference timelike curve stays timelike.""")
consequence('265 266 268',r"""For every pair of events \(P,P'\) so separated inside the ball, the Weyl unitaries of all ten fields at \(P\) commute with all those at \(P'\) at every real scaling. Hence their bounded spectral functions commute across the two events. Each entry of \(L^{-1}\) is a bounded function of the ten readings at its own event. The coframe is numerical. If either event lies outside the ball, one matrix is numerical from the outset. Thus
\[
 \boxed{[\,U(P),V(P')\,]=0,\qquad
  U,V\ \text{any entries of }\widehat g\ \text{or }\widehat g^{-1}.}
\]
This is a pointwise operator statement in the exterior. It covers the absolute radial entry, lapse and shift as functions of the local matrix. No subtraction between two radii is needed.""")
assume(r"""A definition of spacelike separation intrinsic to an arbitrary quantum geometry with no reference causal structure is \textbf{NOT COMPUTED}.""")

section('A genuinely quantum timelike test')
school()
consequence('264 268 269',r"""To check that the whole construction has not become a set of classical random numbers, take two readings at the center five time units apart. Their order changes a vacuum expectation.""")
graduate()
define(r"""Take independent channel vectors \(v_A\), the ten real coordinate unit vectors, and \(f_A(u)=c(1-4u^2/M^2)_+^6 v_A\), where \(c>0\) gives unit norm. The wave vacuum is \(\Omega\).""")
consequence('264 265 269 274',r"""For any channel let \(X=X_{f_A}(0), Y=X_{f_A}(D)\). Their field vectors have squared norm two and inner product \(i\). Hence \([X,Y]=2iI\). At one time all ten fields \(X_{f_A}\) have independent centered Gaussian vacuum distributions of variance two, by the characteristic function \(\langle e^{iQ(z)}\rangle_\Omega=e^{-\|z\|^2/2}\). This gives all ten matrix directions wherever \(w>0\).""")
tested('264 265 269',r"""For \(\sigma,\tau=\pm1\) the Weyl product yields \(\langle e^{i\sigma X}e^{i\tau Y}\rangle_\Omega=e^{-2-i\sigma\tau}\). Reversing order reverses the phase. Expanding both sines gives
\[
 \langle[\sin X,\sin Y]\rangle_\Omega=2i e^{-2}\sin(1),\quad
 \langle[L_{ab}(0,x_0),L_{ab}(D,x_0)]\rangle_\Omega
     =\frac{i\epsilon^2}{32}e^{-2}\sin(1)\ne0 ,
\]
where the last formula uses any fixed frame pair without summation.""")
figure('cell-delay','264 267 268 269',r"""\textbf{Positive delays in units of \(M\).} The green segment contains every possible spacelike delay inside the ball. The orange interval indicates where a commutator can be nonzero. The dot is the vacuum test. Checks 264, 267--269.""",r"""
\begin{tikzpicture}[font=\sffamily\small,x=1.64cm,y=1cm]
\draw[ink](0,0)--(6.4,0);
\foreach \x in {0,1,2,3,4,5,6}{\draw[ink](\x,.06)--(\x,-.06);\node[below]at(\x,-.05){\x};}
\draw[sea,line width=4pt](0,.4)--(2.57143,.4);
\draw[rust,line width=4pt](4,.4)--(6,.4);
\foreach \x in {4,6}{\filldraw[draw=rust,fill=white](\x,.4)circle(2pt);}
\fill[ink](5,.4)circle(2.5pt);
\node[sea]at(1.28,.94){\(0\le |s-t|/M\le18/7\)};
\node[rust]at(5,.94){overlap};
\end{tikzpicture}""")

section('What generates time evolution?')
school()
consequence('263 264 270 271',r"""The distant mass stays fixed while the inner metric changes. The model uses a separate operator to move the clock windows. This operator admits arbitrarily large negative energies, so it has no state of lowest energy.""")
graduate()
consequence('264 270',r"""Define \(U_t f(u)=f(u-t)\) on the one-particle space. It is unitary with \(U_t=e^{itK}\), \(K=i\,d/du\) on the Sobolev domain of square integrable functions with square integrable weak derivative. On each particle sector let \(H\) be the sum of the copies of \(K\), zero on the vacuum. Then \(e^{itH}Q(z)e^{-itH}=Q(U_tz)\) since creation inserts the translated vector. This produces the metric time law.""")
consequence('263 270 271',r"""On generalized plane waves \(e^{-iku}\) the operator \(K\) acts by \(k\) over the entire real line. Normalized packets supported in arbitrarily far positive or negative frequency intervals prove both unboundedness statements. The vacuum is invariant but is not a ground state. The generator differs from the fixed ADM operator \(mI\). The model has no upper frequency cutoff, but its evolution lacks a positive energy condition.""")
figure('cell-energy','263 270 271',r"""\textbf{Three distinct quantities.} Horizontal position is the dimensionless spectral value. The clock generator \(MK\) runs over the real line. A positive time generator would require a lower bound. The normalized ADM mass has one value. Checks 263, 270 and 271.""",r"""
\begin{tikzpicture}[font=\sffamily\small,x=1.35cm,y=.87cm]
\foreach \x in {-3,-2,-1,0,1,2,3}{\draw[slate!20](\x,0)--(\x,2.7);\node[below]at(\x,0){\x};}
\node[left]at(-3.32,2.35){\(MK\)};
\node[left]at(-3.32,1.35){positive example};
\node[left]at(-3.32,.35){ADM mass / \(m\)};
\draw[rust,very thick,{Stealth}-{Stealth}](-3.2,2.35)--(3.2,2.35);
\draw[sea,very thick,-{Stealth}](0,1.35)--(3.2,1.35);
\fill[sea](0,1.35)circle(2pt);\fill[ink](1,.35)circle(2.7pt);
\end{tikzpicture}""")

section('The boundary Hamiltonian obstruction')
school()
consequence('263 268 270 271',r"""Suppose the energy that advances time could be measured entirely by the metric on a very distant sphere. Locality would make that measurement commute with a simultaneous measurement deep inside. If energy generates the motion, the inner measurement would then stop changing.""")
graduate()
assume(r"""Consider a possibly different asymptotically flat theory. Assume a physical time automorphism \(A(t)=e^{itH}A e^{-itH}\) on bounded physical metric observables with fixed compact spatial support at the time of measurement. Assume the Hamiltonian is a limit of boundary operators \(B_R(t)\) built from local metric data on distant shells. Require that for vectors in a common dense test space,
\[
 \frac{d}{dt}\langle\xi,A(t)\zeta\rangle
   =i\lim_{R\to\infty}\langle\xi,[B_R(t),A(t)]\zeta\rangle .
\]
A sufficient hypothesis is convergence of the two boundary forms with \(A(t)\zeta\) and \(A(t)^*\xi\) as test vectors, together with the ordinary Heisenberg form identity. Assume distant shells are spacelike to the compact support and the local algebras commute.""")
consequence('263 268 271',r"""At each time the commutator vanishes for all sufficiently large \(R\). Hence the derivative is zero. Every test matrix element is constant by the mean value theorem applied to its real and imaginary parts. Density and boundedness give \(A(t)=A(0)\). The argument uses no bound on the spectrum. Moreover, in an exact mass sector preserved by \(A\), if \(H=mI\) then the two phases in the time law cancel directly.""")
consequence('263 269 270 271',r"""The explicit model avoids this conclusion because its clock generator is independent of the asymptotic metric. Keeping its timelike commutator while replacing its generator by the ADM mass is impossible. An observable that changes the mass sector, an operator tied to infinity by a nonlocal coordinate prescription, or an independent clock requires a fresh analysis. Fixing a classical mass parameter alone does not imply \(H=mI\).""")

section('A separate test for positive energy')
school()
consequence('268 269 270 272',r"""There is a second difficulty even without a distant boundary. For two nearby points, locality forces the commutator to be zero for a short time. If the time derivative varies continuously as the points approach each other, positivity of energy severely restricts the possible quantum fluctuations.""")
graduate()
assume(r"""Take \(H\ge0\) with \(H\Omega=0\) and bounded self-adjoint observables \(A_x\) at spatial points in an open set. For each \(x\ne y\) require \([A_x,A_y(t)]=0\) on an open time interval containing zero. Suppose \(A_x\Omega\) belongs to the form domain of \(H\) and \(x\mapsto H^{1/2}A_x\Omega\) is norm continuous. Here \(A_y(t)=e^{itH}A_y e^{-itH}\).""")
consequence('268 272',r"""Put \(v_x=A_x\Omega\). The two expectations in the commutator are \(\langle v_x,e^{itH}v_y\rangle\) and \(\langle v_y,e^{-itH}v_x\rangle\). The spectral theorem permits differentiation at zero in these pairings. Indeed \(|(e^{it\lambda}-1)/t|\le\lambda\) for \(\lambda\ge0\), and the first absolute cross moment is bounded by the product of the two form norms by Cauchy--Schwarz. Thus at distinct points
\[
 0=\left.\partial_t\langle[A_x,A_y(t)]\rangle_\Omega\right|_{t=0}
 =2i\,{\rm Re}\langle H^{1/2}v_x,H^{1/2}v_y\rangle .
\]
Send \(y\to x\). Then \(\|H^{1/2}v_x\|^2=0\), so \(A_x\Omega\in\ker H\). In particular its same-point vacuum commutator vanishes at every time, even for a degenerate ground space.""")
consequence('269 270 272',r"""The delayed vacuum test is incompatible with these hypotheses. This argument does not show that all observables are scalar. Distributional fields without point values and extended measurements with overlapping supports need not satisfy these assumptions.""")

section('Testing the Einstein initial data')
school()
consequence('264 265 268 269 273 274',r"""The metric can be measured jointly over a short time interval because all its entries there commute. This lets us test the geometry of a spatial slice using ordinary real numbers. We must test more than its shape. Its time derivative also enters Einstein's constraints.""")
graduate()
assume(r"""Use the unit future normal \(n^\mu_{\perp}\), induced spatial metric \(h\), extrinsic curvature \(K_{ij}\), trace \(K_{\rm tr}\) and scalar curvature \({}^{(3)}R\). For zero cosmological constant the Hamiltonian constraint reads
\[
 {\cal C}={}^{(3)}R+K_{\rm tr}^2-K_{ij}K^{ij}
   =16\pi G\,T_{\mu\nu}n^\mu_{\perp} n^\nu_{\perp} .
\]
Here \(T\) is the stress tensor. Use this classical expression in the commuting short-time data. No stress tensor is chosen to enforce the answer.""")
consequence('264 268 269 274',r"""Use the ten unit profiles. All fields in a time interval of length less than \(4M\) commute spectrally. The derivative \(\dot X\) is obtained by differentiating both translated profiles in \(L^2\). In the joint vacuum distribution the derivative exists in mean square by the field covariance. The same derivative rule for \(S=\sin X\) follows by the bounded second derivative of sine and Gaussian fourth moments of increments.""")
consequence('264 269 273 274',r"""For each channel the two real Gaussian variables \(X,\dot X\) have variances \(2,2\|f_A'\|^2>0\) and covariance zero, because \(\int f_A\cdot f_A'\,du=0\). Different channels are orthogonal. The twenty numbers have full joint support. In particular the point \(X=\dot X=0\) in all channels lies in the support, with every neighborhood of positive probability. At this point \(S=\dot S=0\).""")
consequence('265 266 273 274',r"""On this slice the shift and its spatial derivatives vanish, \(\partial_t h=0\), and the extrinsic curvature is zero. All three vacuum momentum expressions, spatial divergences of \(K^j{}_i-\delta^j_i K_{\rm tr}\), are then zero. The spatial metric is \(h=(1-\epsilon w)\bar h\). The remaining equation demands zero scalar curvature in vacuum.""")

section('An exact constraint violation')
school()
consequence('263 273 274',r"""At the center the quantum deformation changes the curvature even when the instantaneous motion is zero. The change has the wrong sign for vacuum or for matter with nonnegative energy density measured by the normal observer.""")
graduate()
consequence('263 273 274',r"""Write \(\lambda=1-\epsilon w\). For \(h=\lambda\bar h\) in three spatial dimensions, the conformal scalar curvature formula at a stationary point of \(\lambda\) is
\[
 {}^{(3)}R(h)=\lambda^{-1}{}^{(3)}R(\bar h)-2\lambda^{-2}\bar\Delta\lambda .
\]
Indeed the connection difference is \((\delta^k_i\partial_j\lambda+\delta^k_j\partial_i\lambda-\bar h_{ij}\bar h^{kl}\partial_l\lambda)/(2\lambda)\). At the center only its differentiated terms survive. The reference slice is time symmetric and vacuum, so its scalar curvature is zero.""")
tested('263 273 274',r"""There \(\partial_i\partial_j w=-12\delta_{ij}/M^2\), \(\bar h^{ij}\delta_{ij}=2+F=14/5\), and the first derivatives of \(w\) vanish. Consequently
\[
 \boxed{M^2{\cal C}=-\frac{336\epsilon}{5(1-\epsilon)^2},\qquad
  M^2{\cal C}\big|_{\epsilon=1/8}=-\frac{384}{35}.}
\]
A direct three-dimensional curvature calculation and the independently evaluated four-dimensional contraction \(2G_{\mu\nu}n^\mu_{\perp}n^\nu_{\perp}\) give the same result. Here \(G_{\mu\nu}\) is the Einstein tensor.""")
consequence('266 273 274',r"""The constraint depends continuously on the twenty numbers since all spatial coefficients are fixed functions and the lapse and spatial metric are nonsingular. Hence a neighborhood of positive vacuum probability has negative residual. A single failed constraint rules out the proposed vacuum dynamics.""")
figure('cell-residual','273 274',r"""\textbf{Failure at the center.} The ordinate is \(M^2{\cal C}\) on the zero field and zero velocity data. The dot marks \(\epsilon=1/8\). Checks 273 and 274.""",r"""
\begin{tikzpicture}[font=\sffamily\small,x=35cm,y=.085cm]
\foreach \y in {0,-10,-20,-30}{\draw[slate!24](0,\y)--(.25,\y);\node[left]at(0,\y){\y};}
\draw[ink](0,-30)--(0,0)--(.25,0);
\foreach \x in {0,.125,.25}{\node[above]at(\x,0){\x};}
\draw[rust,very thick,domain=0:.25,samples=65]plot(\x,{-67.2*\x/(1-\x)^2});
\fill[ink](.125,-10.97143)circle(2.3pt);\node[below left]at(.125,-11){\(-384/35\)};
\node at(.125,-35){Amplitude \(\epsilon\)};
\end{tikzpicture}""")

section('Nonlinear stability within the model')
school()
consequence('265 266 275 276',r"""Change the quantum preparation, the shapes of the clock windows or the spatial weights. The differences in the expected metric and inverse entries stay bounded at every time. This tests the model's nonlinear formulas. It does not evolve freely perturbed Einstein data.""")
graduate()
define(r"""Compare two models with the same \(m\), ball and delay, using real profiles \(f_A,\tilde f_A\) in the same windows. Allow different scalar spatial amplitudes \(p=\epsilon w,\tilde p=\tilde\epsilon\tilde w\) in \([0,1/4]\) vanishing outside \(B\). Use the uniform profile distance \(d=\max_A\|f_A-\tilde f_A\|_2\). Let \(\varrho,\tilde\varrho\) be density matrices and assume \(n_*={\rm Tr}(\varrho(N+I))<\infty\) for particle number \(N\) when varying profiles. Put \(\delta=\|\varrho-\tilde\varrho\|_1\), the trace norm difference.""")
consequence('264 265 275 276',r"""At a common time all fields in both models commute spectrally. For the change of a single sine the absolute difference is at most \(|Q(z)|\), with \(\|z\|\le\sqrt2 d\) by disjoint windows. The ladder estimates on each particle sector give \(\|Q(z)\xi\|\le2\|z\|\|(N+I)^{1/2}\xi\|\). Therefore the expected absolute difference is at most \(2\sqrt{2n_*}d\), by Cauchy--Schwarz and decomposition of the state. Bound the matrix norm by the sum over sixteen entries. With \(\alpha=\sup_x\max(p,\tilde p)\), the expected norm of the change of \(L\) is bounded by
\[
 B_*=\tfrac32\|p-\tilde p\|_\infty+4\alpha\sqrt{2n_*}\,d .
\]""")
consequence('265 266 275 276',r"""Use \(L^{-1}-\tilde L^{-1}=L^{-1}(\tilde L-L)\tilde L^{-1}\), then trace duality for the change of state. Writing \(\Delta\langle\cdot\rangle\) for the two-model expectation difference, each frame entry obeys
\[
 \sup_{t,x}|\Delta\langle L_{ab}\rangle|\le B_*+11\delta/8,\qquad
 \sup_{t,x}|\Delta\langle (L^{-1})_{ab}\rangle|
 \le64B_*/25+8\delta/5 .
\]
For unchanged profiles the term containing \(d\) is omitted and no number moment is needed. The constants are independent of the elapsed time.""")

section('What has and has not been proved')
school()
consequence('263 265 266 268 269 273 275',r"""Every entry of a quantum metric can obey the light travel test even when measurements at different times depend on their order. That is only one requirement on gravity. In this example Einstein's equation for the curvature of a spatial slice gives a definite failure.""")
graduate()
level('Within the construction')
consequence('263 264 265 266 267 268 269 275 276',r"""The prescribed map from clock profiles to a metric is local in the commutator sense. It acts on a four-dimensional exterior with the same ADM mass for all states. The uniform estimates concern expected entries and inverse entries in a fixed frame. They allow perturbations of the ten profiles, states and spatial weight within the stated class.""")
level('What must change for Einstein dynamics')
consequence('263 268 269 270 271 272 273 274',r"""The time translation generator is independent of the boundary mass and unbounded below. With distinct-point spacelike commutativity and energy form continuity, a nonnegative generator with a vacuum ground state excludes the same nonzero vacuum test. Independently, exact local commutativity with the entire boundary generator would freeze the local observables under the stated limit hypothesis. The nonzero Hamiltonian residual supplies a direct check within the model.""")
assume(r"""The construction gives a proposed operator assignment. There is no demonstrated equivalence between these ten fluctuating entries and the physical graviton degrees of freedom. General nonlinear stability, evolution through the horizon, exclusion of trapped surfaces and unification at all energies are \textbf{NOT COMPUTED}. The obstructions do not exclude every possible quantization.""")
cell_study=body[:]

body=[]
section('Origin of the metric construction')
school()
source('Owner request','Research question',r"""The question concerns spacelike commutativity of the whole metric at fixed mass. I chose a four-dimensional Schwarzschild exterior with ten operator perturbations supported in a ball. The construction and tests were developed without web or literature search. No claim of historical priority is made.""")
consequence('263 264 265 267 268',r"""The distant mass stays fixed because every change is confined to a bounded region. Signals can cross that region before two clock windows that share complementary quantum quantities can overlap.""")
graduate()
assume(r"""Use light speed and reduced Planck constant one, Newton constant \(G>0\), zero electric charge and cosmological constant, \(m>0\) constant and \(M=Gm\). Use static time \(t\), Cartesian spatial coordinates \(x\), \(r=|x|>2M,\ n=x/r,\ F=1-2M/r\). Take
\[
 e^0=\sqrt F\,dt,\quad e^i=dx^i+(F^{-1/2}-1)n^i\,dr,\quad
 \bar g=\eta_{ab}e^a\otimes e^b,\quad\eta={\rm diag}(-1,1,1,1).
\]
Frame indices run from zero to three, spatial indices from one to three.""")
tested('263',r"""The spatial metric is \(\bar h_{ij}=\delta_{ij}+2M n_i n_j/(r-2M)\). The reference Ricci tensor is zero. The ADM surface mass, meaning the limit of the integral of \(n^i(\partial_j\bar h_{ij}-\partial_i\bar h_{jj})\) divided by \(16\pi G\), is \(\lim_{r\to\infty}r M/(G(r-2M))=m\).""")
consequence('263 267 274',r"""Use \(x_0=(10M,0,0)\), the ball of radius \(M\) about \(x_0\), and \(w=(1-|x-x_0|^2/M^2)_+^6\), with positive part denoted by a subscript plus. This cutoff is \(C^5\). A straight path within the ball has optical length at most \(\int |dx|/F\le18M/7\), since \(r\ge9M\) there. The optical length is the travel time of a null path along the specified segment.""")

section('Creation, locality and the timelike check')
school()
consequence('264 268 269',r"""Each oscillator appears in two windows. Different quantities of that oscillator can disagree about their order. The window centers are five units apart and the widths are one, using \(M\) as the time unit.""")
graduate()
assume(r"""Use symmetric Fock space over \(L^2(\mathbb R,du;\mathbb C^{10})\), inner product linear in the second slot, creation \(a^\dagger(v)\), adjoint \(a(v)\), and \([a(v),a^\dagger(z)]=\langle v,z\rangle I\) with identity \(I\). Use the Weyl relations for the exponentials of \(Q(v)=a^\dagger(v)+a(v)\).""")
define(r"""For real profiles \(f\) supported in \([-M/2,M/2]\) write \(f_t(u)=f(u-t)\), \(D=5M\). Assign creation \(a^\dagger(f_t+i f_{t-D})\) and field \(X_f(t)=Q(f_t+i f_{t-D})\). Use one profile \(f_A\) per unordered pair \(A=(a,b)\). Put
\[
 S_{ab}=\sin X_{f_A},\quad
 L=\eta-\epsilon w(I_4+S/8),\quad
 \widehat g=L_{ab}e^a\otimes e^b,\qquad0<\epsilon\le1/4 .
\]
Here \(I_4\) is the numerical identity and \(S\) is symmetric.""")
consequence('264 265 266 267 268',r"""The commutator of \(X_f(t),X_h(s)\) is \(2iI\) times \(\langle f_t,h_{s-D}\rangle-\langle f_{t-D},h_s\rangle\). Both terms vanish for \(|s-t|\le4M\), which covers every reference-spacelike pair in the ball. At equal time the joint spectra give \(\|S\|\le4\), so \(I_4+S/8\) lies between \(I_4/2\) and \(3I_4/2\). Thus \(L\) has Lorentz signature, \(\|L\|\le11/8\), \(\|L^{-1}\|\le8/5\) and the reference cones can only widen. Weyl commutativity gives commuting spectral functions for every metric and inverse entry at spacelike separation. Outside the ball the metric is numerical.""")
tested('264 269',r"""For the same real unit profile \(f\) in one channel at both times, \(X=X_f(0),Y=X_f(D)\) satisfy \([X,Y]=2iI\). Their vacuum Weyl product for signs \(\sigma,\tau=\pm1\) has expectation \(e^{-2-i\sigma\tau}\) in the order \(e^{i\sigma X}e^{i\tau Y}\). The sine commutator has expectation \(2ie^{-2}\sin(1)\), nonzero.""")

section('Two independent restrictions on time evolution')
school()
consequence('263 269 270 271 272',r"""The model has an independent way to advance the clock. Replacing it by one fixed mass would stop the motion. A different test checks what a lowest-energy state would allow.""")
graduate()
consequence('264 269 270',r"""Translation on the oscillator labels is \(U_t f(u)=f(u-t)\) with generator \(i\,d/du\) in the convention \(e^{itK}\). The Fourier variable on \(e^{-iku}\) runs over all real \(k\). The generator on Fock space adds these frequencies. Its vacuum is invariant and its spectrum is unbounded below.""")
assume(r"""For the first test assume a physical observable \(A(t)\) with fixed compact spatial support and a Hamiltonian \(H\) whose commutator is a boundary limit. Specifically assume on a dense test space
\[
 \partial_t\langle\xi,A(t)\zeta\rangle
 =i\lim_{R\to\infty}\langle\xi,[B_R(t),A(t)]\zeta\rangle
\]
for boundary observables \(B_R\) localized on shells spacelike to the support at sufficiently large radius \(R\). Assume spacelike commutativity.""")
consequence('263 268 271',r"""Every sufficiently distant commutator vanishes. Hence \(A(t)\) is constant for bounded observables, by the mean value theorem and density. When \(H=mI\) on a sector preserved by \(A\), the two phases in \(e^{itH}Ae^{-itH}\) cancel directly.""")
assume(r"""For the second test assume \(H\ge0,\ H\Omega=0\), bounded self-adjoint point observables \(A_x\) for \(x\) in an open spatial set with \(H^{1/2}A_x\Omega\) continuous in position, and commutativity of \(A_x\) with \(A_y(t)=e^{itH}A_y e^{-itH}\) on an open time interval about zero for each \(x\ne y\).""")
consequence('268 269 272',r"""The derivative at zero of \(\langle\Omega,[A_x,A_y(t)]\Omega\rangle\) is \(2i\,{\rm Re}\langle H^{1/2}A_x\Omega,H^{1/2}A_y\Omega\rangle\). The spectral theorem gives this by bounding the difference quotient by energy and applying Cauchy--Schwarz. The derivative vanishes at distinct points. Continuity then gives \(A_x\Omega\in\ker H\), excluding the nonzero same-point vacuum commutator under these assumptions. Singular fields need not meet the continuity condition.""")

section('Constraint and stability calculations')
school()
consequence('266 273 274 275',r"""The metric readings stay bounded as time passes. Yet some of the allowed readings require negative energy density in Einstein's equation. The two tests address different questions.""")
graduate()
consequence('264 268 269 274',r"""Take \(f_A=c(1-4u^2/M^2)_+^6v_A\), with real orthonormal channel vectors \(v_A\) and normalization \(c>0\) giving unit norm. On a time interval shorter than \(4M\) all the fields commute. The translated profiles have square integrable derivatives. At one time the vacuum fields and their derivatives have a joint Gaussian law with independent channels and diagonal covariance \(2,2\|f_A'\|^2>0\) per channel by integration by parts. The zero data lie in its support.""")
tested('263 265 273 274',r"""There \(S=\partial_t S=0\). Spatial metric \(h=(1-\epsilon w)\bar h\) has zero extrinsic curvature since the shift and spatial metric velocity vanish. The vacuum Hamiltonian constraint reduces to zero spatial scalar curvature \({}^{(3)}R\). At the center, \(\partial_i\partial_jw=-12\delta_{ij}/M^2\), \(\partial_iw=0\), and \({\rm tr}(\bar h^{-1})=14/5\) in Cartesian coordinates. The conformal change gives
\[
 M^2{}^{(3)}R=\frac{2\epsilon M^2\bar\Delta w}{(1-\epsilon)^2}
 =-\frac{336\epsilon}{5(1-\epsilon)^2} .
\]
Here \(\bar\Delta\) uses \(\bar h\). The value is \(-384/35\) at \(\epsilon=1/8\), requiring negative normal energy density by division of the curvature by \(16\pi G\). The violation persists on an open set by continuity.""")
consequence('265 266 275 276',r"""Compare two models at fixed mass and delay, replacing \(\epsilon w\) by spatial amplitudes \(p,\tilde p\) in \([0,\alpha]\), \(\alpha\le1/4\), and profile distance \(d=\max_A\|f_A-\tilde f_A\|_2\). For density matrices \(\varrho,\tilde\varrho\) write \(n_*={\rm Tr}(\varrho(N+I))<\infty\) with particle count \(N\), and \(\delta=\|\varrho-\tilde\varrho\|_1\) in trace norm. The common equal-time spectral calculus, sine slope and ladder bounds give mean absolute change at most \(2\sqrt{2n_*}d\) per sine at equal time. Sum over the sixteen entries to obtain \(B_*=\tfrac32\|p-\tilde p\|_\infty+4\alpha\sqrt{2n_*}d\). The inverse identity and trace duality bound changes of expected frame entries by \(B_*+11\delta/8\) and inverse entries by \(64B_*/25+8\delta/5\) for all times.""")

section('Calculation record and review')
school()
source('Local execution','Method',r"""Six programs evaluate the same integer instructions. The symbolic calculation uses a different route to the curvature. Finite examples can expose mistakes. The claims about all points and times depend on the proofs.""")
graduate()
cell_topics=['Exterior mass and coframe','Translated oscillator profiles','Ten symmetric directions','Signature and inverse bounds','Optical crossing time','Spacelike commutators','Timelike vacuum phase','Translation generator','Boundary time evolution','Ground state derivative','Hamiltonian residual','Cutoff and field derivatives','Profile and inverse changes','Trace estimates']
table([('Check','Test','Per run')]+[(str(i),cell_topics[i-263],format(counts['rust'][i],',')) for i in range(263,277)],[computed([i]) for i in range(263,277)])
source('Evidence '+cell_commit,'Local calculation paths',r"""Each of Rust, C, C++, Python, Ruby and Wolfram Language recorded \textbf{"""+format(sum(counts['rust'][i] for i in range(263,277)),',')+r"""} new comparisons and \textbf{"""+format(sum(counts['rust'][i] for i in range(1,277)),',')+r"""} overall. The deterministic calculation commit covering twelve registered paths is\par \texttt{"""+cell_commit+r"""}""")
source('Calculation corrections','Local reruns',r"""A large integer literal exceeded the C++ reader's input range. I factored the integer into smaller operands before evaluation. I clarified the cutoff regularity, the interval of possible overlap, the squared norm, the commutator order and the curvature contraction. All six ran again. Document review clarified the spacelike region, channel labels, Gaussian variables and hypotheses of the ground state test.""")
source('Review assignments','Conversation activity',r"""Match /root/cell\_terms for terminology and /root/cell\_paper, /root/cell\_record and /root/cell\_master for text and ledger checks. These are internal reviews.""")

section('Reproduction and limits')
school()
consequence('273',r"""At the zero data the slice scalar curvature equals twice the normal component of the spacetime Einstein tensor. Their common negative value violates the vacuum constraint.""")
graduate()
source('Local verification commands','Configured Mac',r"""Start at the project root. Full verification runs all six languages, including the installed Wolfram kernel. The additional Cargo sequence repeats the Rust run. No time integration is used.""")
for command in ['source my-venv/bin/activate','make check',r'DIRECT\_WOLFRAM\_KERNEL=1 make verify',
                r'work=\$(mktemp -d)',r'python checks/program.py "\$work/ops"',
                'cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline',
                r'/Users/nsh/.cargo/bin/cargo run --offline -- "\$work/ops"','cd ../..','make check','make build',
                'scripts/Publish-and-Verify.command --preflight']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Configured Mac','Local verification commands')))
source('Verification scope','Proof and program',r"""The integer program checks translated support, matrix bounds, the slice curvature and finite trace examples. Wolfram also tests the restricted window overlap condition, the ADM integrand and twice the normal component of the four-dimensional Einstein tensor. The continuum spectral and stability arguments use the stated hypotheses.""")
assume(r"""General nonlinear Einstein stability, a positive-energy realization of the delayed model, and unification at all energies are \textbf{NOT COMPUTED}.""")
source('Transport','Publication procedure',r"""The initial Git request failed to resolve github.com. From the project root on a networked Mac run \texttt{scripts/Publish-and-Verify.command} to publish and verify main. Local validation cannot certify the remote commit.""")
cell_record=body[:]


# The sixteen editions below are the reviewed sources of the new part.
# Use their blocks directly so prose, proof steps, figures and check IDs
# cannot drift between the two collected editions and the separate ones.
gravity_pairs = (
    ('Trapped surfaces', 'Original geometries and modified sources', 167,181,
     trapping_study,trapping_record),
    ('Elastic collapse', 'Charge, shear and the turning radius',182,191,
     elastic_study,elastic_record),
    ('Neutral collapse', 'Radial stability and quantum noise',192,206,
     neutral_study,neutral_record),
    ('Tensor stability', 'Six components and the mixture test',207,219,
     tensor_study,tensor_record),
    ('Correlated gravity', 'Joint outcomes and classical evolution',220,234,
     correlation_study,correlation_record),
    ('Quantum metric', 'A cylindrical wave with an energy limit',235,248,
     metric_study,metric_record),
    ('Wave locality', 'Local waves and the radial obstruction',249,262,
     wave_study,wave_record),
    ('Full metric', 'Ten entries and a failed vacuum constraint',263,276,
     cell_study,cell_record),
)
gravity_source = '292e4598e551fdb31ca0b813d7938055f88056cb'
gravity_parts = [blocks for *_,paper_blocks,notes in gravity_pairs
                 for blocks in (paper_blocks,notes)]
def page_count(blocks):
    return sum(item[0]=='page' for item in blocks)

# Keys are *printed* page numbers. Preserve both historical page schemes.
# The master already contains the full collected sequence on pages 169-328.
def gravity_ranges(first):
    result={}
    for index,(short,_,lo,hi,paper_blocks,notes) in enumerate(gravity_pairs,1):
        record=first+page_count(paper_blocks)
        after=record+page_count(notes)
        result[index]=(first,record,after)
        first=after
    return result
# These pages supersede the zero-Lambda studies for physical applications.
body=[]
section('Gravity with a positive cosmological constant')
school()
consequence('277 278 279 287 292',r"""Imagine two rulers. One is set by the mass of a star. The other measures the scale of cosmic expansion. The earlier comparison discarded the second. That changes which spheres can hold a stationary observer, even when the correction near the star is tiny. It also changes the equation a proposed quantum metric must pass.""")
source('Owner correction, 25 December 2026','Cosmological constant and the eight-study integration',r"""\textbf{Reading order.} Use this chapter for the eight answers. The parts marked “Zero Lambda” preserve the old problems and derivations for comparison only. Never transfer a condition at infinity or a numerical threshold from those controls without rederiving it.""")
graduate()
assume(r"""Use four dimensions, signature \((-+++)\), light speed and reduced Planck constant one, Newton constant \(G>0\), stress tensor \(T_{ab}\) and Einstein tensor \(G_{ab}=\mathrm{Ric}_{ab}-g_{ab}\mathcal R/2\) with spacetime scalar curvature \(\mathcal R\). Fix
\[
 G_{ab}+\Lambda g_{ab}=\kappa T_{ab},\qquad
 \kappa=8\pi G,\qquad H=\sqrt{\Lambda/3}>0.
\]
Here \(H\) is an inverse length. For spherical examples let \(M>0\) be a mass length and take \(0<d=H^2M^2\le10^{-5}\), except when deriving the general horizon criterion. This is a sufficient domain chosen for proofs. No fit of \(H\) is attempted.""")
source('Planck Collaboration, Planck 2018 results VI, arXiv:1807.06209v4','Abstract, p. 1',r"""The \href{https://arxiv.org/abs/1807.06209}{Planck 2018 cosmological parameters}, abstract, report consistency with a spatially flat cosmological model containing a cosmological constant and cold dark matter.""")
source('DESI Collaboration, DESI DR2 Results II, arXiv:2503.14738v3','Abstract, results combining surveys',r"""The \href{https://arxiv.org/abs/2503.14738}{DESI DR2 distance analysis}, abstract, reports a preference for evolving dark energy in some combined data sets. Positive constant \(\Lambda\) is a model choice here. The data do not uniquely identify that law.""")
level('What changes in each study')
table([('Study','Revised problem','Result and checks'),
       ('1','Vacuum, dust and a density cap','Local tests 277--280'),
       ('2','Charged solid and field energy','Two turns 277, 281'),
       ('3','Neutral star with adjusted stress','Radial bound 282--283'),
       ('4, 5','Tensor motion and joint outcomes','Local control 284--286'),
       ('6, 7','Expanding cylinder and wave support','Linear tests 287--290'),
       ('8','Delayed quantum metric in a static patch','Failure 291--292')],
       [computed(ids) for ids in ([277,278,279,280],[277,281],[282,283],[284,285,286],[287,288,289,290],[291,292])])

section('Solve for the exterior before using it')
school()
consequence('277 278',r"""Radius \(r\) labels spheres of area \(4\pi r^2\). Keep the star fixed and double \(r\). The mass correction halves, while the cosmic correction grows fourfold. Dropping the growing term and then taking the radius to infinity changes the question.""")
graduate()
define(r"""Write \(d\Omega^2=d\theta^2+\sin^2\theta\,d\phi^2\) for unit sphere geometry. On a static spherical interval take
\[
 ds^2=-e^{2\psi(r)} f(r)\,dT^2+dr^2/f(r)+r^2 d\Omega^2,\quad f>0.
\]
A prime denotes \(d/dr\). Set \(\mu(r)=r[1-f(r)-H^2r^2]/2\). This subtracts the cosmological contribution from the geometric spherical mass length \(r(1-\nabla r\cdot\nabla r)/2\).""")
consequence('171 184 277 284',r"""For lapse \(N=e^\psi\sqrt f\), the radial connections are \(\Gamma^T_{Tr}=N'/N,\ \Gamma^r_{TT}=fNN',\ \Gamma^r_{rr}=-f'/(2f),\ \Gamma^r_{\theta\theta}=-rf,\ \Gamma^\theta_{\theta r}=1/r\), with analogous azimuthal factors. Contracting gives
\[
 G^T{}_T=\frac{rf'+f-1}{r^2},\qquad
 G^r{}_r-G^T{}_T=\frac{2f\psi'}r,\qquad
 \kappa\rho=\frac{2\mu'}{r^2},
\]
where \(\rho=-T^T{}_T\). Vacuum and radial electric fields both have \(T^r{}_r=-\rho\). Thus \(\psi\) is constant and can be absorbed into \(T\). Then \(G^\theta{}_\theta=f''/2+f'/r\), also the azimuthal value.""")
tested('184 277 281',r"""For vacuum put \(Q=0\). For geometrized charge \(Q\) take field \(F_{Tr}=Q/r^2\), so \(\partial_r(r^2 F^{Tr})=0\), with \(\kappa T^a{}_b=Q^2 r^{-4}\operatorname{diag}(-1,-1,1,1)\). Integrate \(2\mu'=Q^2/r^2\), calling the constant \(M\). The answer is
\[
 \boxed{\mu=M-\frac{Q^2}{2r},\qquad f=1-\frac{2M}{r}+\frac{Q^2}{r^2}-H^2r^2.}
\]
Indeed \(G^T{}_T+3H^2=-Q^2/r^4\) and \(G^\theta{}_\theta+3H^2=Q^2/r^4\).""")
consequence('277 278',r"""For \(Q=0\) this is the Kottler or Schwarzschild--de Sitter solution. The curvature contraction \(R_{abcd}R^{abcd}=(f'')^2+4(f'/r)^2+4[(1-f)/r^2]^2=48M^2/r^6+24H^4\) stays finite at positive roots. A regular null chart distinguishes these roots from the central singularity. This derivation fixes the static family up to clock normalization.""")
assume(r"""Use the local parameter \(M\) of the solved exterior. No asymptotically flat mass or clock at infinity is assumed.""")

section('Study 1. Two horizons and one static region')
school()
consequence('277 278',r"""A positive \(f\) permits a clock at fixed radius. The mass term excludes such clocks near the center. The cosmic term excludes them again far away. Watch the area of an outgoing flash to test the future black-hole region.""")
graduate()
consequence('277 278',r"""Put \(x=r/M\) in neutral vacuum. The unique maximum of \(f=1-2/x-dx^2\) occurs at \(x=d^{-1/3}\), with value \(1-3d^{1/3}\). Both ends have negative sign. There are two simple positive roots \(r_b<r_c\) precisely when
\[
 27d=9\Lambda M^2<1.
\]
Equality gives a double root at \(3M\). Above it there is no static interval in this family. Under the example bound \(f(2M)<0,\ f(3M)>0,\ f(12M)>0\), hence \(2M<r_b<3M<12M<r_c\). Arbitrarily increasing \(M\) at fixed \(\Lambda\) loses the patch.""")
figure('lambda-horizons','277 278',r"""\textbf{Two roots.} With \(y=Hr\), a horizon satisfies \(y-y^3=2HM\). The shaded interval has positive lapse squared. The dashed line is the critical level. For visibility the lower line illustrates \(2HM=1/5\) outside the small-\(d\) examples. Checks 277 and 278.""",r"""
\begin{tikzpicture}[x=10.5cm,y=8cm,font=\sffamily\small]
\fill[mist] (.20915,.2) -- plot[domain=.20915:.87888,samples=70](\x,{\x-\x*\x*\x}) -- cycle;
\draw[->,slate](0,0)--(1.09,0)node[right]{$y$};
\draw[->,slate](0,0)--(0,.475)node[above]{$y-y^3$};
\draw[slate,dashed](0,.3849)--(1,.3849)node[right]{$2/(3\sqrt3)$};
\draw[rust,thick](0,.2)--(1,.2)node[right]{$2HM$};
\draw[sea,very thick]plot[domain=0:1,samples=80](\x,{\x-\x*\x*\x});
\foreach \p/\l in {.20915/b,.87888/c}{\draw[ink,dotted](\p,.2)--(\p,0)node[below]{$Hr_\l$};\fill[ink](\p,.2)circle(2pt);}
\node[ink]at(.55,.277){static};
\node[below] at(1,0){$1$};
\end{tikzpicture}""")
consequence('167 278',r"""Use \(dv=dT+dr/f\) and the regular continuation with radial metric \(-f\,dv^2+2\,dv\,dr\), determinant \(-1\). Continue the future direction inward from \(r_b<r<r_c\) across the future black-hole horizon. For \(\ell=\partial_v+(f/2)\partial_r,\ n=-\partial_r\), both null with \(\ell\cdot n=-1\), expansion is fractional area change, \(\theta_k=2k(r)/r\). Thus \(\theta_\ell=f/r,\ \theta_n=-2/r\). Below \(r_b\) both are negative. A time-reversed extension would reverse the verdict. No future-trapping conclusion at the far horizon follows from the sign of \(f\) alone.""")

section('Study 1. Let a dust star fall')
school()
consequence('278 279',r"""Start a dust ball at rest. The extra outward acceleration shifts its starting radius. The surface still falls through the smaller horizon. A moment later even a slightly smaller sphere in the dust traps light.""")
graduate()
assume(r"""Use proper time \(\tau\) and a homogeneous closed interior
\(ds^2=-d\tau^2+a(\tau)^2(d\chi^2+\sin^2\chi\,d\Omega^2)\).
Let \(s=\sin\chi_b\), \(0<\chi_b<\pi/2\), \(R=as\) at the boundary. A dot denotes \(d/d\tau\). Match to \(f=1-C,\ C(r)=2\mu(r)/r+H^2r^2\) with \(\psi=0\). Here \(\mu\) can include exterior matter.""")
consequence('168 171 174 175 277 279',r"""The normal and spatial Einstein equations are \(3(\dot a^2+1)/a^2=\kappa\rho+3H^2\) and \(2\ddot a/a+(\dot a^2+1)/a^2=3H^2-\kappa P\). Equating the squared radial gradients at the join and differentiating on moving arcs gives
\[
 \dot R^2=C(R)-s^2,\quad \ddot R=C'(R)/2,\quad
 \kappa\rho=\frac{6\mu(R)}{R^3},\qquad \kappa P=-\frac{2\mu'(R)}{R^2}.
\]
The acceleration equation continues through a simple turn and enforces the spatial equation there. Differentiation gives \(\dot\rho+3\dot R(\rho+P)/R=0\). Outside, \(\kappa p_r=-2\mu'/r^2,\ \kappa p_\perp=-\mu''/r\), so radial traction agrees.""")
consequence('175 184 186 279',r"""The induced geometry is \(-d\tau^2+R^2d\Omega^2\). The outward normal derivative of radius equals \(\cos\chi_b=\sqrt{f+\dot R^2}\) on both sides. The two normal accelerations are zero and \((\ddot R+f'/2)/\cos\chi_b=0\). These fix both independent components of the boundary bending, hence there is no thin gravitational shell. At a future crossing the ingoing chart gives \(\dot v=1/(\cos\chi_b-\dot R)\), finite.""")
consequence('168 278 279',r"""For dust take \(\mu=M,\ s=1/2\). On \(1\le x=R/M\le9\), \(C=2/x+dx^2\) strictly decreases since \(dx^3<1\). At 8 it exceeds \(1/4\), at 9 it falls below. The inner rest point lies between them. The collapsing branch reaches \(r_b\) in finite proper time by integrating \(dR/\sqrt{C-s^2}\) in reverse radial order. The endpoint singularity is an integrable inverse square root. At the surface the signs of the expansions are those of \(\dot R\pm\cos\chi_b\). Just below \(r_b\) both are negative, also on nearby inner spheres by continuity.""")

section('Study 1. A density cap changes the answer')
school()
consequence('170 173 279 280',r"""Spread a fixed mass over a core whose central density stays finite. If the strength of gravity peaks low enough the ball bounces while light can still escape through the surface. We must check the whole region out to the chosen wall.""")
graduate()
assume(r"""Assign \(\mu(r)=Mr^3/(r^2+b^2)^{3/2}\) with core length \(b=M\). This is the saturated response \(D/[1+(D/\rho_*)^{2/3}]^{3/2}\) to \(D=3M/(4\pi G r^3)\), with \(\rho_*=3M/(4\pi G b^3)\), multiplied by \(4\pi G r^3/3\). This prescription changes the source. Set \(s^2=1/2\) in the moving ball.""")
consequence('170 172 173 279 280',r"""With \(x=r/M\), \(C=C_0+dx^2,\ C_0=2x^2/(1+x^2)^{3/2}\). The maximum of \(C_0\) at \(\sqrt2\) is \(4/(3\sqrt3)<4/5\). Thus \(C<4/5+144/10^5<1\) on \(0\le x\le12\). At the center \(\mu=O(r^3)\) makes the static geometry regular. For the moving ball internal compactness is \(C(R)(\sin\chi/s)^2\).""")
consequence('174 176 279 280',r"""The level \(1/2\) is crossed once in \((0,1)\) and once in \((2,5)\). Indeed \(C(1),C(2)>1/2>C(5)\) in dimensionless radius. On \([1,2]\) the minimum of \(C_0\) is at an endpoint. The derivative divided by \(2x\) is \((2-x^2)/(1+x^2)^{5/2}+d\), positive up to 1 and negative on \([2,5]\) since \(2/26^{5/2}>10^{-5}\). The inner allowed component has two simple turns.""")
figure('lambda-core','279 280',r"""\textbf{Two different tests.} At \(d=10^{-5}\) motion requires \(C\ge s^2\). A round horizon would require the higher line. Only the interval shown is tested. Checks 279 and 280.""",r"""
\begin{tikzpicture}[x=.9cm,y=3cm,font=\sffamily\small]
\draw[slate,->](0,0)--(12.7,0)node[right]{$r/M$};\draw[slate,->](0,0)--(0,1.22)node[above]{$C$};
\foreach \i in {1,2,5,8,12}{\draw[slate](\i,0)--(\i,-.04)node[below]{\i};}
\draw[rust,thick](0,1)--(12,1)node[right]{$1$};
\draw[ink,dashed](0,.5)--(12,.5)node[right]{$s^2$};
\draw[sea,very thick]plot[domain=0:12,samples=105](\x,{2*\x*\x/((1+\x*\x)*sqrt(1+\x*\x))+.00001*\x*\x});
\end{tikzpicture}""")
consequence('173 180 181 280',r"""At fixed \(\rho_*\), however, \(M/b\) grows like \(M^{2/3}\). The cap does not give this bound for every mass. For \(X=(D/\rho_*)^{2/3}\), differentiating the specified response \(\rho(D)\) and \(P=D\rho_D-\rho\) yields \(dP/d\rho=-5X/[3(1+X)]<0\). This instability of the fluid law survives adding \(\Lambda\) to the field equations.""")

section('Study 2. A charged ball with two turns')
school()
consequence('277 279 281',r"""Charge stores energy between spheres. Use a second sphere at a finite radius to count it. The earlier stationary observer at infinity has no place in this geometry. The new orbit can still oscillate between two turning radii.""")
graduate()
assume(r"""Put charge on a comoving boundary, with zero interior electric field, a jump in electric flux and no surface stress. Impose this idealization independently of the matter model. Use the solved exterior with \(Q/M=5/4\). Write \(x=Q^2/(MR)\) on the orbit and \(s^2=399/625\).""")
consequence('182 183 184 186 277 279 281',r"""The jump supplies surface charge \(Q/(4\pi R^2)\) in flux units. The interior uses \(\mu(R)=M-Q^2/(2R)\), giving \(\kappa P=-Q^2/R^4\), the exterior radial tension. With \(R<B<12M\) the exterior mass increment is
\[
 \mu(B)-\mu(R)=\int_R^B\frac{Q^2}{2r^2}\,dr
 =\frac{Q^2}2(1/R-1/B).
\]
This is the spherical mass balance. A level with assigned energy \(\mu(R)/G\) plus this increment divided by \(G\) gives \(\mu(B)/G\). Equating it to \(M/G\) at finite \(B\) omits \(Q^2/(2GB)\).""")
tested('277 279 281',r"""The motion obeys
\[
 \dot R^2=\frac{16}{25}\big[1-(x-1)^2\big]+d\,\frac{(25/16)^2}{x^2}-\frac{399}{625}.
\]
This is negative at \(9/10,11/10\), positive at 1. The second derivative \(-32/25+6d(25/16)^2/x^4\) is negative throughout this interval. Hence the two roots are simple and unique there. For both bouncing examples, writing \(R_-<R_+\) for the turns, the exact proper period is \(2\int_{R_-}^{R_+}dR/\sqrt{C(R)-s^2}\). The charged exterior has \(C\le16/25+144d<1\) up to \(12M\).""")
consequence('183 187 188 189 281',r"""With \(D=3M/(4\pi GR^3)\), \(\rho=D(1-x/2)\), \(P=-Dx/6\), prescribe shear modulus \(3(\rho+P)/4\). Differentiation along the fixed-charge material law gives \(dP/d\rho=-2x/[3(3-2x)]\). Shear adds \(4/3\) times the squared transverse speed \(3/4\) to this derivative. Thus \(1/12\le c_L^2=1-2x/[3(3-2x)]\le1/2\) by monotonicity. These are short-wave speeds. Charged surface microphysics and full stability are \textbf{NOT COMPUTED}.""")

figure('lambda-charge','279 281',r''' \textbf{Allowed orbit.} Positive squared speed lies between the two zero crossings. The vertical scale is magnified by a thousand at \(d=10^{-5}\). Checks 279 and 281.''',r'''
\begin{tikzpicture}[x=5cm,y=.42cm,font=\sffamily\small]
\draw[slate,->](-1.1,0)--(1.16,0)node[right]{$x$};
\draw[slate,->](0,-5.4)--(0,2.65)node[right]{$10^3\dot R^2$};
\foreach \i/\labelx in {-1/0.90,0/1.00,1/1.10}{\draw[slate](\i,-.12)--(\i,.12);\node[below]at(\i,-5.45){\labelx};}
\draw[sea,very thick]plot[domain=-1:1,samples=61](\x,{1.6-6.4*\x*\x+.0244140625/((1+.1*\x)*(1+.1*\x))});
\foreach \j in {-4,-2,1}{\draw[slate](0,\j)--(-.02,\j)node[left]{\j};}
\draw[slate,dotted](-1,-5.3)--(-1,0)(1,-5.3)--(1,0);
\end{tikzpicture}''')

section('Study 3. Rebuild the neutral pressure law')
school()
consequence('192 195 282 283',r"""The cosmological term accelerates each layer outward. Keeping the old pressure would leave an extra push. I reduce the supporting force by precisely that amount. This choice recovers a solvable motion, with clocks that still depend on the cosmic term.""")
graduate()
define(r"""Use shell label \(0\le x\le1\), metric \(-N^2dt^2+A^2dx^2+R^2d\Omega^2\), \(D=N^{-1}\partial_t,\ E=A^{-1}\partial_x,\ U=DR,\ \Gamma=ER,\ c=E\log N\). Prime means \(\partial_x|_t\). Choose \(L=8M,\ a=M/L=1/8,\ \mu=Mx^3\). The center follows by smooth limits.""")
consequence('193 194 282',r"""For zero radial pressure and flux use
\[
 \Gamma^2=1+U^2-2\mu/R-H^2 R^2,\quad A=R'/\Gamma,\quad
 DU=-\mu/R^2+H^2R+c\Gamma,\quad D\Gamma=cU .
\]
The last equation follows by differentiating the first. The \(D,E\) frame Hessian of \(R\) has \(H_{00}=DU-c\Gamma,\ H_{01}=D\Gamma-cU=0,\ H_{11}=E\Gamma-wU\), where \(w=D\log A=U'/R'\). Hence
\[
 H_{00}=-\mu/R^2+H^2R,\qquad H_{11}=\mu/R^2-\mu'/(RR')-H^2R.
\]
Set \(B_0=(1+U^2-\Gamma^2)/R^2\). The Einstein components \(G_{00}=B_0-2H_{11}/R,\ G_{11}=-B_0-2H_{00}/R,\ G_{01}=-2H_{01}/R\) give \(\kappa\rho=2\mu'/(R^2R')\), \(p_r=0\) and zero flux after including \(\Lambda\).""")
consequence('193 194 282',r"""For the angular component differentiate \(w\) to get \(Dw+w^2=(DU)'/R'+c(DU-Uw)/\Gamma\). Substitute \(DU\) and the \(x\) derivative of \(\Gamma^2\) into the radial plane curvature
\[
 K=Dw+w^2-Ec-c^2=\frac{2\mu}{R^3}-\frac{\mu'}{R^2 R'}+H^2-\frac{c\mu'}{\Gamma RR'} .
\]
Then \(G_{22}+\Lambda=(H_{11}-H_{00})/R-K+3H^2=c\mu'/(\Gamma RR')=\kappa p_\perp\), also in the other angular direction. Thus \(2p_\perp/\rho=cR/\Gamma\).""")
assume(r"""Postulate \(R=LxZ,\ U=x\sqrt a V,\ J=R'/L,\ \beta=H^2L^2/a=512d\) and
\[
 F=Z^{-2}+1-Z-2V-\beta Z,\qquad
 p_\perp/\rho=x^2aZF/(2\Gamma^2).
\]
This is a tuned material prescription. No microscopic derivation is assumed.""")

section('Study 3. Keep adjacent shells apart')
school()
consequence('192 195 196 282 283',r"""Two neighboring shells can reach their turns at different times. We need a positive lower bound on their spacing at the same coordinate time. That is why the estimate includes a clock derivative.""")
graduate()
tested('192 195 282 283',r"""Let \(Ds=\sqrt a/L,\ s(0,x)=0\). Then \(c=xaF/(L\Gamma)\) and \(N'/N=xaFJ/\Gamma^2\). The outward term in \(DU\) cancels the new term in \(F\). One gets
\[
 Z_s=V,\quad V_s=1-Z-2V,\quad
 \Gamma^2=1+x^2a(V^2-2/Z-\beta Z^2).
\]
For smooth center-even initial values \(Z=1+p(x), V=q(x)\),
\[
 Z=1+[p+(p+q)s]e^{-s},\qquad V=[q-(p+q)s]e^{-s}.
\]
The derivative of \((Z-1)^2+V^2\) in \(s\) is \(-4V^2\).""")
consequence('192 195 196 283',r"""Let \(\delta=\sup_x\max(|p|,|q|,|p'|,|q'|)\le1/32\). Denote fixed-phase derivatives by a vertical bar. The absolute values of \(Z-1,V,Z_{|x},V_{|x}\) are bounded by \(\delta E_0\) with \(E_0=(1+2s)e^{-s}\). Both \(E_0,sE_0\le2\), using \(e^s\ge1+s\) and \(2(1+s+s^2/2+s^3/6)-s(1+2s)=2+s[(2s-3)^2+3]/12\). Thus \(15/16\le Z\le17/16\). Using \(\beta<1/100\) gives \(4/5<\Gamma<6/5,\ 1/2<F<3/2\).""")
consequence('195 196 282 283',r"""Set \(B=s'\). Differentiate \(s_t=N\sqrt a/L\) across shells. Using \(\Gamma_s/\Gamma=x^2aVF/\Gamma^2\) to cancel the \(B\) term gives
\[
 J=Z+x Z_{|x}+xVB,\qquad
 B=\Gamma\int_0^s\frac{xaF(Z+xZ_{|x})}{\Gamma^3}\,ds'.
\]
Hence \(|B|\le(6/5)(1/8)(3/2)(18/16)(5/4)^3s<s/2\) for \(s>0\). Solve \(s'=B(s,x)\) from \(s(t,0)=t\sqrt a/L\). Growth is at most linear, so the solution extends to 1 and \(s\ge e^{-1/2}s(t,0)\). The variation \(s_t\) stays positive by \((s_t)'=B_s s_t\). This recovers \(N\) and fixes the clock.""")
consequence('192 196 283',r"""In particular \(J\ge15/16-1/16-1/32=27/32\). Since \(Z_s=V\) and \(V_s=1-Z-2V\), spatial derivatives at fixed time have error at most \(\delta(1+3s/2)E_0\). They tend uniformly to zero together with \(Z-1,V\). This proves nonlinear radial stability in the stated first-derivative norm for the revised law.""")

section('Studies 1 to 3. Test a surface of any shape')
school()
consequence('163 165 279 280 281 282 283',r"""Picture every outward light front labeled by the time it reaches the edge. A closed surface has a smallest label. If the surface were trapped, its bending at that point would force the label to curve down, contradicting a minimum.""")
graduate()
consequence('192 195 204 282 283',r"""First allow a finite neutral pulse \(p=0,q=-1\). Now \(Z=1-se^{-s}>5/8,\ V=(s-1)e^{-s}\). Since \(-1\le V\le e^{-2}\), \(0<F<5,\ 3/4<\Gamma<9/8\). Thus \(0\le B\le(9/8)(1/8)5(4/3)^3s=5s/3\). Before \(s=1\), \(x|VB|\le5s(1-s)/3\le5/12\). Later \(VB\ge0\). So \(J>5/8-5/12>0\). Both data families have \(\Gamma^2-U^2=1-ax^2(2/Z+\beta Z^2)>0\). At \(x=1\) the Kottler normal derivative is \(\sqrt{f+U^2}=\Gamma\), and normal acceleration \((DU+f'/2)/\Gamma=c\), with \(f'=df/dr\). The join has matching first and second fundamental forms.""")
consequence('161 163 164 165 175 279 280 281 282 283',r"""Restrict to the open region \(r<12M\) of the capped, charged and neutral examples, including their interiors, during the stated future evolutions. Throughout, the future outgoing radial null vector \(k\) has \(k(r)>0\) by the compactness bounds and regular center orientation. Use retarded time \(u=T-\int dr/f\) outside. Its derivative along the boundary is \(1/(\sqrt{f+\dot R^2}+\dot R)>0\). Extend it inward by constancy along outgoing rays. In the homogeneous case \(d\chi/d\tau=1/a\) is bounded below. In the neutral case \(dx/dt=N\Gamma/(LJ)\) is bounded below since \(J\) is bounded and positive and \(N'/N\ge0,\ N(t,0)=1\). Thus rays reach the edge in finite time. For the static cap use retarded time directly.""")
consequence('163 164 165 279 282',r"""Smooth dependence gives \(\nabla u=-\alpha k,\ \alpha>0\). In boundary normal coordinates the metric is \(C^1\). Tangential derivatives and the outgoing null condition fix the first derivatives on both sides. Differentiate these along the edge, then differentiate the null condition normally. The remaining second derivative agrees by transversality. At the regular center a spatial radial cusp \(-\mathrm{const}\,|{\bf x}|\) excludes a minimum along a spacelike tangent with zero time component.""")
consequence('163 165 279 282',r"""At a minimum on a compact spacelike two-surface without boundary its tangents project isometrically to the angular plane modulo \(k\). The intrinsic Laplacian is \(-2\alpha k(r)/r+\nabla u\cdot\mathcal H\), where \(\mathcal H\) is the trace of its normal second fundamental form. Both future expansions nonpositive imply \(\mathcal H\) past causal or zero since \(\theta_n=-n\cdot\mathcal H\). The sum is strictly negative, impossible at a minimum. This excludes even weak future trapping wholly in the tube.""")

section('Studies 4 and 5. A regular reference star')
school()
consequence('284 285',r"""A star can be supported by stress along spherical layers. Choose its density so that it tapers smoothly to zero at the surface. Then tilt a clock slightly toward earlier readings at larger radii. Its curvature will test surfaces even after the star loses spherical symmetry.""")
graduate()
assume(r"""Work on the tube \(0\le r<12M\), with bounds obtained on its closure. Let \(L=8M,\ x=r/L\). Set \(\mu=M P(x)\), where \(P=(35x^3-42x^5+15x^7)/8\) for \(x\le1\) and \(P=1\) outside. Take zero radial pressure, time-independent spatial metric \(h_0=dr^2/f+r^2d\Omega^2\) with \(f=1-2\mu/r-H^2r^2\), and lapse \(N(L)=\sqrt{f(L)}\).""")
consequence('277 284',r"""Inside, \(P'=105x^2(1-x^2)^2/8\), with \(P(1)=1\) and first two derivatives zero there. For \(y=x^2\in[0,1]\), \(2\mu/r=(35y-42y^2+15y^3)/32<1/2\) by testing endpoints and the derivative roots. Outside \(2M/r\le1/4\). Thus \(f>0.49\) throughout. The radial Einstein equation with the cosmic term determines
\[
 \frac{d\log N}{dr}=\frac{\mu/r^2-H^2r}{f},\quad
 \kappa\rho=\frac{2\mu'}{r^2},\qquad p_\perp=\frac{r\rho}{2}\frac{d\log N}{dr}.
\]
Here \(\mu'=d\mu/dr\). The angular equation gives the last expression by substitution. The lapse is the exponential of an integral with regular integrand at zero and equals \(\sqrt f\) outside. The joins are \(C^2\).""")
consequence('211 212 284 285',r"""Use proper radial distance \(l\), write primes now for \(d/dl\), and set \(u=t-\epsilon W(l)\) with \(W'=r/N^2,\ W(0)=0\). This is smooth at the center. Let \(w=\epsilon^2r^2/N^2\). For small \(\epsilon>0,\ w<1\), so \(du\) is timelike. Identify a spatial vector \(X\) with \(X+\epsilon\,dW(X)\partial_t\) in \(\ker du\). On this plane \(-\nabla^2u/\epsilon\) pulls back to
\[
 \mathrm{Hess}_{h_0}W+2\,\mathrm{sym}(d\log N\otimes dW)
 -\epsilon^2 N\langle dN,dW\rangle_{h_0}dW\otimes dW ,
\]
where sym averages the two orders. Its radial and angular eigenvalues relative to \(h_0\) are \([r'-(rN'/N)w]/N^2\) and \(r'/N^2\). Since \(r'=\sqrt f\), both have a uniform positive lower bound for sufficiently small fixed tilt.""")

section('Studies 4 and 5. Perturb and then average')
school()
consequence('214 217 222 285 286',r"""Give equal weight to two runs with opposite nonzero velocities and identical shape. Their average velocity is zero. The average squared velocity stays positive. Compare the average energy with the energy computed from the average velocity. The cosmic term shifts both by the same amount.""")
graduate()
assume(r"""Write \(s=t/L\ge0,\ {\bf y}={\bf x}/L\) in Cartesian areal coordinates. In a smooth spatial orthonormal frame set \(h=h_0(I+Q+Q^2)\), \(Q=\chi Y\) symmetric, with smooth mask \(\chi\) supported strictly inside an annulus in the core. Keep lapse \(N\) and zero shift. On all auxiliary \(\mathbb R^3\) prescribe
\[
 Y_{ss}+2Y_s+Y=v^2\Delta_{\bf y}Y .
\]
Choose \(v=0\) in study 4 and fixed \(v>0\) in study 5. This is an imposed response for six components. Take smooth small data in \(H^k\times H^k,\ k\ge5\), using the square-integrable spatial derivative norm through order \(k\).""")
consequence('208 214 215 225 226 284 285',r"""For \(Y=e^{-s}Z\), \(Z\) solves the wave equation. Each Fourier component of \(Z\) is \(Z_0\cos(\omega s)+Z'_0\sin(\omega s)/\omega,\ \omega=v|{\bf k}|\), with quotient \(s\) at zero, \(Z'_0=Y_s(0)+Y(0)\). The multipliers are bounded by 1 and \(s\). Differentiating costs at most one spatial derivative each time. Fourier Cauchy--Schwarz with integrable \((1+|{\bf k}|^2)^{-k+2}\) bounds all derivatives through order two by a constant times the data norm times \((1+s)e^{-s}\). The fixed mask preserves this estimate. The spatial eigenvalue factor \(1+q+q^2\ge3/4\) preserves signature.""")
consequence('163 211 214 225 284 285',r"""The strict clock inequalities are open in uniform \(C^1\) metric norm by the inverse and connection formulas. At a minimum of \(u\) on a closed weakly future trapped surface, its tangents lie in \(\ker du\). The negative Hessian trace and past timelike gradient paired with past causal or zero mean curvature contradict the Laplacian test. Thus small data preserve exclusion in the tube. Outside the mask the original geometry persists. Defining \(T=(G_{ab}+\Lambda g_{ab})/\kappa\) componentwise enforces conservation by the contracted Bianchi identity. This constructs a stress response. Evolution for independent matter is \textbf{NOT COMPUTED}.""")
consequence('217 219 220 221 222 223 286',r"""For each joint outcome let \(A=h^{-1}h_t/(2N)\), \(D(A)=[(\mathrm{tr}A)^2-\mathrm{tr}(A^2)]/2\). Normal energy obeys \(\kappa\rho_n={}^{(3)}R/2+D(A)-\Lambda\). At fixed shape the signed difference in \(\kappa\rho_n\) from using the mean velocity is \(\mathbb E D(A-\mathbb EA)\) by expansion. Equal opposite \(A=\pm aI/(2NL)\) give \(3a^2/(4N^2L^2)\) for dimensionless amplitude \(a\). Here the joint distribution must be given. Varying shapes also require averaging their intrinsic curvatures.""")

consequence('207 210 220 221 222 285 286',r'''In study 4 use means of \((C_i+C_i^*)/2\) for prefix isometries \(C_i\) on words to select small initial profiles. In study 5 take first-letter readings \(\sigma_z=\operatorname{diag}(1,-1)\) and the swap \(\sigma_x\), both zero on the empty word. Use effects \([I+(\sigma\,\sigma_z+\tau\,\sigma_x)/\sqrt2]/4\) for signs \(\sigma,\tau\). Anticommutation gives eigenvalues \(0,1/2\) on the pair. The effects are positive and sum to identity. Tensor products with a specified state supply a joint law for assigning profiles. The estimates hold for every outcome obeying the same smallness bound.''')

section('Studies 6 and 7. The old cylinder fails')
school()
consequence('235 236 287 288',r"""The old coordinates used the area of a cylindrical band as the distance label on a time and distance grid with the same local scale factor on both axes. The grid forces one curvature sum to be zero. Positive \(\Lambda\) requires a positive sum. Let the band grow with the cosmic scale and the contradiction disappears.""")
graduate()
assume(r"""Take two symmetry directions, angle \(\theta\) of period \(2\pi\) and length coordinate \(z\) of period \(\ell\). In the diagonal background write the metric as \(h+e^{2P}d\theta^2+e^{2Q}dz^2\), with two-dimensional Lorentzian base \(h\), functions \(P,Q\) on that base, and orbit area factor \(W=e^{P+Q}\). Use vacuum or minimally coupled massless scalars constant on each orbit, with no potential. Work off the axis.""")
consequence('235 236 287',r"""Write \(\Box_h=\nabla_a\nabla^a\) for the base wave operator. The mixed connections for orbit \(i\) of log radius \(P_i\) are \(\Gamma^i_{ai}=\partial_aP_i,\ \Gamma^a_{ii}=-e^{2P_i}\nabla^aP_i\). Contracting yields \(\mathrm{Ric}^i{}_i=-\Box_h P_i-\nabla P_i\cdot\nabla\log W\) without a sum. The trace-reversed scalar terms have zero orbit components. Consequently
\[
 \boxed{-\Box_h W/W=\mathrm{Ric}^\theta{}_\theta+\mathrm{Ric}^z{}_z=2\Lambda.}
\]
In the old reduction \(W=R\) and \(h=e^{2b}(-dT^2+dR^2)\). Its wave operator on \(R\) is \(e^{-2b}(-\partial_T^2+\partial_R^2)R=0\) for every \(b\). This is an exact obstruction to that simultaneous choice. A new boundary clock alone cannot fix the bulk equation.""")
tested('287 288',r"""An exact vacuum replacement away from \(r=0\) is
\[
 ds_0^2=A^2(-d\eta^2+dr^2+\alpha^2r^2d\theta^2+dz^2),
 \quad A=-1/(H\eta),\quad \eta<0,\quad 0<\alpha\le1.
\]
Here \(W=\alpha r A^2\), so \((W_{\eta\eta}-W_{rr})/(A^2W)=6H^2\). Direct contraction gives \(\mathrm{Ric}_{ab}=3H^2g_{ab}\). At fixed time the circumference to proper radius ratio is \(2\pi\alpha\). For \(\alpha=1\) the axis is regular. For \(\alpha<1\) the axis is excluded and its source is unspecified.""")
assume(r"""Hold \(\alpha\) fixed. The old conical-end mass, energy split and nonlinear length estimates are withdrawn here. An analogous conserved quantum charge for this expanding boundary is \textbf{NOT COMPUTED}.""")

section('A gravitational wave on the expanding cylinder')
school()
consequence('288 289',r"""Draw a square with one side running around a cylinder and one along it. A shear changes the angle between the sides. Its first-order change in area is zero. The wave below measures this change of angle. Expansion changes how its amplitude depends on time.""")
graduate()
assume(r"""Use the regular axis \(\alpha=1\) for the quantum calculation. Keep only the coefficient linear in a perturbation parameter. Set \(\delta g_{\theta z}=\delta g_{z\theta}=A^2r\,u(\eta,r)\), all other variations zero. Impose the regular angular harmonic condition \(u=O(r)\) with \(u/r\) smooth and even at the origin. Fix the positive normalization of the reduced field by the quadratic action below.""")
consequence('287 288',r"""In Cartesian transverse coordinates the spatial perturbation divided by \(A^2\) has mixed \(z\) entries \((-y,x)u/r\). Its trace and divergence vanish. Differentiating the Christoffel formula, \(\delta\Gamma^a_{bc}=g^{ad}(\nabla_b\delta g_{dc}+\nabla_c\delta g_{db}-\nabla_d\delta g_{bc})/2\), then taking \(\nabla_a\delta\Gamma^a_{bc}-\nabla_c\delta\Gamma^a_{ba}\), gives zero for all entries of \(\delta(\mathrm{Ric}-\Lambda g)\) except the symmetric pair. Each of those equals \(r/2\) times
\[
 u_{\eta\eta}-2u_\eta/\eta-u_{rr}-u_r/r+u/r^2 .
\]
The last term comes from differentiating the direction \((-y,x)/r\). This cross polarization differs from the old diagonal mode.""")
define(r"""Use action \(\frac12\int A^2 r(u_\eta^2-u_r^2-u^2/r^2)\,dr\,d\eta\) and real radial basis \(J_1(kr)\) with measure \(k\,dk,\ k>0\). Here \(J_1(z)=\sum_{j\ge0}(-1)^j(z/2)^{2j+1}/[j!(j+1)!]\).""")
tested('288 289 290',r"""Variation gives the displayed wave equation set to zero. The Bessel equation supplies the spatial eigenvalue \(k^2\). For
\[
 v_k(\eta)=\frac{H(1+ik\eta)e^{-ik\eta}}{\sqrt{2k^3}},\quad
 v_k''-2v_k'/\eta+k^2v_k=0,\qquad
 A^2(v_k\bar v_k'-\bar v_k v_k')=i .
\]
Indeed the derivative of the numerator is \(Hk^2\eta e^{-ik\eta}\). The last equality normalizes the conjugate momentum \(A^2r u_\eta\).""")
consequence('250 254 288 289 290',r"""On symmetric Fock space over \(L^2(k\,dk)\), integrate \(J_1(kr)[v_k a(k)+\bar v_k a^\dagger(k)]k\,dk\), with \([a(k),a^\dagger(l)]=\delta(k-l)I/k\). Smear with smooth compact ring tests in \(r\,dr\) away from zero. The squared norm near zero is bounded by a constant times \(\int_0^1 k\, k^2 k^{-3}\,dk\). Repeated spatial integration by parts gains \(k^{-2}\) each time at infinity. This defines the linear field on finite particle vectors.""")

section('Studies 6 and 7. Which waves commute?')
school()
consequence('289 290',r"""Removing short wavelengths smooths an initially sharp pulse. Its tails can then reach another ring immediately. With the full range of wavelengths, signals from a localized pulse cannot reach another ring before light can.""")
graduate()
consequence('288 289 290',r"""\textbf{Study 6.} Replace the old energy budget by a sharp wave number cutoff \(0<k\le K\) as a controlled test. These are distinct restrictions. At equal times the field commutator vanishes. Its derivative in the second time variable is
\[
 \left.\partial_\sigma[u(\eta,r),u(\sigma,s)]\right|_{\sigma=\eta}
   =\frac{iI}{A^2}\int_0^K kJ_1(kr)J_1(ks)\,dk .
\]
Choose disjoint rings in \(0<r,s<1/K\). For \(0<z\le1\), successive absolute terms in \(J_1(z)\) have ratio \(z^2/[4(j+1)(j+2)]\le1/8\). Thus \(J_1(z)\ge z/2-z^3/16>0\). The derivative survives nonnegative nonzero smearing. At sufficiently small nonzero delay the commutator is nonzero while the rings are still spacelike.""")
consequence('250 253 288 289 290',r"""\textbf{Study 7.} Use the full half-line. Apply the unitary plane Fourier transform to \(e^{i\theta}h(r)\). Expanding the angular exponential and integrating selects the first harmonic, giving \(-i e^{i\phi}\int J_1(kr)h(r)r\,dr\), with \(\phi\) the frequency angle. Fourier inversion therefore gives \(\int kJ_1(kr)J_1(ks)\,dk=\delta(r-s)/r\) distributionally. The equal-time derivative is local.""")
consequence('288 289 290',r"""After smearing the first field, multiply the resulting radial commutator by \(e^{i\theta}\) to obtain a planar wave \(w\) with \(w_{\eta\eta}-\Delta w=2w_\eta/\eta\). Its initial displacement is zero and its velocity is supported on the first ring. On a shrinking disk of radius decreasing at unit speed, differentiate \(\int(|w_\eta|^2+|\nabla w|^2)/2\). The boundary contribution is minus half the integral of \(|w_\eta-\partial_n w|^2+|\nabla_{\rm tan}w|^2\), with \(n\) outward. The volume term is bounded by \(4/|\eta|\) times the energy. On any compact time interval below zero, zero initial energy remains zero by integration of the differential inequality. The zero initial value fixes the constant.""")
consequence('250 253 289 290',r"""This proves zero commutator for rings separated by more than the conformal time delay. The Weyl relations then give commuting exponentials. An unsmoothed nonlinear quantum metric on the open cylinder is \textbf{NOT COMPUTED}.""")

figure('lambda-signals','288 289 290',r'''\textbf{Earliest signal.} The shaded region is the causal future in conformal coordinates of initial data on a ring. The sharp cutoff gives a response outside that region. The time interval shown ends before \(\eta=0\). Checks 288--290.''',r'''
\begin{tikzpicture}[x=1cm,y=.85cm,font=\sffamily\small]
\fill[mist](3,0)--(.65,2.35)--(5.35,2.35)--cycle;
\draw[sea,very thick](.65,2.35)--(3,0)--(5.35,2.35);
\draw[slate,->](0,0)--(10,0)node[right]{$r$};
\draw[slate,->](0,0)--(0,2.7)node[above]{$\Delta\eta$};
\draw[slate,dashed](7,0)--(7,2.38);
\fill[rust](7,.6)circle(2pt)node[right]{cutoff tail};
\node[ink]at(3,1.8){causal future};
\node[below]at(3,0){first ring};\node[below]at(7,0){second ring};
\end{tikzpicture}''')

section('Study 8. A laboratory between the horizons')
school()
consequence('264 268 278 291',r"""One profile can overlap the other’s delayed copy only after a separation greater than \(4M\) in static coordinate time. Even the slowest crossing along a straight chord needs less time. Light could already have connected the events before the two readings can fail to commute.""")
graduate()
define(r"""Use the static time \(t=T\) of neutral Kottler and Cartesian areal coordinates \({\bf x}\) with \(r=|{\bf x}|\). The active ball has center \({\bf x}_0=(10M,0,0)\), radius \(M\), weight \(w=(1-|{\bf x}-{\bf x}_0|^2/M^2)_+^6\) where the subscript means positive part. Use the static orthonormal frame and flat frame matrix \(\eta_0=\operatorname{diag}(-1,1,1,1)\).""")
consequence('267 278 291',r"""The whole chord between any two points has \(9M\le r\le11M\). Thus \(f\ge1-2/9-121d>3/4\). Along it,
\[
 dt_{\rm null}^2=f^{-2}dr^2+f^{-1}(|d{\bf x}|^2-dr^2)
 \le f^{-2}|d{\bf x}|^2,\qquad \Delta t_{\rm null}\le 8M/3 .
\]
Any longer delay allows a timelike connection.""")
assume(r"""For real unit profiles \(p\) with support in \([-M/2,M/2]\), use bosonic Fock space over \(L^2(\mathbb R;\mathbb C^{10})\). With \(p_t(u)=p(u-t)\) define \(X_p(t)=a^\dagger(z)+a(z)\), \(z=p_t+i p_{t-5M}\), with annihilation antilinear. Place ten sines of these fields in a symmetric four by four matrix \(S\), one per independent entry. Set \(L=\eta_0-\epsilon w(I_4+S/8)\), \(0<\epsilon\le1/4\).""")
consequence('264 265 266 268 270 275 276 291',r"""The commutator is \(2iI(\langle p_t,q_{s-5M}\rangle-\langle p_{t-5M},q_s\rangle)\). Both overlaps vanish for \(|s-t|\le4M\). Spacelike pairs in the ball satisfy that bound. Elsewhere the metric is prescribed. Weyl commutation extends this to the metric and inverse by spectral calculus. Since \(\|S\|\le4\) on each joint spectrum, \(I_4+S/8\) lies between \(I_4/2\) and \(3I_4/2\). The cones widen, signature persists, \(\|L^{-1}\|\le8/5\), and the inverse difference bound follows by multiplying the entry perturbation on both sides by the two inverses. Translation of profiles still has frequencies of either sign, unbounded below.""")
consequence('277 278 291',r"""A surrounding unperturbed annulus determines \(M\) by the subtracted mass formula. There is no static spatial infinity in this patch. The previous asymptotically flat mass interpretation is withdrawn.""")

section('Study 8. The corrected vacuum test')
school()
consequence('273 277 292',r"""Space already has curvature before we change the metric. First subtract what the cosmological term requires. Then ask whether the deformation leaves an excess or a deficit. A negative residual remains, so the proposed metric fails this vacuum test.""")
graduate()
consequence('264 268 269 273 274 292',r"""Use orthogonal channel vectors with normalized profiles proportional to \((1-4u^2/M^2)_+^6\). The field and its derivative at one time commute by the open interval of commutation. In the vacuum their joint law is Gaussian, with variances \(2,2\|p'\|^2>0\) and cross term zero by integration by parts. Thus simultaneous zero values and derivatives belong to the support. At those data, shift and spatial velocity vanish, so extrinsic curvature \(K\) is zero. The spatial metric is \(h=(1-\epsilon w)h_0\), with \(h_0\) the Kottler slice.""")
consequence('273 277 286 292',r"""Write \(\mathcal C={}^{(3)}R(h)+(\mathrm{tr}K)^2-|K|^2-2\Lambda\), which must equal \(2\kappa\rho_n\). The static background has \({}^{(3)}R(h_0)=2\Lambda\). For \(b=1-\epsilon w\), the three-dimensional conformal curvature law is
\[
 {}^{(3)}R(bh_0)=b^{-1}{}^{(3)}R(h_0)-2b^{-2}\Delta_0 b
                  +\tfrac32 b^{-3}|\nabla b|_0^2 .
\]
At the center the gradient is zero and \(\partial_i\partial_j b=12\epsilon\delta_{ij}/M^2\). The eigenvalues of the background inverse \(h_0^{-1}\) relative to the Euclidean metric are \(f,1,1\), with \(f=4/5-100d\). Contract the Hessian with this inverse.""")
tested('277 292',r"""Subtract the background contribution to obtain
\[
 \boxed{M^2\mathcal C=
 \frac{6d\epsilon(1-\epsilon)-24\epsilon(14/5-100d)}{(1-\epsilon)^2}<0.}
\]
At \(\epsilon=1/8\), multiplication by \(64/49\) gives \(M^2\mathcal C=-384/35+(19242/49)d\).""")
consequence('273 274 292',r"""The sign follows already from \(6d\le6/10^5\) and \(14/5-100d\ge14/5-1/1000\). At zero amplitude the residual vanishes. With positive amplitude the failure persists on a neighborhood of support data by continuity and hence has positive probability. It is not necessary to assign nonzero probability to one exact configuration. This is a classical constraint test on commuting data. An operator ordering prescription for an unrestricted quantum gravity theory is \textbf{NOT COMPUTED}.""")

figure('lambda-laboratory','277 292',r'''\textbf{Vacuum deficit at fixed amplitude.} With \(\epsilon=1/8\) the graph shows the change from the old residual, magnified by a thousand. This correction is positive. The full residual stays negative. The open endpoint is a limiting value. Checks 277 and 292.''',r'''
\begin{tikzpicture}[x=.95cm,y=.8cm,font=\sffamily\small]
\draw[slate,->](0,0)--(11.4,0)node[right]{$10^6d$};
\draw[slate,->](0,0)--(0,4.55)node[right]{$10^3(M^2\mathcal C+384/35)$};
\draw[sea,very thick](0,0)--(10,{19.242/4.9});
\draw[slate,dotted](10,0)--(10,{19.242/4.9})--(0,{19.242/4.9});
\draw[sea,fill=white](0,0)circle(2.1pt);
\fill[sea](10,{19.242/4.9})circle(2pt);
\foreach \i in {0,5,10}{\node[below]at(\i,0){\i};}
\foreach \i in {1,2,3,4}{\draw[slate](0,\i)--(-.08,\i)node[left]{\i};}
\end{tikzpicture}''')

section('What was corrected and how to check it')
school()
source('Owner correction and activity record','Eight studies at '+gravity_source+', 25 December 2026',r"""I carried the earlier zero cosmological constant into the collected analysis without first solving the revised exterior. The correction starts with the exterior and changes each affected interior, boundary or test. The old calculations remain as controls. For example, the same vacuum test on the same laboratory needs a different reference curvature.""")
consequence('278 279 280 281 283 285 287 289 290 292',r"""The dust crossing survives. The safe bouncing examples require chosen matter laws and a restricted region. The cylinder needs a different wave problem. The laboratory still fails the field equation. These are separate tests. Passing one does not establish a theory of quantum gravity.""")
graduate()
level('Program checks and mathematical scope')
lambda_topics=['Vacuum, electric field and curvature','Null directions and horizon signs',
               'Dust and homogeneous matching','Density cap and turning margins',
               'Electric boundary, orbit and speeds','Moving shells and angular stress',
               'Clock cancellation and spacing','Regular density and lapse',
               'Tilted clock and tensor evolution','Joint kinetic term and common shift',
               'Orbit area and expansion','Background and linear Ricci tensor',
               'Time modes and normalization','Bessel bound and wave flux',
               'Chord bound and time windows','Vacuum residual from metric derivatives']
table([('Check','Equation or test','Per language')]+[(str(i),lambda_topics[i-277],format(counts['rust'][i],',')) for i in range(277,293)],[computed([i]) for i in range(277,293)])
source('New local evidence at '+lambda_commit,'Checks 277 through 292 and complete rerun',r"""Each of Rust, C, C++, Python, Ruby and Wolfram Language reported """+format(sum(counts['rust'][i] for i in range(277,293)),',')+r""" new component comparisons and """+format(sum(counts['rust'][i] for i in range(1,293)),',')+r""" overall. Shared integer instructions test identities and margins. Independent Wolfram expressions also contract the expanding metric to first order and the laboratory metric at the center. The proofs supply the continuum, limiting and global arguments. Counts are not independent proofs.""")
source('Calculation identity and scope','Checks 1 through 292 and control tree '+gravity_source,r"""The deterministic calculation identifier is\par\texttt{"""+lambda_commit+r"""}. The controls use the public source revision\par\texttt{"""+gravity_source+r"""}.""")

section('Notation, assumptions and review trail')
school()
consequence('277 278 279 281 287 292',r"""Ask which mass, which clock and which boundary a claim uses. A sphere can measure a mass parameter locally. A star can carry a clock on its edge. Neither measurement requires a stationary observer infinitely far away. For an expanding cylinder we instead specify how a ring changes with time.""")
graduate()
define(r"""In this chapter \(H=\sqrt{\Lambda/3}\) always has dimensions of inverse length. It never denotes a Hamiltonian or the evolving expansion rate of a star. The scale \(d=H^2M^2\) is dimensionless. \(M\) labels the exterior integration constant or the cap normalization. \(\mu\) excludes the cosmological contribution. \(Q\) denotes electric charge in study 2, a spatial tensor in studies 4 and 5 and the log scale of the axial direction in studies 6 and 7. \(K\) is radial curvature in study 3, a wave number cutoff in study 6 and extrinsic curvature in study 8.""")
define(r"""For studies 1 and 2, \(s\) is a boundary sine. In studies 3 to 5 it is a time variable. In the wave commutator it is a second radius. In the laboratory commutator it denotes a second time. The charged variable \(x\) is inverse radius, the neutral \(x\) labels a shell and the regular star uses \(x=r/L\). The wave scale \(A\) differs from the neutral radial metric factor. The laboratory matrix \(L\) differs from the length \(8M\). Each historical study resets its own notation.""")
assume(r"""Use the revised equations only in the stated domains. The earlier flat vacuum and flat scattering calculations are conditional reference problems. Their extension to a cosmological scattering theory, a derivation from Loom spacetime and an observational determination of the proposed matter laws are \textbf{NOT COMPUTED}.""")
level('Reproduction and review')
source('Local code and execution log','25 December 2026, checks 277 through 292',r"""From the project root on the configured Mac run \texttt{source my-venv/bin/activate} and \texttt{make verify}. The emitter \texttt{checks/program.py} writes integer instructions. \texttt{scripts/verify.sh} builds Rust with Cargo and C with CMake, runs all six implementations and compares outputs before retaining them. The first extended run exposed a C++ input width limit. Reading literals at signed register width fixed it. The tests use exact expressions, without time stepping.""")
source('Review assignments and corrections','25 December 2026, B4 and E5 activity entries',r"""The terminology review corrected the powers of radius in curvature comments, distinguished a fixed sample of \(\Gamma\) from the general identity, separated the scaled force parameters and clarified area factors, angular order and the laboratory normalization. Text review corrected a denominator description, the dust and damping citations, the sign convention for the mixture difference and the wave propagation claim, the sign notation and a figure citation. The checks were rerun. Match the assignments and replies for /root/terminology, /root/record\_audit and /root/master\_audit in the activity record. Use \texttt{make check} for the source and ledger gate and \texttt{make build} for the printed editions.""")
lambda_part=body[:]
extra_pages=page_count(lambda_part)
assert extra_pages==18


# Both volumes print the same nonlinear extension, including proofs and limitations.
cylinder_parent='10e3aa617f804d963569148c9132862b11533d5d'
body=[]
section('Two polarizations inside an expanding wall')
school()
consequence('287 288 293 296 299 301 312',r"""Imagine painting a grid on the surface of a cylinder. One gravitational wave stretches the grid in one direction and shortens it in the other. Another tips the right angles. Now ask how much energy the second change costs if the first has already happened. Reversing the first change alters that cost. This is a test that a sum of two independent small-wave energies would fail.""")
consequence('296 297 298 302 304 305 306 308 313 314',r"""I let the waves change radial distances and the rates of clocks. The quantum construction assigns probabilities to entire spatial geometries and evolves state vectors reversibly. I treat a cavity first and then the open cylinder. Both use a rule for resolving fine detail. Taking that rule away in a particular way erases the dynamics. That failure matters as much as the successful finite-resolution construction.""")
graduate()
level('Claim and scope')
consequence('293 294 295 296 297 298 299 303 304 305 306 308 311 312 313 314 315 316',r"""\textbf{Result.} Within a two-symmetry vacuum sector I solve the nonlinear radial constraints on a specified gauge domain. Quantizing the reduced generator gives a model with countably many canonical pairs, a positive Hilbert space, a normalized geometry measurement and unitary evolution on each finite time interval. The amplitude dependence is retained exactly. The resolution and treatment of invalid readings are explicit quantum postulates.""")
assume(r"""\textbf{Limit of the answer.} A regulator-independent quantization on the entire expanding cylinder, an operator Einstein equation for products of measured metric entries, and equivalence to unrestricted four-dimensional quantum gravity are \textbf{NOT COMPUTED}. No assertion of uniqueness or experimental validity is made.""")
figure('cylinder-flow','293 296 299 304 305 306',r"""\textbf{Order of operations.} The Hamiltonian and each complete geometry reading are constructed from the solved radial data. The two outputs have different uses. Checks 293, 296, 299 and 304--306.""",r"""
\begin{tikzpicture}[font=\sffamily\small,box/.style={draw=sea,fill=mist,rounded corners=2pt,align=center,minimum height=1.1cm,inner sep=6pt}]
\node[box](a) at (0,0){two shapes\\two momenta};
\node[box](b) at (3.7,0){solve radial\\constraints};
\node[box](c) at (7.3,0){quantize\\symbols};
\node[box,fill=sand,draw=rust](d) at (11, .92){state evolution};
\node[box,fill=sand,draw=rust](e) at (11,-.92){geometry readings};
\foreach \i/\j in {a/b,b/c,c/d,c/e}{\draw[ink,thick,-{Stealth}](\i)--(\j);}
\end{tikzpicture}""")
source('Ashtekar and Pierri, arXiv:gr-qc/9606085v1','p. 1, abstract',r"""A useful comparison is \href{https://arxiv.org/abs/gr-qc/9606085}{Ashtekar and Pierri, 1996}, abstract, on Einstein--Rosen quantization with asymptotically flat boundary conditions. The expanding wall, gauge calculation and measurement rule below are derived or postulated here. The earlier comparison supplies no positive-\(\Lambda\) quantization theorem.""")

section('The geometry and the two clocks')
school()
consequence('287 293 298',r"""The clock on the outer wall sets the time label. A clock carried normally to a spatial slice measures local proper time. We allow the two rates to differ. We also let the radial grid move sideways relative to the normals. Freezing both choices in advance would remove part of the gravitational response.""")
graduate()
assume(r"""Take \(\mathrm{Ric}(g_{\rm phys})=\Lambda g_{\rm phys}\), \(\Lambda>0\), signature \((-+++)\). Write \(g_{\rm phys}=L_*^2g,\ L_*>0\). In dimensionless coordinates the displayed metric obeys \(\mathrm{Ric}(g)=3H^2g,\ H=L_*\sqrt{\Lambda/3}>0,\ a(t)=e^{Ht}\). Take \(0\le r\le1\), angle \(\theta\) of period \(2\pi\) and axial \(z\) of period \(\ell>0\). Fields depend only on \(t,r\). Require a regular axis, a fixed marking of the two cycles, and no mixing of these cycles with the time and radial directions. The latter condition selects the orthogonally transitive sector.""")
define(r"""Let \(Y=(\theta,z)^{\mathsf T}\). With lapse \(N>0\), shift \(S\), radial scale \(B=e^b>0\), and orbit area per coordinate area \(W>0\) off the axis, use
\[
 ds^2=-N^2dt^2+B^2(dr+Sdt)^2+W\,dY^{\mathsf T}M\,dY ,
 \qquad
 M=\begin{pmatrix}e^P&e^P Q\\ e^P Q&e^{-P}+e^P Q^2\end{pmatrix}.
\]
Set \(q=(P,Q)\), \(P=\log r+\phi\), and \(D=N^{-1}(\partial_t-S\partial_r)\). A prime means \(\partial_r\) and a dot \(\partial_t\).""")
tested('293',r"""The leading minor is positive and \(\det M=1\). Every positive symmetric matrix of determinant one has this form by solving for the first entry and the ratio of off-diagonal to first entry. For any variation \(d\),
\[
 \mathrm{tr}(M^{-1}dM)=0,\qquad
 \tfrac12\mathrm{tr}[(M^{-1}dM)^2]=(dP)^2+e^{2P}(dQ)^2 .
\]
Write \(G_q=\operatorname{diag}(1,e^{2P})\) for this shape metric and \(|\cdot|_q\) for its norm. Its inverse defines the dual norm \(|\cdot|_{q,*}\).""")
assume(r"""At the wall prescribe \(W=a^2,\ \phi=Q=0,\ N=1,\ S=0\). This is a driven Dirichlet boundary with wall proper time \(L_*t\). At the axis require even smooth \(\phi,Q\) and elementary flatness, meaning circumference divided by proper radius tends to \(2\pi\). Use smooth compatible data when discussing classical solutions. For instantaneous quantum readings use even \(C^3\) regular profiles, including the scaled momenta.""")

section('From Einstein gravity to canonical variables')
school()
consequence('293 294 295',r"""A slice has three kinds of motion. Its radial spacing changes, its cylindrical bands change area, and the bands change shape. The clock and grid enforce two equations. Keeping them until after variation prevents losing the equations for energy and radial momentum.""")
graduate()
define(r"""Use the spatial metric \(h_{ij}\), extrinsic curvature \(K_{ij}=(\dot h_{ij}-\mathcal L_{S\partial_r}h_{ij})/(2N)\), and spatial scalar curvature \(R_3\). Divide the Einstein action including the fixed-boundary variational term by \(C_* = 2\pi\ell L_*^2/(16\pi G)\), with Newton constant \(G\) and light speed one. The normalized bulk Lagrangian density is \(NBW[R_3+K_{ij}K^{ij}-(\mathrm{tr}K)^2-6H^2]\).""")
consequence('293 294 295',r"""Put \(k=Db-S'/N,\ w=DW/W\). The mixed radial curvature is \(k\), and the orbit block is \((wI+M^{-1}DM)/2\). Squaring and tracing gives the kinetic combination \(-2kw-w^2/2+|Dq|_q^2/2\). In proper radial distance \(dl=B\,dr\), the same trace decomposition for spatial orbits gives
\[
 R_3=-2W_{ll}/W+W_l^2/(2W^2)-|q_l|_q^2/2.
\]
Indeed their bending matrix \(A=(W_l I/W+M^{-1}M_l)/2\) gives \(R_3=-2(\mathrm{tr}A)_l-(\mathrm{tr}A)^2-\mathrm{tr}(A^2)\), since each orbit is intrinsically flat. Direct spatial curvature contraction is an independent check.""")
tested('294 295 296',r"""The momenta of \(b,W,q\) are
\[
 p_b=-2BWw,\qquad p_W=-B(2k+w),\qquad \pi=BW G_qDq .
\]
Invert these relations and subtract the Lagrangian from momentum times velocity. Integrating the shift derivative once gives the bulk generator \(N\mathcal C+S\mathcal D\), where
\[
 \begin{aligned}
 B\mathcal C={}&\frac{p_b^2}{8W}-\frac{p_b p_W}{2}
 +\frac{|\pi|_{q,*}^2}{2W}+2W''-2b'W'-\frac{W'^2}{2W}
 +\frac W2 |q'|_q^2+6H^2 WB^2,\\
 \mathcal D={}&-p_b'+p_b b'+p_W W'+j,\qquad j=\pi\cdot q'.
 \end{aligned}
\]
The term \(-p_b'\) follows from \(p_b S'\). The two multipliers impose \(\mathcal C=\mathcal D=0\).""")
assume(r"""Here \(b,W\) remain canonical variables until both constraints have been formed. The listed checks cover the Legendre transform and radial equations. The Hamiltonian formulation of the Einstein action is the starting physical input.""")

section('A gauge in which the radial equation is linear')
school()
consequence('296 297 298',r"""Choose the area of a band as the radial label, adjusted for expansion. Fix how fast that area grows for a normal observer. A reciprocal distance then obeys a linear equation even though its source contains the two waves multiplied together. Integrating this equation keeps their backreaction.""")
graduate()
assume(r"""Choose \(W=a^2r,\ p_b=-4HWB\), so \(DW=2HW\). This selects a chart wherever the reconstructed distance stays positive. No condition of conformal flatness is imposed on these coordinates. Use \(\pi=(\pi_\phi,\pi_Q)\), with \(\pi_\phi/r,\pi_Q/r^3\) even at the axis, smooth classically and \(C^3\) for instantaneous readings.""")
tested('294 295 296',r"""The momentum equation gives \(p_W=-4HB-j/a^2\). In \(B\mathcal C\) the three terms in \(H^2WB^2\) have coefficients \(2,-8,6\). Their sum vanishes. The mixed term \(-2HrBj\) remains. Also \(P'=1/r+\phi'\), so the \(1/r\) part of the radial gradient energy cancels \(-W'^2/(2W)\). Define
\[
 E=\frac{\pi_\phi^2+e^{-2P}\pi_Q^2}{4a^4r}
   +\frac r4\big[(\phi')^2+e^{2P}(Q')^2\big],\qquad I(r)=\int_0^r E(s)\,ds .
\]
Then \(b'=\phi'/2+E-HrBj/a^2\). Thus the cancellation has retained the expansion rate in the dynamics.""")
consequence('293 296 297',r"""At the axis \(W e^P=a^2r^2 e^\phi\), so elementary flatness fixes \(B(0)=a e^{\phi(0)/2}\). Write \(y=a e^{\phi/2}/B\). The exact radial solution is
\[
 y'=-Ey+\frac{H}{a}r e^{\phi/2}j,\qquad
 \boxed{y(r)=e^{-I(r)}\left[1+\frac Ha\int_0^r e^{I(s)+\phi(s)/2}s j(s)\,ds\right].}
\]
The stated powers at the axis give \(E=O(r),\ j=O(1)\), so \(y(0)=1,\ y'(0)=0\). Multiplication by \(e^I\) proves uniqueness. A slice is in this chart precisely when \(m=\min_{[0,1]}y>0\), given the regularity and wall assumptions.""")
consequence('287 296 297 298',r"""Set both regular shapes and momenta to zero. Then \(E=j=0,\ y=1,\ B=a\). With unit lapse and zero shift this gives the expanding cylinder with regular axis. Writing \(d\eta=dt/a\) and \(\eta=-1/(Ha)\) recovers the conformal form. The factor \(W=a^2r\) is essential.""")

section('Fix the lapse and the wall generator')
school()
consequence('296 298 299',r"""An observer at the wall uses one clock to compare different runs. The clock rates deeper inside are determined by the waves. When the radial grid moves, it contributes to the generator of time evolution. Omitting that contribution changes which wave travels past a given label.""")
graduate()
consequence('294 296 298',r"""Preserve the two gauge conditions. The equation for \(W\) gives \(S=2Hr(1-N)\). On the constraint surface the \(b,p_b\) equations before imposing their preservation are
\[
 \dot b=N\left(H+\frac{j}{2Ba^2}\right)+Sb'+S',\qquad
 \dot p_b=-12H^2NWB-2(NW'/B)'+(Sp_b)' .
\]
In the second equation the derivative in \(b\) acts on both \(B^{-1}\) and the cosmological term. Substitute these expressions in \(\partial_t(p_b+4HWB)=0\). The shift derivatives cancel and
\[
 (\log N)'=b'+HrBj/a^2=\phi'/2+E,\qquad
 N=e^{\phi/2+I(r)-I(1)} .
\]
This is positive and uniquely normalized by the wall clock, with \(S(1)=0\). The homogeneous lapse variation with zero wall value vanishes and then so does the shift variation. This establishes local gauge fixing, without a global gauge theorem.""")
consequence('295 296 299',r"""With \(W,q\) fixed at the wall, the radial variation of the bulk generator leaves \(2N(\delta W'-W'\delta b)/B\) there. Add \(-2NW'/B\) and the prescribed reference \(2a\). At the regular axis \(S=O(r)\). Including the \(-W'^2/(2W)\) and \(P'\) terms, the axial variation is proportional to \(\delta W'-2W'\delta b+W'\delta\phi=0\) by elementary flatness. No inner charge remains.""")
tested('296 297 299',r"""In the canonical one-form, \(p_b\,db+p_W\,dW=d(-4HWB)-(j/a^2)dW\). Drop the exact differential and insert \(\dot W=2HW\). The remaining pairs are \((\phi,\pi_\phi),(Q,\pi_Q)\), with generator
\[
 \boxed{K_t=2a[1-y(1)]+2H\int_0^1 rj(r)\,dr .}
\]
The first term is the reference-subtracted wall contribution. The second tracks the moving area labels. The clock Hamiltonian depends explicitly on time. A conserved mass at infinity is \textbf{NOT COMPUTED}.""")

section('Recover the coupled wave equations')
school()
consequence('299 300 301',r"""One check on a proposed energy is to use it to predict the velocity. Another is to recover the equation for tiny waves. Passing both checks still leaves a harder test. A sufficiently large shear must also be able to change the other polarization.""")
graduate()
define(r"""Let \(L(r)=e^{I(r)-I(1)}\), \(J=(H/a)r e^{\phi/2}j\), \(F=2a L y,\ V=2Hr(1-N)\). In variations below the time and wall values are fixed. Subscripts on \(E\) denote partial derivatives treating \(q,q',\pi\) as independent.""")
consequence('296 297 298 299',r"""Differentiate the linear radial equation at fixed axis value. Its integrating factor gives \(\delta y(1)=\int_0^1 L(-y\,\delta E+\delta J)\,dr\). Thus
\[
 \delta K_t=\int_0^1 \left(F\,\delta E+V\,\delta j-HrNj\,\delta\phi\right)dr .
\]
In particular \(F,V\) here are coefficients of the variation. The radial boundary term from the shapes vanishes by the prescribed wall and the axial powers. Hamilton's equations are
\[
 \begin{aligned}
 \partial_t(\phi,Q)&=F E_\pi+V q'
    =\frac{N}{BW}G_q^{-1}\pi+S q',\\
 \dot\pi&=\partial_r(F E_{q'}+V\pi)-F E_q+HrNj(1,0)^{\mathsf T}.
 \end{aligned}
\]
The first line agrees with the unreduced momenta. In the second, \(E_{q'}=(r/2)(\phi',e^{2P}Q')^{\mathsf T}\) and \(E_q=(r e^{2P}Q'^2/2-e^{-2P}\pi_Q^2/(2a^4r),0)^{\mathsf T}\). The explicitly displayed last term also follows by differentiating \(N W/(Br)\) in the unreduced \(P\) equation with the lapse held fixed in the variation.""")
consequence('288 289 299 300',r"""In the pure cross direction about the background the quadratic part is \(\int_0^1 [\pi_Q^2/(2a^3 r^3)+ar^3 Q'^2/2]\,dr\). Therefore
\[
 \ddot Q+3H\dot Q=a^{-2}(Q''+3Q'/r).
\]
With \(u=rQ,\ d\eta=dt/a\), the equation becomes \(u_{\eta\eta}-2u_\eta/\eta-u''-u'/r+u/r^2=0\), and \(\delta g_{\theta z}=a^2 r u\). This is the earlier local differential equation. The wall replaces the open radial boundary. Its normal modes need not have the open cylinder's continuous spectrum.""")

section('A nonlinear prediction and a failed chart')
school()
consequence('301 302 312',r"""Give one wave a fixed initial shape. Stretch the grid first in one direction, then repeat with the opposite stretch. With a second wave present, the two preparations cost different amounts of wall energy. A separate test shows why the chosen radial coordinate cannot cover every possible preparation.""")
graduate()
tested('297 299 301 312',r"""Take \(f(r)=1-r^2,\ \phi=x f,\ Q=z_0 f,\ \pi=0\), with real amplitudes \(x,z_0\). These are instantaneous data. Here \(j=0\), so \(m=e^{-I(1)}>0\) for all finite amplitudes. Exactly,
\[
 I(1)=x^2/4+z_0^2\int_0^1 r^5 e^{2x(1-r^2)}\,dr,\qquad
 K_t=2a(1-e^{-I(1)}).
\]
For \(x>0,\ z_0\ne0\) the integrand for the cross term is strictly larger on \(0<r<1\) than at \(-x\). Its derivative at zero integrates to \(2(1/6-1/8)=1/12\). Thus
\[
 \left.\partial_x K_t\right|_{x=0}=\frac{a z_0^2}{6}e^{-z_0^2/6}.
\]
Even at \(z_0=0\) the fourth derivative in \(x\) at zero is \(-3a/2\). This excludes a purely quadratic generator in these coordinates.""")
figure('cylinder-response','301 311 312',r"""\textbf{Cross response.} The normalized slope at zero initial diagonal stretch is \(w e^{-w}\) for \(w=z_0^2/6\). The graph is the classical prediction and its coherent-state limit along \(\sigma=h^{1/8},\ h\downarrow0\). Checks 301, 311 and 312.""",r"""
\begin{tikzpicture}[x=2.05cm,y=6cm,font=\sffamily\small]
\draw[slate,->](0,0)--(5.65,0)node[right]{$w$};
\draw[slate,->](0,0)--(0,.47)node[above]{$a^{-1}\partial_x K_t$};
\draw[sea,very thick]plot[domain=0:5.45,samples=90](\x,{\x*exp(-\x)});
\foreach \i in {0,...,5}{\node[below]at(\i,0){\i};}
\draw[slate,dotted](0,.36788)node[left]{$1/e$}--(1,.36788)--(1,0);
\fill[rust](1,.36788)circle(2pt)node[right,yshift=6pt]{maximum};
\end{tikzpicture}""")
consequence('297 302',r"""Now set \(\phi=Q=\pi_Q=0,\ \pi_\phi=-k r f\) with \(k>0\). Then \(I(1)=k^2/(24a^4)\) and \(rj=\pi_\phi\). Since \(e^I\ge1\) multiplies a nonpositive source, the bracket in \(y(1)\) is at most \(1-Hk/(4a)\). For \(k>4a/H\) it is negative. A zero occurs before the wall. This is a failure of this gauge reconstruction. A curvature singularity is \textbf{NOT COMPUTED}.""")

section('Resolve the shapes without a last mode')
school()
consequence('293 303 309',r"""Describe a curve by a list of numbers multiplying simple shapes. Every shape vanishes at the wall. High entries of the list still participate, but the measuring rule suppresses them. A longer list and a sharper measuring rule are different changes.""")
graduate()
define(r"""Use the normalized quantum parameter \(h=\hbar/C_*>0\), distinct from the spatial metric \(h_{ij}\). In channel \(i=1,2\) let \(\rho_1=r,\ \rho_2=r^3\). Orthonormalize \((1-r^2)r^{2k},\ k=0,1,\ldots\) in \(L^2([0,1],\rho_i\,dr)\) with positive leading coefficient in the polynomial after factoring out \(1-r^2\). Interleave the two lists into \(f_j,\ j\ge1\), using channel 1 first. Write \(i(j)\) for its channel.""")
consequence('294 303',r"""Using \(s=r^2\), the moment integrals reduce to \(\tfrac12\int_0^1 s^{n-1}(1-s)^2 ds=1/[n(n+1)(n+2)]\) for \(n\ge1\). Independence gives a nonsingular Gram matrix at every order. To see density, continuous functions vanishing near 1 are dense in either weighted space. Divide such a function by \(1-s\), approximate uniformly by polynomials in \(s\) and restore the factor. For finite expansions, a coefficient \(x_j\) of the regular shape and coefficient \(p_j\) of \(\pi_i/\rho_i\) pair as \(\int\pi\cdot d q\,dr=\sum p_j\,dx_j\). These are the canonical variables before resolution.""")
assume(r"""Choose \(D_j=1+\sum_{\nu=0}^3\sup_{[0,1]}|\partial_r^\nu f_j|\). For \(\sigma>0\) use \(\lambda_j=\exp(-\sigma 2^j D_j)\). Unless specified otherwise \(\sigma=h^{1/8}\). In each channel form the data
\[
 u_i=\sum_{i(j)=i}\lambda_j x_j f_j,\qquad
 \pi_i=\rho_i\sum_{i(j)=i}\lambda_j p_j f_j,\qquad (u_1,u_2)=(\phi,Q).
\]
This is a choice of resolution in the marked radial basis. Its scale is independent of the time label. It is not a proper distance cutoff.""")
consequence('303 307 309',r"""Set \(L_0^2=\sum_{j\ge1}2^jD_j^2\lambda_j^2(x_j^2+p_j^2)\). By Cauchy--Schwarz and \(\sum 2^{-j}=1\), each series for \(u_i,\pi_i/\rho_i\) converges in \(C^3\) when \(L_0<\infty\), with norm bounded by \(L_0\). In particular the axis parities and boundary values hold. The estimate
\[
 2^jD_j^2\lambda_j^2\le 2^{-j}/(e^2\sigma^2)
\]
follows by maximizing \(v e^{-v}\). This summable majorant will control the infinitely many quantum fluctuations.""")

section('Quantize the complete reading')
school()
consequence('303 304 305 307',r"""A measurement returns one entire list of positions and momenta with noise. Compute the shape and the radial distance using that same list. The square of a reported number and the result of multiplying two quantum operators are different procedures. Keeping that distinction prevents a false claim about the quantum constraints.""")
graduate()
define(r"""Let \(d\nu\) be product probability measure for independent complex \(\alpha_j\) with density \(e^{-|\alpha_j|^2}/\pi\) in the complex plane. Set \(x_j+i p_j=\sqrt{2h}\,\alpha_j\). On bosonic Fock space \(\mathcal F\) over \(\ell^2(\mathbb N)\) map the occupation basis with finite total occupation by
\[
 V|{\bf n}\rangle=\prod_j\bar\alpha_j^{\,n_j}/\sqrt{n_j!}\quad\text{in }L^2(\nu).
\]
This \(V\) is an embedding, distinct from the earlier coefficient of \(\delta j\). Write \(T(f)=V^* M_f V\), where \(M_f\) is multiplication by a bounded measurable symbol \(f\).""")
consequence('303 304 305 307 309',r"""Angular integration gives zero for unequal powers and the radial moment \(\int_0^\infty e^{-s}s^n ds=n!\) follows by integration by parts. Thus \(V\) is isometric. Every state vector of norm one induces probability \(|V\psi|^2d\nu\). Also \(\mathbb E_\nu L_0^2\le2h/(e^2\sigma^2)\), so almost every list gives regular data, including for those state probabilities. No infinite tensor product of normalized coherent vectors at a typical noisy label is required.""")
assume(r"""For each list compute \(I,y,m\) by the radial formulas. Write \(I_*=I(1)\). At \(m>0\) assign acceptance probability
\[
 c=\exp\{-h[L_0^2+I_*^2+m^{-2}-1]\}.
\]
At \(m\le0\) set \(c=0\). With probability \(1-c\) return the background datum \(o\) of zero regular shapes and momenta. For an observable \(F_t\) of the solved data \(d_t\), use
\[
 \widehat F_t=T\big(c F_t(d_t)+(1-c)F_t(o)\big)
\]
with only the second term evaluated at rejection. Apply the same rule to the generator. This is a physical postulate and retains the rejected probability.""")
consequence('297 304 305',r"""Since \(y(0)=1\), \(m\le1\), so \(0\le c\le1\). Applying the map to event indicators defines a positive operator-valued measure. Countable additivity in matrix elements follows by dominated convergence, and total probability is \(T(1)=I\). Repeated readings would require a choice of measurement instrument beyond these single-time probabilities.""")

section('What the quantum constraints mean')
school()
consequence('296 297 304 305 307',r"""Every returned snapshot passes the two radial tests, even when the detector returns the background. But averaging snapshots and then testing their average can spoil a nonlinear equation. Even a single oscillator provides a way to see the difference.""")
graduate()
consequence('293 296 297 298 304 305 309',r"""Reconstruct \(W,p_b,p_W,B,N,S,M\) for a complete reading at a fixed time. At any fixed \(r>0\), or after a bounded radial average away from the axis, the constraints evaluated on this joint reading have zero symbol on every valid list and on \(o\). Hence
\[
 \widehat{\mathcal C}=0,\qquad \widehat{\mathcal D}=0,\qquad
 \widehat{|\mathcal C|^2+|\mathcal D|^2}=0 .
\]
These are reduced, jointly evaluated constraints. Only the two shape pairs were quantized. There is no independent lapse or shift oscillator. The quantized components of the geometry are first moments of this measurement.""")
consequence('297 298 303 305 309',r"""For fixed \(h>0\) and a compact time interval, the first moments of the metric and its inverse are bounded operators at each \(r>0\). Here is the bound. The regular functions and their first derivatives are bounded by \(L_0\). The axial powers cancel the apparent pole of \(j\), giving \(|j|\le C(1+L_0^2)\). In the formula for \(y(r)\), each exponential \(e^{I(s)-I(r)}\) for \(s\le r\) is at most one. Thus on accepted data
\[
 m\le y(r)\le1+C e^{L_0/2}(1+L_0^2),\quad
 e^{-L_0/2-I_*}\le N\le e^{L_0/2}.
\]
Here and below a finite \(C\) may depend on the time interval. Substitution in \(B=a e^{\phi/2}/y\) and the orbit block bounds each entry and inverse entry by a polynomial in \(1+L_0,m^{-1}\) times \(\exp[C(1+L_0+I_*)]\), with a radius-dependent constant. Multiplication by \(c\) bounds this and any fixed positive power of it. No uniform bound on inverse angular components at the coordinate axis is claimed.""")
consequence('304 305 307 310',r"""Even before acceptance weighting, compression gives
\[
 T(f^2)-T(f)^2=V^* M_f(I-VV^*)M_fV\ge0
\]
for real bounded \(f\). For a bare coordinate \(x_j\) on the vacuum the two expectations are \(h\) and \(h/2\), by the Gaussian moments and the ladder action below. Thus inserting separately compressed entries into a nonlinear identity is unjustified. A closed algebra of unreduced quantum constraints is \textbf{NOT COMPUTED}.""")

section('The generator and its unitary propagator')
school()
consequence('299 304 305 306 309',r"""As the cylinder expands, the rule that advances a state changes with time. Successive steps must be applied in their physical order. A bound on the generator lets us sum the entire time-ordered series and then undo it by running the clock backwards.""")
graduate()
consequence('296 297 299 309',r"""A useful bound avoids exponential sensitivity of the wall energy. Put \(T_r=I_*-I(r)\ge0\). Since \(\phi(1)=0\), Cauchy--Schwarz gives
\[
 |\phi(r)|/2\le\sqrt{T_r\log(1/r)},\quad
 -T_r+\phi(r)/2\le\tfrac14\log(1/r).
\]
The second inequality completes a square. Hence the source in \(y(1)\) is bounded in magnitude by \((H/a)r^{3/4}|j|\). Since \(\int_0^1 r^{3/4}dr=4/7\), the generator satisfies \(|K_t|\le C(1+L_0^2)\).""")
consequence('299 304 305 306 309',r"""Now \(K_t(o)=0\). The generator \(\widehat K_t=T(c K_t)\) is self-adjoint and bounded by \(C\sup_{v\ge0}(1+v)e^{-hv}<\infty\), uniformly on each compact time interval. For each regular list, \(y,I\) depend continuously on time in uniform norm, hence so does \(m\). The zero extension of \(cK_t\) is continuous at \(m=0\) because of \(e^{-h/m^2}\). Dominated convergence after multiplication by any \(V\psi\) gives strong continuity.""")
consequence('304 306 309',r"""For \(t\ge s\), set
\[
 U(t,s)=I+\sum_{n\ge1}(-i/h)^n
 \int_{s<t_n<\cdots<t_1<t}\widehat K_{t_1}\cdots\widehat K_{t_n}\,
 dt_n\cdots dt_1 .
\]
The integrals are taken on vectors. With common norm bound \(C_h\), the \(n\)-th term has norm at most \([C_h(t-s)/h]^n/n!\) by successive integration. Thus the series converges in operator norm and the integral equation gives \(ih\partial_t U=\widehat K_t U\) strongly. Iteration of the same estimate on differences proves uniqueness.""")
consequence('306 309',r"""Self-adjointness makes the derivative of every propagated inner product zero. Solving the integral equation backwards supplies the two-sided inverse by uniqueness, so \(U(t,s)^*=U(s,t)\). Uniqueness also gives composition across intermediate times. This defines unitary evolution for every finite pair of times. Neither an instantaneous ground state nor an asymptotic scattering operator is needed for this construction.""")

section('A quantum response that survives all modes')
school()
consequence('301 304 307 310 311 312',r"""Prepare the same pattern repeatedly and average the energy readings. As the measurement noise and the quantum scale decrease together, the average approaches the nonlinear curve. At a fixed quantum scale the energy operator still distinguishes some states. Its exact finite-noise curve need not equal the classical one.""")
graduate()
consequence('304 305 307 310',r"""Extend \(T(f)\) to bare polynomial symbols in finitely many variables on the finite occupation span via Gaussian integrability. The finite-center coherent vectors below also lie in the first-moment domains. Let \(a_j,a_j^\dagger\) lower and raise occupation with factors \(\sqrt{n_j},\sqrt{n_j+1}\). Gaussian moments give \(T(\alpha_j)=a_j\), \(T(\bar\alpha_j)=a_j^\dagger\). Thus \(X_j=T(x_j),\ P_j=T(p_j)\) have
\[
 X_j=\sqrt{h/2}(a_j+a_j^\dagger),\qquad
 P_j=i\sqrt{h/2}(a_j^\dagger-a_j),\qquad [X_j,P_k]=ih\delta_{jk}I .
\]
These are bare operators. The resolved first moments include \(c\lambda_j\) in their symbols.""")
consequence('303 304 307 309 311',r"""For a center with finitely many nonzero pairs \((x_j^0,p_j^0)\), use the normalized coherent vector of amplitudes \(\beta_j=(x_j^0+i p_j^0)/\sqrt{2h}\). Its occupation coefficients are \(e^{-\sum|\beta_j|^2/2}\prod\beta_j^{n_j}/\sqrt{n_j!}\). The embedding shifts each complex Gaussian to mean \(\beta_j\) by completing the square. Each real input then has variance \(h\). Let \(Z\) be the \(L_0\) norm of the centered noise. For every integer \(n\ge1\),
\[
 \mathbb E Z^{2n}\le n!\,[2h/(e^2\sigma^2)]^n .
\]
Indeed use convexity on the normalized summable weights and the moment of a single squared complex radius. With \(\sigma=h^{1/8}\), \(Z\) tends to zero in every finite moment. The finitely many center coefficients converge under smoothing.""")
consequence('297 301 303 307 309 312',r"""At a center with \(m>0\), the reconstructed functions converge in probability by continuity, and \(c\to1\). The polynomial bound on \(K_t\) and the higher moments above give uniform integrability, even for its square. Thus \(\langle\widehat K_t\rangle\to K_t\) and \(\|(\widehat K_t-K_t)\psi_{\beta}\|\to0\), using contractivity of \(V^*\). Both test profiles \(1-r^2\) are first basis functions up to normalization. At any fixed \(x>0,\ z_0\ne0\), the strictly positive energy difference between \(x\) and \(-x\) therefore survives for all sufficiently small positive \(h\). No numerical threshold in \(h\) is asserted.""")

section('Does this dynamics have a classical limit?')
school()
consequence('299 310 311 312',r"""A graph of energies by itself cannot show how a wave starts to move. Holding the reading rule fixed, we compare the initial rate due to quantum state evolution with the classical rate from the wall generator. This is an instantaneous test. Following a whole wave for a long time would require another estimate.""")
graduate()
consequence('304 310 311',r"""For every positive \(h,\sigma\), \(\widehat K_t\) is nonscalar. Indeed \(T(f)=0\) for bounded \(f\) implies all its mixed complex polynomial moments on finite coordinate sets vanish, by the occupation matrix elements. Each conditional expectation on a finite set is zero. To see this, integrate against the exponential of a real linear form with imaginary coefficients, expanding under the Gaussian bound. The Fourier transform of that finite signed density is zero, hence the density is zero by Gaussian convolution and the approximate identity. Cylinder sets generate the product sigma field, giving \(f=0\) almost everywhere.""")
consequence('301 303 304 309 312',r"""The symbol \(cK_t\) equals zero at the background and is strictly positive at the pure nonzero diagonal test profile, which has a finite input preimage since \(\lambda_j>0\). Both have neighborhoods of positive measure. Control a finite head by its positive Gaussian density and use the summable variance and Markov's inequality on the independent tail. Continuity at both centers now excludes an almost everywhere constant symbol. Thus the propagator cannot be a scalar phase for every small time increment.""")
consequence('299 304 307 310 311',r"""Write \(k_h\) for the coherent expectation as a function of the center. Varying \(p_j^0\) translates the coherent vector by \(e^{i\,\delta p X_j/h}\) up to phase. Thus in quadratic-form notation
\[
 \frac{\langle[X_j,\widehat K_t]\rangle}{ih}=\partial_{p_j^0}k_h,\qquad
 \frac{\langle[P_j,\widehat K_t]\rangle}{ih}=-\partial_{x_j^0}k_h .
\]
At a finite center inside the chart these derivatives converge to the corresponding derivatives of \(K_t\). For detail, a derivative of the translated Gaussian inserts the centered real noise divided by \(h\), of root mean square \(h^{-1/2}\). On a fixed small \(L_0\) neighborhood the error from replacing \(c\) by 1 is \(O(h)\). Taylor expand the unsuppressed generator at the smoothed center. Its first two derivatives are bounded there by differentiating the finite radial integrals, using the regular axis powers. The quadratic remainder has root mean square \(O(h^{3/4})\). The complement contributes \(o(1)\) even after differentiation by the higher moment bounds. Only the selected linear term survives, times \(\lambda_j\to1\).""")
consequence('307 310 311',r"""Replacing a bare input by its resolved reading makes a vector error \(O(h)\) relative to \(\lambda_j X_j\) or \(\lambda_j P_j\) by the same neighborhood estimate. In the commutator this pairs with the \(o(1)\) centered generator error. Thus the Hamiltonian part of the initial rate also converges for the resolved readings. A finite-time semiclassical convergence theorem is \textbf{NOT COMPUTED}.""")

section('Two limits give different theories')
school()
consequence('303 304 305 306 308 309',r"""First keep the measuring rule and let the list contain more and more entries. The dynamics survives. Now change the rule itself to admit arbitrarily fine detail with the quantum noise held fixed. The acceptance probability collapses. The distinction prevents mistaking a converged calculation for a scale-independent theory.""")
graduate()
consequence('303 304 305 306 309',r"""\textbf{Remove the auxiliary mode truncation.} At fixed \(h,\sigma>0\) set all inputs above \(n\) to zero, keeping the same Hilbert space. The summable \(L_0\) tail gives almost sure convergence in \(C^3\) of the reconstructed profiles. The zero extension handles \(m=0\). The uniform bound on \(cK_t\) gives strong convergence on every vector by dominated convergence. For a state \(\psi\) and \(s\le t\), variation of constants bounds the propagator difference by
\[
 h^{-1}\int_s^t\|(\widehat K_{\tau,n}-\widehat K_\tau)U(\tau,s)\psi\|\,d\tau .
\]
The right side tends to zero uniformly in the upper endpoint on a compact interval. This is a genuine countable-mode dynamics at fixed resolution.""")
consequence('303 304 305 306 308 309',r"""\textbf{Remove the smoothing at fixed \(h>0\).} Now send \(\sigma\downarrow0\) after the mode limit. Infinitely many independent vacuum coordinates satisfy \(|\alpha_j|^2\ge1\) almost surely. Indeed the probability of no such event in a block of \(n\) is \((1-e^{-1})^n\). Thus \(L_0^2\uparrow\infty\) by monotone convergence of its terms. Since \(|cK_t|\le C(1+L_0^2)e^{-hL_0^2}\), the generator tends strongly to zero and \(U(t,s)\) tends strongly to the identity by the same estimate. Bounded geometry readings converge to their background values. This is a failure of the chosen prescription in that limit, with no impossibility claim for another quantization.""")
figure('cylinder-limits','303 306 308 309 311',r"""\textbf{Paths in the two-scale plane.} Leftward at fixed \(h\) gives trivial evolution. Moving along \(\sigma=h^{1/8}\) toward zero yields the tested classical initial response. The horizontal axis is \(\sigma^8\). Checks 303, 306, 308, 309 and 311.""",r"""
\begin{tikzpicture}[x=2.1cm,y=.87cm,font=\sffamily\small]
\draw[slate,->](0,0)--(4.8,0)node[right]{$\sigma^8$};
\draw[slate,->](0,0)--(0,3.65)node[above]{$h$};
\draw[rust,very thick,-{Stealth}](3.8,2.9)--(.08,2.9)node[midway,above]{fixed quantum scale};
\draw[sea,very thick,-{Stealth}](2.5,2.5)--(.08,.08);
\node[sea,anchor=west]at(1.55,1.1){classical response};
\end{tikzpicture}""")

section('Pass to an open expanding cylinder')
school()
consequence('297 298 299 313 314',r"""Now remove the physical wall from the definition of the problem. Far away the waves become weak, but each radial step can still be longer than in the background. That change affects the ratio of circumference to distance and contributes to the energy. A boundary term survives even though there is no material cylinder there.""")
graduate()
assume(r"""Use the same dimensionless metric and vacuum symmetries on \(0\le r<\infty\), so spatial topology is \(\mathbb R^2\times S^1\) with the regular axis included. Normalize \(N\to1,\ S\to0\) at the expanding end. Keep \(W=a^2 r\) and \(DW=2HW\). For each \(F\) among \(\phi,Q,\pi_\phi/r,\pi_Q/r^3\) take even \(C^3\) profiles with
\[
 \sup_{r\ge0}(1+r)^{6+k}|\partial_r^k F|<\infty,\qquad k=0,1,2,3 .
\]
Require the same decay for variations. For classical histories assume smooth compatibility and locally uniform bounds including time derivatives. This specifies an asymptotic sector. It allows an angle at infinity different from the one at the regular axis.""")
consequence('296 297 298 313 314',r"""Retain the radial solution for \(y\). At large \(r\), \(j=O(r^{-6})\) and \(E=O(r^{-9})\), since \(\pi_\phi=O(r^{-5}),\ \pi_Q=O(r^{-3}),\ e^P=O(r)\) with \(e^{-P}=O(1/r)\). Thus \(I_\infty-I(r)=O(r^{-8})\) and \(y_\infty-y(r)=O(r^{-4})\). Use \(m=\min_{[0,\infty]}y>0\), including the endpoint at infinity. Then
\[
 N=e^{\phi/2+I-I_\infty}=1+O(r^{-6}),\quad S=O(r^{-5}),\quad
 B_\infty=a/y_\infty .
\]
The circumference of the angular orbit is \(2\pi L_* a r e^{\phi/2}\). Divide by \(L_*\int_0^r B\,ds\) and take the limit to get \(2\pi y_\infty\).""")
consequence('294 298 314',r"""On compatible classical histories the radial equation for \(\dot b\) gives \(\dot b_\infty=H\). Indeed \(S'=O(r^{-6})\), \(j\to0\) and \(S b'\to0\). The assumed bounds permit the time derivative through the convergent radial integrals. Thus \(\partial_t y_\infty=0\) on those histories. This is an asymptotic angle parameter. Its conservation after quantum smoothing is \textbf{NOT COMPUTED}.""")

section('The surface generator at infinity')
school()
consequence('296 299 313 314',r"""Before sending a boundary away, keep track of every contribution to the action. One term depends only on the endpoint data and grows without bound with the chosen radius. We subtract that term at finite radius, where its change can be computed exactly. The wave energy and the effect of moving coordinates remain.""")
graduate()
consequence('295 296 299 313 314',r"""Cut the symplectic potential at radius \(R\). The eliminated pairs give the exact differential of
\[
 D_R=-4H\int_0^R WB\,dr
\]
and \(-\int_0^R(j/a^2)\,\delta W\,dr\). Since \(B_\infty=a/y_\infty\), the leading term of \(D_R\) is \(-2H a^3R^2/y_\infty\), which depends on the data. Choose the reduced potential by subtracting \(\delta D_R\) at each finite \(R\), or the endpoint difference of \(D_R\) in the action. The exterior derivative on phase space is unchanged because \(\delta^2 D_R=0\). We quantize this reduced potential directly. A unitary limit of the discarded phases is \textbf{NOT COMPUTED}.""")
consequence('295 296 299 313 314',r"""The shape part \(\int\pi\cdot\delta q\,dr\) converges. With the area gauge fixed, the gravitational surface variation is \(-2Na^2\delta b/B\) at \(R\). Add \(2a-2a^2/B(R)\) to the generator. The remainder tends to zero since \(N\to1\) and \(\delta b\) is bounded. Shape surface terms are proportional to \((NW/B)(P'\delta\phi+e^{2P}Q'\delta Q)\) and vanish by decay. The shift term \(S p_b\) and its allowed variations are \(O(R^{-4})\). The time part of the reduced potential supplies the same bulk drift as in the cavity. Thus
\[
 \boxed{K_t^\infty=2a(1-y_\infty)+2H\int_0^\infty rj\,dr .}
\]
Here the superscript denotes the open end. The surface term alone need not be constant because \(a\) varies.""")
consequence('297 299 300 313 314',r"""The endpoint variation obeys the previous integrating-factor identity with \(I_*\) replaced by \(I_\infty\) and upper limit infinity. The tails and their first variations have integrable majorants from the prescribed weights. Hence the same two coupled Hamilton equations follow in the interior. The reference solution \(\phi=Q=\pi=0\) has \(y_\infty=1,\ K_t^\infty=0\). This recovers the expanding, regular open cylinder and its local linear cross equation within one nonlinear classical reduction.""")

section('Quantum evolution with an open end')
school()
consequence('303 304 306 307 313 314 316',r"""Compress the infinite radius onto a finite interval for bookkeeping. It still describes a point at every radius. Choose shapes that become small fast enough at large distance. We can then sharpen the numerical description by keeping more shapes while the quantum resolution stays fixed.""")
graduate()
define(r"""For the open model use \(s=r^2/(1+r^2)\) and orthonormalize \((1-s)^3s^k\) in channel \(i\) with weight \(\rho_i\,dr\) as before. Replace \(D_j\) by \(1+\sum_{k=0}^3\sup_{r\ge0}(1+r)^{6+k}|\partial_r^k f_j|\). Retain \(\lambda_j,L_0,\nu,V,T\), the two shape pairs, and acceptance \(c\), using \(I_*=I_\infty\) and the open minimum. Use \(K_t^\infty\) in the quantum generator.""")
consequence('303 304 307 313 314',r"""The weight after extracting two shape factors is
\[
 (1-s)^6 r^{2i-1}dr=\tfrac12 s^{i-1}(1-s)^{5-i}\,ds .
\]
Multiplication by \((1-s)^3\) identifies this weighted polynomial space after completion with the original radial space. Continuous functions are dense for the finite measure and polynomials approximate them uniformly. Every basis function has the required derivative bounds. The same Cauchy--Schwarz proof now gives almost sure convergence in all four weighted norms for each profile.""")
consequence('297 304 305 306 308 309 314',r"""Uniformly on compact times, \(|j|\le C(1+L_0^2)(1+r)^{-6}\). Using \(e^{I(r)-I_\infty}\le1\) yields
\[
 |K_t^\infty|\le C(1+L_0^2)e^{L_0/2}.
\]
Multiplication by \(e^{-h L_0^2}\) bounds this at each fixed \(h>0\). The absolute radial tail estimates are uniform on bounded profile sets, so \(m\) and \(I_\infty\) are continuous there. The previously proved compression, geometry bounds at fixed positive radius, zero joint constraints, unitary propagation and strong removal of the auxiliary mode truncation all follow with this bound. At fixed \(h\), taking \(\sigma\downarrow0\) again gives the identity propagator in the strong limit.""")
consequence('303 306 307 311 314',r"""For the coherent limit set \(A_0=2h/(e^2\sigma^2)\). The noise moments give \(\mathbb E e^{Z^2/(2A_0)}\le\sum_{n\ge0}2^{-n}=2\). Completing the square bounds \(e^{bZ}\) by \(e^{b^2 A_0/2}e^{Z^2/(2A_0)}\) for every fixed \(b>0\). This controls every fixed power of the new generator bound uniformly as \(h\downarrow0,\ \sigma=h^{1/8}\). The local Taylor and tail proof of the initial Hamiltonian response therefore extends to finite centers in the open chart.""")

section('An open-cylinder prediction and a limit test')
school()
consequence('301 311 312 315 316',r"""We can now repeat the stretch experiment without a wall. The interaction survives. We can also turn off all inputs beyond an increasingly distant ring and check that the predicted evolution approaches the one on the open cylinder.""")
graduate()
tested('297 299 311 312 315',r"""Let \(f=(1+r^2)^{-3},\ \phi=x f,\ Q=z_0 f,\ \pi=0\). Now
\[
 I_\infty=\frac{3x^2}{28}
 +9z_0^2\int_0^\infty\frac{r^5 e^{2x f}}{(1+r^2)^8}\,dr,\qquad
 \left.\partial_x K_t^\infty\right|_{0}
 =\frac{a z_0^2}{20}e^{-3z_0^2/70}.
\]
Indeed \(r\,dr=d(r^2)/2\), giving the cross integral including its factor 9 at zero as \(3/70\) and its derivative as \(1/40\). These profiles are finite centers after normalization. The positive contrast for \(x>0,\ z_0\ne0\) survives in the same joint coherent limit. For \(k>0,\ \phi=Q=\pi_Q=0,\ \pi_\phi=-kr f\), one instead has \(I_\infty=k^2/(40a^4)\) and the bracket at infinity is at most \(1-Hk/(4a)\). Thus the chart fails when \(k>4a/H\).""")
figure('cylinder-open','311 312 314 315',r"""\textbf{Open-cylinder slope.} For \(w=3z_0^2/70\), the normalized slope is \((7/6)w e^{-w}\) along the classical family and in the joint coherent limit. Checks 311, 312, 314 and 315.""",r"""
\begin{tikzpicture}[x=2.1cm,y=4.4cm,font=\sffamily\small]
\draw[slate,->](0,0)--(5.5,0)node[right]{$w$};
\draw[slate,->](0,0)--(0,.55)node[above]{$a^{-1}\partial_x K_t^\infty$};
\draw[sea,very thick]plot[domain=0:5.2,samples=90](\x,{7*\x*exp(-\x)/6});
\draw[slate,dotted](0,.4292)node[left]{$7/(6e)$}--(1,.4292)--(1,0);
\fill[rust](1,.4292)circle(2pt);
\foreach \i in {0,...,5}{\node[below]at(\i,0){\i};}
\end{tikzpicture}""")
consequence('297 304 306 314 316',r"""On the same open-model Fock space multiply the four regular inputs by a taper equal to one through \(R\) and zero from \(2R\) on. Between them use \(v=r/R-1\) and \(1-35v^4+84v^5-70v^6+20v^7\). Its derivative is \(-140v^3(1-v)^3\), so derivatives through third order match the constants. The taper derivatives are \(O(R^{-k})\) for order \(k\), preserving the decay bounds uniformly for \(R\ge1\). Keep the original \(L_0,h,\sigma\), recomputing \(I,y,m\) and the generator. The omitted integrated tails are \(O(R^{-4})\) or smaller for each fixed list. Thus the compressed generators and propagators converge strongly by the same domination and variation-of-constants proof. This removes a taper on inputs. It does not identify two different boundary quantizations.""")

section('What is proved and what remains open')
school()
consequence('296 299 301 305 306 308 312 314 315',r"""The cylinder supplies a working example in which waves change their own geometry, the quantum states evolve without losing probability, and opposite stretches cost different energies in the joint limit when shear is present. We had to specify what to do if a reading asks for an impossible radial distance in our coordinates. Removing smoothing at fixed positive \(h\) returns only the background.""")
graduate()
level('Verification register')
cylinder_topics=['Orbit matrix and shape norm','Kinetic form and momenta','Spatial curvature and vacuum term',
 'Radial elimination and canonical form','Radial solution and variations','Gauge preservation and clock',
 'Wall term and generator derivative','Cross-polarization limit','Profile energy and mixed derivative',
 'Failure of the positive chart','Radial basis and summable weights','Gaussian normalization and ladder action',
 'Joint residuals and compression','Time ordering and unitarity coefficients','Gaussian moments and excess noise',
 'Tail cost at fixed quantum scale','Wall bound and resolution scaling','Ordered products and commutators',
 'Translations and initial response','Finite-amplitude contrast','Open basis and canonical potential',
 'Asymptotic angle and tail bounds','Open cross response and gauge failure',r'\(C^3\) taper and exhaustion']
table([('Check','Test','Per language')]+[(str(i),cylinder_topics[i-293],format(counts['rust'][i],',')) for i in range(293,317)],[computed([i]) for i in range(293,317)])
source('New evidence '+cylinder_commit,'Checks 293 through 316, repeated local verification',r"""The six implementations each recorded """+format(sum(counts['rust'][i] for i in range(293,317)),',')+r""" new comparisons and """+format(sum(counts['rust'].values()),',')+r""" in total. Counts refer to the common integer program. Independent symbolic checks include the spatial Ricci contraction, the integrated profile derivative and canonical signs. The proofs above establish the infinite-dimensional statements. The finite matrix tests alone cannot establish them.""")
assume(r"""Equivalence under physical wall removal, sharp local causality of reconstructed quantum distances, continuation through failed gauge charts, and a nontrivial regulator-independent quantum limit are \textbf{NOT COMPUTED}.""")

section('Provenance of the nonlinear construction')
school()
source('Owner request for the expanding cylinder','Prior positive-Lambda chapter and new task, 25 December 2026',r"""The starting calculation treated one small wave. It did not let that wave change its own radial geometry. I kept the expanding background, introduced a clock on a finite wall and solved the two radial constraints before assigning quantum probabilities. I then solved the radial constraints on the half-line with explicit conditions at infinity. The boundary and measurement prescriptions are choices.""")
consequence('287 288 296 298 300 305 308',r"""The tests recover the small wave equation and show where two stronger claims fail. The old simultaneous coordinate choices do not solve the orbit-area equation. The new quantum prescription loses its dynamics in the fixed-quantum-scale sharp limit. Neither result rules out other constructions.""")
graduate()
level('Dictionary and evidence boundaries')
define(r"""Here \(H\) is the dimensionless expansion rate, \(K_t\) is the normalized time generator and \(K_{ij}\) is extrinsic curvature. The symmetry matrix \(M\) has determinant one and carries no mass label. \(Q\) is the off-diagonal shape, \(z\) an axial coordinate, \(z_0\) a test amplitude. \(P\) is a log scale, \(P_j\) a bare momentum operator. The radial exponent integral \(I(r)\) differs from the identity \(I\). The symbol \(\sigma\) denotes resolution and \(h\) the normalized quantum parameter. The prior \(u=rQ\) applies to the linearized cross mode.""")
source('Expansion and evidence history','Source tree '+cylinder_parent+' and deterministic calculation ID '+cylinder_commit,r"""The first identifier is the public starting tree. The second identifies the exact twelve-path calculation snapshot independently of the eventual publication commit.\par\texttt{"""+cylinder_parent+r"""}\par\texttt{"""+cylinder_commit+r"""}""")
level('Reproduction and correction history')
source('Project verification','Local Mac calculation and build procedure',r"""From the repository root activate \texttt{source my-venv/bin/activate}. Run \texttt{make verify}. The emitter \texttt{checks/program.py} and \texttt{scripts/verify.sh} drive Rust through Cargo, C through CMake, C++, Python, Ruby and the installed Wolfram kernel. The kernel also derives identities separately. No evolution solver is used. After reviewed changes regenerate via \texttt{python scripts/documents.py --write}. Run \texttt{make check} and \texttt{make build}.""")
source('Calculation review and verification activity','Independent assignments, source amendments and reruns',r"""The symbolic maximization initially had its constraint in the variable slot. I corrected the call. Review distinguished the radial curvature normalization, two time coordinates and the unweighted upper bound. I enlarged the ladder buffer, separated variance and ordered product tests and corrected a polynomial test from \(r^3\) to \(r^5\) in the mixed derivative. The open calculation restored the \(1/2\) Jacobian in the polynomial check. Text review clarified the expanding sign, regularity, moment domains, scale factors, graph and tail citations, the sign of the open example and the initial-rate limit. The six-language rerun followed. Match the assignments and replies of /root/terminology for terminology and /root/record\_audit and /root/master\_audit for independent text and ledger review in the activity record.""")
cylinder_part=body[:]
cylinder_pages=page_count(cylinder_part)
assert cylinder_pages==20


volume_pages={names[0]:gravity_ranges(87+extra_pages),names[1]:gravity_ranges(169)}
def volume_headings(name):
    """Mark part boundaries for the running heads, PDF outline and Markdown."""
    if name not in volume_pages:
        return {}
    starts={1:'Loops, fields and gravitation'}
    for i,(first,record,_) in volume_pages[name].items():
        title='Zero Lambda / '+str(i)+' / '+gravity_pairs[i-1][0]
        starts[first]=title
        starts[record]=title+' / Provenance'
    if name==names[0]:
        starts.update({85:'Positive Lambda',85+extra_pages:'Zero Lambda / Eight gravity studies',247+extra_pages:'Zero Lambda / Comparisons'})
    else:
        starts.update({85:'Earlier gravity studies',329:'Zero Lambda / Eight gravity studies',334:'Positive Lambda'})
    starts[(250 if name==names[0] else 334)+extra_pages]='Nonlinear cylinder / Positive Lambda'
    return starts

def gravity_guide(name):
    """Route readers to each proof and its own dated evidence in this volume."""
    global body
    body=[]
    section('Eight earlier studies at zero Lambda')
    school()
    consequence('167 168 192 195 196 199 200 203 206',r"""If a star and a black hole have the same mass, must they trap light in the same way? In a collapsing dust star, both flashes from a sphere can lose area. A star with stresses that slow its layers can stay outside that region. Measuring the mass alone leaves out the motion and the stresses.""")
    consequence('217 219 222 237 241 249 253 268 273',r"""A second question concerns what we measure. Averaging a collection of classical histories can hide the effect of opposite velocities. Quantum waves and quantum rulers also require a test of whether changing the order of two readings matters. The last example passes a test for distant measurements but fails an equation for the initial shape of space.""")
    graduate()
    level('Where to find each proof and its provenance')
    rows=[('Study','Question and model','Proof / record pages')]
    entries=[]
    for i,(title,question,lo,hi,_,_) in enumerate(gravity_pairs,1):
        a,b,c=volume_pages[name][i]
        def span(start,end):
            return r'\hyperlink{page.'+str(start)+'}{'+str(start)+'--'+str(end)+'}'
        rows.append((str(i),r'\textbf{'+title+r'}\newline '+question,
                     span(a,b-1)+' / '+span(b,c-1)))
        entries.append(dict(citation('Collected gravity studies at '+gravity_source,
                    f'{title}, study 1-{b-a} and record 1-{c-b}'),kind='gravity index',study=i))
    table(rows,entries)
    level('How to use these results')
    assume(r"""These comparisons set \(\Lambda=0\). Use “Positive Lambda” for revised results. Keep each result with its original hypotheses. Treat a modified source, boundary clock or measurement rule as an assumption wherever introduced. Deriving these eight models from the Lorentz super-loop or the Loom grating Hamiltonian is \textbf{NOT COMPUTED}.""")
    consequence('171 184 193 215 221 225 238 241 250 265',r"""The first five studies concern classical geometries, some with quantum inputs. The last three assign operators to gravitational quantities.""")
    source('Editorial organization of the gravity sequence at '+gravity_source,'Study and provenance pairs in their original order',r"""Each record preserves the original calculation and review history. Statements about pending publication describe the time of that study.""")

    section('Mass, collapse and the shape of a surface')
    school()
    consequence('167 168 173 180 190 199 200',r"""To compare a series of heavier stars, ask what changes along with the mass. Holding a density limit fixed, increasing a charge and making a neutral star larger are three different experiments. A second distinction matters too. Checking every round sphere still leaves open the question of a tilted or bent surface.""")
    graduate()
    define(r"""In the spherical comparisons \(G>0\) is Newton's constant, \(m\) is the total mass, \(M=Gm\) is a length and \(r\) is the radius inferred from area \(4\pi r^2\). Take light speed one. Define \(C=1-g^{ab}\partial_a r\,\partial_b r\), using inverse metric \(g^{ab}\) of signature \((-+++)\). Strict future trapping means both future null area expansions are negative. The weak test allows zero.""")
    level('Three different mass scalings')
    consequence('167 168 173 176 180 181',r"""In study 1 the unmodified collapsing dust surface is strictly trapped below \(2M\). In the alternative source law, a density cap \(\rho_*>0\) sets a core radius \(b\). Substitution gives the peak compactness
\[
 b^3=\frac{3M}{4\pi G\rho_*},\qquad
 C_{\rm pk}=\frac{4M}{3\sqrt3\,b},\qquad
 C_{\rm pk}^3=\frac{256\pi G\rho_* M^2}{243\sqrt3}.
\]
Thus \(C_{\rm pk}<1\) eventually fails at fixed cap. Choosing \(b=M\) instead requires a cap varying as \(M^{-2}\). The separate acoustic instability assumes a local fluid with pressure determined by density alone.""")
    consequence('184 185 187 189 190 191',r"""In study 2 the corresponding length is set by charge. Let \(Q\) be geometrized electric charge, \(\lambda=Q/M>1\), \(y=Q^2/(Mr)\). Completing the square gives
\[
 C_{\rm ext}=\frac{2M}{r}-\frac{Q^2}{r^2}
             =\lambda^{-2}[1-(1-y)^2]\le\lambda^{-2}<1 .
\]
The interior compactness is the surface value times the squared fractional radius. The bound survives scaling at fixed \(\lambda\). The short-wavelength speed calculation has its own amplitude restriction.""")
    consequence('192 193 195 196 199 200 205 206',r"""Study 3 uses neutral layers. Write \(x\) for the layer label, \(R\) for its radius, \(L\) for the relaxed outer radius and \(\xi\) for the enclosed mass fraction. The small-data estimates \(R_x/L\ge13/16\) and \(2M\xi/R\le4/15\) control layer ordering and compactness separately. Dust can conserve the same type of mass fraction and still trap light.""")
    consequence('173 177 178 179 190 191 198 199 200 212 213 229 230',r"""For a smooth compact spacelike two-surface without boundary, the clock proofs use a minimum of a continuous time label. At a smooth minimum the intrinsic Laplacian is nonnegative. The clock estimates and trapping signs force it to be negative. At a radial cusp a separate argument excludes a central minimum. The wholly static case of study 1 uses a different proof. Strict trapping would make the surface divergence of the tangential part of the future timelike Killing field positive everywhere, whereas its integral is zero.""")
    return body[:]

body=[]
section('Why averaging the geometry loses information')
school()
consequence('215 217 219 221 222',r"""Imagine two equally likely motions of an initially identical patch of space. One expands as fast as the other contracts. The mean velocity is zero. Squaring the velocities before averaging gives a positive number. Studies 4 and 5 locate exactly where that choice enters Einstein's equation.""")
graduate()
level('A common initial slice')
define(r"""Use a common spatial metric \(h\), zero shift, lapse \(N>0\), future unit normal \(n\) and time coordinate \(t\). Set \(K=\partial_t h/(2N)\), \(A=h^{-1}K\), \(\kappa=8\pi G\). Write \(\rho=T(n,n)\) for normal energy density and \(R^{(3)}(h)\) for the scalar curvature of this slice. Let \(\mathbb E\) denote expectation over preparations.""")
consequence('215 219 222',r"""The Hamiltonian constraint reads
\[
 \kappa\rho=\tfrac12 R^{(3)}(h)+D(A),\qquad
 D(A)=\tfrac12\big[(\operatorname{tr} A)^2-\operatorname{tr}(A^2)\big].
\]
Put \(\bar A=\mathbb E A,\ B=A-\bar A\). Both mixed terms in the quadratic expansion have expectation zero because \(\mathbb E B=0\). Consequently
\[
 \mathbb E D(A)-D(\bar A)=\mathbb E D(B).
\]
For two preparations with probabilities \(p,1-p\) the right side is \(p(1-p)D(A_1-A_2)\).""")
consequence('217 219 221 222',r"""Take \(A_\pm=\pm a I_3/(2NL)\) with \(a>0\) dimensionless, \(I_3\) the identity and \(L\) the length scale. At equal weights \(\bar A=0\). The squared trace contributes nine times the squared scalar coefficient and the trace of the square contributes three times that coefficient squared. Hence
\[
 \mathbb E D(A)=\frac{3a^2}{4N^2L^2},\qquad D(\bar A)=0 .
\]
A single state-independent density observable is affine under mixing. Its mean cannot agree with the constraint evaluated on the mean geometry for both endpoints and their mixture.""")
level('Which rule changes?')
consequence('210 214 215 216 217 219 220 221 222 223 225 226 227 233',r"""Study 4 reconstructs a source for prescribed decay of six spatial components. Its density on the mean geometry need not be affine. Study 5 chooses a joint outcome, evaluates the constraint in that history and then averages. This restores the displayed term. A calculation using only separate one-mode statistics can miss the sign of the correction. The resulting histories are classical. Their stability estimates use the specified stresses, norms and allowed disturbances.""")
assume(r"""An independently derived relativistic matter theory for these stresses and unrestricted nonlinear Einstein stability are \textbf{NOT COMPUTED}.""")

section('Which gravitational quantities commute?')
school()
consequence('237 244 249 253 256 257 268 269 273',r"""A wave at one place, a ruler built from all the energy farther out, and a metric reading in a small laboratory are different measurements. Passing the light travel test for one leaves the others to be checked. The laboratory example also shows why one must test gravity's equations separately.""")
graduate()
level('One boundary charge, two choices of clock')
consequence('235 236 237 238 239 240 241 244 246 249 250 254 261',r"""Studies 6 and 7 use a polarized cylinder with a compact direction of period \(\ell\). Write \(g=G/\ell\) for the reduced coupling. With wave energy \(H\ge0\), clock momentum \(p\) and auxiliary total \(E\), the conical mass \(m\) obeys
\[
 E=p+H,\qquad m=\frac{1-e^{-4gE}}{4g}.
\]
At fixed \(\ell\), fixing \(m\) fixes \(E\). The extra premise \(p\ge0\) gives \(H\le E\). In study 6 the bounded, time-independent self-adjoint generator \(H\) of relative time makes each matrix element of \([A_R,e^{iHz}A_S e^{-iHz}]\) entire in complex time \(z\) for bounded wave observables \(A_R=\psi(0,R)\) at radii \(R>0\). If it vanished for \(|t|<|R-S|\) for every distinct pair, the identity theorem would give zero for all times. Continuity in radius in operator norm lets \(S\to R\). The derivative at \(t=0\) would then be zero, contradicting the nonzero vacuum expectation of \([A_R,i[H,A_R]]\) for this wave.""")
consequence('249 250 251 252 253 254 255 256 257 258 259 261 262',r"""Study 7 permits \(p=E-H\) with no lower bound. The wave spectrum is no longer cut off. The wave commutator has causal support in the reduced geometry. The absolute radial potential includes exterior energy, so a spacelike commutator survives. A difference of two potentials cancels the shared exterior term. The bound on orbit lengths uses smeared observables and a weighted state norm.""")
level('A different exterior and a separate constraint')
consequence('263 264 265 266 267 268 269',r"""Study 8 fixes the Arnowitt--Deser--Misner mass \(m\) at spatial infinity of a Schwarzschild exterior, with \(M=Gm\). The delayed windows require \(\big||s-t|-5M\big|<M\) for a nonzero field commutator at times \(s,t\). Reference-spacelike events in the ball have \(|s-t|\le18M/7<4M\). These ranges are disjoint. Spectral commutativity extends the zero to every entry of the metric and its inverse. A timelike test remains nonzero.""")
consequence('263 264 265 266 268 269 270 271 272 273 274 275 276',r"""The time generator has no lower bound. The joint support includes zero field and time derivative in every channel. For these time-symmetric data at the center of the ball, amplitude \(\epsilon=1/8\) gives vacuum constraint residual \(M^2{\cal C}=-384/35\), where \({\cal C}\) is the spatial scalar curvature at these data. The required vacuum value is zero. Stability of the expected entries in a fixed frame cannot repair this discrepancy.""")
assume(r"""Combining the three models into a positive-energy quantum Einstein theory is \textbf{NOT COMPUTED}.""")

section('Evidence for the eight studies')
school()
source('Publication and verification history, 25 December 2026','Original editions at '+gravity_source,r"""Each study includes its derivations followed by its calculation record. A test can verify a formula at many inputs. A claim for every mass, every surface or every time still needs an argument showing why the conclusion follows throughout its stated range. The comparison pages keep those hypotheses with the results.""")
graduate()
level('Comparison counts per implementation')
rows=[('Checks','What the tests cover','Comparisons')]
entries=[]
for short,_,lo,hi,_,_ in gravity_pairs:
    numbers=list(range(lo,hi+1))
    rows.append((f'{lo}--{hi}',short,format(sum(counts['rust'][i] for i in numbers),',')))
    entries.append(dict(computed(numbers),kind='gravity check register'))
table(rows,entries)
source('Six local execution records and calculation revision '+cell_commit,'Checks 167 through 276 and complete rerun, 25 December 2026',r"""The eight groups contain 110 checks and """+format(sum(counts['rust'][i] for i in range(167,277)),',')+r""" comparisons per implementation. Shared checks 167 and 168 are counted only once. The original 276 checks give """+format(sum(counts['rust'][i] for i in range(1,277)),',')+r""" comparisons per implementation. Rust, C, C++, Python, Ruby and Wolfram Language use the same integer instructions. Separate Wolfram calculations test selected symbolic identities. The six totals measure agreement on the instructions.""")
level('Source and review history')
source('Collected editions, source control','Public tree and deterministic calculation identifier',r"""The first identifier below is the public source revision of the eight studies and their records. The second is the reproducible calculation identifier through check 276. Earlier identifiers inside each record describe that stage. The calculation identifiers need not be public branch tips.\par \texttt{"""+gravity_source+r"""}\par \texttt{"""+cell_commit+r"""}""")
source('Integration activity and edition generator','Source comparison, compilation and reviewer assignments, 25 December 2026',r"""Each pair retains its own notation and source locators. Review separated the proof for a static geometry from the clock argument on a surface without boundary. It also identified the need to specify the bounded generator, the interval of zeros for every pair of radii, and continuity in operator norm. The revised comparison supplies these hypotheses and the associated wave checks. For the review trail match /root/terminology, /root/record\_audit and /root/master\_audit to the assignments and replies in the activity record.""")
source('Reproduction in the project environment','Verification, source gate and typesetting',r"""In the project root on the configured Mac, activate \texttt{source my-venv/bin/activate}. Run \texttt{make verify}, \texttt{make check} and \texttt{make build}. The build compares every study and record with the collected text and ledger entries after adjusting page numbers. No time integrator is needed.""")
gravity_comparison=body[:]
gravity_chapters=[item for part in gravity_parts for item in part]
prior_studies=[study,handoff,energy_study,constraint_study,flow_study,collapse_study]
proposal_guide=gravity_guide(names[0])
master_guide=gravity_guide(names[1])
assert page_count(proposal)==page_count(master)==84
assert page_count(proposal_guide)==page_count(master_guide)==2
assert page_count(gravity_comparison)==3 and page_count(gravity_chapters)==160
finish([proposal+lambda_part+proposal_guide+gravity_chapters+gravity_comparison+cylinder_part,
        master+sum(prior_studies,[])+gravity_chapters+master_guide+gravity_comparison+lambda_part+cylinder_part,
        *prior_studies,*gravity_parts])
