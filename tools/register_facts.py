"""Computes aggregate facts from the private preservation repository AT A GIVEN COMMIT (read through git, no working-tree reads),
so a count is always tied to the exact revision it was measured at."""
import subprocess, json, re
def _git(repo,*a): return subprocess.check_output(["git","-C",repo]+list(a),text=True,encoding="utf-8")
def head(repo): return _git(repo,"rev-parse","--short","HEAD").strip()
def full(repo,c): return _git(repo,"rev-parse","--short",c).strip()
def facts_at(repo,commit):
    files=[f for f in _git(repo,"ls-tree","-r","--name-only",commit).splitlines()]
    slu=[f for f in files if re.search(r'(^|/)slu-records[^/]*\.jsonl$',f)]
    recs=kernel=0
    for f in slu:
        for l in _git(repo,"show",commit+":"+f).splitlines():
            if l.strip():
                recs+=1
                if json.loads(l).get("formal_verification")=="KERNEL_ACCEPTED_AXIOM_CLEAN": kernel+=1
    manifest=[l for l in _git(repo,"show",commit+":MANIFEST.sha256").splitlines() if l.strip()]
    rcf=[f for f in files if f.endswith("CI-RECEIPT-lean-verify-5-2026-12-18.md")][0]
    rc=_git(repo,"show",commit+":"+rcf)
    m=re.search(r'"theorems_axiom_clean": (\d+), "statement_only": (\d+), "errors": (\d+)',rc)
    run=re.search(r'Run: (\d+)',rc).group(1); cm=re.search(r'Commit: (\w{7})',rc).group(1)
    return {"slu_records":recs,"slu_files":len(slu),"kernel_records":kernel,"manifest_entries":len(manifest),
            "lean_theorems_clean":int(m.group(1)),"lean_statement_only":int(m.group(2)),"ci_run":run,"ci_commit":cm}
