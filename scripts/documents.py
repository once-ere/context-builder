"""Render the two independent, self-contained editions from reviewed claim blocks.
Only --write creates a ledger. The build uses --gate, which cannot bless edited text.
"""
from pathlib import Path
from layout import CALCULATIONS, EDITIONS, FIGURES
from guide import render_guide
from policy import render_policy, RULEBOOK
import re, sys, json, hashlib

commit='d59c1685d4d2024bd09bca3b9ac7e1a443835d5e'
names=EDITIONS
evidence=Path('checks/evidence/run.txt').read_text().splitlines()
counts={}
for line in evidence:
    if line.isalpha(): engine=line; counts[engine]={}
    else:
        number,count=map(int,line.split())
        counts[engine][number]=count
assert set(counts)=={'rust','c','cpp','python','ruby','mathematica'}
assert all(r==counts['rust'] and set(r)==set(range(1,65)) and min(r.values())>0 for r in counts.values())
# Only a short fixed set of markup commands is needed in the shared prose.
def markdown(s):
    s=re.sub(r'\\textbf\{([^{}]+)\}',r'**\1**',s)
    s=re.sub(r'\\emph\{([^{}]+)\}',r'*\1*',s)
    s=re.sub(r'(?<=[a-zA-Z0-9])--(?=[a-zA-Z0-9])','–',s)
    s=re.sub(r'\\texttt\{([^{}]+)\}',lambda m:'`'+m[1].replace(r'\_','_')+'`',s)
    s=re.sub(r'\\\[\s*',lambda _:r'\[',s)
    s=re.sub(r'\s*\\\]',lambda _:r'\]',s)
    return s.replace(r'\[','\n\n$$\n').replace(r'\]','\n$$\n\n').replace(r'\(','$').replace(r'\)','$').replace('~',' ').replace(r'\&','&')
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
    if re.search(r'22\.5 degrees|unit elements',text,re.I): raise SystemExit('Superseded wording')
    assert {r['figure'] for r in records if 'figure' in r}==set(FIGURES)
    assert set(range(1,57))=={k for r in records for k in r.get('checks',[])}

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

section('What the construction establishes')
assume(r"""Use this proposed context with an OpenAI or Anthropic model as a set of definitions, hypotheses and reproducible results. Keep each result attached to its assumptions. A check number identifies a program test. A definition fixes a convention. A source label records what was printed. \textbf{NOT COMPUTED} identifies a question left open. Line numbers locate the original wording in the 1,602-line input.""")
school()
tested('4 31',r"""Can every multiplication in the proposed loop be represented by ordinary transformations of a state? Try three elements of norm one. Putting parentheses on the left gives a particular vector. Putting them on the right gives its negative. Composing ordinary transformations always gives the same answer for both choices. A transformation rule that respects every product would therefore have to lose a sign.""")
tested('23 33 37 41',r"""Can a model built from a connection describe waves of a metric? In the specified flat vacuum, for the wave traveling along the third spatial axis, two independent changes of shape remain after removing changes of coordinates. One stretches the two transverse axes in opposite ways. The axes of the second pattern are rotated by 45 degrees relative to those of the first. This calculation concerns classical waves.""")
graduate()
tested('4 31',r"""A multiplicative map from the norm-one complex octonions into any associative group identifies the scalar units \(+1\) and \(-1\). Consequently it cannot restrict to the defining spinor action on the norm-one complex quaternion subgroup. The proof uses just three explicit factors and cancellation. It leaves actions by other groups, including groups generated by translations of the loop, as separate questions.""")
tested('17 25 36 37 40',r"""At the flat reference vacuum on the oriented, invertible, torsion-free branch with zero total volume coefficient and nonzero curvature coefficient, use the nonzero null covector \(k=(1,0,0,-1)\). For this covector the linearized Ricci equation modulo coordinate displacements has two tensor polarizations. The quadratic kinetic energy in this sector has the positive sign for a negative curvature coefficient in the conventions below.""")
level('How to use the evidence')
assume(r"""For a new calculation, state the scalar field, dimension, metric signs, index order, transformation law and varied fields. Carry a check forward only within its tested domain. Preserve the distinction between a formula adopted as a definition and an equation obtained by variation. Do not treat the name of the loop as a supersymmetry hypothesis.""")
original('12--18',r"""\textbf{NOT COMPUTED.} The abstract announces avoidance of high-energy no-go theorems. A physical scattering theory realizing such an exception is an open task. The two mathematical questions above replace that announcement.""")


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


section('Boundaries of the physical claims')
school()
original('12--18',r'''A no-go theorem says that certain conclusions cannot hold together with specified hypotheses. To claim an exception one must state the hypotheses and exhibit the physical model. The abstract named no such example. Preserve the proposed loop as a mathematical object. A physical counterexample is \textbf{NOT COMPUTED}.''')
tested('4 31 46',r'''A multiplication table for elements, the group of transformations preserving that multiplication, and a group of transformations on particle states answer different questions. The two bracketings give a concrete way to distinguish the first from ordinary composition. The quaternion subgroup still acts by automorphisms.''')
graduate()
assume(r'''Use \(\mathrm{SL}(n,K)\) for determinant-one matrices over a field \(K\), and \(\mathrm{SU}(n)\) for the unitary subgroup over \(\mathbb C\). Write \(\mathrm{SO}(p,q)\) for determinant-one real isometries of a form with \(p\) positive and \(q\) negative squares. For the spinor action use the spin cover of the identity component. By scattering operator we mean the map from incoming to outgoing asymptotic states.''')
source('Coleman and Mandula, Physical Review 159 (1967)','1251',r"""Coleman and Mandula, page 1251, concern a connected group acting unitarily on scattering states. Test the Poincaré subgroup, particle species below each mass bound, analyticity of elastic amplitudes, nontrivial scattering and distributional generator kernels. Their product conclusion is local. \textbf{NOT COMPUTED} for this model.""")
source('Haag, Lopuszanski and Sohnius, Nuclear Physics B 88 (1975); Weinberg and Witten, Physics Letters B 96 (1980)','257--260 and 388',r"""For Haag, Lopuszanski and Sohnius, pages 257--260, specify graded charges and their brackets on states. For Weinberg and Witten, page 388, distinguish a covariant conserved current carrying charge from a covariant energy-momentum tensor. \textbf{NOT COMPUTED} for both applications.""")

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
figure('polarizations','23 41 50',r'''\textbf{Figure 5. Checks 23, 41 and 50.} Green marks the expanding axis and orange the contracting axis. The arrow shows the rotation of the expanding axis. This is a schematic of the matrices, with arbitrary amplitude.''',r'''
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
original('8--23',r"""The title and abstract present a tentative exception as an established result. The opening promises two questions but develops only the metric question explicitly. The new opening asks about a representation of the entire loop and the independent metric calculation. A theorem-level exception remains \textbf{NOT COMPUTED}. The proposal does not attribute these revisions to the original author.""")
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
source('Super-loop avoids No-Go Theorems in High-Energy Physics','1--6',r"""The six-page study guide uses the same printed norm symbol for a quadratic form and its polarization. Reserve \(Q\) for the former, \(x^{\mathsf T}y\) for the bilinear form, \(\mathbb O_{\mathbb C}\) for the ambient algebra and \(\mathcal L\) for the loop. Pages 4--6 list possible theorem comparisons. They supply questions, with no calculated exception imported.""")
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
'Circle generator and quaternion pairing','Reduced vacuum coefficient sign','Division on the finite example']
assert len(topics)==56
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
checks=body[:]

body=[]
section('The two corrections on resumption')
school()
source('Unreleased preliminary draft and independent terminology review on 24 December 2026 and user message authorizing resumption','Opening page, draft generator lines 137--138 and opening paragraph of the resumption message',r"""The first draft gave half the required angle in the introduction. It also described three octonions with an ambiguous expression that could refer to the multiplicative identity. The user authorized resumption after the review stopped the first draft. Both replacements are now part of the opening explanation.""")
tested('23 41 50',r"""The axes of the two tensor patterns differ by \textbf{45 degrees}. A diagonal of a square bisects its vertex angle. The rotation generator mixes the two patterns with twice the angle of the physical axes. The finite rotation verifies the actual axes independently of that explanation.""")
tested('4 43 49',r"""The three factors are \textbf{elements of norm one}. In the basis used here they are \(u_1,u_2,u_4\). Each has one coefficient equal to one and the rest zero. The identity is \(u_0\). Naming the norm condition removes the ambiguity.""")
graduate()
tested('1 5 32 42 43 56',r"""The finite example tests every table entry, every row and every column. The infinite construction requires a different argument. The entries of both translation-inverse products are quadratic polynomials. The diagonal coefficients and all pairwise mixed coefficients give equality for arbitrary complex inputs. Norm composition places every quotient back in the level set. Polarization also proves the Moufang law, which is extra structure beyond the definition of a loop.""")
tested('44 45 46 47 48',r"""The marked points test both real sections of the same complex quadric. The rank calculation concerns the derivative of the subgroup action on Hermitian matrices. The checked automorphism identity is polynomial in quaternion coordinates. Its residual for an unrestricted quaternion is divisible by the quadratic norm minus one. The argument uses no inference from a finite sample to the entire level set.""")
level('How to verify the review history')
source('Project review activity, resumed turn','Terminology reviewer creation and follow-up messages',r"""The independent terminology reviewer was created as /root/terminology. Match that name in the creation record, the separate findings and the follow-up reviews of the corrections, diagrams and provenance. Review of wording and review of the claims ledger have separate roles. Neither replaces an execution result.""")
source('Input inventory, exact versions by SHA-256','All pages, extraction and selected visual comparisons',r"""The input consisted of a six-page guide and ten research papers totaling 267 pages, together with the five pages of project rules and the original manuscript. The review used full-page text extraction, optical character recognition for scanned text and visual inspection of selected equations. This is not a character-by-character verification of every scan.""")
history=body[:]
body=[]
section('Reproducing the evidence')
school()
source('Local execution record at '+commit,'All six output blocks',r"""The calculation version is identified by the following Git commit. Each implementation reads the same integer instructions. This tests agreement in arithmetic and evaluation. Separate matrix and polynomial calculations check selected formulas by another route.""")
source('Git commit of the verification programs','Root tree',r"""\texttt{d59c1685d4d2024bd09bca3b9ac7e1a443835d5e}""")
source('Project execution procedure','Verification commands',r"""In the project directory on the specified Mac, run \texttt{make verify} outside the sandbox. It uses the local Python environment, builds and runs Rust through Cargo, builds C with CMake, and also runs C++, Python, Ruby and the local Wolfram kernel. Rule D3 names four languages and requires six. C++ and Ruby complete the six. This is exact algebra. No differential equation integrator is needed.""")
graduate()
source('Project execution procedure','Program compilation and argument contract',r"""Each implementation evaluates \texttt{verify(path)} with one file path. A record has three integers. Operation zero appends a literal. Operations one and two append the sum and product of two numbered entries. A negative operation compares two entries and assigns that comparison to the absolute value of the operation. The first stored entry is numbered one. Failure aborts verification. The six outputs are retained separately within the run record.""")
source('Project execution procedure','Individual Rust commands',r"""For an individual Rust run use the following commands from the project root, in order. The argument after the double hyphen is the generated instruction file. The verification script uses a temporary directory for the same steps.""")

for command in ['source my-venv/bin/activate','python checks/program.py /tmp/context-instructions','cd checks/rust','/Users/nsh/.cargo/bin/cargo build --offline','/Users/nsh/.cargo/bin/cargo run --offline -- /tmp/context-instructions','cd ../..']:
    body.append(('Run',r'\texttt{'+command+'}',citation('Project execution procedure','Shell command')))
source('Build and publication procedure','Registered editions',r'''Run \texttt{make build} to compare the complete sources and the calculation digests with the claims ledger before each typesetting pass. After an intentional reviewed edit, \texttt{python scripts/documents.py --write} regenerates the registered editions. Never use regeneration to bypass review.''')
source('Project publication procedure','Publisher entry points',r'''The command \texttt{make publish} publishes the named deliverables directly to main without force. Use \texttt{make watch} to repeat every 60 seconds. It uses a separate checkout and excludes unrelated local files and deletions.''')
source('Repository organization, main tree at 7f9f3e4e07504f7d03da28f30711e77e148bcfbe and current file inventory, plus the independent reviewer creation and repository review records','Repository root, registered paths and /root/terminology assignment and responses for the reorganization',r"""The repository guide records the transition from the earlier root directory. The current editions and guide belong in \texttt{docs/}, the evidence in \texttt{checks/evidence/}, the maintenance tools in \texttt{scripts/} and the previous stop record in \texttt{archive/}. Use \texttt{make check} to validate the layout, links and texts. The independent terminology reviewer for this transition is /root/terminology.""")
source('Owner request for a mandatory framework, assignment record for /root/terminology, original input digest in the ledger and revised rules','Original HARD-RULES.pdf, pages 1–5, SHA-256 3c6c89a6f5955fc54576ecf143c1c1723c74ee1fb790819ec0ac31cde1f66d0b and revised provisions A4, G1, G2, K1 through K8',r"""The owner made the framework mandatory for OpenAI and Anthropic agents. The source is \texttt{docs/guide/HARD-RULES.tex}. Section K supplies both root instruction files and their common printable edition. The original five-page rules remain identified by their input digest. The updated rules add the framework, reformat long commands and identify checks 13 and 14. The local Git check applies to checkouts where it is installed.""")
operations=body[:]


# Each edition contains the complete argument, illustrations and its own provenance.
# The master leads with the changes and symbol decisions for readers auditing them.
proposal=core+history+corrections+lord+checks+operations
master=history+corrections+core+lord+checks+operations
finish([proposal,master])
