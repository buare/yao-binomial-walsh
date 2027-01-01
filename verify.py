"""六爻同構的全部等式，窮舉驗算。只用 Python 標準庫。
Exhaustive checks of every identity in Six Lines, One Structure. Standard library only.

    python verify.py
"""
import re
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

# 約定 Convention: x = 0 = 陰 yin, y = 1 = 陽 yang；左邊是初爻 leftmost letter = bottom line
WORDS = ["".join(w) for w in product("xy", repeat=6)]          # (x+y)^6 不合併 uncollected
B = range(64)
pop = lambda n: bin(n).count("1")
W = [[(-1) ** pop(k & t) for t in B] for k in B]
LINES = [32, 16, 8, 4, 2, 1]


def check(zh, en, ok):
    print("✓" if ok else "✗", zh, "|", en)
    assert ok, en


def times(a, c):
    """(a 的多項式) × (x + c·y)，係數依 y 的次數排  multiply by (x + c*y)."""
    out = [0] * (len(a) + 1)
    for i, v in enumerate(a):
        out[i] += v
        out[i + 1] += c * v
    return out


# 1 名稱 Names: read from index.html, compare with the two trigrams of each hexagram
html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
ring = [s.split("|") for s in re.search(r"const ring='([^']+)'", html)[1].split()]
UP = "乾兌離震巽坎艮坤"
TRI = dict(zip(UP, ["111", "110", "101", "100", "011", "010", "001", "000"]))
TABLE = {  # 下卦 lower trigram -> 八個上卦 upper trigrams, in the order of UP
    "乾": "乾 夬 大有 大壯 小畜 需 大畜 泰", "兌": "履 兌 睽 歸妹 中孚 節 損 臨",
    "離": "同人 革 離 豐 家人 既濟 賁 明夷", "震": "无妄 隨 噬嗑 震 益 屯 頤 復",
    "巽": "姤 大過 鼎 恆 巽 井 蠱 升", "坎": "訟 困 未濟 解 渙 坎 蒙 師",
    "艮": "遯 咸 旅 小過 漸 蹇 艮 謙", "坤": "否 萃 晉 豫 觀 比 剝 坤"}
check("64 卦名與上下卦相符", "all 64 names match their trigrams",
      all(ring[63 - int(TRI[lo] + TRI[u], 2)][0] == n
          for lo, row in TABLE.items() for u, n in zip(UP, row.split())))
wen = {int(r[2]): 63 - c for c, r in enumerate(ring)}
rev = lambda n: int(f"{n:06b}"[::-1], 2)
check("文王序兩兩相綜，不能綜則錯", "King Wen pairs are reversals, or complements if symmetric",
      sorted(wen) == list(range(1, 65)) and
      all(wen[i + 1] == (rev(wen[i]) if rev(wen[i]) != wen[i] else 63 - wen[i]) for i in range(1, 64, 2)))

# 2 展開 Expansion
check("方圖＝(x+y)⁶ 的原序", "square order = expansion order",
      all(int(w.replace("x", "0").replace("y", "1"), 2) == i for i, w in enumerate(WORDS)))
check("圓圖＝(y+x)⁶，序號相加為 63", "circle order = (y+x)^6; positions add to 63",
      ["".join(w) for w in product("yx", repeat=6)] == WORDS[::-1])
check("合併後 1,6,15,20,15,6,1", "collected coefficients are binomial",
      [sum(w.count("y") == k for w in WORDS) for k in range(7)] == [comb(6, k) for k in range(7)])


# 3 Walsh
def tensor(word):
    v = [1]
    for c in word:
        v = [a * b for a in v for b in ((1, 1) if c == "x" else (1, -1))]
    return v


check("x→(1,1)、y→(1,−1) 的張量積就是 Walsh 列", "tensor products of the terms are the Walsh rows",
      [tensor(w) for w in WORDS] == W)
check("H² = 64 I", "H squared = 64 I",
      all(sum(W[a][t] * W[b][t] for t in B) == (64 if a == b else 0) for a in B for b in B))
check("W_k(s⊕t) = W_k(s) W_k(t)", "every row is a character of (Z2)^6",
      all(W[k][s ^ t] == W[k][s] * W[k][t] for k in B for s in B for t in B))
check("每格＝下卦號 × 上卦號", "each sign = lower trigram sign x upper trigram sign",
      all(W[k][t] == (-1) ** pop((k >> 3) & (t >> 3)) * (-1) ** pop((k & 7) & (t & 7)) for k in B for t in B))
check("對面的卦：W_k(63−t) = (−1)^|k| W_k(t)", "opposite hexagrams match or differ by parity of k",
      all(W[k][63 - t] == (-1) ** pop(k) * W[k][t] for k in B for t in B))
check("變號次數恰為 0 到 63", "sign-change counts are exactly 0..63",
      sorted(sum(r[i] != r[i - 1] for i in range(1, 64)) for r in W) == list(B))

# 4 特徵值 Eigenvalues
check("六鄰之和＝(x 數 − y 數) × 原值", "sum over six neighbours = (x's - y's) x value",
      all(sum(W[k][t ^ m] for m in LINES) == (6 - 2 * pop(k)) * W[k][t] for k in B for t in B))


def layered(k):
    poly = [1]
    for m in LINES:
        poly = times(poly, -1 if k & m else 1)
    return poly == [sum(W[k][t] for t in B if pop(t) == j) for j in range(7)]


check("分層和＝(x+y)^(6−k)(x−y)^k 的係數", "layer sums = coefficients of (x+y)^(6-k)(x-y)^k",
      all(layered(k) for k in B))

# 5 對偶 Duality：窮舉 64 卦的全部 2825 個子群 over all 2825 subgroups
subs, new = {frozenset([0])}, {frozenset([0])}
while new:
    new = {S | {s ^ g for s in S} for S in new for g in B if g not in S} - subs
    subs |= new
dual = lambda S: frozenset(k for k in B if all(W[k][h] == 1 for h in S))
count = lambda S: [sum(pop(h) == j for h in S) for j in range(7)]


def macwilliams(S):
    total = [0] * 7
    for j, a in enumerate(count(S)):
        poly = [a]
        for i in range(6):
            poly = times(poly, -1 if i < j else 1)
        total = [u + v for u, v in zip(total, poly)]
    return [Fraction(v, len(S)) for v in total]


check("|C|·|C⊥| = 64 且 C⊥⊥ = C", "sizes multiply to 64, and the double dual is C",
      len(subs) == 2825 and all(len(S) * len(dual(S)) == 64 and dual(dual(S)) == S for S in subs))
check("一把尺在 C 上的總和是 |C| 或 0", "a ruler sums to |C| on C if it is in the dual, else 0",
      all(sum(W[k][h] for h in S) == (len(S) if k in dual(S) else 0)
          for S in (frozenset(9 * a for a in range(8)), frozenset([0, 63])) for k in B))
check("MacWilliams 恆等式", "MacWilliams identity", all(macwilliams(S) == count(dual(S)) for S in subs))


def pairings(left):
    if not left:
        yield []
    for b in left[1:]:
        for rest in pairings([i for i in left[1:] if i != b]):
            yield [(left[0], b)] + rest


def paired(pairs):
    """每一對爻都相同的卦 hexagrams whose paired lines agree."""
    return frozenset(h for h in B if all(f"{h:06b}"[i] == f"{h:06b}"[j] for i, j in pairs))


PAIRS = list(pairings(list(range(6))))
PURE = frozenset(ring.index(r) for r in ring if r[0] in UP)
check("自對偶的卦組恰是六爻的 15 種配對", "self-dual sets are exactly the 15 pairings of six lines",
      len(PAIRS) == 15 and {S for S in subs if dual(S) == S} == {paired(q) for q in PAIRS})
check("八純卦＝依「應」配對（初四、二五、三上）", "pure hexagrams = the yìng pairing 1-4, 2-5, 3-6",
      frozenset(63 - c for c in PURE) == paired([(0, 3), (1, 4), (2, 5)]) and dual(paired([(0, 3), (1, 4), (2, 5)])) == paired([(0, 3), (1, 4), (2, 5)]))
LOWER_KUN = frozenset(range(8))  # 下卦為坤 lower trigram Kūn
check("八純卦兩兩正交，也和自己正交", "pure hexagrams share an even number of yang lines, each with itself too",
      all(pop(9 * a & 9 * c) % 2 == 0 for a in range(8) for c in range(8)))
check("對偶不是錯卦：對偶必含坤", "the dual is not the complement: a dual always contains Kūn",
      all(0 in dual(S) for S in subs) and count(dual(LOWER_KUN)) == [1, 3, 3, 1, 0, 0, 0] != count(LOWER_KUN)[::-1])

# 6 敵與應 Opposed and responding
name = lambda h: ring[63 - h][0]
yd = [[h for h in B if 3 - pop((h >> 3) ^ (h & 7)) == d] for d in (3, 2, 1, 0)]
check("全敵八純卦、全應泰否咸恆損益既濟未濟", "all opposed = pure; all responding = the eight named",
      {name(h) for h in yd[0]} == set(UP) and {name(h) for h in yd[3]} == set("泰 否 咸 恆 損 益 既濟 未濟".split()))
check("全敵 ⊕ 否 = 全應", "pure hexagrams plus Pǐ = all responding", {h ^ 0b000111 for h in yd[0]} == set(yd[3]))


def product_poly(*factors):
    out = [1]
    for f in factors:
        new = [0] * (len(out) + len(f) - 1)
        for i, u in enumerate(out):
            for j, v in enumerate(f):
                new[i + j] += u * v
        out = new
    return out


DI, YING = [1, 0, 1], [0, 2, 0]  # x²+y², 2xy
check("(x+y)⁶ 依敵應展開：8+24+24+8", "(x+y)^6 split by opposed and responding pairs",
      all(count(g) == [comb(3, k) * c for c in product_poly(*[DI] * (3 - k), *[YING] * k)] for k, g in enumerate(yd))
      and [len(g) for g in yd] == [8, 24, 24, 8])
print("\n全部成立 All checks passed.")
