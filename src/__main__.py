import argparse, json, sys
from . import compression, extract, inspect, structure

def report(d):
    r = {"raw": inspect.fingerprint(d), "raw_strings": inspect.strings(d),
         "transforms": compression.rank_transforms(d), "streams_raw": compression.scan_streams(d),
         "confirmed": [], "hypotheses": [], "errors": []}
    try:
        ents = structure.directory(d)
    except structure.FormatError as e:
        r["errors"].append(str(e))
        return r
    p = structure.decode(d)
    r.update(directory=ents, uncovered=structure.coverage(ents, len(d)),
             streams_decoded=compression.scan_streams(p),
             prefixed_strings=structure.prefixed_strings(p),
             pointers=structure.pointer_candidates(p, [e[k] for e in ents for k in ("offset", "size")]),
             previews={f"0x{o:x}": inspect.hexdump(p, o, 64) for o in [0, 0x24, *[e["offset"] for e in ents]]})
    r["confirmed"] = ["bytes 0..8 are '@Subaz\\0\\0'",
                      f"{len(ents)} directory record(s) give in-bounds name/size/offset after b-k (mode 1) or b+k (mode 0), k=byte[0x14], mode=u32[0x10]; count from 0x0C"]
    r["hypotheses"] = ["0x08 float32 1.0 = version", "0x15..0x23: meaning unknown", "record stride 60, name field 44",
                       "strings in blocks are u8-length-prefixed"]
    return r

def main():
    ap = argparse.ArgumentParser(prog="sdftool")
    ap.add_argument("cmd", choices=["analyze", "hexdump", "strings", "list", "extract"])
    ap.add_argument("file")
    ap.add_argument("-o", "--out")
    ap.add_argument("--offset", type=lambda s: int(s, 0), default=0)
    ap.add_argument("--length", type=lambda s: int(s, 0), default=256)
    ap.add_argument("--decode", action="store_true", help="decode with header key first")
    a = ap.parse_args()
    try:
        with open(a.file, "rb") as f:
            d = f.read()
        view = structure.decode(d) if a.decode else d
        if a.cmd == "analyze":
            text = json.dumps(report(d), indent=1)
            if a.out:
                with open(a.out, "x", encoding="utf-8") as f:
                    f.write(text)
            else:
                print(text)
        elif a.cmd == "hexdump":
            print("\n".join(inspect.hexdump(view, a.offset, a.length)))
        elif a.cmd == "strings":
            for s in inspect.strings(view):
                print(f"0x{s['offset']:08x} {s['enc']} {s['text']}")
        elif a.cmd == "list":
            for e in structure.directory(d):
                print(f"0x{e['offset']:08x} {e['size']:>10} {e['name']}")
        else:
            print(json.dumps(extract.extract(d, a.out or "extracted"), indent=1))
    except (OSError, structure.FormatError) as e:
        sys.exit(f"error: {e}")

if __name__ == "__main__":
    main()
