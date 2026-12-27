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
validate(latest)
for row in index["snapshots"]:
    d=json.loads((root/row["file"]).read_text())
    validate(d); assert d["asOf"]==row["date"]
assert any(latest==json.loads((root/r["file"]).read_text()) for r in index["snapshots"])
print("Validated latest and",len(index["snapshots"]),"archived snapshot(s).")
