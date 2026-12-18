#!/usr/bin/env python3
"""Offline check: every internal href and every #anchor resolves. Lists external links for manual or networked checking."""
import os,re,glob,sys
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
pages={os.path.basename(f):open(f,encoding="utf-8").read() for f in glob.glob(os.path.join(root,"*.html"))}
bad=0; ext=set()
for n,t in pages.items():
    for h in re.findall(r'href="([^"]+)"',t):
        if h.startswith(("http","mailto:","data:")):
            if h.startswith("http") and "fonts." not in h: ext.add(h)
            continue
        pg,_,a=h.partition("#"); pg=pg or n
        if pg not in pages and not os.path.exists(os.path.join(root,pg)): print("MISSING",n,"->",h); bad+=1; continue
        if a and pg in pages and not re.search(r'id="%s"'%re.escape(a),pages[pg]): print("NO ANCHOR",n,"->",h); bad+=1
    for s in re.findall(r'(?:src|href)="(assets/[^"]+)"',t):
        if not os.path.exists(os.path.join(root,s)): print("MISSING ASSET",n,s); bad+=1
print("internal link problems:",bad)
print("external links to verify with network access:"); [print(" ",e) for e in sorted(ext)]
sys.exit(1 if bad else 0)
