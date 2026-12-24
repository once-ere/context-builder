"""Render the two independent, self-contained editions from reviewed claim blocks.
Only --write creates a ledger. The build uses --gate, which cannot bless edited text.
"""
from pathlib import Path
from layout import CALCULATIONS, EDITIONS, FIGURES
from guide import render_guide
from policy import render_policy, RULEBOOK
import re, sys, json, hashlib

commit='4a732facdc5c5d1ca1e042735cbffffc63f28afa'
names=EDITIONS
evidence=Path('checks/evidence/run.txt').read_text().splitlines()
counts={}
for line in evidence:
    if line.isalpha(): engine=line; counts[engine]={}
    else:
        number,count=map(int,line.split())
        counts[engine][number]=count
assert set(counts)=={'rust','c','cpp','python','ruby','mathematica'}
assert all(r==counts['rust'] and set(r)==set(range(1,106)) and min(r.values())>0 for r in counts.values())
# Only a short fixed set of markup commands is needed in the shared prose.
def markdown(s):
    s=re.sub(r'\\href\{([^{}]+)\}\{([^{}]+)\}',lambda m:'['+m[2]+']('+m[1].replace('(','%28').replace(')','%29')+')',s)
    s=re.sub(r'\\textbf\{([^{}]+)\}',r'**\1**',s)
    s=re.sub(r'\\emph\{([^{}]+)\}',r'*\1*',s)
    s=re.sub(r'(?<=[a-zA-Z0-9])--(?=[a-zA-Z0-9])','–',s)
    s=re.sub(r'\\texttt\{([^{}]+)\}',lambda m:'`'+m[1].replace(r'\_','_')+'`',s)
    s=re.sub(r'\\\[\s*',lambda _:r'\[',s)
    s=re.sub(r'\s*\\\]',lambda _:r'\]',s)
    return s.replace(r'\newline ', '<br>').replace(r'\par ', '\n\n').replace(r'\_', '_').replace(r'\[','\n\n$$\n').replace(r'\]','\n$$\n\n').replace(r'\(','$').replace(r'\)','$').replace('~',' ').replace(r'\&','&')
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
    tex=[preamble,r'\newcommand{\edition}{'+edition+'}',r'\hypersetup{pdftitle={'+edition+r'},pdfauthor={Context Builder}}',r'\begin{document}']
    md=['# '+edition+' — Loops, spinors and gravitation']
    records=[]
    page=0
    for item in blocks:
        if item[0]=='page':
            page+=1
            if page>1: tex.append(r'\clearpage')
            tex.append(r'\topic{%02d}{%s}'%(page,item[1]))
            md.append('## %02d  %s'%(page,item[1]))
        elif item[0]=='heading':
            tex.append(r'\level{'+item[1]+'}')
            md.append('### '+item[1])
        elif item[0]=='figure':
            _,key,art,caption,meta=item
            records.append(dict(page=page,text=caption,figure=key,tikz=art,**meta))
            tex.extend([r'\begin{center}',art,r'\end{center}',r'{\small\sffamily\color{slate}'+caption+r'\par}'])
            md.append('!['+key.replace('-',' ')+'](figures/'+key+'.png)\n\n'+markdown(caption))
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

def computed(numbers):
    return dict(status='computed',checks=numbers,commit=commit)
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
    assert {r['figure'] for r in records if 'figure' in r}==set(FIGURES)
    assert set(range(1,106))=={k for r in records for k in r.get('checks',[])}

def finish(versions):
    paths=CALCULATIONS
    for path,record in inputs.items():
        if Path(path).exists() and digest(path)!=record['sha256']:
            raise SystemExit('Input version changed. Review the comparison with '+path)
    ledger=dict(inputs=inputs,calculation_commit=commit,sources={p:digest(p) for p in sorted(paths)},results=counts['rust'],documents={})
    outputs={}
    for name,blocks in zip(names,versions):
        tex,md,records=render(name,blocks)
        outputs['docs/'+name+'.tex']=tex
        outputs['docs/'+name+'.md']=re.sub(r'\n{3,}','\n\n',md)
        for r in records:
            assert r['text'] and r['status'] in ('computed','cited','assumed')
            if r['status']=='computed':
                assert r['checks'] and all(n in counts['rust'] for n in r['checks']) and r['commit']==commit
            elif r['status']=='cited': assert r['reference'] and r['source_page']
        validate_definitions(records)
        ledger['documents'][name]=records
    guide, ledger['documents']['README'] = render_guide(preamble)
    outputs.update(guide)
    policy, rules = render_policy(preamble, commit)
    outputs.update(policy)
    ledger['sources'][str(RULEBOOK)] = digest(RULEBOOK)
    ledger['documents']['HARD-RULES'] = rules
    ledger['documents']['agent-instructions'] = [row for row in rules if row['rule'].startswith('K')]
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
            for row in ledger['documents'][names[0]]:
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
source('Local computation and execution at '+commit,'Common program, six recorded runs and independent Wolfram identities, checks 96 through 105',r"""Each implementation completed \textbf{"""+format(sum(counts['rust'].values()),',')+r""" comparisons in 105 checks}. The ten additional checks account for """+format(sum(counts['rust'][n] for n in range(96,106)),',')+r""". Independent symbolic tests include coordinate Ricci and map equations, the redshift, pulse phase, mixed bracket, helicity limit, spin extrema, thermal kernel, lattice Jacobian and alternating bounds. They are outside the counts. The common integer instructions are shared across all six languages.""")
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
section('Reproducing the evidence')
school()
source('Local execution record at '+commit,'All six output blocks',r"""The calculation version is identified by the following Git commit. Each implementation reads the same integer instructions. This tests agreement in arithmetic and evaluation. Separate matrix and polynomial calculations check selected formulas by another route.""")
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
finish([proposal,master])
