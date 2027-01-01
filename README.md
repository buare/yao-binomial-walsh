# 六爻同構 · Six Lines, One Structure

**中國卦爻傳統與二項式、Walsh 函數的現代表達**
**The Chinese hexagram tradition in the modern language of binomials and Walsh functions**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25858542-blue)](https://doi.org/10.5281/zenodo.25858542)

作者 Author：Chi-Tsung Chen（buare）

六十四卦、(x+y)⁶ 的展開式、64×64 的 Walsh 矩陣，是同一個結構的三種寫法。本專案把三者逐項對上，每一步都寫出計算，也都能用程式驗算。

The 64 hexagrams, the expansion of (x+y)⁶ and the 64×64 Walsh matrix are three notations for one structure. This project matches them term by term, shows every calculation, and checks each one by program.

**互動網頁 Interactive page：** <https://buare.github.io/yao-binomial-walsh/>

也可以下載 [`index.html`](index.html)，用瀏覽器離線打開。可切換中英對照、中文、English。

You can also download [`index.html`](index.html) and open it offline. It switches between side-by-side, Chinese and English.

## 閱讀鏈 · Reading chain

三個專案是同一條線，可以照順序讀，也可以從任何一篇進來。
Three projects, one thread. Read them in order, or enter anywhere.

1. **[六爻同構 Six Lines, One Structure](https://buare.github.io/yao-binomial-walsh/)**（你在這裡 you are here）（[GitHub](https://github.com/buare/yao-binomial-walsh)）<br>語言：六十四卦、(x+y)⁶、Walsh 矩陣，逐項對上<br>The language: 64 hexagrams, (x+y)⁶ and the Walsh matrix, matched term by term
2. **[被遺忘的中國樸素古群論 Group Theory in the Song Dynasty](https://buare.github.io/Group-Theory-in-the-Song-Dynasty/)**（[GitHub](https://github.com/buare/Group-Theory-in-the-Song-Dynasty)）<br>原典：朱熹 1186 年的三十二圖，是一張完整的 64×64 群表<br>The source: Zhu Xi’s 32 charts of 1186, a complete 64×64 group table
3. **[從二項式到週期表的電子 From binomials to the electrons of the periodic table](https://buare.github.io/binomial-yao-orbitals/)**（[GitHub](https://github.com/buare/binomial-yao-orbitals)）<br>物質：同一套展開，用來讀電子軌域、游離能與週期表<br>The matter: the same expansion read as orbitals, ionization energies and the periodic table

## 為什麼公開 · Why this is public

不同的文明用不同的符號，思考過同樣的結構。卦爻用陰陽兩畫，代數用 x 與 y，Walsh 函數用 +1 與 −1。本專案把它們放在同一張桌上，逐項對照，每一步都可以驗算。我們不把古老的寫法當成落後，也不把現代的寫法當成高人一等。這是人類共有的思想，所以公開，人人可用。

Different civilizations have thought about the same structures in different symbols. The hexagrams use broken and solid lines, algebra uses x and y, and Walsh functions use +1 and −1. This project sets them on one table and matches them term by term, with every step open to checking. We do not treat the older notation as backward, nor the modern one as superior. These ideas belong to everyone, so the work is public and free to use.

## 約定 · Convention

| 爻 Line | 字母 Letter | 位元 Bit | Walsh 因子 Factor |
| --- | :---: | :---: | :---: |
| 陰 yin ⚋ | x | 0 | (＋1, ＋1) |
| 陽 yang ⚊ | y | 1 | (＋1, −1) |

最左邊是初爻。方序 k 是六位二進位數，初爻的權重是 32，上爻是 1。這和 [`binomial-yao-orbitals`](https://github.com/buare/binomial-yao-orbitals) 的約定相同。

The leftmost letter is the bottom line. The square position k is the six-bit number in which the bottom line weighs 32 and the top line 1. This is the convention used in [`binomial-yao-orbitals`](https://github.com/buare/binomial-yao-orbitals).

## 一張表對完 · The whole correspondence

| 卦爻 Hexagrams | 二項式 Binomial | Walsh |
| --- | --- | --- |
| 一爻 one line | 一個括號 one bracket (x+y) | 一個二階因子 one 2×2 factor |
| 一卦 one hexagram | 不合併的一項 one uncollected term | 一個函數，矩陣的一列 one function, one matrix row |
| 方圖，坤起 the square, from Kūn | (x+y)⁶ 的原序 in order | 列 0 到 63 rows 0 to 63 |
| 圓圖，乾起 the circle, from Qián | (y+x)⁶ 的原序 in order | 列 63 到 0 rows 63 to 0 |
| 下卦、上卦 lower and upper trigram | (x+y)³ · (x+y)³ | H₈ ⊗ H₈ |
| 陽爻數 number of yang lines, k | 次方 exponents x⁶⁻ᵏyᵏ | 特徵值 eigenvalue 6 − 2k |
| 六爻全變 all six lines flipped | x 與 y 對調 swap x and y | W 乘上 (−1)^|t|，|t| 是 t 的陽爻數 W times (−1)^|t|, where |t| counts yang lines in t |

圓圖的讀法是：左半由乾到復，右半由姤到坤，兩半都從上往下。
The circle is read from the top down on both halves: Qián to Fù on the left, then Gòu to Kūn on the right.

## 走一遍：既濟 · One full example: Jìjì

**1. 卦到項 From hexagram to term**

既濟由初爻到上爻是陽陰陽陰陽陰。 Jìjì reads yang, yin, yang, yin, yang, yin from the bottom.

```text
yxyxyx = 101010
k = 1×32 + 0×16 + 1×8 + 0×4 + 1×2 + 0×1
  = 32 + 8 + 2
  = 42
圓序 circle position = 63 − 42 = 21
合併後 collected: x³y³，同類 20 卦 shared by 20 hexagrams
```

**2. 項到函數 From term to function**

```text
y ⊗ x ⊗ y ⊗ x ⊗ y ⊗ x
→ (＋,−)⊗(＋,＋)⊗(＋,−)⊗(＋,＋)⊗(＋,−)⊗(＋,＋)
W₄₂(t) = (−1)^(t₁+t₃+t₅)
```

**3. 函數到矩陣的一格 From function to one matrix cell**

代入未濟 t = 010101。 Put in Wèijì, t = 010101.

```text
t₁+t₃+t₅ = 0+0+0 = 0
W₄₂(21) = (−1)⁰ = +1
```

**4. 特徵值 Eigenvalue**

把未濟的六爻各翻一次，看函數值變不變。 Flip each line of Wèijì once and see whether the value changes.

```text
翻 flip    1    2    3    4    5    6
字母 letter y    x    y    x    y    x
新值 value −1   +1   −1   +1   −1   +1
總和 sum = 0 = (3 − 3) × (+1)
```

x 有三個，y 有三個，特徵值是 3 − 3 = 0。 Three x's and three y's give the eigenvalue 3 − 3 = 0.

## 為什麼是同一個結構 · Why it is one structure

六爻逐爻相加，同則陰、異則陽，64 卦就成為群 (Z₂)⁶。Walsh 函數是這個群的特徵：

Add hexagrams line by line, same giving yin and different giving yang, and the 64 form the group (Z₂)⁶. The Walsh functions are its characters:

$$W_k(s\oplus t)=W_k(s)\,W_k(t),\qquad W_k(t)=(-1)^{k_1t_1+\cdots+k_6t_6}$$

群一定，特徵表就跟著定，差別只在列與行怎麼排。方圖和圓圖是其中兩種排法。

Fix the group and its character table is fixed; only the ordering of rows and columns is free. The square and the circle are two such orderings.

符號會換，結構不換。《九章算術》的方程術用算籌做消元，和後來的高斯消去法是同一個算法，道理相同。

Notation changes; structure does not. In the same way, the *fangcheng* procedure in the *Nine Chapters on the Mathematical Art* eliminates unknowns with counting rods, and it is the same algorithm later called Gaussian elimination.

## 對偶：每一卦是點，也是尺 · Duality: point and ruler

當作位置，一卦是群 G＝(Z₂)⁶ 裡的一個點；當作 Walsh 函數，它是一把量全部 64 卦的尺。選定六爻的座標以後，兩邊是同一個群：

As a position, a hexagram is a point of G = (Z₂)⁶. As a Walsh function it is a ruler that measures all 64. Once the six lines are fixed as coordinates, the two sides are the same group:

$$G\cong\widehat G$$

取一組對加法封閉的卦 C，量它們全部得 ＋1 的尺，合稱 C 的對偶 C⊥。兩者卦數相乘恆為 64。

Take a set C of hexagrams closed under addition. The rulers that read +1 on all of C form its dual C⊥, and the two sizes always multiply to 64.

| C | C⊥ | 卦數 Sizes |
| --- | --- | :---: |
| 坤、乾 Kūn, Qián | 陽爻數為偶的卦 hexagrams with an even number of yang lines | 2 × 32 |
| 下卦為坤 Kūn below（方圖第一橫排 first row） | 上卦為坤 Kūn above（方圖第一直排 first column） | 8 × 8 |
| **八純卦 the eight pure hexagrams** | **八純卦自己 themselves** | 8 × 8 |

**為什麼八純卦自對偶 Why the pure hexagrams are self-dual**

```text
純卦 pure hexagram = (a, a)，尺 ruler = (u, v)
a·u + a·v = a·(u⊕v)
對每個 a 都是偶數 even for every a  ⇔  u⊕v = 000  ⇔  u = v
```

從展開式也算得出來。把 x 換成 x+y、y 換成 x−y，再除以卦數（MacWilliams 恆等式）：

The expansion gives the same answer. Replace x by x+y and y by x−y, then divide by the size of the set (the MacWilliams identity):

```text
八純卦 pure:  x⁶ + 3x⁴y² + 3x²y⁴ + y⁶ = (x²+y²)³
代換 substitute: ((x+y)²+(x−y)²)³ = (2x²+2y²)³ = 8(x²+y²)³
除以 8 divide by 8: (x²+y²)³
```

這些式子是點名簿，只數各層有幾卦，不是拿來相乘的向量。正交要拿卦和卦去量：共同的陽爻有偶數個，就是正交。算術是模 2，所以一卦可以和自己正交：

These expressions are head counts of each layer, not vectors to be multiplied. Orthogonality is tested hexagram against hexagram: an even number of shared yang lines. The arithmetic is modulo 2, so a hexagram can be orthogonal to itself:

```text
離 Lí 101101 · 坎 Kǎn 010010 = 0 ≡ 0 (mod 2)
離 Lí 101101 · 離 Lí  101101 = 1+0+1+1+0+1 = 4 ≡ 0 (mod 2)
```

把 x、y 的指數對調則是陰陽全反，得到錯卦，不是對偶。
Swapping the exponents of x and y flips every line; it gives the complementary hexagrams, not the dual.

**自對偶與「應」 Self-duality and *yìng***

八純卦初與四同、二與五同、三與上同，這三對正是易學所說的「應」。六爻兩兩配對共有 5×3×1 = 15 種，每一種給出一組自對偶的八個卦，此外再沒有別的自對偶組。八純卦是依「應」配對的那一組。

In the pure hexagrams line 1 matches 4, line 2 matches 5 and line 3 matches 6, the pairs the Yijing tradition calls *yìng* (correspondence). Six lines can be paired in 5×3×1 = 15 ways. Each gives a self-dual set of eight, and there are no others. The pure hexagrams are the set that follows *yìng*.

**敵與應 Opposed or responding**

一對應位的爻，同性叫「敵應」，一陰一陽叫「相應」。《艮·彖傳》：「上下敵應，不相與也。」這兩種情形，正好把 (x+y)² 拆成兩半：

A corresponding pair of two like lines is opposed (*díyìng*); one yin and one yang respond to each other (*xiāngyìng*). The two cases split (x+y)² in half:

```text
(x+y)² = (x²+y²) + 2xy
       = 敵 opposed + 應 responding
(x+y)⁶ = (x²+y²)³ + 3(x²+y²)²(2xy) + 3(x²+y²)(2xy)² + (2xy)³
   64  =    8     +       24       +       24       +   8
```

| 三對應位 Three pairs | 卦 Hexagrams |
| --- | --- |
| 全敵 all opposed | 乾 坤 震 巽 坎 離 艮 兌（八純卦 the pure hexagrams） |
| 全應 all responding | 泰 否 咸 恆 損 益 既濟 未濟 |

八純卦逐卦加上否（000111），上卦三爻全翻，全敵就變成全應。例如離 101101 ⊕ 否 000111 = 101010 既濟。

Adding Pǐ (000111) to a pure hexagram flips its upper trigram and turns all opposed into all responding. For example Lí 101101 ⊕ Pǐ 000111 = 101010 Jìjì.

## 通往物理 · A road to physics

令 x = e^β、y = e^−β，展開式就一次列出全部特徵值與重數：

Put x = e^β and y = e^−β, and the expansion lists every eigenvalue with its multiplicity:

$$(e^{\beta}+e^{-\beta})^6=e^{6\beta}+6e^{4\beta}+15e^{2\beta}+20+15e^{-2\beta}+6e^{-4\beta}+e^{-6\beta}$$

指數是特徵值，係數是重數。這是六個獨立兩態系統的配分函數，一爻一個系統。各爻若互相影響，要另外加上成對的項，那時特徵值就不再只看陽爻數。

Exponents are eigenvalues and coefficients are multiplicities. This is the partition function of six independent two-state systems, one per line. If the lines interact, pair terms have to be added, and the eigenvalue no longer depends on the number of yang lines alone.

電子軌域與週期表的應用，見姊妹專案 [`binomial-yao-orbitals`](https://github.com/buare/binomial-yao-orbitals)。
For electron orbitals and the periodic table, see the companion project above.

## 原圖出處 · Source of the chart

本專案對照的圓圖與方圖，見朱熹《易學啟蒙》，題為「伏羲六十四卦圖」，傳統上歸於邵雍的先天學。「伏羲」是傳統的託名。

The circle and square used here appear in Zhu Xi's *Yixue Qimeng* (Introduction to the Study of the Changes) under the title "Fuxi's Chart of the 64 Hexagrams". Tradition assigns them to Shao Yong's *xiantian* ("before Heaven") learning. The name Fuxi is a traditional attribution.

圖的作者有不同說法：

There are several views on who made the chart:

- **邵雍 Shao Yong**：最通行，朱熹即持此說。 The most common view, held by Zhu Xi.
- **陳摶 Chen Tuan**：朱震記載的傳承是陳摶、种放、穆修、李之才、邵雍，但沒有寫明圖的內容。 Zhu Zhen records a line of transmission from Chen Tuan through Chong Fang, Mu Xiu and Li Zhicai to Shao Yong, without describing the chart.
- **朱熹定型 Given its form by Zhu Xi**：陳峴認為文獻無法確認圖出自邵雍或陳摶，應歸於朱熹（[論文](https://www.rujiazg.com/article/20008)）。 Chen Xian argues that the texts confirm neither Shao Yong nor Chen Tuan, and credits Zhu Xi.
- **清初的質疑 Early Qing criticism**：胡渭《易圖明辨》把先天圖連到《參同契》與內丹，視為《易》外別傳（[論文摘要](https://www.airitilibrary.com/Article/Detail/10132422-201609-201702240016-201702240016-159-221)）。 Hu Wei traces it to the *Cantong qi* and inner alchemy, a tradition outside the *Changes* proper.

排法所依的「一分為二，二分為四」以至六十四，見邵雍《觀物外篇》（[論文](https://www.rujiazg.com/article/22305)）；這就是 (x+y)ⁿ 每乘一次，項數加倍。

The rule behind the order, one divides into two, two into four, and so on to sixty-four, is in Shao Yong's *Guanwu waipian*. It is the doubling of terms each time (x+y)ⁿ gains a factor.

這張圖不是《周易本義》卷首的「卦變圖」，也不是《易學啟蒙·考變占》的三十二幅變占圖（[圖目考辨](http://www.guoxue.com/article/guoyu/007.htm)）。

It is not the hexagram-change chart at the front of Zhu Xi's *Zhouyi Benyi*, nor the 32 divination charts in the last part of *Yixue Qimeng*.

## 驗算 · Verify

```bash
python verify.py
```

只用 Python 標準庫，把上面每一條等式在 64 卦上窮舉一遍，也核對網頁裡的卦名與文王序。

It needs only the standard library. It checks every identity above exhaustively over the 64 hexagrams, and also checks the names and King Wen numbers used in the page.

## 檔案 · Files

| 檔案 File | 內容 Contents |
| --- | --- |
| [`index.html`](index.html) | 中英對照互動網頁 bilingual interactive page |
| [`verify.py`](verify.py) | 窮舉驗算 exhaustive checks |
| [`CITATION.cff`](CITATION.cff) | 引用資訊 how to cite |
| [`LICENSE`](LICENSE) | MIT |

## 引用 · Cite

> Chen, Chi-Tsung (2027). *六爻同構 Six Lines, One Structure* (1.1.0). Zenodo. https://doi.org/10.5281/zenodo.25862047

[10.5281/zenodo.25858542](https://doi.org/10.5281/zenodo.25858542) 永遠指向最新版。[10.5281/zenodo.25862047](https://doi.org/10.5281/zenodo.25862047) 固定是 1.1.0 版，[10.5281/zenodo.25858543](https://doi.org/10.5281/zenodo.25858543) 固定是 1.0.0 版。

The first DOI always resolves to the latest version; the others are fixed to versions 1.1.0 and 1.0.0.

## 授權 · License

MIT © 2026 buare
