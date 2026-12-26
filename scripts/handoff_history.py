"""Frozen handoff evidence. Reconstruct the public part from the named commit.

Run 'python scripts/handoff_history.py --audit' in a complete working clone.
The normal build needs only the stored snapshot, even in a shallow checkout.
Local source bytes, prompts, Git configuration and personal names are excluded.
"""
import collections
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

BASE = "d6ca8864418f4a1faab27072bf6e3907332f65ab"
STORE = Path("checks/evidence/handoff-history.json")


def git(*args, repo="."):
    return subprocess.check_output(["git", "-C", str(repo), *args]).decode().strip()


def timeline(rev, repo="."):
    """Record both sides of each path delta. A move is a deletion plus an addition."""
    rows = []
    for line in git("log", "--reverse", "--format=%H%x09%T%x09%P%x09%cI%x09%s",
                    rev, repo=repo).splitlines():
        sha, tree, parent, stamp, title = line.split("\t", 4)
        changes = []
        for raw in git("diff-tree", "--no-commit-id", "-r", "--raw", "--no-abbrev",
                       "--root", "--no-renames", sha, repo=repo).splitlines():
            meta, path = raw.split("\t", 1)
            oldmode, mode, old, new, op = meta[1:].split()
            changes.append(dict(op=op, path=path, old=old, new=new,
                                oldmode=oldmode, mode=mode))
        rows.append(dict(sha=sha, tree=tree, parent=parent, stamp=stamp, title=title,
                         changes=changes))
    return rows


def public():
    """Derive work units from the page headings and exact baseline claim records."""
    def read(path):
        return git("show", BASE + ":" + path)

    def headings(name):
        values = re.findall(r"^## (\d+)  (.*)$", read("docs/"+name+".md"), re.M)
        assert [int(i) for i, _ in values] == list(range(1, len(values)+1))
        return dict((int(k), v) for k, v in values)

    main = timeline(BASE)
    assert len(main) == 50 and all(b["parent"] == a["sha"] for a,b in zip(main,main[1:]))
    claims = json.loads(read("checks/evidence/claims.json"))
    master = claims["documents"]["MASTER-provenance"]
    titles, proposal = headings("MASTER-provenance"), headings("context-proposed")
    lookup = collections.defaultdict(list)
    for page, title in proposal.items():
        lookup[title].append(page)
    topics, checks, pics = [], {}, []
    for page, title in titles.items():
        records = [r for r in master if r["page"] == page]
        ids = sorted({i for r in records for i in r.get("checks",[])})
        figures = [r["figure"] for r in records if "figure" in r]
        pics.extend(figures)
        topics.append(dict(page=page, title=title, same_title=lookup[title], checks=ids,
                           figures=figures, rows=len(records)))
        for r in records:
            match = re.fullmatch(r"(\d+) / (.+) / ([\d,]+)", r["text"])
            if not match or r.get("checks") != [int(match[1])]:
                continue
            i, label, n = match.groups()
            assert i not in checks and claims["results"][i] == int(n.replace(",",""))
            checks[i] = dict(label=label, count=claims["results"][i], page=page,
                             object=r["commit"])
    assert len(set(pics)) == len(pics) == 136
    assert set(checks) == set(claims["results"]) == set(map(str, range(1,667)))
    assert set(proposal.values()) <= set(titles.values())
    # Exact per-row index, including cited and assumed records. The row number
    # is one-based within the named baseline document, not an invented check.
    index = {}
    for name, records in claims["documents"].items():
        index[name] = [[r.get("page"), r["status"], r.get("checks",[]),
                        hashlib.sha256(r["text"].encode()).hexdigest()] for r in records]
    return dict(base=BASE, commits=main, inputs=claims["inputs"], topics=topics,
                checks=checks, records=index, tree=git("ls-tree","-r",BASE).splitlines())


def capture(tmp):
    """Supply an isolated mirror of the historical bundles and a GitHub run export.

    The required capture export has id, head_sha, run_started_at, conclusion and run_attempt
    from the paginated GitHub hard-rules.yml runs endpoint, separated by tabs.
    Collect local metadata once. Ordinary builds never probe the user's machine.
    """
    data = public()
    old = timeline("--all", tmp / "old.git")
    published = {v["sha"] for v in data["commits"]}
    data["candidates"] = [r for r in old if r["sha"] not in published]
    data["runs"] = [s.split("\t") for s in (tmp/"actions.tsv").read_text().splitlines()]
    data["local_checks"] = sorted(git("log","--all","--format=%H %s",repo=r)
                                  for r in Path(".local").glob("*-evidence.git"))
    return data


if __name__ == "__main__":
    if sys.argv[1:] == ["--audit"]:
        saved = json.loads(STORE.read_text())
        for key, value in public().items():
            if saved[key] != value:
                raise SystemExit("Historical mismatch in " + key)
        print("Baseline verified against Git. Local snapshots and remote runs are separate observations.")
    elif len(sys.argv) == 3 and sys.argv[1] == "--capture" and not STORE.exists():
        STORE.write_text(json.dumps(capture(Path(sys.argv[2])),ensure_ascii=False,
                                    separators=(",",":")).replace("],[", "],\n[")+"\n")
    else:
        raise SystemExit("Use --audit in a full clone. Capture is one-time only.")
