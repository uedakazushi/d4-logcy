# d4-logcy

2026-12-25 / v0.1　日本語研究草稿

最初に [研究方針](00_research_plan.md) と [作業指示](AGENTS.md) を読む。[研究ノート](01_research_notes.md) は外部入力と未解決箇所の照合用。[research-hub](https://github.com/uedakazushi/research-hub) から再開できる。現行資料はこのリポジトリの main で管理する。

## 二つの論文

- [d4-logcy.tex](papers/d4-logcy.tex) は原始単元の一般ファイバーが D₄ 型となる三次元多様体の内在的分類を扱う。分割原稿は [境界の欠損](papers/sections/algebraic/defect.tex)、[N = 7 と最小の欠損例](papers/sections/algebraic/next.tex)、[整数交叉形式](papers/sections/algebraic/integral.tex)、[種数二曲線からの復元](papers/sections/algebraic/moduli.tex)。
- [d4-logcy-mirror.tex](papers/d4-logcy-mirror.tex) は二つの補集合の局所化と [種数二の族の球面・ミラーへの制約](papers/sections/mirror/spheres.tex) を扱う。共通の [文献](papers/references.bib) と [組版設定](papers/d4-common.sty) を使う。各稿を単独で組版できる。

## 内在的認識の結論案

滑らかな連結複素アフィン三次元多様体、反標準 SNC 境界を持つ滑らかな射影コンパクト化、Pic = 0、定数倍を除く単元群が無限巡回、一般ファイバーの第二ホモロジーの根基が階数一、商が負定値 D₄ と仮定する。I は全空間の第三整数ホモロジーの交叉形式。主稿系4.2の系列判定は次の通り。

| 系列 | N = −χ_c | I の有理階数 | I の mod 2 階数 | パラメータ次元 |
| --- | ---: | ---: | ---: | ---: |
| A³ の Fricke 三次曲面の補集合 X₅ | 5 | 0 | 0 | 4 |
| SL₂ の二次式の補集合 X₆ | 6 | 0 | 0 | 5 |
| 種数二、二点を除く V_y | 6 | 4 | 2 | 3 |
| 種数二、二点を除く V_z | 6 | 4 | 4 | 3 |
| 種数二、三点を除く V(c) | 7 | 4 | 4 | 4 |

これは系列を決める。個々の同型類については主稿第1節と定理3.1のパラメータの有限同一視を使う。網羅性は [sl2-logcy の引用版](https://github.com/uedakazushi/sl2-logcy/tree/10da851b039407141fcb0cd030d8a07874f34e17/papers) の模型・周期等を入力とする。具体式の整数交叉形式はこの網羅性に依存しない。

X₆ と X₅ の全 wrapped HMS の証明案は [sl2-logcy-mirror の引用版](https://github.com/uedakazushi/sl2-logcy-mirror/tree/7073d56d6675b76b8344601a4064e1e477a718e4/papers) にある。V_y, V_z のミラー構成は未決。ミラー稿の二曲面の必要条件と、負巡回ホモロジーの仮定3.7を使う非同値性を区別する。両稿とも独立査読、形式検証、先取性の判定は未了。

## 再現

リポジトリ直下で実行する。LuaLaTeX、LuaTeX-ja（ltjsarticle と和文フォント）、amsmath、amsthm、mathtools、geometry、booktabs、hyperref、BibTeX、latexmk を使う。計算は Python 3 と SymPy 1.14.0 で確認した。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/d4-logcy.tex"
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/d4-logcy-mirror.tex"
python3 computations/check.py
```

両稿一括なら `latexmk -norc -r "$PWD/.latexmkrc"`。VS Code ではこのディレクトリを開き、LaTeX Workshop の最初のレシピを使う。PDF と SyncTeX は共に `build/` へ出力する。生成物は Git 管理外。引用先を取得しなくても組版・計算可能。

[検算コード](computations/check.py) はグレブナー基底による臨界長 6,6,7,7、d 方向の二つの判別式と単根性、端の極の組合せ、解消の局所係数、復元の四次式、交叉行列の Smith 標準形を調べる。検算は一般の分類定理や解析的比較を証明するものではない。検査を有効にするため Python の最適化オプションを外す。

2026-12-25 に両稿を上記レシピ相当で組版（主稿15頁、ミラー稿11頁）。未定義参照・引用、組版ログの行幅超過、欠落文字なし。SyncTeX の圧縮ファイル、VS Code 設定の JSON、検算の実行を確認した。VS Code の画面操作は未実施。
