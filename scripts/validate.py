import json, pathlib, sys
root=pathlib.Path(__file__).resolve().parents[1]/"docs"/"data"
index=json.loads((root/"index.json").read_text())
latest=json.loads((root/"latest.json").read_text())
def validate(d):
    for key in ["aa","kora","mlcommons","organizations","sources","domains","asOf"]:
        assert key in d, key
    for key in ["aa","kora","mlcommons"]:
        scores=[x["score"] for x in d[key]]
        assert scores==sorted(scores,reverse=True), key+" order"
        assert all(isinstance(s,(int,float)) and 0<=s<=100 for s in scores), key+" range"
        assert len({x["model"] for x in d[key]})==len(scores), key+" duplicate"
        if key!="mlcommons": assert [x["rank"] for x in d[key]]==list(range(1,len(scores)+1)), key+" rank"
    assert len(d["aa"])>=25 and len(d["kora"])>=25
    assert all(0<=r["prompted"]<=100 for r in d["kora"])
    assert len(d["organizations"])>=50
    assert len(d["domains"])==15
    assert all(s["url"].startswith("https://") for s in d["sources"])
    ids=[s["id"] for s in d["sources"]]
    assert len(set(ids))==len(ids), "duplicate source IDs"
    for domain in d["domains"]:
        assert domain["status"] in {"Measured subset","Partial","Unscored"}, domain["domain"]
        assert all(x.strip() in ids for x in domain["evidence"].split(",")), domain["domain"]+" source reference"
    assert all(s in ids for s in d.get("review",{}).get("highlightIds",[])), "unresolved highlighted source"
validate(latest)
dates=[row["date"] for row in index["snapshots"]]
assert dates==sorted(set(dates)), "snapshot dates must be unique and chronological"
assert dates and latest["asOf"]==dates[-1], "latest date must be newest indexed snapshot"
assert set(p.name for p in (root/"snapshots").glob("*.json"))=={date+".json" for date in dates}, "archive/index mismatch"
for row in index["snapshots"]:
    assert row["file"]=="snapshots/"+row["date"]+".json", "snapshot path/date mismatch"
    d=json.loads((root/row["file"]).read_text())
    validate(d); assert d["asOf"]==row["date"]
assert latest==json.loads((root/index["snapshots"][-1]["file"]).read_text()), "latest differs from newest archive"
assert (root/"latest.json").read_bytes()==(root/index["snapshots"][-1]["file"]).read_bytes(), "latest file must be byte-identical to newest archive"
print("Validated latest and",len(index["snapshots"]),"archived snapshot(s).")
