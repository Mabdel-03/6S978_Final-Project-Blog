"""Recolour the live v2 deck in place from deck2.py's current palette: text colours, fills, backgrounds, images.
Rounded cards are replaced by square ones and sent to the back. Speaker notes are untouched."""
import json, subprocess, sys
sys.argv = ["deck2.py", sys.argv[1]]
import deck2 as D

def color_req(oid, hexcol):
    return {"updateTextStyle": {"objectId": oid, "textRange": {"type": "ALL"}, "style": {"foregroundColor": {
        "opaqueColor": {"rgbColor": D.rgb(hexcol)}}}, "fields": "foregroundColor"}}

def helper_reqs(sid, el):
    spec = {"slides": [{"id": sid, "layout": "BLANK", "elements": [el], "index": 0}]}
    json.dump(spec, open("/tmp/one_el.json", "w"))
    out = subprocess.run([sys.executable, D.HELPER, "build", "/tmp/one_el.json"], capture_output=True, text=True)
    reqs = json.loads(out.stdout)["requests"]
    return [r for r in reqs if "createSlide" not in r]

batches, cur, size = [], [], 0
for sl in D.slides:
    sp, extra = D.build_spec(sl)
    sid = sp["id"]
    reqs = []
    for el in sp["elements"]:
        t = el.get("type")
        if t == "text" and el.get("color"):
            reqs.append(color_req(el["id"], el["color"]))
        elif t == "rect":
            reqs.append({"deleteObject": {"objectId": el["id"]}})
            reqs += helper_reqs(sid, el)
            reqs.append({"updatePageElementsZOrder": {"pageElementObjectIds": [el["id"]], "operation": "SEND_TO_BACK"}})
    for r in extra:
        if "createImage" in r:
            ci = r["createImage"]
            reqs.append({"replaceImage": {"imageObjectId": ci["objectId"], "url": ci["url"],
                                          "imageReplaceMethod": "CENTER_INSIDE"}})
        else:
            reqs.append(r)
    reqs = D.rnd(reqs)
    n = len(json.dumps(reqs, separators=(",", ":")))
    if cur and size + n > 15000:
        batches.append(cur); cur, size = [], 0
    cur += reqs; size += n
batches.append(cur)
for i, b in enumerate(batches):
    json.dump(b, open(f"/tmp/inplace_{i:02d}.json", "w"), separators=(",", ":"))
    print(i, len(b), len(json.dumps(b, separators=(",", ":"))))
