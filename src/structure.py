"""Structure detection. Layout below was derived from ONE sample (settings)."""
import re, struct
from .compression import sub

MAGIC = b"@Subaz\0\0"
KEY_AT, COUNT_AT = 0x14, 0x0C
DIR_START, STRIDE, NAME_LEN = 0x24, 60, 44

class FormatError(Exception):
    pass

def key_of(d):
    if len(d) < DIR_START or not d.startswith(MAGIC):
        raise FormatError("no @Subaz header")
    flag = struct.unpack_from("<I", d, 0x10)[0]
    if flag not in (0, 1):
        raise FormatError(f"unknown mode {flag} at 0x10")
    return d[KEY_AT] if flag else (-d[KEY_AT]) & 255  # mode 0 adds the byte

def decode(d):
    return sub(d, key_of(d))

def directory(d):
    """Read the number of records given at 0x0C; reject any that fail bounds."""
    p, out = decode(d), []
    count = struct.unpack_from("<I", d, COUNT_AT)[0]
    end = DIR_START + count * STRIDE
    if not 0 < count or end > len(d):
        raise FormatError(f"bad record count {count}")
    for i in range(DIR_START, end, STRIDE):
        name = p[i:i + NAME_LEN].split(b"\0")[0]
        size, off = struct.unpack_from("<II", p, i + 48)
        if not (re.fullmatch(rb"[ -~]+", name) and not re.search(rb'[\\/:*?"<>|]', name)
                and end <= off <= len(d) - size):
            raise FormatError(f"bad record at 0x{i:x}")
        out.append({"record_offset": i, "name": name.decode(), "size": size, "offset": off,
                    "unknown_at_44": p[i + 44:i + 48].hex(), "unknown_at_56": p[i + 56:i + 60].hex()})
    return out

def prefixed_strings(p, minlen=3):
    """u8 length + that many printable bytes. Heuristic: can give false hits."""
    r, i = [], 0
    while i < len(p) - 1:
        n = p[i]
        s = p[i + 1:i + 1 + n]
        if n >= minlen and len(s) == n and all(32 <= c < 127 for c in s):
            r.append({"offset": i, "len": n, "text": s.decode()})
            i += n + 1
        else:
            i += 1
    return r

def pointer_candidates(p, targets):
    return {f"0x{t:x}": [m.start() for m in re.finditer(re.escape(struct.pack("<I", t)), p)][:20]
            for t in targets}

def coverage(entries, size):
    r, pos = [], 0
    for e in sorted(entries, key=lambda e: e["offset"]):
        if e["offset"] != pos:
            r.append({"start": pos, "end": e["offset"], "note": "gap/overlap"})
        pos = e["offset"] + e["size"]
    if pos != size:
        r.append({"start": pos, "end": size, "note": "trailing"})
    return r
