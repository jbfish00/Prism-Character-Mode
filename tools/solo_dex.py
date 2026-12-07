#!/usr/bin/env python3
"""Solo Mode tables for Prism (user rulings 2026-11-27, game_plans/SOLO_MODE_PLAN.md section 0).

  python3 tools/solo_dex.py          # writes src/solo_data.asm + docs/SOLO_DEX.md, prints a summary

Read from the BASE ROM (no source tree: Prism is a closed binary):
  species names   tools/character_mode/prism_species_table.tsv (the ROM's own 10-byte name records at 05:55E5)
  evolutions      EvosAttacks (bank $10) via emit_mart_evo.evolutions, plus the Legacy evolution ADD rows
                  (tools/character_mode/legacy_changes.json: they are written post-link, so the base ROM lacks them)
  national dex    tools/character_mode/natdex_canon.json (number -> name), matched by species NAME, never by the ROM's order
Prism has no variant forms (no Alolan / Galarian species), so there is no form list.

Output (bank 118, src/solo.asm includes it):
  CMS_NatTable   dw per species id 1..255: the picker number that picks it (1..1025 national, 1026.. = X001..), 0 = not pickable
  CMS_Family     db per species id 1..255: family number (1..N), the connected component of the evolution edges
Hack-only species (no national number) get X001... in species-id order. Egg (253) and Debug (255) are not pickable.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parent
CM = HERE / "character_mode"
sys.path.insert(0, str(CM))
import emit_mart_evo as em  # noqa: E402

OUT = R / "src" / "solo_data.asm"
DOC = R / "docs" / "SOLO_DEX.md"
NOT_PICKABLE = {253: "Egg", 255: "Debug"}
# the ROM's spelling -> the national dex's
ALIASES = {"porygonz": "porygonz"}
# the picker's text (the charmap has no colon / slash; only letters, digits, space, . - ' !)
STRINGS = [("CMS_TitleText", "Solo Mode"), ("CMS_ListTitleText", "Pick a character"),
           ("CMS_ListHintText", "A OK  L R page"), ("CMS_NoneText", "Not in game"),
           ("CMS_ConfirmText", "A yes  B no"), ("CMS_Hint1", "Up Down  1"),
           ("CMS_Hint2", "Left Right  10"), ("CMS_Hint3", "Select  100"), ("CMS_Hint4", "A pick  B back")]


def enc(s):
    """Prism's charmap (as emit_select.enc; not imported: that module runs on import)."""
    out = []
    for ch in s:
        if "A" <= ch <= "Z": out.append(0x80 + ord(ch) - 65)
        elif "a" <= ch <= "z": out.append(0xA0 + ord(ch) - 97)
        elif "0" <= ch <= "9": out.append(0xF6 + ord(ch) - 48)
        elif ch == " ": out.append(0x7F)
        elif ch == ".": out.append(0xE8)
        elif ch == "-": out.append(0xE3)
        elif ch == "'": out.append(0xE0)
        else: raise SystemExit("no charmap for %r" % ch)
    return out


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower().replace("♀", "f").replace("♂", "m"))


def species_names():
    n = {}
    for line in open(CM / "prism_species_table.tsv"):
        if line.startswith("#") or not line.strip():
            continue
        i, s = line.rstrip("\n").split("\t")[:2]
        n[int(i)] = s
    assert sorted(n) == list(range(1, 256)), "species table is not 1..255"
    return n


def build():
    names = species_names()
    canon = json.loads((CM / "natdex_canon.json").read_text())
    assert len(canon) == 1025
    nat = {}
    for k, v in canon.items():
        nat.setdefault(norm(v), int(k))
    num_of, xs = {}, []
    for sid in range(1, 256):
        if sid in NOT_PICKABLE:
            continue
        key = ALIASES.get(norm(names[sid]), norm(names[sid]))
        if key in nat:
            num_of[sid] = nat[key]
        else:
            xs.append(sid)
    assert len(set(num_of.values())) == len(num_of), "two species share a national number"
    for k, sid in enumerate(xs, 1):
        num_of[sid] = 1025 + k
    # --- families: connected components of the evolution edges (base ROM) + the Legacy adds (written post-link)
    rom = em.ROM.read_bytes()
    edges, stopped = em.evolutions(rom)
    assert not stopped, stopped
    pairs = [(s, t) for s, _, _, t in edges]
    legacy = json.loads((CM / "legacy_changes.json").read_text())
    for r in legacy["evo"]:
        if r["kind"] == "add":
            pairs.append((r["hack_id"], r["target_id"]))
    # the rosters' own family table also joins Sylveon (no evolution edge in the ROM) to Eevee's family
    for line in open(CM / "wildmon_families.tsv").read().splitlines()[1:]:
        c = line.split("\t")
        if int(c[0]) != int(c[2]):
            pairs.append((int(c[0]), int(c[2])))
    par = {s: s for s in range(1, 256)}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for s, t in pairs:
        assert 1 <= s <= 255 and 1 <= t <= 255, (s, t)
        par[find(s)] = find(t)
    roots = sorted({find(s) for s in par}, key=lambda r: min(x for x in par if find(x) == r))
    fam = {s: roots.index(find(s)) + 1 for s in par}
    assert len(roots) <= 255
    members = defaultdict(list)
    for s in sorted(fam):
        members[fam[s]].append(s)
    return dict(names=names, num_of=num_of, xs=xs, fam=fam, members=members, nfam=len(roots), pairs=pairs)


def emit(d):
    nx = len(d["xs"])
    L = ["; GENERATED by tools/solo_dex.py: do not edit.",
         "DEF CMS_TOTAL EQU %d          ; picker numbers 1..%d: national 1..1025, then X001..X%03d" % (1025 + nx, 1025 + nx, nx),
         "DEF CMS_X_FIRST EQU 1026       ; picker number of X001", "",
         "CMS_NatTable::     ; species id -> picker number (dw, index id - 1); 0 = not pickable"]
    nums = [d["num_of"].get(s, 0) for s in range(1, 256)]
    for i in range(0, 255, 8):
        L.append("\tdw " + ", ".join(str(x) for x in nums[i:i + 8]))
    L.append("\nCMS_Family::       ; species id -> family number (index id - 1)")
    fam = [d["fam"][s] for s in range(1, 256)]
    for i in range(0, 255, 16):
        L.append("\tdb " + ", ".join(str(x) for x in fam[i:i + 16]))
    L.append("")
    for label, text in STRINGS:
        L.append("%s:\n\tdb %s, $50    ; \"%s\"" % (label, ", ".join("$%02X" % b for b in enc(text)), text))
    OUT.write_text("\n".join(L) + "\n")


def doc(d):
    L = ["# Solo Mode dex (Prism)", "",
         "Generated by `tools/solo_dex.py` from the base ROM's own species, evolution and Legacy tables; do not edit by hand.",
         "Numbers are **national** Pokédex numbers (matched by species name, not by the ROM's own order). Prism's own species",
         "(no national number) get `X001`... in species-id order. Prism has no variant forms, so there is no form list.",
         "Egg and Debug cannot be picked. The family is the set of species connected by the game's own evolution lines",
         "(plus the Legacy pass's added evolutions and the rosters' family table, which joins Sylveon to Eevee).", "",
         "| id | name | internal species id | family |", "|---|---|---|---|"]
    rows = []
    for sid in range(1, 256):
        if sid in NOT_PICKABLE:
            continue
        n = d["num_of"][sid]
        ident = "%04d" % n if n <= 1025 else "X%03d" % (n - 1025)
        root = d["names"][d["members"][d["fam"][sid]][0]]
        rows.append((n, ident, d["names"][sid], sid, root))
    for _, ident, nm, sid, root in sorted(rows):
        L.append("| %s | %s | %d | %s family |" % (ident, nm, sid, root))
    DOC.parent.mkdir(exist_ok=True)
    DOC.write_text("\n".join(L) + "\n")


def main():
    d = build()
    emit(d)
    doc(d)
    print("pickable %d (X ids %d: %s), families %d"
          % (len(d["num_of"]), len(d["xs"]), ", ".join(d["names"][s] for s in d["xs"]), d["nfam"]))


if __name__ == "__main__":
    main()
