#!/usr/bin/env python3
"""工環図の有限対照検査（2026-12-31）。
条件付きの計数を再現する。8工具の網羅性を証明するコードではない。
正本：https://app.notion.com/p/44707488a0f181529d52c5b8d10b174a
"""
from itertools import product


def ring():
    names = ("逸脱", "無効", "無関係", "消散", "無差別", "具体", "文脈", "抽象")
    axes = ("境界", "条件", "共有", "区別") * 2
    distance = lambda a, b: min((a-b) % 8, (b-a) % 8)
    edges = set()
    for i in range(8):
        a, b = (i-3) % 8, (i+3) % 8
        assert distance(a, b) == 2
        edges.add(tuple(sorted((a, b))))
        assert axes[(i-2) % 8] == axes[(i+2) % 8]
        assert axes[i] == axes[(i+4) % 8]
        print(names[i], "−3:", names[a], "+3:", names[b], "対極:", names[(i+4)%8])
    assert len(edges) == 8


def normal_form_counts():
    # 共104のMに限る。文字列の隣接8規則から既約語を列挙。
    rules = {"NN", "DD", "RR", "EE", "ND", "DN", "NR", "RN"}
    words = {""}
    cumulative = [1]
    for _ in range(5):
        words = {w+c for w in words for c in "NDRE" if not w or w[-1]+c not in rules}
        cumulative.append(cumulative[-1] + len(words))
    totals = []
    for L in (3, 4, 5):
        m = cumulative[L]
        # QQ, XX, XQ, QX. Each has two constants.
        qq, xx, cross = m+2, m+2+1+2*(L-2), cumulative[L-1]+2
        totals.append(qq+xx+2*cross)
    assert totals == [99, 213, 459]
    print("53+8 eq, X/Q form counts:", totals)


def copy_naturality():
    maps = list(product(range(3), repeat=2))
    # values 0,1,2 correspond to probabilities 0,.5,1 for output=1
    same = sum(all(p*(2-p)*(f[1]-f[0])*(h[1]-h[0]) == 0
                   for p in g)
               for g, f, h in product(maps, repeat=3))
    assert same == 549
    print("pair precomposition: pass", same, "fail", 729-same)


def image(rows, p):
    """Support image, bit set p."""
    out = 0
    for i in range(2):
        if p >> i & 1:
            out |= rows[i]
    return out


def wp_rel(rows, q, strict):
    return sum(1 << i for i, r in enumerate(rows)
               if (not strict or r != 0) and r & ~q == 0)


def relation_checks():
    maps = list(product(range(4), repeat=2))
    n = wp_diff = wlp_diff = bot_diff = 0
    for f, g, p, r in product(maps, maps, range(4), range(4)):
        n += 1
        composite = tuple(image(g, z) for z in f)
        a = p & ~wp_rel(composite, r, True) == 0
        b = p & ~wp_rel(f, wp_rel(g, r, True), True) == 0
        wp_diff += a != b
        wlp_diff += (p & ~wp_rel(composite, r, False) == 0) != (
            p & ~wp_rel(f, wp_rel(g, r, False), False) == 0)
        # Add failure point bit 4; extend both maps with absorbing failure.
        F = tuple(z or 4 for z in f) + (4,)
        G = tuple(z or 4 for z in g) + (4,)
        C = tuple(_image3(G, z) for z in F)
        good = all(not (p >> i & 1) or C[i] & ~r == 0 for i in range(2))
        bot_diff += good != b
    assert (n, wp_diff, wlp_diff, bot_diff) == (4096, 110, 0, 0)
    print("relations:", n, "naive wp mismatch", wp_diff,
          "wlp mismatch", wlp_diff, "failure-point mismatch", bot_diff)


def _image3(rows, p):
    out = 0
    for i in range(3):
        if p >> i & 1:
            out |= rows[i]
    return out


def wp_prob(F, q, mass, strict):
    return sum(1 << i for i, r in enumerate(F) if
               (not strict or sum(r) == mass) and
               all(not v or q >> j & 1 for j, v in enumerate(r)))


def sp_prob(F, p):
    out = 0
    for i, row in enumerate(F):
        if p >> i & 1:
            for j, v in enumerate(row):
                if v:
                    out |= 1 << j
    return out


def subprob_checks():
    rows = [(a, b) for a in range(3) for b in range(3-a)]
    maps = list(product(rows, repeat=2))
    n = wd = ld = sd = diff = 0
    for f, g, p, r in product(maps, maps, range(4), range(4)):
        n += 1
        comp = tuple(tuple(sum(row[k]*g[k][j] for k in range(2)) for j in range(2))
                     for row in f)
        a = p & ~wp_prob(comp, r, 4, True) == 0
        b = p & ~wp_prob(f, wp_prob(g, r, 2, True), 2, True) == 0
        wd += a != b
        l = p & ~wp_prob(comp, r, 4, False) == 0
        ld += l != (p & ~wp_prob(f, wp_prob(g, r, 2, False), 2, False) == 0)
        q = sp_prob(f, p)
        s = p & ~wp_prob(f, q, 2, True) == 0 and q & ~wp_prob(g, r, 2, True) == 0
        sd += a != s
        diff += a != l
    assert (n, wd, ld, sd, diff) == (20736, 0, 0, 0, 7580)
    print("subprob:", n, "wp/wlp/sp mismatch:", wd, ld, sd,
          "wp vs wlp difference:", diff)


if __name__ == "__main__":
    ring()
    normal_form_counts()
    copy_naturality()
    relation_checks()
    subprob_checks()
