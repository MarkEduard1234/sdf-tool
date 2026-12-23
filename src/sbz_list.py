#!/usr/bin/env python3
"""Read-only .sbz scanner. Usage: python sbz_list.py file.sbz [out.json]
Heuristic: finds class names and full file paths by pattern; does not parse object fields."""
import collections, json, re, sys

CLASSES = (b"CAppFormObject", b"CWaterPlane", b"CMyTreeCtrlObject", b"CGroupObject",
           b"SDrawElementObject", b"CGeomObject", b"CJointObject", b"CReflectionSampler", b"CSceneEntry")

def scan(d):
    objs = []
    for c in CLASSES:
        tag = bytes([len(c)]) + c          # u8 length + name
        objs += [{"offset": m.start(), "class": c.decode()} for m in re.finditer(re.escape(tag), d)]
    objs.sort(key=lambda o: o["offset"])
    refs = collections.defaultdict(list)
    for m in re.finditer(rb"[A-Z]:\\[\w \\.\-()]+?\.(?:x|bmp|jpg|tga|dds|wav|avi|sbz|ffe|fx)(?=\x00)", d, re.I):
        refs[m.group().decode("latin1").rsplit("\\", 1)[-1]].append(m.start())
    return {"size": len(d), "class_counts": collections.Counter(o["class"] for o in objs),
            "embedded": {"x_models": d.count(b"xof 030"), "jpeg": d.count(b"\xff\xd8\xff"),
                         "wav": d.count(b"WAVEfmt")},
            "references": dict(sorted(refs.items())), "objects": objs}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(sys.argv[1], "rb") as f:
        r = scan(f.read())
    if len(sys.argv) > 2:
        with open(sys.argv[2], "x", encoding="utf-8") as f:
            json.dump(r, f, indent=1)
    print(dict(r["class_counts"]), r["embedded"], len(r["references"]), "references")
    for n, o in r["references"].items():
        print(f"{len(o):5}  {n}")
