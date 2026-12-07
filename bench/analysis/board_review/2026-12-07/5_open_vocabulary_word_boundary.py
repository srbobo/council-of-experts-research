"""Field vocabulary from the seats to the final report on the early open
advisory runs (bench/runs/imported).

Descriptive, defined on 2026-12-06 after every benchmark result was known, at
the author's request. Reads stored records only; calls no model and writes
nothing. The model behind each call is read from the reply itself
(raw_response.model), not from the seat label. A field term counts as the
seats' own if it appears in a seat's reply and not in the question or in any
system prompt of the run. Term lists: FRAMEWORKS from
train/run_probe_domain_signature.py, fixed 2026-08-11 (after these runs).

    .venv/bin/python bench/analysis/open_vocabulary/measure.py
"""
import collections, glob, json, statistics as st, sys, re
from pathlib import Path
ROOT = str(Path(__file__).resolve().parents[4])
sys.path.insert(0, ROOT)
from train.run_probe_domain_signature import FRAMEWORKS

ORIG = {"healthcare": ("Llama3-Med42-8B-GGUF", "med42-repro"),
        "legal": ("Saul-Instruct-v1-GGUF", "saul-repro"),
        "finance": ("qwen-finance-r:coe", "qwen-finance-repro")}

def _rx(k):
    k=k.lower(); tail = "" if k in ("indemnif","amortiz") else r"(?:s|es)?(?![a-z])"
    return re.compile(r"(?<![a-z])"+re.escape(k)+tail)
_RX={f:{k:_rx(k) for k in v} for f,v in FRAMEWORKS.items()}
def terms(text, field=None):
    lo = (text or "").lower(); fs = [field] if field else list(FRAMEWORKS)
    return {k.lower() for f in fs for k in FRAMEWORKS[f] if _RX[f][k].search(lo)}
def kind(turns):
    ms = {t.get("seat"): (t.get("raw_response") or {}).get("model", "") for t in turns}
    if len(ms) < 3: return None
    if all(any(p in ms.get(s, "") for p in ORIG[s]) for s in ORIG): return "industry"
    if all(m == "gpt-oss:20b" for m in ms.values()): return "gpt-oss"
    return None

G = collections.defaultdict(lambda: collections.defaultdict(list)); cases = collections.defaultdict(set)
for f in glob.glob(f"{ROOT}/bench/runs/imported/*.json"):
    try: d = json.load(open(f))
    except Exception: continue
    de = d.get("deliberation") or {}; turns = de.get("turns") or []; syn = de.get("synthesis") or {}
    k = kind(turns)
    if not k or not syn.get("output_text"): continue
    lead = (syn.get("raw_response") or {}).get("model", "?")
    q = de.get("query") or ""
    sysp = " ".join(m["content"] for t in turns for m in t.get("input_messages", []) if m["role"] == "system")
    sysp += " " + " ".join(m["content"] for m in syn.get("input_messages", []) if m["role"] == "system")
    if not any(m["role"] == "system" for m in syn.get("input_messages", [])):
        # lead instructions sent as the user message: count the text before the first contribution as prompt
        u = syn["input_messages"][0]["content"]; sysp += " " + u.split(turns[0]["output_text"][:200])[0]
    base = terms(q) | terms(sysp)
    seat_txt = " ".join(t.get("output_text") or "" for t in turns)
    S = terms(seat_txt) - base
    fin = syn["output_text"]; think = ((syn.get("raw_response") or {}).get("message") or {}).get("thinking") or ""
    F = terms(fin) - base
    g = G[(k, lead, d.get("source"))]; cases[(k, lead, d.get("source"))].add(d.get("case_id"))
    g["seat_chars"].append(len(seat_txt)); g["final_chars"].append(len(fin)); g["think_chars"].append(len(think))
    g["seat_new"].append(len(S)); g["final_new"].append(len(F))
    g["carried"].append(len(S & F)); g["lead_own"].append(len(F - S))
    if S: g["carried_share"].append(len(S & F) / len(S))
    if S and think: g["think_share"].append(len(S & (terms(think) - base)) / len(S))
    g["final_dens"].append(len(F) / max(len(fin) / 1000, 1e-9))

print(f"{'seats':<9}{'lead':<22}{'source':<15}{'runs':>5}{'cases':>6}{'seat ch':>9}{'final ch':>9}{'think ch':>9}"
      f"{'seat new':>9}{'carried':>8}{'share':>7}{'in think':>9}{'lead own':>9}")
for key in sorted(G, key=lambda k: (k[0], k[1], k[2] or "")):
    g = G[key]; n = len(g["seat_new"])
    if n < 10: continue
    m = lambda x: st.mean(g[x]) if g[x] else float("nan")
    print(f"{key[0]:<9}{key[1][:21]:<22}{(key[2] or '')[:14]:<15}{n:>5}{len(cases[key]):>6}{m('seat_chars'):>9.0f}{m('final_chars'):>9.0f}"
          f"{m('think_chars'):>9.0f}{m('seat_new'):>9.2f}{m('carried'):>8.2f}{m('carried_share'):>7.2f}{m('think_share'):>9.2f}{m('lead_own'):>9.2f}")

print("\npooled by seats and lead")
P = collections.defaultdict(lambda: collections.defaultdict(list))
for (k, lead, src), g in G.items():
    for x, v in g.items(): P[(k, lead)][x] += v
for key, g in sorted(P.items()):
    if len(g["seat_new"]) < 10: continue
    m = lambda x: st.mean(g[x]) if g[x] else float("nan")
    print(f"{key[0]:<9}{key[1][:21]:<22} runs {len(g['seat_new']):>4}  seat chars {m('seat_chars'):6.0f}  final chars {m('final_chars'):6.0f} "
          f"({m('final_chars')/m('seat_chars'):.2f} of seats)  seat-new terms {m('seat_new'):.2f}  carried {m('carried'):.2f} "
          f"(share {m('carried_share'):.2f})  lead's own {m('lead_own'):.2f}")

print("\nunder gpt-oss:20b as lead, restricted to the scenarios both kinds of seat answered")
SIX = {c for (k, lead, src), cs in cases.items() if k == "industry" and lead == "gpt-oss:20b" for c in cs}
R = collections.defaultdict(lambda: collections.defaultdict(list))
for f in glob.glob(f"{ROOT}/bench/runs/imported/*.json"):
    try: d = json.load(open(f))
    except Exception: continue
    de = d.get("deliberation") or {}; turns = de.get("turns") or []; syn = de.get("synthesis") or {}
    k = kind(turns)
    if not k or not syn.get("output_text") or d.get("case_id") not in SIX: continue
    if (syn.get("raw_response") or {}).get("model") != "gpt-oss:20b": continue
    q = de.get("query") or ""
    sysp = " ".join(m["content"] for t in turns for m in t.get("input_messages", []) if m["role"] == "system")
    sysp += " " + " ".join(m["content"] for m in syn.get("input_messages", []) if m["role"] == "system")
    base = terms(q) | terms(sysp)
    S = terms(" ".join(t.get("output_text") or "" for t in turns)) - base
    F = terms(syn["output_text"]) - base
    R[k]["new"].append(len(S)); R[k]["carried"].append(len(S & F)); R[k]["own"].append(len(F - S))
    if S: R[k]["share"].append(len(S & F) / len(S))
for k, g in R.items():
    print(f" {k:<9} runs {len(g['new'])}  seat-new {st.mean(g['new']):.2f}  carried {st.mean(g['carried']):.2f}  "
          f"share {st.mean(g['share']):.2f}  lead's own {st.mean(g['own']):.2f}")
