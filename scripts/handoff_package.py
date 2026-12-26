"""Prepare a local archive for the owner. This command never pushes or uploads.

With no arguments verify the source set. With --pack build a new private ZIP
from a clean tracked tree on main. Restore instructions are in the owner guide.
Run only on the configured Mac. The public repository has no private payload.
"""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

from handoff_history import BASE, STORE, git

ROOT = Path.cwd()
LOCAL = ROOT / ".local"
TARGET = LOCAL / "claude-fable-handoff.zip"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def original_set(data):
    """Permit only baseline inputs and a narrow list of supplementary research files."""
    selected = {}
    for key, entry in data["inputs"].items():
        path = ROOT / key
        if path.resolve() != path or not path.is_file() or digest(path) != entry["sha256"]:
            raise SystemExit("Missing or altered input: "+key)
        selected["private/"+key] = path
    for path in sorted((ROOT/"NASH").iterdir())+[ROOT/"infoNotes.bib"]:
        if path.suffix not in {".nb", ".tex", ".bib"}:
            continue
        if not path.is_file() or path.resolve() != path:
            raise SystemExit("Check supplementary source: "+path.name)
        selected["private/"+str(path.relative_to(ROOT))] = path
    supplement = sorted((name[8:],digest(path)) for name,path in selected.items()
                        if name[8:] not in data["inputs"])
    if hashlib.sha256(json.dumps(supplement).encode()).hexdigest() != "d8a35eee83d58c6b620ca35a7d132841008c26c7a1998ac308ac3853c8420ca6":
        raise SystemExit("Supplemental source set has changed. Review it before exporting.")
    return selected


def prepare(data, stage):
    """Retain the actual main history plus separate historical calculation objects."""
    if (git("branch","--show-current") != "main" or git("status","--porcelain","-uno")
            or git("rev-parse","HEAD") != git("rev-parse","origin/main")):
        raise SystemExit("Need clean, synchronized tracked files on main")
    subprocess.run(["git","merge-base","--is-ancestor",BASE,"HEAD"],check=True)
    subprocess.run(["make","check"],check=True)
    selected = original_set(data)
    tip = git("rev-parse","HEAD")
    (stage/"REVISION").write_text(tip+"\n")
    (stage/"TREE").write_text(git("rev-parse","HEAD^{tree}")+"\n")
    subprocess.run(["git","bundle","create",stage/"main.bundle","refs/heads/main"],check=True)
    (stage/"guide").mkdir()
    for name in ("claude-handoff","claude-instructions","project-actions"):
        for ext in ("md","tex","pdf"):
            path = Path("docs/guide")/(name+"."+ext)
            shutil.copyfile(path,stage/"guide"/path.name)
    # Copy only the ten identified Git histories. Verify the exact main tips.
    for item in data["candidates"]:
        path = LOCAL/("context-builder-main-"+item["sha"][:12]+".bundle")
        if path.resolve()!=path or git("bundle","list-heads",str(path)) != item["sha"]+" refs/heads/main":
            raise SystemExit("Wrong historical bundle: "+str(path))
        subprocess.run(["git","bundle","verify",path],check=True,stdout=subprocess.DEVNULL)
        selected["earlier/"+path.name] = path
    evidence = stage/"evidence"
    evidence.mkdir()
    actual = []
    for path in sorted(LOCAL.glob("*-evidence.git")):
        if path.resolve()!=path:
            raise SystemExit("Unexpected symbolic evidence repository")
        record = git("log","--all","--format=%H %s",repo=path)
        if record not in data["local_checks"]:
            raise SystemExit("Unrecognized evidence repository")
        actual.append(record)
        subprocess.run(["git","-C",path,"bundle","create",
                        evidence/(record[:12]+".bundle"),"refs/heads/main"],check=True)
    if sorted(actual)!=data["local_checks"]:
        raise SystemExit("Incomplete historical evidence")
    for path in sorted(stage.rglob("*")):
        if path.is_file():
            selected[str(path.relative_to(stage))]=path
    manifest = "".join(digest(path)+"  "+key+"\n" for key,path in sorted(selected.items()))
    with zipfile.ZipFile(stage/"owner.zip","x",compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
        for key,path in sorted(selected.items()):
            z.write(path,key)
        z.writestr("SHA256SUMS",manifest)
    # Reopen every member. Refuse a raced change or a corrupt archive.
    with zipfile.ZipFile(stage/"owner.zip") as z:
        if set(z.namelist())!=set(selected)|{"SHA256SUMS"} or z.read("SHA256SUMS").decode()!=manifest:
            raise SystemExit("Archive index mismatch")
        for line in manifest.splitlines():
            expected,key=line.split("  ",1)
            if hashlib.sha256(z.read(key)).hexdigest()!=expected:
                raise SystemExit("Archive mismatch: "+key)
    if git("rev-parse","HEAD")!=tip:
        raise SystemExit("main moved while packaging")
    # An exclusive hard link on the same volume avoids overwriting an old export.
    os.link(stage/"owner.zip",TARGET)
    print("Private archive",TARGET,"main",tip,"members",len(selected)+1)


if __name__ == "__main__":
    os.umask(0o077)
    if LOCAL.resolve()!=LOCAL or not LOCAL.is_dir():
        raise SystemExit("Use the configured owner checkout")
    data=json.loads(STORE.read_text())
    if sys.argv[1:] == ["--pack"]:
        if TARGET.exists():
            raise SystemExit("Keep or move the existing archive before preparing another")
        with tempfile.TemporaryDirectory(dir=LOCAL) as temp:
            prepare(data,Path(temp))
    elif len(sys.argv)==1:
        print("Verified input hashes:",len(data["inputs"]),"total selected:",len(original_set(data)))
    else:
        raise SystemExit("Use no argument to inspect or --pack to create")
