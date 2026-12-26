#!/usr/bin/env python3
"""The character in every picture of the player (2026-12-26, src/player_art.asm), live in the shipping ROM.

  all 113 offered characters, outfit 1 chosen (so a stock picture would be the wrong one):
    bike and surf sheets (05:4008, what the engine calls when the player's state changes), the fishing sheet (14:4FF2)
    and the field-move pose (2C:570B): every tile in VRAM = Prism's frame with the character's head, composed again
    here by build_player_art.compose(); battle back picture (3C:4B82), intro / Hall of Fame front picture (3C:4B46) and
    the small map icon (00:22BC): every tile = the committed art
  real screens, three characters: a wild battle opens with the back picture's tiles and colours; the trainer card and
    the Hall of Fame show the portrait in its colours; the naming screen and the town map show the icon in its colours;
    riding, surfing on real water, a real rod cast and a real Cut use the composed tiles
  Character Mode off: each of these draws byte for byte what the control build without the feature draws
usage: test_player_art.py [--tamper]    (--tamper expects the NEXT character's pictures and must FAIL)
"""
import json
import struct
import sys
sys.path[:0] = ["tools", "tools/tests", "tools/character_mode"]
from cmlib import CM
from live_battle import give_mon, open_start_menu, run_script, start_wild
import build_player_art as P
import gblz
import test_live_obstacles as OB
from test_live_obstacles import warp

OFFERED, EXPECT = 113, 113 * 7 + 3 * 14 + 15
STATE = "tools/emu_states/ck9.state"
base = P.BASE.read_bytes()
off = lambda b, a: b * 0x4000 + a - 0x4000
TPL = {"bike": P.grids(gblz.decompress(base, off(0x30, 0x4F95))[0][:384]), "surf": P.grids(gblz.decompress(base, off(0x20, 0x5E5B))[0][:384]),
       "fish": P.grids(base[off(0x28, P.FISH):][:384]), "lift": P.grids(base[off(0x28, P.LIFT):][:128])}
ARMS = {"fish": P.arm_masks(P.outfits(base, P.FISH, 0x180), P.fish_arm, 0), "lift": P.arm_masks(P.outfits(base, P.LIFT, 0x80), P.lift_arm, 1)}
PROG = {"bike": P.BIKE, "surf": P.SURF, "fish": P.FISHP, "lift": P.LIFTP}
rd = lambda f: open(f, "rb").read()


def want(c, man):
    w = rd(f"art/overworld/{c}.2bpp")
    g, m = P.grids(w), None
    m = P.hair_masks(g)
    W = {k: P.raw2bpp(P.compose(TPL[k], g, m, PROG[k], ARMS.get(k))) for k in TPL}
    raw = rd(f"art/portraits/{c}.2bpp")
    pal = lambda f: list(struct.unpack("<4H", rd(f))[1:3])
    W.update(walk=w, back=rd(f"art/player/{c}_back.2bpp"), front=b"".join(raw[(y * 7 + x) * 16:][:16] for x in range(7) for y in range(7)),
             back_col=pal(f"art/player/{c}_back.pal"), front_col=pal(f"art/portraits/{c}.pal"), icon_col=[P.SKIN, P.OBJ[man[c]["palette"]]])
    return W


class Scr(CM):
    def vram(self, bank, a, n):
        return bytes(self.pb.memory[bank, a + i] for i in range(n))

    def halves(self, bank, n):
        return self.vram(bank, 0x8000, n) + self.vram(bank, 0x8800, n)

    def pal(self, a):
        """colours 1 and 2 of a palette in WRAM bank 5"""
        m = self.pb.memory
        return [m[5, a + i] | m[5, a + 1 + i] << 8 for i in (2, 4)]

    def fresh(self, c, outfit=1):
        self.load(STATE)
        self.wb(0xDFD7, outfit)
        self.wb(0xFFDE, 0)                      # no tile animation: it rewrites tile $03 of $9000
        self.set_char(c)

    def until(self, target, frames, **regs):
        """run a routine that waits for a button at its end"""
        try:
            self.call(target, frames=frames, **regs)
        except TimeoutError:
            pass


def units(cm, snap, c):
    """the seven picture loaders, each called as the engine calls it"""
    out = {}
    m = cm.pb.memory
    for st, k in ((1, "bike"), (4, "surf")):
        cm.restore(snap); cm.set_char(c); cm.wb(0xD9A0, st); cm.call((5, 0x4008)); out[k] = cm.halves(1, 0xC0)
    cm.restore(snap); cm.set_char(c); cm.call((0x14, 0x4FF2)); out["fish"] = cm.halves(1, 0xC0)
    cm.restore(snap); cm.set_char(c); cm.call((0x2C, 0x570B)); out["lift"] = cm.halves(1, 0x40)
    cm.restore(snap); cm.set_char(c); cm.call((0x3C, 0x4B82)); out["back"] = cm.vram(0, 0x9310, 576)
    cm.restore(snap); cm.set_char(c); cm.call((0x3C, 0x4B46)); out["front"] = cm.vram(0, 0x9000, 784)
    cm.restore(snap); cm.set_char(c); cm.call((0, 0x22BC)); out["walk"] = bytes(m[6, 0xD000 + i] for i in range(384))
    return out


def screens(cm, c):
    """the real screens; returns {name: (tiles, colours)}"""
    out = {}
    cm.fresh(c); cm.wb(0xDCD7, 0); cm.wb(0xDCD8, 0xFF); give_mon(cm, 25, 20); start_wild(cm, 19, 5)
    for _ in range(900):
        cm.tick()
        if cm.rb(0xD22D) == 1 and cm.rb(0xD206):
            break
    cm.tick(110)
    out["battle"] = cm.vram(0, 0x9310, 576), cm.pal(0xD000)
    cm.fresh(c); cm.wb(0xDCD7, 0); cm.wb(0xDCD8, 0xFF); give_mon(cm, 25, 20); open_start_menu(cm)
    cm.tap("down", 4, 12); cm.tap("down", 4, 12); cm.tap("a", 4, 150)
    out["card"] = cm.vram(0, 0x9000, 784), next((cm.pal(0xD000 + 8 * i) for i in range(1, 8) if cm.rb(0xCDD9 + 20 * 2 + 15) & 7 == i), None)
    cm.fresh(c); cm.until((0x35, 0x4CEF), 420)
    out["hof"] = cm.vram(0, 0x9000, 784), cm.pal(0xD000)
    cm.fresh(c); cm.until((4, 0x5413), 140, b=1, d=0xD4, e=0x7D)
    out["naming"] = cm.vram(0, 0x8000, 0x80), cm.pal(0xD040)
    cm.fresh(c); warp(cm, 30, 6, 10, 10); cm.until((0x23, 0x4DD6), 150)
    out["map"] = cm.vram(0, 0x8100, 0x80), cm.pal(0xD040)
    for k, st, x, y in (("ride", 1, 10, 10), ("water", 4, 5, 3)):
        cm.fresh(c); cm.wb(0xD9A0, st); warp(cm, 30, 6, x, y)
        assert cm.rb(0xD9A0) == st, k
        out[k] = cm.halves(1, 0xC0), None
    # a rod cast facing the water, nothing bites (script 2C:59D3)
    OB.setup(cm, c, [], 0xFF, 5, 4); cm.wb(0xDFD7, 1); cm.tap("up", 2, 20); run_script(cm, 0x2C, 0x59D3); cm.tick(48)
    out["cast"] = cm.halves(1, 0xC0), None
    # Cut on a real tree
    OB.setup(cm, c, [], 0xFF, OB.TREE[0] + 2, OB.TREE[1]); cm.wb(0xDFD7, 1)
    cm.pb.button_press("left"); cm.tick(20); cm.pb.button_release("left"); cm.tick(40)
    hit = []
    cm.pb.hook_register(0x2C, 0x573E, lambda _: hit.append(cm.halves(1, 0x40)), None)
    for _ in range(8):
        cm.tap("a", 4, 60)
    cm.pb.hook_deregister(0x2C, 0x573E)
    out["cut"] = hit[0] if hit else b"", None
    return out


def main():
    tamper = "--tamper" in sys.argv
    man = {int(k): v for k, v in json.load(open("art/overworld/manifest.json")).items()}
    ids = sorted(man)
    assert len(ids) == OFFERED, len(ids)
    fails = checks = 0

    def check(ok, msg, quiet=False):
        nonlocal fails, checks
        checks += 1
        fails += not ok
        if not (ok and quiet):
            print(("ok   " if ok else "FAIL ") + msg)

    exp = lambda c: want(ids[(ids.index(c) + 1) % len(ids)] if tamper else c, man)
    cm = Scr()
    cm.fresh(None)
    snap = cm.snapshot()
    good = dict.fromkeys(("bike", "surf", "fish", "lift", "back", "front", "walk"), 0)
    for c in ids:
        W, G = exp(c), units(cm, snap, c)
        for k in good:
            good[k] += G[k] == W[k]
            check(G[k] == W[k], f"{man[c]['name']}: {k}", quiet=True)
    for k, n in good.items():
        print(f"{k}: {n} of {OFFERED} characters, every tile")
    by = {v["name"]: c for c, v in man.items()}
    for n in ("Misty", "Volkner", "Hilda"):
        c = by[n]
        W, G = exp(c), screens(cm, c)
        icon = W["walk"][:0x40] + W["walk"][0xC0:0x100]
        for k, tiles, col in (("battle", W["back"], W["back_col"]), ("card", W["front"], W["front_col"]), ("hof", W["front"], W["front_col"]),
                              ("naming", icon, W["icon_col"]), ("map", icon, W["icon_col"]), ("ride", W["bike"], None), ("water", W["surf"], None),
                              ("cast", W["fish"], None), ("cut", W["lift"], None)):
            t, p = G[k]
            check(t[:len(tiles)] == tiles, f"{n}: {k}: {len(tiles) // 16} tiles")
            if col:
                check(p == col, f"{n}: {k}: colours {['%04X' % v for v in col]} (got {['%04X' % v for v in p]})")
    cm.stop()
    # Character Mode off = the control build, picture by picture
    res = []
    for rom in ("build/prism_cm.gbc", "build/prism_cm_noplayerart.gbc"):
        x = Scr(rom, rom[:-4] + ".sym")
        x.fresh(None)
        res.append((units(x, x.snapshot(), None), screens(x, None)))
        x.stop()
    for part in (0, 1):
        for k in res[0][part]:
            if k == "cut":
                continue                       # no Cut without a learner when Character Mode is off
            g, w = res[0][part][k], res[1][part][k]
            check(g == w and any(g[0] if part else g), f"Character Mode off: {k} as in the control build")
    ok = checks == EXPECT
    print(f"{checks} checks (want {EXPECT})")
    print("ALL PASS" if ok and not fails else f"FAILED: {fails}")
    sys.exit(0 if ok and not fails else 1)


if __name__ == "__main__":
    main()
