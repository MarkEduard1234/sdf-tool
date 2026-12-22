"""Write directory blocks to a new folder. Never touches the input."""
import hashlib, os
from .structure import decode, directory

def extract(data, outdir):
    entries, plain = directory(data), decode(data)
    os.makedirs(outdir, exist_ok=True)
    done = []
    for n, e in enumerate(entries):
        a, b = e["offset"], e["offset"] + e["size"]
        path = os.path.join(outdir, f"{n:02d}_{e['name']}")
        with open(path, "xb") as f:  # refuses to overwrite
            f.write(plain[a:b])
        done.append({"file": path, "sha256": hashlib.sha256(plain[a:b]).hexdigest()})
    return done
