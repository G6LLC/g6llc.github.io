#!/usr/bin/env python3
"""Compares counts published on the site (elements with data-fact) against tools/facts.json.
Reports discrepancies and exits 1 if any. It NEVER edits pages and never promotes a verification status:
a human updates the page text and the status labels after reading the discrepancy."""
import os, re, json, glob, sys
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
F=json.load(open(os.path.join(root,"tools","facts.json")))
bad=0; seen=0
for f in sorted(glob.glob(os.path.join(root,"*.html"))):
    t=open(f,encoding="utf-8").read()
    for k,v in re.findall(r'data-fact="([^"]+)">([^<]*)<',t):
        seen+=1
        if k not in F["facts"]: print("UNKNOWN FACT",os.path.basename(f),k); bad+=1; continue
        if str(F["facts"][k])!=v.strip(): print("STALE",os.path.basename(f),k,"page:",v,"register:",F["facts"][k]); bad+=1
print("register commit",F["register_commit"],"generated",F["generated_utc"][:19])
print("facts checked:",seen,"discrepancies:",bad)
sys.exit(1 if bad else 0)
