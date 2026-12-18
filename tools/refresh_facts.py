#!/usr/bin/env python3
"""Usage: python3 tools/refresh_facts.py /path/to/dm3-lab-institutional-memory [commit]
Measures aggregate facts AT the given register commit (default HEAD) and writes tools/facts.json with that commit recorded.
manifest_failures and euler_modules are DECLARED values (not recomputed here): re-run tools/check_manifest.sh in the register and compare the CI run record."""
import sys, os, json, datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import register_facts as R
repo=sys.argv[1]; commit=R.full(repo,sys.argv[2]) if len(sys.argv)>2 else R.head(repo)
f=R.facts_at(repo,commit); f["manifest_failures"]=0; f["euler_modules"]=89
json.dump({"generated_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"register_commit":commit,"facts":f,
 "declared":["manifest_failures","euler_modules"]},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"facts.json"),"w"),indent=1)
print(commit,json.dumps(f))
