# D₄ 型の研究ノート

2026-12-25 / v0.1

[研究方針](00_research_plan.md) の課題に対応する照合箇所と、論文外で使う観察を置く。SL は [sl2-logcy v0.105](https://github.com/uedakazushi/sl2-logcy/tree/10da851b039407141fcb0cd030d8a07874f34e17/papers)、SLM は [sl2-logcy-mirror v0.22](https://github.com/uedakazushi/sl2-logcy-mirror/tree/7073d56d6675b76b8344601a4064e1e477a718e4/papers)。以下はこの版での番号である。

## 単元射を起点にした分類

[SL 第44節](https://github.com/uedakazushi/sl2-logcy/blob/10da851b039407141fcb0cd030d8a07874f34e17/papers/sections/intrinsic-open.tex) の一般点上の同型判定には同稿[第18節](https://github.com/uedakazushi/sl2-logcy/blob/10da851b039407141fcb0cd030d8a07874f34e17/papers/sections/fricke.tex)の捩れた Fricke 表示を使う。第44節の原稿は v0.108 の 8a6da57 でも引用版と同文であることを確認した。元の定理44.11の入力は N ≤ 6 と ℓ = N の両方。N はコンパクト台 Euler 数の負、ℓ は原始単元 t の微分の零スキームの長さ。t の定数倍・逆転のどちらでも零スキームは変わらない。

[主稿第2節](papers/sections/algebraic/defect.tex) の検証では次を分ける。

- **模型**　SL 補題44.5と第7・9・23節。各水平面の鎖をたどる向きを揃える。境界二成分では二本の切断を一つに数えない。半周ずらした展開でベクトルが負になるのは基礎の二成分 (0,0) から始めるため。正規化で枝が離れても部分和の順序を保持する。部分和の射影の内積が異なる節点で正になることが、非正規の場合と周期の極の双方で効く。
- **一つの有限値**　SL [第25・26節](https://github.com/uedakazushi/sl2-logcy/blob/10da851b039407141fcb0cd030d8a07874f34e17/papers/sections/words.tex) の終点表示を各点で独立に使う。先に全有限値で同じ三次式を仮定すると、証明すべき境界退化を落とす。主稿命題2.3の非正規候補では四次式を底の変数で一度割ってから退化を見る。
- **周期**　最大の外部依存は SL [定理31.8](https://github.com/uedakazushi/sl2-logcy/blob/10da851b039407141fcb0cd030d8a07874f34e17/papers/sections/exceptional-deformation.tex) の第44節への適用。端の半安定化と境界支持の豊富束が保たれ、根の対数周期微分が単元になることを確認する。ここを保留しても主稿定理2.1の最初の等号は端の接触を使わない。二つ目の等号では接触があれば右辺から端での接触次数を引く必要がある。内部では SL [定理31.12](https://github.com/uedakazushi/sl2-logcy/blob/10da851b039407141fcb0cd030d8a07874f34e17/papers/sections/exceptional-contact.tex) の局所積分を根系 A,D ごとに追う。
- **整数位相**　[定理4.1](papers/sections/algebraic/integral.tex) は具体式だけを出発点とする。一般ファイバーの D₄ 格子と全空間の三次の交代形式を区別する。曲面 D の H₁ を有理化すると二系列の差が消える。V_y での非自明な二捩れ類は二つの Weierstrass 点の差。V_z では二つの穿孔で既に平方根に分岐がある。
- **一般次数**　[定理5.1](papers/sections/algebraic/moduli.tex) は六点が一般の場合の数で、特別な曲線上での平坦性は主張しない。V_y で二点を順序付きで 0,∞ に固定し残り四点を r₁,…,r₄ とすれば、無限遠候補は p⁴ = r₁r₂r₃r₄ を満たす。一点を 1 に規格化後も一つの r の零で Eisenstein となる。従って順序を全て固定した配置空間上でこの四重被覆は巡回的で連結。分割だけを記録するときは 0 と ∞ の交換が必要である。V_z での四次式の分岐と合わせて、粗モジュライ空間上のモノドロミーは別に調べる。

## ミラーに対する検査

SLM の [第21節](https://github.com/uedakazushi/sl2-logcy-mirror/blob/7073d56d6675b76b8344601a4064e1e477a718e4/papers/sections/d4-modifying.tex) と [第24節の局所化](https://github.com/uedakazushi/sl2-logcy-mirror/blob/7073d56d6675b76b8344601a4064e1e477a718e4/papers/sections/fricke-localization.tex) は、X₆ の同値案、二つの商、数値類の原始性を与える。さらに [定理24.24・注意24.25](https://github.com/uedakazushi/sl2-logcy-mirror/blob/7073d56d6675b76b8344601a4064e1e477a718e4/papers/sections/fricke-mixed.tex) の同値の選び方で実余芯を第一の錐に送る証明案がある。B 側の二つの同値は [定理24.13](https://github.com/uedakazushi/sl2-logcy-mirror/blob/7073d56d6675b76b8344601a4064e1e477a718e4/papers/sections/fricke-kernel.tex) を参照。任意の同値で同じ平面に台が入るとは限らない。

[ミラー稿第2節](papers/d4-logcy-mirror.tex) の代数的な別検査では、J = (s,e)O と二切断を使う。B = O_T のシフトなら、E は全ての M_i の間に同型を与え S は零となる。よって Floer 計算では n = 1 を先に試す。s が零作用するだけで十分としない。原点だけでの完備化から大域的な単射性を推論する場合、重みの軌道が原点に達するかも確認する。自己射の次数上界を使う証明と、SLM 注意24.25 の二頂点での階数比較は別の経路である。

[ミラー稿第3節](papers/sections/mirror/spheres.tex) の三球面の証明では係数 d と単元 t を分ける。a = h = 1 の d 方向の全空間は A³ × Gₘ、正則ファイバーは V。従って六つの thimble の境界が整数基底になる。一方で一つのミラーファイバーへの集中には、交叉グラフが連結な四つを別に選ぶ。六球面が圏を生成するとは言えない。六つは固有対象であり、非固有な余芯の生成は別の問題である。

**巡回ホモロジーの残点**　仮定3.7は非零性だけを要する。HP の次数零は七次元で、この一方向さえ殺せば球面の張る六次元が上限となる。Zhao の局所化と Ganatra の同変写像の比較では同じ負冪を用いない類を保つことを確認する。単に HP の次元が七であることからは仮定は出ない。SLM [補題6.2](https://github.com/uedakazushi/sl2-logcy-mirror/blob/7073d56d6675b76b8344601a4064e1e477a718e4/papers/sections/numerical.tex) の有限切断の議論を補題3.8で分離した。V_z の奇数 Pfaffian はこの仮定に依存しない。

**比較先を探す条件**　アフィン上固有な滑らかな三次元多様体を候補とする場合、異なるファイバーに一枚ずつの曲面を置くだけでは系3.2に反する。同じファイバー内の二つの独立な曲面類と、それらに交わる曲線類を先に調べ、固有対象の Euler 行列を計算する。この制約から特定の解消の存在や一般の非可換ミラーの不存在は結論しない。
