from pathlib import Path
import csv, json
from datetime import datetime, date, timedelta
from collections import defaultdict
from itertools import combinations
D=Path(__file__).resolve().parents[1]/"data"
def read(n):
    with (D/(n+".csv")).open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))
def dt(s): return datetime.fromisoformat(s.replace("Z","+00:00"))
e=json.loads((D/"expected_results.json").read_text(encoding="utf-8"))
r=read("residents_raw"); w={x["world_id"] for x in read("worlds")}
assert len(r)==e["raw_records"]==len({x["record_id"] for x in r})
groups=defaultdict(list)
for x in r:
    if x["birth_date"]: groups[(x["name"].strip(),x["birth_date"])].append(x["record_id"])
pairs=sorted([sorted(z) for v in groups.values() for z in combinations(v,2)])
assert pairs==e["exact_name_birth_candidate_pairs"]
evidence={x["record_id"]:x for x in read("verification_evidence")}
ids={x["record_id"]:x for x in read("identity_resolution")}
assert set(ids)=={x["record_id"] for x in r}
assert len({x["person_id"] for x in ids.values()})==e["resolved_person_count_including_provisional"]
assert sorted(k for k,v in ids.items() if v["decision"]=="PROVISIONAL_SINGLE")==e["provisional_single_records"]
for a,b in e["verified_match_pairs"]: assert evidence[a]["verified_person_id"]==evidence[b]["verified_person_id"]==ids[a]["person_id"]==ids[b]["person_id"]
for a,b in e["verified_distinct_pairs"]: assert evidence[a]["verified_person_id"]!=evidence[b]["verified_person_id"] and ids[a]["person_id"]!=ids[b]["person_id"]
for k,v in ids.items():
    if v["evidence_id"]: assert evidence[k]["evidence_id"]==v["evidence_id"] and evidence[k]["verified_person_id"]==v["person_id"]
b=[x for x in r if x["birth_date"]]; n=len(r); cutoff=dt(e["baseline"])
q={"Q01":[len(b),n],"Q02":[sum(date.fromisoformat(x["birth_date"])<=cutoff.date() for x in b),len(b)],"Q03":[sum(x["world_id"] in w for x in r),n],"Q04":[sum(x["status"] in {"ACTIVE","INACTIVE"} for x in r),n],"Q05":[sum(timedelta(0)<=dt(x["received_at"])-dt(x["updated_at"])<=timedelta(minutes=15) for x in r),n],"Q06":[sum(timedelta(0)<=cutoff-dt(x["updated_at"])<=timedelta(days=30) for x in r),n],"Q07":[sum(x["name"]==x["name"].strip() for x in r),n]}
assert q==e["quality"],q
events=read("events")
assert len(events)==len({x["event_id"] for x in events})==e["event_count"]
assert sum(int(x["amount_units"]) for x in events)==e["event_amount_sum"]
assert len({ids[x["record_id"]]["person_id"] for x in events})==e["distinct_event_persons"]
changes=read("change_events"); seen=set(); latest={}
for x in changes:
    if x["message_id"] in seen: continue
    seen.add(x["message_id"]); k=x["record_id"]
    if k not in latest or int(x["sequence"])>int(latest[k]["sequence"]): latest[k]=x
z=e["latest_change"]; x=latest[z["record_id"]]
assert int(x["sequence"])==z["sequence"] and x["status"]==z["status"]
assert [x["doc_id"]+":"+x["version"] for x in read("documents") if date.fromisoformat(x["retention_until"])<cutoff.date() and x["legal_hold"]=="0"]==e["expired_document_candidates"]
edges=defaultdict(list)
for x in read("lineage"): edges[x["upstream"]].append(x["downstream"])
seen=set(); queue=["residents_raw.birth_date"]; descendants=[]
while queue:
    for x in edges[queue.pop(0)]:
        if x not in seen: seen.add(x); descendants.append(x); queue.append(x)
assert descendants==e["birth_date_lineage_descendants"]
print("PASS: raw, identity, quality, events, change events, documents, lineage")
