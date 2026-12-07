import json, collections, statistics as st
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
R69=[json.loads(l) for l in open(ROOT/"bench/runs/cell69_runs.jsonl")]
R68=[json.loads(l) for l in open(ROOT/"bench/runs/cell68_runs.jsonl")]
ROLES=("healthcare","legal","finance")
for u in ("chain_ind","chain_gpt"):
    v=[r for r in R69 if r["unit"]==u and r.get("tensions")]
    agree=dis=0; earliest=collections.Counter(); route=collections.Counter()
    for r in v:
        for line in (l.strip() for l in r["tensions"].splitlines() if l.strip()):
            low=line.lower(); hits=[x for x in ROLES if x in low]
            if hits:
                first=min(hits,key=low.index); earliest[first]+=1; route[r["route"]]+=1
                if len(hits)>1:
                    if first==r["route"]: agree+=1
                    else: dis+=1
                break
    print(u,"multi-role first line: route == earliest-mentioned role",agree,"differs",dis,"| earliest-mentioned role",dict(earliest),"| route",dict(route))
    # where does the first matched line sit? header lines?
    ex=[r["tensions"].splitlines()[:3] for r in v[:3]]
    print(ex)
# exhausted steps
for name,rows,unit in (("chain",R68,"chain"),("chain_ind",R69,"chain_ind")):
    v=[r for r in rows if r["unit"]==unit]
    c=collections.Counter()
    for r in v:
        for s in r["steps"]:
            c[("budget_exhausted",bool(s.get("budget_exhausted")))]+=1
            c[("done",s.get("done_reason"))]+=1
            c[("out>=max",(s.get("output_tokens") or 0)>=s.get("max_tokens",1e9))]+=1
    print(name,dict(c))
    hit=[r for r in v if any((s.get("output_tokens") or 0)>=s["max_tokens"] for s in r["steps"])]
    rest=[r for r in v if r not in hit]
    print("  runs with output>=max:",len(hit),"acc",round(st.mean(float(r['ok']) for r in hit),3) if hit else None,"rest",round(st.mean(float(r['ok']) for r in rest),3))
    hit=[r for r in v if any(s.get("budget_exhausted") for s in r["steps"])]
    rest=[r for r in v if r not in hit]
    print("  runs with budget_exhausted:",len(hit),"acc",round(st.mean(float(r['ok']) for r in hit),3) if hit else None,"rest",round(st.mean(float(r['ok']) for r in rest),3), collections.Counter(s['step'].split('|')[-1] for r in hit for s in r['steps'] if s.get('budget_exhausted')))
