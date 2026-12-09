#!/usr/bin/env python3
"""Regenerate assets/cell-catalogue.tsv: all 5 x 6 x 10 = 300 cell addresses.

Keys follow ECTA section 7.1:
  key = namespace + ":" + SHA256("ecta:v1|" + namespace + "|" + kind + "|" + slug)[0:20]
with namespace "cell", kind "cell", and slug "<pillar>/<layer>/<domain>".
The file holds only addresses. It does not record activation decisions or review questions.
"""
import hashlib
import sys
from pathlib import Path

PILLARS = ["decomposition", "enumeration", "recursion", "demarcation", "convergence"]
LAYERS = ["l0-research", "l1-logical-inference", "l2-interpolation",
          "l3-evaluation", "l4-adjudication", "l5-synthesis"]
DOMAINS = ["identity", "topology", "contracts", "state", "authority", "persistence",
           "resources", "recoverability", "verification", "composition"]


def mint(namespace, kind, slug):
    digest = hashlib.sha256(f"ecta:v1|{namespace}|{kind}|{slug}".encode("utf-8")).hexdigest()
    return f"{namespace}:{digest[:20]}", digest


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets" / "cell-catalogue.tsv"
    rows = ["key\tidentity_sha256\tslug\tpillar\tlayer\tdomain\tactivation\texecution_status"]
    seen = set()
    for p in PILLARS:
        for l in LAYERS:
            for d in DOMAINS:
                slug = f"{p}/{l}/{d}"
                key, full = mint("cell", "cell", slug)
                if key in seen:
                    raise SystemExit(f"prefix collision at {key}; see ECTA 7.1")
                seen.add(key)
                rows.append(f"{key}\t{full}\t{slug}\t{p}\t{l}\t{d}\t\tNOT_RUN")
    out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"wrote {len(rows) - 1} cells to {out}")


if __name__ == "__main__":
    main()
