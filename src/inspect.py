"""Fingerprinting. Nothing here interprets the format."""
import collections, hashlib, math, re

def hexdump(d, off=0, n=128):
    out = []
    for i in range(max(off, 0), min(off + n, len(d)), 16):
        c = d[i:i + 16]
        out.append(f"{i:08x}  {c.hex(' '):<47}  " + "".join(chr(b) if 32 <= b < 127 else "." for b in c))
    return out

def entropy(d):
    n = len(d)
    return -sum(v / n * math.log2(v / n) for v in collections.Counter(d).values()) if n else 0.0

def strings(d, minlen=4):
    r = [{"offset": m.start(), "enc": "ascii", "text": m.group().decode()}
         for m in re.finditer(rb"[ -~]{%d,}" % minlen, d)]
    r += [{"offset": m.start(), "enc": "utf-16le", "text": m.group().decode("utf-16le")}
          for m in re.finditer(rb"(?:[ -~]\x00){%d,}" % minlen, d)]
    return r

MAGICS = {b"PK\x03\x04": "zip", b"\x1f\x8b\x08": "gzip", b"BZh": "bzip2", b"\xfd7zXZ\x00": "xz",
          b"DDS ": "dds", b"\x89PNG": "png", b"RIFF": "riff", b"OggS": "ogg", b"xof ": "directx .x"}

def magics(d):
    return [{"offset": m.start(), "type": t} for s, t in MAGICS.items()
            for m in re.finditer(re.escape(s), d)]

def repeats(d, k=16, top=10):
    c = collections.Counter(d[i:i + k] for i in range(0, len(d) - k + 1, 4))
    return [{"hex": s.hex(), "count": v, "first_offset": d.find(s)} for s, v in c.most_common(top) if v > 1]

def fingerprint(d):
    freq = collections.Counter(d).most_common(16)
    return {"size": len(d), "sha256": hashlib.sha256(d).hexdigest(),
            "size_mod": {str(m): len(d) % m for m in (2, 4, 8, 16)},
            "entropy": round(entropy(d), 4),
            "entropy_4k": [{"offset": i, "h": round(entropy(d[i:i + 4096]), 3)} for i in range(0, len(d), 4096)],
            "top_bytes": [{"byte": f"0x{b:02x}", "count": c} for b, c in freq],
            "magics": magics(d), "repeats": repeats(d)}
