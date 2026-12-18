#!/usr/bin/env python3
"""Freshness and provenance check. Never edits pages and never promotes a verification status.
  python3 tools/check_freshness.py                 page vs facts.json (counts and cited revisions)
  python3 tools/check_freshness.py REGISTER_REPO   additionally re-measures the registers at the CITED commit and at HEAD
Checks: (1) every data-fact on a page equals facts.json; (2) every page citing a register commit (data-rev=register) cites
facts.json's commit; (3) cited CI run equals the receipt's run; (4) with REGISTER_REPO: facts.json equals a fresh measurement
AT the cited commit (a count must belong to the revision it cites), and the cited commit is reported against register HEAD."""
import os, re, json, glob, sys
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.join(here,"..")
sys.path.insert(0,here)
F=json.load(open(os.path.join(here,"facts.json"))); facts=F["facts"]; bad=0; seen=0
def flag(*a):
    global bad; print(*a); bad+=1
for f in sorted(glob.glob(os.path.join(root,"*.html"))):
    n=os.path.basename(f); t=open(f,encoding="utf-8").read()
    for k,v in re.findall(r'data-fact="([^"]+)">([^<]*)<',t):
        seen+=1
        if k not in facts: flag("UNKNOWN FACT",n,k)
        elif str(facts[k])!=v.strip(): flag("STALE",n,k,"page:",v,"register:",facts[k])
    for v in re.findall(r'data-rev="register">([^<]*)<',t):
        seen+=1
        if v!=F["register_commit"]: flag("REVISION MISMATCH",n,"page cites register",v,"facts.json measured at",F["register_commit"])
    for v in re.findall(r'data-rev="ci_run">([^<]*)<',t):
        seen+=1
        if v!=str(facts["ci_run"]): flag("CI RUN MISMATCH",n,"page",v,"receipt",facts["ci_run"])
if len(sys.argv)>1:
    import register_facts as R
    repo=sys.argv[1]; live=R.facts_at(repo,F["register_commit"])
    for k,v in live.items():
        if str(facts.get(k))!=str(v): flag("MEASUREMENT AT CITED COMMIT DIFFERS",k,"facts.json",facts.get(k),"measured at",F["register_commit"],":",v)
    h=R.head(repo)
    print("register HEAD:",h,"| cited commit:",F["register_commit"],"|","CURRENT" if h==F["register_commit"] else "NEWER REGISTER COMMITS EXIST (page cites an older revision; re-measure and review)")
print("checked:",seen,"problems:",bad)
sys.exit(1 if bad else 0)
