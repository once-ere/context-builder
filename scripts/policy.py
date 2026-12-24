"""Extract the complete rules and the two identical agent instructions.

HARD-RULES.tex is the only source for policy text. Preserve equations as
LaTeX and command listings literally. The ledger records every numbered rule.
"""
import re
from pathlib import Path

RULEBOOK = Path('docs/guide/HARD-RULES.tex')
COUNTS = {'A': 5, 'B': 6, 'C': 6, 'D': 5, 'E': 6, 'F': 4, 'G': 3, 'H': 1, 'J': 3, 'K': 8}
TITLE = 'K. Mandatory repository framework'


def to_markdown(text):
    """Convert the limited presentation markup in the numbered rules."""
    tick = chr(96)
    text = text.replace(r'\begin{GQListing}', tick*3+'bash').replace(r'\end{GQListing}', tick*3)
    text = text.replace(r'\[','\n$$').replace(r'\]','$$\n').replace(r'\par','')
    text = text.replace('-{}-', '--').replace(r'\_', '_').replace(r'\%', '%')
    text = re.sub(r'\\href\{([^}]+)\}\{([^}]+)\}', r'[\2](\1)', text)
    text = re.sub(r'\\(?:path|texttt)\{([^}]+)\}', lambda m:tick+m[1]+tick, text)
    return re.sub(r'\\url\{([^}]+)\}', r'<\1>', text)


def render_policy(preamble, commit):
    """Fail closed on a missing section, rule, or publication requirement."""
    body = RULEBOOK.read_text().split(r'\bigskip',1)[1].split(r'\textbf{END OF HARD RULES}',1)[0]
    body = re.sub(r'\\addcontentsline\{toc\}\{section\}\{[^}]+\}|\\clearpage', '', body)
    parts = re.split(r'\\section\*\{([^}]+)\}', body)
    sections = dict(zip(parts[1::2], parts[2::2]))
    if parts[0].strip() or [s[0] for s in sections] != list(COUNTS):
        raise SystemExit('Review the rules section order.')
    full, short, records = ['# HARD RULES'], ['# '+TITLE], []
    for heading, text in sections.items():
        full.append('## '+heading)
        codes = re.findall(r'^([A-Z][0-9]+)\.',text,re.M)
        if codes != [heading[0]+str(i) for i in range(1,COUNTS[heading[0]]+1)]:
            raise SystemExit('Missing or reordered provision in '+heading)
        paragraphs = re.split(r'(?=^[A-Z][0-9]+\.)', text.strip(), flags=re.M)
        if paragraphs[0].strip():
            raise SystemExit('Unnumbered rule in '+heading)
        for code, para in zip(codes, paragraphs[1:]):
            para = para.strip()
            full.append(to_markdown(para))
            if heading == TITLE:
                short.append(to_markdown(para))
            if code in ('G1','G2'):
                row = dict(status='computed',checks=[13 if code=='G1' else 14],commit=commit,
                           reference='Eric A. Lord, General relativity from gauge invariance (1971)',
                           source_page='434 and 436, equations 4-14 and 4-31' if code=='G1'
                           else '435, equations 4-19 and 4-20')
            elif code=='B4':
                row = dict(status='cited',reference='Owner instruction refining B4 on 24 December 2026',
                           source_page='Opening correction on conventional mathematical language and direction to resume after the stop recorded at 42c147b')
            else:
                row = dict(status='cited',reference='Owner instructions for the repository framework'
                           if heading==TITLE else 'Original HARD-RULES.pdf supplied by the owner',
                           source_page='Framework request, main tree bc13e79 and explicit authorization of workflow directory, rule changes and temporary validation tags' if heading==TITLE
                           else 'Pages 1–5, provision '+code)
            records.append(dict(rule=code,text=para,**row))
    instructions = '\n\n'.join(short)+'\n'
    for term in ('OpenAI','Anthropic','docs/guide/HARD-RULES.pdf','scripts/layout.py',
                 'make check','make build','make verify','make install-hooks','make publish'):
        if term not in instructions:
            raise SystemExit('Section K must address '+term)
    # Both identical Markdown files use the same printable edition of section K.
    tex = [preamble,r'\usepackage{xurl}',r'\newcommand{\edition}{Agent instructions}',
           r'\hypersetup{pdftitle={Mandatory repository framework}}',r'\begin{document}',r'\fancyfoot[L]{\sffamily\footnotesize Mandatory repository framework}',
           r'{\sffamily\bfseries\LARGE\color{ink}'+TITLE+r'\par}',sections[TITLE].strip(),r'\end{document}']
    outputs = {'docs/guide/HARD-RULES.md':'\n\n'.join(full+['**END OF HARD RULES**'])+'\n',
               'docs/guide/agent-instructions.tex':'\n'.join(tex)+'\n',
               'AGENTS.md':instructions, 'CLAUDE.md':instructions}
    return outputs, records
