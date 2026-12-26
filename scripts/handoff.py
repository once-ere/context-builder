"""Build the research brief, owner procedure and historical action catalogue.

The baseline stays fixed when later research is appended. Only the entry point
scripts/documents.py writes these editions. All displays come from these same
records, and each table row has a corresponding locator in the shared ledger.
"""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import json
import re
from handoff_history import BASE, STORE
from handoff_text import brief, instructions, actions

REV = "617dec40a8015bd31b9e5f0768098ac239e07554e14bcf26085ce0c7c1c03b9e"
NAMES = ("claude-handoff","claude-instructions","project-actions")
TICK = chr(96)


def escaped(text):
    codes = {"\\":r"\textbackslash{}", "{" :r"\{", "}":r"\}", "&":r"\&",
             "#":r"\#", "_":r"\_", "%":r"\%", "$":r"\$", "^":r"\textasciicircum{}",
             "~":r"\textasciitilde{}"}
    return "".join(codes.get(c,c) for c in text).replace("--","-{}-")


def inline(text):
    # Inline math, fixed-width paths and ordinary text are kept distinct.
    parts = re.split(r"(\$[^$]+\$|"+TICK+r"[^"+TICK+r"]+"+TICK+r")",text)
    out=[]
    for item in parts:
        if item.startswith("$"):
            out.append(r"\("+item[1:-1]+r"\)")
        elif item.startswith(TICK):
            out.append(r"{\small\texttt{"+escaped(item[1:-1]).replace("/",r"/\allowbreak{}")+"}}")
        else:
            out.append(escaped(item))
    return "".join(out)


def spans(values):
    """Compact *exactly* consecutive integers. Never fill gaps in a check list."""
    intervals=[]
    for x in sorted(set(values)):
        if not intervals or x!=intervals[-1][1]+1:
            intervals.append([x,x])
        else:
            intervals[-1][1]=x
    return ", ".join(str(a) if a==b else f"{a}-{b}" for a,b in intervals) or "-"


class Volume:
    def __init__(self,name,title,preamble):
        self.name=name
        self.page=0
        self.title=title
        self.rows=[]
        self.md=["# "+title,""]
        self.tex=[preamble,r"\newcommand{\edition}{"+escaped(title)+"}",
                  r"\hypersetup{pdftitle={"+escaped(title)+r"},pdfauthor={Context Builder}}",
                  r"\fancyfoot[L]{\sffamily\footnotesize\color{slate}Research transfer\quad / \quad 26 December 2026}",
                  r"\begin{document}\raggedbottom\raggedright\setlength{\parskip}{6pt}",
                  r"\setlength{\tabcolsep}{3pt}"]

    def record(self,s,where):
        self.rows.append(dict(status="cited",reference="Context Builder transfer, "+BASE,
                              source_page=where,section=self.section,page=self.page,text=s))

    def start(self,title,tag,where):
        self.page+=1
        self.section=title
        self.ref=where
        i=str(self.page).zfill(2)
        if self.page>1:
            self.tex.append(r"\clearpage")
        self.tex+=[r"\topic{"+i+"}{"+escaped(title)+"}",
                   r"{\sffamily\bfseries\small\color{rust}"+escaped(tag)+r"\par}"]
        self.md+=["## "+i+"  "+title,"","**"+tag+"**",""]
        self.record(title+" / "+tag,where)

    def para(self,s,where=None):
        self.record(s,where or self.ref)
        self.md.extend([s,""])
        self.tex.append(inline(s)+r"\par")

    def sub(self,s):
        self.record(s,self.ref)
        self.md.extend(["### "+s,""])
        self.tex.append(r"\level{"+escaped(s)+"}")

    def code(self,s):
        self.record(s,self.ref)
        self.md.extend([TICK*3+"text",s,TICK*3,""])
        self.tex.extend([r"\begingroup\color{ink}\fontsize{9}{11}\selectfont\begin{verbatim}",s,
                         r"\end{verbatim}\endgroup"])

    def link(self,label,url):
        self.record(label+" "+url,url)
        self.md.extend(["["+label+"]("+url+")",""])
        self.tex.append(r"\href{"+url+r"}{\sffamily\color{sea}"+escaped(label)+r"}\par")

    def table(self,headers,widths,items,size=9.5):
        self.md.extend(["| "+" | ".join(headers)+" |","|"+"---|"*len(headers)])
        self.tex.append(r"{\sffamily\fontsize{"+str(size)+"}{"+str(size+2.1)+r"}\selectfont"
                        r"\renewcommand{\arraystretch}{1.15}\begin{tabular}{@{}"+
                        "".join(r">{\raggedright\arraybackslash}p{"+str(w)+r"\linewidth}" for w in widths)
                        +r"@{}}\toprule")
        self.tex.append(" & ".join(r"\textbf{\color{sea}"+escaped(s)+"}" for s in headers)+r"\\\midrule")
        self.record(" / ".join(headers),self.ref)
        for fields,loc in items:
            vals=list(map(str,fields))
            assert len(vals)==len(headers)
            self.record(" / ".join(vals),loc)
            self.md.append("| "+" | ".join(vals)+" |")
            self.tex.append(" & ".join(inline(s) for s in vals)+r"\\")
        self.tex.append(r"\bottomrule\end{tabular}\par}")
        self.md.append("")

    def finish(self,ledger,outputs):
        self.tex.append(r"\end{document}")
        base="docs/guide/"+self.name
        outputs[base+".md"]="\n".join(self.md).rstrip()+"\n"
        outputs[base+".tex"]="\n".join(self.tex)+"\n"
        ledger["documents"][self.name]=self.rows


def chunks(rows,number):
    for i in range(0,len(rows),number):
        yield rows[i:i+number]


def catalogue(v,data):
    """Present the durable action history in several complementary indexes."""
    main,other=data["commits"],data["candidates"]
    names={r["sha"]:k+str(i).zfill(2) for k,seq in (("H",main),("B",other))
           for i,r in enumerate(seq,1)}
    run_map={r[1]:r[0] for r in data["runs"]}
    for history,heading in [(main,"Published history"),(other,"Earlier gravity snapshots")]:
        for part in chunks(history,8):
            first,last=(names[r["sha"]] for r in (part[0],part[-1]))
            v.start(heading+"  "+first+" to "+last,"HISTORY   /   COMMIT RECORDS",
                    "Git log, "+first+" through "+last)
            v.para("H numbers follow the ancestry of main. B numbers identify separate local bundles with common parent H29. Titles are historical descriptions. A run number identifies GitHub validation. A dash means no matching run in the export.", "handoff-history.json, commits H01-H50, candidates B01-B10 parent IDs and runs from hard-rules.yml")
            for r in part:
                i=names[r["sha"]]
                stamp=r["stamp"].replace("T"," ")
                v.para(f'{i}   {stamp}   /   {len(r["changes"])} paths   /   Run {run_map.get(r["sha"],"-")}',r["sha"])
                v.para(r["title"]+"  "+TICK+r["sha"]+TICK,r["sha"])
    for part in chunks(sorted(data["runs"],key=lambda r:r[2]),22):
        first,last=part[0][0],part[-1][0]
        v.start("Validation runs  "+first,"GITHUB   /   HARD RULES","Actions "+first+" to "+last)
        v.para("The workflow tests a proposed Git object. A successful test by itself does not establish publication. Outside means the tested object is outside the fifty-commit main history. All times below are UTC.")
        v.table(["Run","Start in UTC","Commit","History","Result"],[.17,.25,.19,.14,.15],
                [([i,stamp.replace("T"," ")[:-1],sha[:12],names.get(sha,"Outside"),state],
                 "https://github.com/once-ere/context-builder/actions/runs/"+i)
                 for i,sha,stamp,state,attempt in part])
    for part in chunks(data["topics"],24):
        first,last=part[0]["page"],part[-1]["page"]
        v.start(f"Work by topic   M{first} to M{last}","RESEARCH   /   ACTION INDEX",
                f"Master headings and ledger pages {first}-{last}")
        v.para("Each row records a section developed, checked or documented. The words are its original heading, including questions. M gives the master page. P gives proposal pages with the same title. An equal title alone does not guarantee equal content.")
        v.table(["M","P","Work recorded","IDs","Art"],[.065,.105,.58,.075,.075],
                [([r["page"],spans(r["same_title"]),r["title"],len(r["checks"]),len(r["figures"])],
                  "Master p. "+str(r["page"])) for r in part],9.3)
        v.para("IDs counts distinct check numbers cited on the page. Art counts drawings. Zero records an empty list in that field. The evidence file retains the lists and a digest of each underlying entry’s text.")
    check_items=sorted(data["checks"].items(),key=lambda p:int(p[0]))
    for part in chunks(check_items,25):
        lo,hi=part[0][0],part[-1][0]
        v.start("Calculations   "+lo+" to "+hi,"EVIDENCE   /   SIX IMPLEMENTATIONS",
                "Baseline check tables and recorded counts "+lo+" to "+hi)
        rows=[]
        for check,item in part:
            label=item["label"].replace(r"\(C^3\)","C³")
            rows.append(([check,label,format(item["count"],","),item["page"],item["object"][:9]],
                         "Master p. "+str(item["page"])+", check "+check))
        v.para("Each row records a calculation executed by all six programs. The count is the number of integer equalities per program. M identifies the evidence table page. Object abbreviates the calculation identifier recorded there.")
        v.table(["ID","Test performed","Count","M","Object"],[.06,.54,.12,.06,.15],rows,9.3)
        v.para("These are test names. Their scope is the algebra checked. The owner’s hypotheses, analytic proofs and open cases remain separate.")
    # Invert changes by path. The addition, modification and deletion columns
    # are a lossless representation of the action type at each revision.
    paths=defaultdict(lambda:defaultdict(list))
    for r in main+other:
        ident=names[r["sha"]]
        for d in r["changes"]:
            paths[d["path"]][ident[0]+d["op"]].append(int(ident[1:]))
    for part in chunks(sorted(paths),19):
        v.start("Files   "+str(sorted(paths).index(part[0])+1)+" to "+str(sorted(paths).index(part[-1])+1),
                "OPERATIONS   /   PATH HISTORY","Git path deltas H01-H50 and B01-B10")
        v.para("Each number identifies a revision in the history register. Main shows H numbers. Bundles shows B numbers compared with H29. A means added, M modified and D deleted. Moves preserve both paths as separate actions.")
        rows=[]
        for path in part:
            def changes(series):
                return "  ".join(op+" "+spans(paths[path][series+op]) for op in "AMD"
                                 if paths[path][series+op]) or "-"
            rows.append(([path,changes("H"),changes("B")],path))
        v.table(["Path","Main","Bundles"],[.52,.23,.205],rows,8.8)
    art=[(r["page"],s) for r in data["topics"] for s in r["figures"]]
    for start in range(0,len(art),44):
        v.start("Illustrations   "+str(start+1)+" to "+str(min(start+44,len(art))),
                "FIGURES   /   SOURCE AND RENDERING","Master drawing records")
        v.para("Each identifier links a drawing authored in the research generator to a rendered PNG file. M gives the master page. The inventory resolves the directory. Both columns are read downwards.")
        rows=[]
        for j,(p,label) in enumerate(art[start:start+22]):
            p2,l2=art[start+j+22] if start+j+22<len(art) else ("","")
            rows.append(([p,label,p2,l2],f"Master pp. {p} {p2}".strip()))
        v.table(["M","Drawing","M","Drawing"],[.07,.38,.07,.38],rows)
    v.start("Calculation repositories","LOCAL EVIDENCE   /   PRESERVED SEPARATELY",
            "Sixteen local main references in the historical evidence export")
    v.para("These local repositories contain calculation inputs and results. Several cover the same range. Each object is retained separately. Their identifiers are distinct from the main publication timeline.")
    v.table(["Object","Checks"],[.66,.23],
            [([r.split()[0],r.split()[-1]],r) for r in data["local_checks"]])
    v.para("The owner package stores one bundle per object, named by its first twelve characters. The baseline also records later calculation identifiers computed from exact path contents. Those identifiers need not exist as checkout commits.", "scripts/handoff_package.py prepare, handoff-history.json local_checks and checks, scripts/documents.py calculation identifiers")
    v.start("Input fingerprint register","INPUTS   /   LOCAL ONLY","Baseline input ledger")
    v.para("Each original file was compared with its recorded SHA-256 digest. These fingerprints identify the versions used for comparison. The original rulebook remains historical. The active rules are those under docs/guide.")
    for name,r in data["inputs"].items():
        v.para(name+"   /   "+(str(r["pages"])+" pages" if "pages" in r else str(r["lines"])+" lines")
               +"  "+TICK+r["sha256"]+TICK,name)


def render(ledger,outputs,preamble):
    if sha256(STORE.read_bytes()).hexdigest()!=REV:
        raise SystemExit("Handoff history digest mismatch")
    data=json.loads(STORE.read_text())
    if data["base"]!=BASE:
        raise SystemExit("Wrong research baseline")
    ledger["handoff"]={"base":BASE,"history_sha256":REV,
                       "source_sha256":{str(p):sha256(p.read_bytes()).hexdigest()
                           for p in sorted(Path("scripts").glob("handoff*.py"))}}
    for key,title,writer in zip(NAMES,("Claude Fable research brief","Owner transfer instructions",
                                        "Project action provenance"),(brief,instructions,actions)):
        volume=Volume(key,title,preamble)
        writer(volume)
        if key==NAMES[2]:
            catalogue(volume,data)
        volume.finish(ledger,outputs)
