#!/usr/bin/env python3
"""Pokemon Legacy balance pass (user 2026-11-26) on linked Prism ROMs; user 2026-11-28: "write what fits".

usage: python3 -I tools/apply_legacy.py ROM.gbc [ROM2.gbc ...]      (tools/build.sh, after tools/apply_move_best.py)
       python3 -I tools/apply_legacy.py --check BUILT CONTROL [--tamper KIND]
       python3 -I tools/apply_legacy.py --plan CONTROL                 (print what is written and what is left out)
Rows: tools/character_mode/legacy_changes.json (copy of game_plans/legacy_balance_2026-11-26/slices/legacy_prism.json).
Every row asserts the value it replaces. CONTROL = build/prism_cm_nolegacy.gbc (the build before this step = the previous
release byte for byte).

- Moves (84): movepatch layout gbc7 on top of the best-version values (`from` = the best-version `to`). Prism's type 10 is
  Fairy (Togepi line 10/10, Togetic 10/Flying); the shared type_map also votes id 6 Fairy (two moves), and its
  lowest-id rule would write 6, so id 6 is dropped from the map here.
- Stats (213): 24-byte base-stat records at 0x51A0E (byte 0 = species id, then hp atk def spd sat sdf).
- Evolutions + level-up moves: pokecrystal EvosAttacks in bank $10 (EvosAttacksPointers 10:5DEF, 256 bank-local
  pointers; data 10:5FEF..10:7F87; 10:7F87-10:7FFF is $FF, 121 bytes). Evolution entries until 0 (method 5 = 4 bytes,
  6 = location list until $FF then species, $0A = 5 bytes, others 3), then (level, move) pairs until 0, ascending.
  Three pre-evolutions share their evolution's block: Jigglypuff (39) -> Wigglytuff (40), Kadabra (64) -> Alakazam (65),
  Tangela (114) -> Tangrowth (116): the pre-evolution's evolution entries sit right before the other block, whose first
  byte (no evolutions) ends them. A shared list stays shared and gets the rows of both species; where they move the same
  move to different levels or add it at different levels, the earlier level.
  The data is rewritten block by block in the same order and the pointers retargeted; it must end by 10:8000.
  * evolution 'lower' rows (11): the level of the one level entry to that target, in place.
  * evolution 'add' rows: written only where the item can be used from the bag (its ItemEffects entry, 03:66F2 + 2*(id-1),
    is EvoStoneEffect 03:68F2; King's Rock, Metal Coat, Up-Grade, Dubious Disc, Prism Scale answer 03:7665; Metal Coat twice): 6 written
    (4 level, Thunder Stone, Leaf Stone), 6 not.
  * 'earlier' rows (813): re-level one entry, stable re-sort. No growth.
  * 'add' rows (852): 2 bytes each; there is room for ADDS_WRITTEN. Order (user 2026-11-28, the re-pick): moves learnt
    while levelling, Lv2-50, first (lowest level first, then Prism species id, then slice order), then Lv1 (the
    evolve/reminder moves of newer games), then Lv51+. The first release (2026-11-28, e96737c) took the lowest levels
    first, which was 51 Lv1 moves. The rest are left out and listed in tools/character_mode/legacy_left_out.json (the
    change doc reads it).
- Relearner: Moraga's builder lists the mon's and its pre-evolutions' level-up moves at $D003.. with room up to $D073:
  every species' union must stay under 112 (asserted).
--check reads the built ROM back against the control: each row reads its `to` (or, left out, is absent), every list is
the control's list plus exactly those rows and ascending, every other evolution entry and stat is the control's, the
shares hold, and no byte outside the move bytes / stat bytes / bank $10 table+data differs. --tamper KIND breaks one row
of a kind in memory first (run_tests.sh: each must fail)."""
import json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import movepatch

SLICE = ROOT / "tools/character_mode/legacy_changes.json"
LEFT_OUT = ROOT / "tools/character_mode/legacy_left_out.json"
MOVE_TABLE = 0x41263 - 7
STATS = 0x51A0E
STRIDE = 24
STAT_KEYS = ["hp", "attack", "defense", "speed", "specialAttack", "specialDefense"]
BANK = 0x10
PTRS = 0x41DEF                     # 10:5DEF
DATA0, DATA_END = 0x5FEF, 0x8000   # bank-local
ITEM_EFFECTS, STONE_EFFECT = 0xE6F2, 0x68F2
SHARES = {39: 40, 64: 65, 114: 116}
EXPECT = dict(moves=84, stats=213, abilities=0, learn_adds=852, learn_earlier=813, evo=23)
EXPECT_EVO = dict(lower=11, add=6, present=0, unusable_item=6)
ADDS_WRITTEN = 51                  # pinned 2026-11-28 (103 bytes free after the evo adds)
BAND = lambda lv: 0 if 2 <= lv <= 50 else (1 if lv <= 1 else 2)   # the re-pick order (user 2026-11-28)
RELEARN_ROOM = 0x73 - 0x03         # $D003..$D072


def off(local):
    return BANK * 0x4000 + local - 0x4000


def evo_len(r, i):
    m = r[i]
    if m == 6:
        j = i + 1
        while r[j] != 0xFF:
            j += 1
        return j + 2 - i
    return {5: 4, 0x0A: 5}.get(m, 3)


def ptrs(rom):
    return [struct.unpack_from("<H", rom, PTRS + 2 * i)[0] for i in range(256)]


def parse(rom, p):
    """-> (evo entries as bytes, [[level, move]], end offset)"""
    i = off(p)
    ev = []
    while rom[i]:
        n = evo_len(rom, i)
        ev.append(bytes(rom[i:i + n]))
        i += n
    i += 1
    L = []
    while rom[i]:
        L.append([rom[i], rom[i + 1]])
        i += 2
    return ev, L, i + 1


def model(rom):
    P = ptrs(rom)
    order = sorted(set(P))
    blocks = {p: parse(rom, p) for p in order}
    for a, b in SHARES.items():
        pa, pb = P[a - 1], P[b - 1]
        ev_a = blocks[pa][0]
        assert pa + sum(map(len, ev_a)) == pb and rom[off(pb)] == 0, "share %d -> %d not where expected" % (a, b)
    nxt = dict(zip(order, order[1:]))
    for p in order:
        e = blocks[p][2]
        owner = [s for s in SHARES if P[s - 1] == p]
        if p in nxt and not owner:
            assert e == off(nxt[p]), "block %#x ends at %#x, next %#x" % (p, e, off(nxt[p]))
    assert blocks[order[-1]][2] == off(0x7F87)
    return P, order, blocks


def names():
    n = {}
    for line in open(ROOT / "tools/character_mode/prism_species_table.tsv"):
        if line.startswith("#") or not line.strip():
            continue
        i, s = line.rstrip("\n").split("\t")[:2]
        n[int(i)] = s
    return n


def load():
    sl = json.loads(SLICE.read_text())
    for k, n in EXPECT.items():
        assert len(sl[k]) == n == sl["expect"][k], "slice %s: %d rows, want %d" % (k, len(sl[k]), n)
    return sl


def owner(s):
    return SHARES.get(s, s)


def plan(control):
    """-> dict: per species evo entries + per list owner learnset (after the rows), the rows written / left out"""
    sl = load()
    nm = names()
    P, order, blocks = model(control)
    sp_of = {}
    for s in range(1, 257):
        sp_of.setdefault(P[s - 1], []).append(s)
    evos = {s: list(blocks[P[s - 1]][0]) for s in range(1, 257)}
    for a in SHARES:
        pass                                # the sharer's entries are its own (parse stops at the shared 0)
    lists = {}
    for s in range(1, 257):
        o = owner(s)
        if o not in lists:
            lists[o] = [list(e) for e in blocks[P[o - 1]][1]]
    ev = dict(lower=0, add=0, present=0, unusable_item=0)
    unusable = []
    for c in sl["evo"]:
        s = c["hack_id"]
        assert nm[s].lower().replace(" ", "") == c["species"].lower().replace(" ", "").replace("'", "'"), (nm[s], c["species"])
        if c["kind"] == "lower":
            hits = [i for i, e in enumerate(evos[s]) if e[0] == 1 and nm[e[2]].lower() == c["target"].lower()]
            assert len(hits) == 1, "evo lower %s -> %s: %d level entries" % (c["species"], c["target"], len(hits))
            e = evos[s][hits[0]]
            assert e[1] == c["from"], "evo lower %s: ROM L%d, slice L%d" % (c["species"], e[1], c["from"])
            evos[s][hits[0]] = bytes([1, c["to"], e[2]])
            ev["lower"] += 1
            continue
        assert nm[c["target_id"]].lower() == c["target"].lower(), (c["target_id"], c["target"])
        line = bytes([c["method_id"], c["param"], c["target_id"]])
        if line in evos[s]:
            ev["present"] += 1
            continue
        if c["method"] == "item":
            eff = struct.unpack_from("<H", control, ITEM_EFFECTS + 2 * (c["param"] - 1))[0]
            if eff != STONE_EFFECT:
                ev["unusable_item"] += 1
                unusable.append("%s -> %s (%s: item effect 03:%04X, not EvoStoneEffect)" % (c["species"], c["target"], c["param_name"], eff))
                continue
        assert c["method"] in ("level", "item"), c
        evos[s].append(line)
        ev["add"] += 1
    assert ev == EXPECT_EVO, "evo counts %s, want %s" % (ev, EXPECT_EVO)
    # 'earlier': grouped per (list owner, move, from level); a shared list takes the earlier 'to'
    earl = {}
    for c in sl["learn_earlier"]:
        k = (owner(c["hack_id"]), c["move_id"], c["from"])
        earl[k] = min(earl.get(k, 99), c["to"])
    for (o, mv, fr), to in earl.items():
        hits = [e for e in lists[o] if e[1] == mv and e[0] == fr]
        assert len(hits) == 1, "earlier species %d move %d L%d: %d entries" % (o, mv, fr, len(hits))
        hits[0][0] = to
    for o in lists:
        lists[o].sort(key=lambda e: e[0])           # stable
    # adds: grouped per (list owner, move), the earlier level; Lv2-50 first, then Lv1, then Lv51+ (BAND)
    adds = {}
    for i, c in enumerate(sl["learn_adds"]):
        k = (owner(c["hack_id"]), c["move_id"])
        assert all(e[1] != c["move_id"] for e in lists[k[0]]), "add %s %s: already learnt" % (c["species"], c["move"])
        if k not in adds or c["level"] < adds[k][0]:
            adds[k] = (c["level"], k[0], i)
    cand = sorted(adds.items(), key=lambda kv: (BAND(kv[1][0]),) + kv[1])

    def size(L, E):
        n = 0
        for p in order:
            ss = sp_of[p]
            s = ss[0]
            n += sum(map(len, E[s]))
            if s in SHARES:
                continue                             # its block is its entries; the shared block follows
            n += 1 + 2 * len(L[owner(s)]) + 1
        return n

    room = DATA_END - DATA0
    base_size = size(lists, evos)
    free = room - base_size
    take = free // 2
    written, left = cand[:take], cand[take:]
    for (o, mv), (lv, _, _) in written:
        L = lists[o]
        j = max([j + 1 for j, e in enumerate(L) if e[0] <= lv], default=0)
        L.insert(j, [lv, mv])
    assert size(lists, evos) <= room
    # relearner room: own + pre-evolution lists
    pre = {}
    for s in range(1, 257):
        for e in evos[s]:
            pre.setdefault(e[-1], set()).add(s)
    worst = 0
    for s in range(1, 257):
        seen, stack, moves = set(), [s], set()
        while stack:
            t = stack.pop()
            if t in seen:
                continue
            seen.add(t)
            moves |= {e[1] for e in lists[owner(t)]}
            stack += pre.get(t, ())
        worst = max(worst, len(moves))
    assert worst < RELEARN_ROOM, "relearner list %d >= %d" % (worst, RELEARN_ROOM)
    rows_by_key = {}
    for c in sl["learn_adds"]:
        rows_by_key.setdefault((owner(c["hack_id"]), c["move_id"]), []).append(c)
    return dict(sl=sl, P=P, order=order, sp_of=sp_of, evos=evos, lists=lists, ev=ev, unusable=unusable,
                written={k: v[0] for k, v in written}, left={k: v[0] for k, v in left}, rows_by_key=rows_by_key,
                earl=earl, base_size=base_size, free=free, worst_relearn=worst,
                longest=max((len(L), o) for o, L in lists.items()))


def pack(pl):
    out = bytearray()
    newp = {}
    for p in pl["order"]:
        ss = pl["sp_of"][p]
        s = ss[0]
        here = DATA0 + len(out)
        for t in ss:
            newp[t] = here
        out += b"".join(pl["evos"][s])
        if s in SHARES:
            continue
        out += b"\x00" + b"".join(bytes(e) for e in pl["lists"][owner(s)]) + b"\x00"
    assert DATA0 + len(out) <= DATA_END
    return out + b"\xFF" * (DATA_END - DATA0 - len(out)), newp


def type_map(sl):
    tm = dict(sl.get("type_map") or json.loads((ROOT / "tools/character_mode/move_changes.json").read_text())["type_map"])
    assert tm.get("10") == "Fairy" and tm.pop("6") == "Fairy"
    return tm


def apply(path):
    p = Path(path)
    rom = bytearray(p.read_bytes())
    pl = plan(rom)
    sl = pl["sl"]
    rep = movepatch.apply(rom, {"changes": sl["moves"], "type_map": type_map(sl)}, MOVE_TABLE, "gbc7")
    assert rep["deferred"] == 0, rep["deferred_rows"]
    for c in sl["stats"]:
        r = STATS + STRIDE * (c["hack_id"] - 1)
        assert rom[r] == c["hack_id"], "stat record %d at %#x reads id %d" % (c["hack_id"], r, rom[r])
        i = r + 1 + STAT_KEYS.index(c["field"])
        assert rom[i] == c["from"], "stats %s %s: ROM %d, slice %d" % (c["species"], c["field"], rom[i], c["from"])
        rom[i] = c["to"]
    data, newp = pack(pl)
    rom[off(DATA0):off(DATA_END)] = data
    for s in range(1, 257):
        struct.pack_into("<H", rom, PTRS + 2 * (s - 1), newp[s])
    p.write_bytes(rom)
    print("legacy %s: %d move values, %d stats, evo %s, earlier %d rows, adds %d written / %d left out (%d bytes free before "
          "the adds), longest list %s" % (p.name, rep["applied"], len(sl["stats"]), pl["ev"], len(sl["learn_earlier"]),
                                         len(pl["written"]), len(pl["left"]), pl["free"], pl["longest"]))
    return pl


def write_left_out(pl):
    nm = names()
    rows = []
    for k, lv in sorted(pl["left"].items(), key=lambda kv: (kv[1], kv[0])):
        for c in pl["rows_by_key"][k]:
            rows.append(dict(species=c["species"], hack_id=c["hack_id"], move=c["move"], move_id=c["move_id"], level=c["level"]))
    LEFT_OUT.write_text(json.dumps(dict(
        why="Prism bank $10 room (user 2026-11-28: write what fits): adds written lowest level first until 10:8000",
        written=len(pl["written"]), left_out_groups=len(pl["left"]), evo_not_written=pl["unusable"], rows=rows), indent=1) + "\n")


def unstack(built):
    """For tools/apply_move_best.py --check: a ROM carrying the Legacy move rows gets each row's `from` back, so the
    best-version check still pins every byte of the table. A ROM without them is returned as is; a partial set fails."""
    sl = load()
    tm = type_map(sl)
    tids = movepatch.type_ids(tm)
    rows = sl["moves"]
    cur = [movepatch.get(built, "gbc7", MOVE_TABLE, c["hack_move_id"], c["field"], {}) for c in rows]
    to = [movepatch.enc(c, tids, None, "to") for c in rows]
    fr = [movepatch.enc(c, tids, None, "from") for c in rows]
    moved = [i for i in range(len(rows)) if to[i] != fr[i]]
    if not any(cur[i] == to[i] for i in moved):
        return built
    if cur != to:
        raise SystemExit("FAIL Legacy move rows: %d of %d read their 'to'" % (sum(a == b for a, b in zip(cur, to)), len(rows)))
    out = bytearray(built)
    for c in reversed(rows):
        v = movepatch.enc(c, tids, None, "from")
        if c["field"] == "type":
            v = {"Normal": 0}.get(c["from"], v)
        movepatch.put(out, "gbc7", MOVE_TABLE, c["hack_move_id"], c["field"], v, {})
    return bytes(out)


TAMPERS = ("move", "stat", "evo_lower", "evo_add", "earlier", "add", "left_out", "pointer", "stray")


def tamper(rom, kind, pl):
    sl = pl["sl"]
    P = ptrs(rom)
    if kind == "move":
        c = sl["moves"][5]
        movepatch.put(rom, "gbc7", MOVE_TABLE, c["hack_move_id"], c["field"], c["from"], {})
    elif kind == "stat":
        c = sl["stats"][7]
        rom[STATS + STRIDE * (c["hack_id"] - 1) + 1 + STAT_KEYS.index(c["field"])] = c["from"]
    elif kind in ("evo_lower", "evo_add"):
        c = next(c for c in sl["evo"] if c["kind"] == kind[4:] and (kind == "evo_lower" or c["method"] == "level"))
        i = off(P[c["hack_id"] - 1])
        while rom[i]:
            n = evo_len(rom, i)
            if rom[i] == 1 and rom[i + 1] == c["to" if kind == "evo_lower" else "param"]:
                rom[i + 1] = c["from"] if kind == "evo_lower" else c["param"] + 1
                return
            i += n
        raise SystemExit("tamper: no entry")
    elif kind in ("earlier", "add", "left_out"):
        if kind == "earlier":
            (o, mv, fr), lv = next(iter(pl["earl"].items()))
            want = lambda e: e == (lv, mv)
        elif kind == "add":
            (o, mv), lv = sorted(pl["written"].items())[len(pl["written"]) // 2]
            want = lambda e: e == (lv, mv)
        else:                                       # a left-out add sneaks in: replace a written entry with it
            (o, mv), lv = sorted(pl["written"].items())[0]
            (o2, mv2), lv2 = next((k, v) for k, v in pl["left"].items() if k[0] == o)
            want = lambda e: e == (lv, mv)
        ev, L, _ = parse(rom, P[o - 1])
        i = off(P[o - 1]) + sum(map(len, ev)) + 1
        for k in range(len(L)):
            if want(tuple(L[k])):
                if kind == "earlier":
                    rom[i + 2 * k] = fr
                elif kind == "add":
                    rom[i + 2 * k + 1] = 0x01 if mv != 1 else 0x02
                else:
                    rom[i + 2 * k + 1] = mv2
                return
        raise SystemExit("tamper: no list entry")
    elif kind == "pointer":
        a, b = PTRS + 2 * 9, PTRS + 2 * 10
        rom[a:a + 2], rom[b:b + 2] = rom[b:b + 2], rom[a:a + 2]
    elif kind == "stray":
        rom[off(0x7FFF)] ^= 0x01 if rom[off(0x7FFF)] != 0xFF else 0x55
        if rom[off(0x7FFF)] == 0xFF:
            rom[off(0x7FFE)] = 0x00


def check(built, control, kind=None):
    pl = plan(control)
    sl = pl["sl"]
    built = bytearray(built)
    if kind:
        tamper(built, kind, pl)
    bad = []
    tids = movepatch.type_ids(type_map(sl))
    for c in sl["moves"]:
        got = movepatch.get(built, "gbc7", MOVE_TABLE, c["hack_move_id"], c["field"], {})
        want = movepatch.enc(c, tids, None, "to")
        if got != want:
            bad.append("move %s %s: %r, want %r" % (c["move"], c["field"], got, want))
    touched = set()
    for c in sl["moves"]:
        touched.update(movepatch.touched_bytes("gbc7", MOVE_TABLE, c["hack_move_id"], c["field"], {}))
    srows = {}
    for c in sl["stats"]:
        i = STATS + STRIDE * (c["hack_id"] - 1) + 1 + STAT_KEYS.index(c["field"])
        srows[i] = c
        if built[i] != c["to"]:
            bad.append("stat %s %s: %d, want %d" % (c["species"], c["field"], built[i], c["to"]))
    # bank $10: the built table read back species by species against the control's
    P0, _, blocks0 = model(control)
    P1 = ptrs(built)
    order1 = sorted(set(P1))
    if not all(DATA0 <= p < DATA_END for p in P1):
        bad.append("pointer outside 10:%04X-%04X" % (DATA0, DATA_END))
        order1 = []
    for a, b in SHARES.items():
        ev = parse(built, P1[a - 1])[0]
        if P1[a - 1] + sum(map(len, ev)) != P1[b - 1]:
            bad.append("share %d -> %d broken" % (a, b))
    ends = sorted(parse(built, p)[2] for p in order1)
    if ends and ends[-1] > off(DATA_END):
        bad.append("data runs past 10:8000")
    elif ends and any(b != 0xFF for b in built[ends[-1]:off(DATA_END)]):
        bad.append("bytes after the last block are not $FF")
    lower = {(c["hack_id"], c["target"].lower()): c for c in sl["evo"] if c["kind"] == "lower"}
    adds_ok = {(c["hack_id"], bytes([c["method_id"], c["param"], c["target_id"]])) for c in sl["evo"] if c["kind"] == "add"}
    nm = names()
    for s in range(1, 257):
        ev0, L0, _ = blocks0[P0[s - 1]]
        ev1, L1, _ = parse(built, P1[s - 1])
        exp = []
        for e in ev0:
            k = (s, nm.get(e[-1], "").lower())
            if e[0] == 1 and k in lower:
                exp.append(bytes([1, lower[k]["to"], e[2]]))
                if e[1] != lower[k]["from"]:
                    bad.append("control evo %s: L%d" % (k, e[1]))
            else:
                exp.append(e)
        extra = ev1[len(exp):]
        if ev1[:len(exp)] != exp or any((s, e) not in adds_ok for e in extra):
            bad.append("species %d evolutions %s, want %s + Legacy adds" % (s, [e.hex() for e in ev1], [e.hex() for e in exp]))
        if L1 != sorted(L1, key=lambda e: e[0]):
            bad.append("species %d level-up list not ascending" % s)
    n_evo_add = sum(len(parse(built, P1[s - 1])[0]) - len(blocks0[P0[s - 1]][0]) for s in range(1, 257))
    if n_evo_add != EXPECT_EVO["add"]:
        bad.append("%d evolution entries added, want %d" % (n_evo_add, EXPECT_EVO["add"]))
    # learnsets per list owner: the control list, 'earlier' rows re-levelled, written adds present, left-out adds absent
    seen_o = set()
    n_add = 0
    for s in range(1, 257):
        o = owner(s)
        if o in seen_o:
            continue
        seen_o.add(o)
        L0 = [tuple(e) for e in blocks0[P0[o - 1]][1]]
        L1 = [tuple(e) for e in parse(built, P1[o - 1])[1]]
        exp = []
        for lv, mv in L0:
            exp.append((pl["earl"].get((o, mv, lv), lv), mv))
        for (oo, mv), lv in pl["written"].items():
            if oo == o:
                exp.append((lv, mv))
                n_add += 1
        if sorted(L1) != sorted(exp):
            bad.append("species %d list %s, want %s" % (o, sorted(set(L1) ^ set(exp)), "control + rows"))
        for (oo, mv), lv in pl["left"].items():
            if oo == o and any(m == mv for _, m in L1):
                bad.append("species %d: left-out add move %d is in the list" % (o, mv))
    if ADDS_WRITTEN is not None and n_add != ADDS_WRITTEN:
        bad.append("%d adds written, want %d" % (n_add, ADDS_WRITTEN))
    # nothing else changed
    region = range(PTRS, off(DATA_END))
    stray = [i for i in range(len(control)) if built[i] != control[i] and i not in touched and i not in srows
             and not (region.start <= i < region.stop)]
    if stray:
        bad.append("%d stray bytes, first %s" % (len(stray), [hex(i) for i in stray[:6]]))
    return bad, pl, n_add


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--check":
        kind = a[a.index("--tamper") + 1] if "--tamper" in a else None
        built, control = Path(a[1]).read_bytes(), Path(a[2]).read_bytes()
        bad, pl, n = check(built, control, kind)
        for b in bad[:20]:
            print("FAIL", b)
        print("Legacy check%s: %d moves, %d stats, evo %s, %d earlier groups, %d adds written (want %s), %d left out, "
              "longest list %s, relearner worst %d: %d failures (want 0)"
              % (" (tamper %s)" % kind if kind else "", len(pl["sl"]["moves"]), len(pl["sl"]["stats"]), pl["ev"],
                 len(pl["earl"]), n, ADDS_WRITTEN, len(pl["left"]), pl["longest"], pl["worst_relearn"], len(bad)))
        sys.exit(1 if bad else 0)
    if a[0] == "--plan":
        pl = plan(Path(a[1]).read_bytes())
        print("free before adds %d B; adds written %d, left out %d; longest %s; relearner worst %d; evo %s; not written %s"
              % (pl["free"], len(pl["written"]), len(pl["left"]), pl["longest"], pl["worst_relearn"], pl["ev"], pl["unusable"]))
        sys.exit(0)
    pl = None
    for x in a:
        pl = apply(x)
    if pl:
        write_left_out(pl)
