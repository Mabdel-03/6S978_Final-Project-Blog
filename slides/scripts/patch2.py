"""Patch the v2 slides already in the deck after the title/part-name revision, then write the remaining batches.

Usage: python patch2.py <sha> <n_existing>   (old deck slides occupy indices 0..42)
Writes /tmp/p2patch_NN.json (patches for existing slides) and /tmp/p2rest_NN.json (remaining new slides).
"""
import json, subprocess, sys
SHA, NEX = sys.argv[1], int(sys.argv[2])
sys.argv = [sys.argv[0], SHA]
import deck2 as D
import deck2_before_titles as OLD
OLDT = {sl["id"]: sl.get("title") for sl in OLD.slides}

OFF = 43
FULL = {"v2_contents", "v2_d0", "v2_d1", "v2_d2", "v2_d3", "v2_d4", "v2_d5", "v2_1_over", "v2_1_verdict"}


def reqs_for(i, sl):
    sp, ex = D.build_spec(sl)
    sp["index"] = OFF + i
    json.dump({"slides": [sp]}, open("/tmp/one.json", "w"))
    out = subprocess.run([sys.executable, D.HELPER, "build", "/tmp/one.json"], capture_output=True, text=True)
    if out.stderr.strip():
        print("WARN", sl["id"], out.stderr.strip())
    return D.rnd(json.loads(out.stdout)["requests"] + ex)


def oid(r):
    (k, v), = r.items()
    return v.get("objectId")


def group(reqlists, prefix, limit=16000):
    groups, cur, size = [], [], 0
    for rl in reqlists:
        n = len(json.dumps(rl, separators=(",", ":")))
        if cur and size + n > limit:
            groups.append(cur); cur, size = [], 0
        cur += rl; size += n
    if cur:
        groups.append(cur)
    for j, g in enumerate(groups):
        json.dump(g, open(f"/tmp/{prefix}_{j:02d}.json", "w"), separators=(",", ":"))
        print(prefix, j, len(g), len(json.dumps(g, separators=(",", ":"))))


patches = []
for i, sl in enumerate(D.slides[:NEX]):
    sid = sl["id"]
    if sid == "v2_title":
        continue
    rl = reqs_for(i, sl)
    if sid in FULL:
        patches.append([{"deleteObject": {"objectId": sid}}] + rl)
    else:
        keep = {f"{sid}_strip"} | ({f"{sid}_title"} if sl["title"] != OLDT[sid] else set())
        pl = []
        for r in rl:
            o = oid(r)
            if o not in keep:
                continue
            if "createShape" in r:
                pl.append({"deleteText": {"objectId": o, "textRange": {"type": "ALL"}}})
                continue
            pl.append(r)
        patches.append(pl)
group(patches, "p2patch")
group([reqs_for(i, sl) for i, sl in enumerate(D.slides) if i >= NEX], "p2rest")
json.dump({s["id"]: s["notes"] for s in D.slides}, open("/tmp/v2notes.json", "w"))
print([s["id"] for s in D.slides[:NEX]][-3:], len(D.slides))
