"""Body = Parts 0-2 + one 'next steps' slide + thank-you; Parts 3-5 become Appendix A-C (Mahmoud, 2026-12-09).
Built against live revision AG_LXi5dngeGUA, after Mahmoud's own edits (contents Part 3 line, trimmed body lists,
his 'Next Steps' divider and 4 duplicated slides, which are parked at the end, not deleted)."""
import json

L = ["0   The problem: biological reasoning models ignore their biological input\n",
     "1   Three attempted methods to make the models use their input\n",
     "2   Understanding why the evaluations could not show a gain\n"]
N3 = "3   Our next steps in building robust evals for biological input utilization"
MUTED = {"red": 0x9A / 255, "green": 0x9A / 255, "blue": 0x9A / 255}
P5_OLD = "Next: building an evaluation that requires composing facts"
P5_NEW = "Building an evaluation that requires composing facts"
APX = {"A": ["v2_3_over", "v2_3_cell", "v2_3_sig", "v2_3_task", "v2_3_c2s", "v2_3_short", "v2_3_gen"],
       "B": ["v2_4_task", "v2_4_knn", "v2_4_cross", "v2_4_cap", "v2_4_defer", "v2_4_dose", "v2_4_kdtask", "v2_4_kd",
             "v2_4_bio", "v2_4_mit"],
       "C": ["v2_5_gap", "v2_5_tracks", "v2_5_splits", "v2_5_circuit", "v2_5_status", "v2_5_rules"]}
PARKED = ["h6f8c1958c27a10ab_1_3", "h6f8c1958c27a10ab_1_17", "h6f8c1958c27a10ab_1_24", "h6f8c1958c27a10ab_1_31",
          "h6f8c1958c27a10ab_1_38"]
NEXT = [  # (old, new) on the duplicated slide
    ("PART 5", "PART 3"),
    (P5_OLD, "Our next steps in building robust evals for biological input utilization"),
    ("Any evaluation of biological reasoning should follow three rules",
     "We are actively exploring the same problems in perturbation modeling"),
    ("1  Show the input alone suffices", "Less memorizable"),
    ("A label-free reference, such as a probe or a nearest-neighbour vote, must answer each item from the input alone.",
     "Each outcome is a measured change across about 20,000 genes: more features to learn from, and far harder to "
     "recall from a name than a disease label."),
    ("2  Cross labels with evidence", "More complex relationships"),
    ("Hide, keep and falsify the label while keeping, scrambling and editing the evidence.",
     "Effects pass through networks of genes, and they shift with cell type, dose and combinations of perturbations."),
    ("3  Check that the answer can change", "What we are building"),
    ("A model stuck on one verdict scores the base rate, and every input-use metric reads zero for the wrong reason.",
     "A less memorizable evaluation that holds out whole genes, cell lines and perturbation combinations, so recall "
     "cannot stand in for reading the data."),
    ("Each held up across all of our experiments, and each stays valid however strong the model gets.",
     "Perturb-Eval, in progress: 20 task families, scored on held-out genes, cell lines, combinations, studies and "
     "doses."),
]


def rat(old, new, pages=None):
    r = {"replaceAllText": {"containsText": {"text": old, "matchCase": True}, "replaceText": new}}
    if pages:
        r["replaceAllText"]["pageObjectIds"] = pages
    return r


def muted(obj, a, b):
    return {"updateTextStyle": {"objectId": obj, "textRange": {"type": "FIXED_RANGE", "startIndex": a, "endIndex": b},
                                "style": {"bold": False, "foregroundColor": {"opaqueColor": {"rgbColor": MUTED}}},
                                "fields": "bold,foregroundColor"}}


reqs = []
ids = {"v2_5_rules": "v2_next", "v2_5_rules_strip": "v2_next_strip", "v2_5_rules_title": "v2_next_title",
       "v2_5_rules_foot": "v2_next_foot"}
for i in range(3):
    ids.update({f"v2_5c_card{i}": f"v2_nc_card{i}", f"v2_5c_hd{i}": f"v2_nc_hd{i}", f"v2_5c_bd{i}": f"v2_nc_bd{i}"})
reqs.append({"duplicateObject": {"objectId": "v2_5_rules", "objectIds": ids}})
reqs += [rat(o, n, ["v2_next"]) for o, n in NEXT]
# body dividers: kicker and a muted line 3 for the next-steps slide
n012 = len("".join(L))
for p, sid in enumerate(["v2_d0", "v2_d1", "v2_d2"]):
    reqs.append(rat(f"Part {p} of 5", f"Part {p} of 3", [sid]))
    if sid == "v2_d1":  # no trailing empty paragraph
        reqs.append({"insertText": {"objectId": "v2_d1_list", "insertionIndex": n012 - 1, "text": "\n" + N3}})
        reqs.append(muted("v2_d1_list", n012, n012 + len(N3)))
    else:
        reqs.append({"insertText": {"objectId": f"{sid}_list", "insertionIndex": n012, "text": N3}})
        reqs.append(muted(f"{sid}_list", n012, n012 + len(N3)))
# appendix dividers: drop body lines, relabel 3/4/5 as A/B/C
for p, (sid, letter) in enumerate(zip(["v2_d3", "v2_d4", "v2_d5"], "ABC")):
    reqs.append({"deleteText": {"objectId": f"{sid}_list",
                                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": n012}}})
    reqs.append(rat(f"Part {p + 3} of 5", f"Appendix {letter}", [sid]))
    for d, l in zip("345", "ABC"):
        reqs.append(rat(f"{d}   ", f"{l}   ", [sid]))
for (letter, pages), d in zip(APX.items(), "345"):
    reqs.append(rat(f"PART {d}", f"APPENDIX {letter}", pages))
reqs.append(rat(P5_OLD, P5_NEW))
reqs.append({"updateSlidesPosition": {"slideObjectIds": ["v2_next", "v2_end"], "insertionIndex": 23}})
reqs.append({"updateSlidesPosition": {"slideObjectIds": PARKED, "insertionIndex": 56}})
if __name__ == "__main__":
    print(json.dumps(reqs, ensure_ascii=False))
