"""Byte-transform and compression testing."""
import bz2, lzma, re, zlib

def sub(d, key):
    return d.translate(bytes((i - key) & 255 for i in range(256)))

def xor(d, key):
    return d.translate(bytes(i ^ key for i in range(256)))

def score(d):
    """Characters in varied mixed-letter words. Heuristic only."""
    return sum(len(w) for w in re.findall(rb"[A-Z]?[a-z]{3,}", d) if len(set(w)) >= 3)

def rank_transforms(d, top=5):
    sample = d[:65536]
    r = [(score(f(sample, k)), n, k) for n, f in (("sub", sub), ("xor", xor)) for k in range(256)]
    return [{"op": n, "key": f"0x{k:02x}", "score": s} for s, n, k in sorted(r, reverse=True)[:top]]

def scan_streams(d, minout=64, limit=1 << 24):
    """Report only streams that decompress to a proper end."""
    tests = [(rb"\x78[\x01\x5e\x9c\xda]", "zlib", lambda: zlib.decompressobj()),
             (rb"\x1f\x8b\x08", "gzip", lambda: zlib.decompressobj(31)),
             (rb"BZh[1-9]", "bzip2", bz2.BZ2Decompressor),
             (rb"\xfd7zXZ\x00", "xz", lzma.LZMADecompressor)]
    hits = []
    for pat, name, make in tests:
        for m in re.finditer(pat, d):
            o = make()
            try:
                out = o.decompress(d[m.start():], limit)
            except (zlib.error, OSError, lzma.LZMAError, EOFError, ValueError):
                continue
            if o.eof and len(out) >= minout:
                hits.append({"offset": m.start(), "type": name, "out_size": len(out)})
    return hits
