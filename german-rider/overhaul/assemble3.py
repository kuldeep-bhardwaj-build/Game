#!/usr/bin/env python3
"""German Rider V3.1: compact packed data (gzip+base64) + responsive layout.
Same content/rules as assemble2; steps are generated in the browser from
core exchanges + shared filler pools instead of storing every step."""
import base64, gzip, json, pathlib, re, sys
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from assemble import TRANSACTIONAL, SOCIAL  # noqa
from assemble2 import BUREAUCRATIC, JOURNEY_FILLER, BUREAU_PLACES, SOCIAL_PLACES, LENGTHS  # noqa

def pool_key(meta):
    if meta["mode"] == "journey":
        return "j"
    if meta["place"] in BUREAU_PLACES:
        return "b"
    if meta["place"] in SOCIAL_PLACES:
        return "s"
    return "t"

def compact_conv(meta, c, length, seed):
    return [meta["id"], meta["place"], meta["icon"], meta["topic"],
            meta.get("kind") or meta.get("act"), meta.get("n") or 0,
            length, pool_key(meta), seed, c["npc"], c["avatar"],
            c["thing"], c["time"], c["price"], c.get("intro", ""), c.get("outro", ""),
            [[e["npcDe"], e["npcEn"], e["playerDe"], e["playerEn"], e["task"]]
             for e in c["core"]]]

def main():
    manifest = json.loads((HERE / "content" / "manifest.json").read_text())
    content = {}
    for f in sorted((HERE / "content").glob("batch-*.json")):
        if "brief" in f.name or "part" in f.name:
            continue
        for obj in json.loads(f.read_text()):
            content[obj["id"]] = obj
    journey = [compact_conv(m, content[m["id"]], LENGTHS[(m["n"] - 1) % 4], m["n"] * 7)
               for m in manifest["journey"]]
    places = []
    for pi, p in enumerate(manifest["places"]):
        metas = [m for m in manifest["placeScenarios"] if m["place"] == p["name"]]
        scenarios = [compact_conv(m, content[m["id"]], LENGTHS[(pi + si) % 4],
                                  pi * 13 + si * 7)
                     for si, m in enumerate(metas)]
        places.append([p["name"], p["icon"], scenarios])
    pools = {"j": JOURNEY_FILLER, "t": TRANSACTIONAL, "s": SOCIAL, "b": BUREAUCRATIC}
    data = {"pools": pools, "journey": journey, "places": places}
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()
    packed = base64.b64encode(gzip.compress(raw, 9)).decode()
    print(f"compact JSON {len(raw)} bytes -> gzip+base64 {len(packed)} chars")

    template = (HERE / "template3.html").read_text()
    old = (ROOT / "german-rider-40-levels.html").read_text()
    svg = re.search(r"<svg.*?</svg>", old, re.S).group(0)
    html = template.replace("__MAP_SVG__", svg).replace("__PACKED__", packed)
    (ROOT / "index.html").write_text(html)
    print(f"built index.html {len(html.encode())} bytes")

if __name__ == "__main__":
    main()
