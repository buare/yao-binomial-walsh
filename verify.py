"""六爻同構的全部等式，窮舉驗算。只用 Python 標準庫。
Exhaustive checks of every identity in Six Lines, One Structure. Standard library only.

    python verify.py
"""
import re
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
print("\n全部成立 All checks passed.")
