import json, re, collections, statistics as st, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(ROOT)); sys.path.insert(0,str(ROOT/"gst/src"))
from train.run_probe_domain_signature import FRAMEWORKS
from gst.smallcluster import t_interval, sign_flip_p
R69=[json.loads(l) for l in open(ROOT/"bench/runs/cell69_runs.jsonl")]
R70=[json.loads(l) for l in open(ROOT/"bench/runs/cell70_runs.jsonl")]
def wb(term): return re.compile(r"(?<![A-Za-z])"+re.escape(term.lower())+(r"" if term.lower() in ("indemnif","amortiz") else r"(?![a-z])"))
WB={f:{t:wb(t) for t in v} for f,v in FRAMEWORKS.items()}
sub=collections.Counter(); wbc=collections.Counter(); ex=collections.defaultdict(collections.Counter)
texts=[]
for r in R69:
    if r.get("contributions"):
        for role,t in r["contributions"].items(): texts.append((r["unit"],role,t))
for r in R70:
    for role,t in zip(r["order"],r["proposals"]): texts.append((r["unit"],role,t))
for u,role,t in texts:
    lo=t.lower()
    for f,v in FRAMEWORKS.items():
        for term in v:
            if term.lower() in lo:
                sub[(f,term)]+=1
                if WB[f][term].search(lo): wbc[(f,term)]+=1
                else:
                    for m in re.finditer(r"[a-z\-]*"+re.escape(term.lower())+r"[a-z\-]*",lo): ex[term][m.group(0)]+=1
print("texts:",len(texts))
print("term  substring-hits  word-boundary-hits")
for k in sorted(sub,key=lambda k:-sub[k]):
    if sub[k]!=wbc[k]: print(f"  {k[0]:<10} {k[1]:<14} {sub[k]:>5} {wbc[k]:>5}  e.g. {ex[k[1]].most_common(4)}")
# re-run harness density comparison with word-boundary matching, own-field seat densities
FIELD={"law":"legal","health":"healthcare","business":"finance"}
def terms(text,field,boundary):
    lo=(text or "").lower()
    return {t for t in FRAMEWORKS[field] if (WB[field][t].search(lo) if boundary else t.lower() in lo)}
for boundary in (False,True):
    print("\nboundary" if boundary else "\nsubstring (as in paper)")
    for role in ("healthcare","legal","finance"):
        by=collections.defaultdict(lambda: collections.defaultdict(list))
        for r in R69:
            if not r.get("contributions"): continue
            t=r["contributions"][role]
            by[r["item"]][r["unit"]].append(len(terms(t,role,boundary))/max(len(t)/1000,1e-9))
        d=[st.mean(v["chain_ind"])-st.mean(v["chain_gpt"]) for v in by.values() if v.get("chain_ind") and v.get("chain_gpt")]
        a=st.mean(st.mean(v["chain_ind"]) for v in by.values() if v.get("chain_ind")); b=st.mean(st.mean(v["chain_gpt"]) for v in by.values() if v.get("chain_gpt"))
        m,lo,hi=t_interval(d); print(f"  harness {role:<10} ind {a:.3f} gpt {b:.3f} diff {m:+.3f} [{lo:+.3f},{hi:+.3f}]")
    # pipeline
    for role in ("healthcare","legal","finance"):
        by=collections.defaultdict(lambda: collections.defaultdict(list))
        for r in R70:
            for ro,t in zip(r["order"],r["proposals"]):
                if ro==role: by[r["item"]][r["unit"]].append(len(terms(t,role,boundary))/max(len(t)/1000,1e-9))
        d=[st.mean(v["pipe_ind"])-st.mean(v["pipe_gpt"]) for v in by.values() if v.get("pipe_ind") and v.get("pipe_gpt")]
        a=st.mean(st.mean(v["pipe_ind"]) for v in by.values()); b=st.mean(st.mean(v["pipe_gpt"]) for v in by.values())
        m,lo,hi=t_interval(d); print(f"  pipeline {role:<10} ind {a:.3f} gpt {b:.3f} diff {m:+.3f} [{lo:+.3f},{hi:+.3f}]")
# how many harness seat texts contain any own-field term at all
for u in ("chain_ind","chain_gpt"):
    n=k=0
    for r in R69:
        if r["unit"]==u and r.get("contributions"):
            for role,t in r["contributions"].items():
                n+=1; k+=bool(terms(t,role,True))
    print(u,"seat texts with >=1 own-field term (word boundary):",k,"/",n)
# sub-question echo: new terms in seats that are also in the plan sub-questions
for u in ("chain_ind","chain_gpt"):
    tot=inplan=0
    for r in R69:
        if r["unit"]!=u or not r.get("contributions"): continue
        allf=lambda s: {t for f in FRAMEWORKS for t in FRAMEWORKS[f] if WB[f][t].search((s or '').lower())}
        q=r["output"] and ""
        seat=allf(" ".join(r["contributions"].values()))
        plan=allf(" ".join((r.get("plan") or {}).values())+" "+" ".join(r.get("quantities") or []))
        tot+=len(seat); inplan+=len(seat&plan)
    print(u,"seat field terms (word boundary) also present in planner's quantities/sub-questions:",inplan,"/",tot)
