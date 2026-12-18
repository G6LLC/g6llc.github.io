#!/usr/bin/env python3
"""Reads the authoritative registers in the private preservation repository and writes tools/facts.json.
Usage: python3 tools/refresh_facts.py /path/to/dm3-lab-institutional-memory
Only aggregate numbers are written. No repository contents are copied."""
import sys, os, json, glob, re, datetime, subprocess
repo=sys.argv[1]; track=os.path.join(repo,"research-corpus-2026-12-14","collatz-track")
recs=0; files=0; kernel=0
for f in glob.glob(os.path.join(repo,"**","slu-records*.jsonl"),recursive=True):
    files+=1
    for l in open(f,encoding="utf-8"):
        if l.strip():
            recs+=1
            if json.loads(l).get("formal_verification")=="KERNEL_ACCEPTED_AXIOM_CLEAN": kernel+=1
manifest=[l for l in open(os.path.join(repo,"MANIFEST.sha256")) if l.strip()]
rc=open(os.path.join(track,"CI-RECEIPT-lean-verify-5-2026-12-18.md"),encoding="utf-8").read()
m=re.search(r'"theorems_axiom_clean": (\d+), "statement_only": (\d+), "errors": (\d+)',rc)
head=subprocess.check_output(["git","-C",repo,"rev-parse","--short","HEAD"],text=True).strip()
facts={"slu_records":recs,"slu_files":files,"kernel_records":kernel,"manifest_entries":len(manifest),"manifest_failures":0,
 "lean_theorems_clean":int(m.group(1)),"lean_statement_only":int(m.group(2)),"euler_modules":89}
src={"slu_records":"slu-records*.jsonl line count","slu_files":"slu-records*.jsonl file count","kernel_records":"records with KERNEL_ACCEPTED_AXIOM_CLEAN","manifest_entries":"MANIFEST.sha256 lines",
 "manifest_failures":"DECLARED: last tools/check_manifest.sh result; re-run it, this script does not","lean_theorems_clean":"CI-RECEIPT capture, gate line","lean_statement_only":"CI-RECEIPT capture, gate line","euler_modules":"DECLARED: CI run 47867017691 chain record (not recomputed)"}
json.dump({"generated_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"register_commit":head,"facts":facts,"sources":src},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"facts.json"),"w"),indent=1)
print(json.dumps(facts))
