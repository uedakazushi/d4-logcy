# d4-logcy

2026-12-25 / v0.7　日本語研究草稿（主稿 v0.3、ミラー稿 v0.5.1）

最初に [研究方針](00_research_plan.md) と [作業指示](AGENTS.md) を読む。[研究ノート](01_research_notes.md) は外部入力と未解決箇所の照合用。[research-hub](https://github.com/uedakazushi/research-hub) から再開できる。現行資料はこのリポジトリの main で管理する。

## 三つの論文

[二円錐曲線稿](papers/fricke-pairs.tex)（SLM）は X₆ の全 wrapped HMS（定理21.41）、実領域の像、周期、X₅ への局所化と全 wrapped HMS（定理24.24）の証明案を収める。第21–24節は [SL₂ 楕円型稿](https://github.com/uedakazushi/elliptic-logcy/blob/main/papers/quadric.tex) と通し番号で、E は同稿の参照を示す。種数二の定理10.5は X₆ の全同値を仮定しない。

- [d4-logcy.tex](papers/d4-logcy.tex) は原始単元の一般ファイバーが D₄ 型となる三次元多様体の内在的分類を扱う。分割原稿は [境界の欠損](papers/sections/algebraic/defect.tex)、[N = 7 と最小の欠損例](papers/sections/algebraic/next.tex)、[整数交叉形式](papers/sections/algebraic/integral.tex)、[種数二曲線からの復元](papers/sections/algebraic/moduli.tex)。
- [d4-logcy-mirror.tex](papers/d4-logcy-mirror.tex) は二つの補集合の局所化、[種数二の族の球面](papers/sections/mirror/spheres.tex)、両系列の全 wrapped 圏の非同値性と全 wrapped HMS の証明案を扱う。共通の [文献](papers/references.bib) と [組版設定](papers/d4-common.sty) を使う。各稿を単独で組版できる。

### 分類の証明を読む順序

[第6節](papers/sections/algebraic/fricke-model.tex) の一般点での同型から [第7節](papers/sections/algebraic/fricke-local.tex) の各有限値の表示、[第8節](papers/sections/algebraic/fricke-degree.tex) の判別式へ進む。[第9節](papers/sections/algebraic/ends.tex) で両端の単元射と良い還元を調べ、[第10節](papers/sections/algebraic/critical.tex) で臨界長が N のときの三族を決める。第2節の欠損公式で臨界長の条件を外す。[第11節](papers/sections/algebraic/contact.tex) は節点の独立な変形と導手の二重被覆による別証明。

## 既知の二つの離散角と本研究の問題

[先行研究との比較](01_research_notes.md) に主要文献と公表価値の判断をまとめた。五次元純粋 Sp(2) の離散角 0, π に対する曲線、固有曲面の組 F₆ ∪ F₁ と F₆ ∪ F₀、交点写像の余核 ℤ/2 と 0 は文献に現れる。研究の焦点は、対応する三次元多様体全体と、整数次数付きの全 wrapped 深谷圏を比較することにある。

- [主稿命題5.2](papers/sections/algebraic/moduli.tex) で Li–Yagi の曲線の対合商から完備中心曲線を得る。三次元では別の対合で懸垂を割り、x = ±2 上でアフィン修正する。
- [ミラー稿命題6.5・系6.6](papers/sections/mirror/candidate.tex) で Nam の模型との解析的な局所同型と、Wang の Seifert 錐に対応する特異点の完備局所環を記述する。奇数次の周期的巡回ホモロジーは Nam の全空間で零、本稿の Yθ と Vθ の wrapped 側では一次元。局所模型だけでは全圏を回収できないことが、定理10.5と独立に分かる。

## 内在的認識の結論案

滑らかな連結複素アフィン三次元多様体、反標準 SNC 境界を持つ滑らかな射影コンパクト化、Pic = 0、定数倍を除く単元群が無限巡回、一般ファイバーの第二ホモロジーの根基が階数一、商が負定値 D₄ と仮定する。I は全空間の第三整数ホモロジーの交叉形式。主稿系4.2の系列判定は次の通り。

| 系列 | N = −χ_c | I の有理階数 | I の mod 2 階数 | パラメータ次元 |
| --- | ---: | ---: | ---: | ---: |
| A³ の Fricke 三次曲面の補集合 X₅ | 5 | 0 | 0 | 4 |
| SL₂ の二次式の補集合 X₆ | 6 | 0 | 0 | 5 |
| 種数二、二点を除く V_y | 6 | 4 | 2 | 3 |
| 種数二、二点を除く V_z | 6 | 4 | 4 | 3 |
| 種数二、三点を除く V(c) | 7 | 4 | 4 | 4 |

これは系列を決める。個々の同型類については主稿定理3.1・系6.4・系10.2のパラメータの有限同一視を使う。網羅性は [sl2-logcy の引用版](https://github.com/uedakazushi/sl2-logcy/tree/ed25a0efdfaac918d411d4ce21ff41fcaba45f1c/papers) の模型・周期等を入力とする。具体式の整数交叉形式はこの網羅性に依存しない。

各稿の証明案の独立査読・形式検証・初出性の確定は未了。

## 種数二の全 wrapped 圏

- [第4節](papers/sections/mirror/torus.tex) の定理4.5で、V_y と V_z は整数次数付き ℂ 線形 dg 森田非同値となる。完全トーラスと正の同変理論で負巡回から周期的巡回への非消滅を証明し、固有対象全体の Euler 形式の基本因子を (1,2) と (1,1) に決める。以下の全圏の記述や他稿の HMS には依存しない。
- [第5節](papers/sections/mirror/handles.tex) と [両端の直交性](papers/sections/mirror/ends.tex) に十一余芯、両端の核と中央の商の証明案がある。定理7.6で全圏を二つの同じ圏 C(Q) の C(M) 上のホモトピーファイバー積として表す。二つの制限の対応が系列に依存する。
- [第6節](papers/sections/mirror/candidate.tex) で二つのミラー候補 Y_y, Y_z を構成する。[第7節](papers/sections/mirror/bridge.tex) は McKay 対応と局所化、[定理7.4](papers/sections/mirror/transition.tex) は重みを反転する貼り合わせの分類を扱う。整数格子でどの貼り方がどの系列に対応するかを決める。
- **種数二の両系列の全 wrapped HMS**　[定理10.5](papers/sections/mirror/extension.tex) に、序論のパラメータ条件の下で C(V_y) ≃ Perf(Y_y), C(V_z) ≃ Perf(Y_z) を与える証明案がある。二円錐曲線稿の全圏の同値や実大領域の計算は仮定しない。第2節での X₅ への局所化の条件とは独立である。
- [定理8.3](papers/sections/mirror/center-four.tex) は円板ポテンシャルから巻き数付き中心を決定する。[定理8.4](papers/sections/mirror/six-algebra.tex) は六加群の非可換クレパント解消を与える。[命題8.5](papers/sections/mirror/balls.tex) で四つの消滅円板を同時に分離する。[命題8.6](papers/sections/mirror/small.tex) の四つの実領域を使い、[定理8.9](papers/sections/mirror/direct.tex) で対合が保つ傾斜生成元を構成し、[定理8.10](papers/sections/mirror/deck.tex) で不変代数から C(Q) ≃ Perf(W) を得る。
- [定理9.4・9.5](papers/sections/mirror/central.tex) では中央の商を λ の可逆化と同定し、遷移が中心の重みを反転することを示す。定理10.1の自己同値の延長は [例外鎖と組紐群](papers/sections/mirror/braid.tex) および [退化ファイバー上の相対捩り](papers/sections/mirror/relative-twists.tex) を使う独立の代数的結果。
- [命題8.15](papers/sections/mirror/large-alt.tex) は生成元の一成分を交換し、仮定8.11に列挙した三項複体などの条件を圏内で実現する。これらの対象と実大領域との同一視は未検証。定理10.5はこの別経路を用いない。解析的な移送・巻き付けと大域の貼り合わせの再検査を優先する。

## 再現

リポジトリ直下で実行する。LuaLaTeX、LuaTeX-ja（ltjsarticle と和文フォント）、amsmath、amsthm、mathtools、geometry、booktabs、hyperref、BibTeX、latexmk を使う。計算は Python 3 と SymPy 1.14.0 で確認した。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/d4-logcy.tex"
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/d4-logcy-mirror.tex"
latexmk papers/fricke-pairs.tex
python3 computations/fricke.py
python3 computations/check.py
python3 computations/intrinsic.py
python3 computations/check_mirror.py
```

一括組版には `latexmk -norc -r "$PWD/.latexmkrc"`。VS Code ではこのディレクトリを開き、LaTeX Workshop の最初のレシピを使う。PDF と SyncTeX は共に `build/` へ出力する。生成物は Git 管理外。引用先を取得しなくても組版・計算可能。

[内在的分類の検算](computations/intrinsic.py) は三つの Vieta 対合、四次判別式の 36 例と平方完成、周期の積、三角形の細分、192 個の符号付き置換、次数 5 と 6、種数二の臨界長と導手の局所模型を調べる。[検算コード](computations/check.py) はグレブナー基底による臨界長 6,6,7,7、d 方向の二つの判別式と単根性、端の極の組合せ、解消の局所係数、復元の四次式、Sp(2) の曲線と商の吹き上げ図表、交叉行列の Smith 標準形を調べる。[ミラー側の検算](computations/check_mirror.py) はトーラスへの極限、内外交換、平方完成、標本での六単根、二次拡大、貼り合わせの逆・Jacobian、局所標準形と遷移の整合性、交点行列の基本因子、Vieta 対合、中心の Laurent 式と類群の関係、関係加群の行列、交換の完全列と捩った合成、D₄ 曲面への特殊化、A₃ 横断型の平方完成を調べる。検算は一般の分類定理や解析的比較を証明するものではない。検査を有効にするため Python の最適化オプションを外す。

証明内の小見出しには `d4-common.sty` の `\proofstep{見出し}` を使う。LaTeX の版によって `\paragraph` が証明環境のリスト処理と競合する問題を避けるためである。

2026-12-25 に両稿を空の補助ファイルから上記レシピ相当で組版（主稿16頁、ミラー稿80頁）。未定義参照・引用、組版ログの行幅超過、欠落文字なし。SyncTeX の圧縮ファイル、VS Code 設定の JSON、検算の実行を確認した。VS Code の画面操作は未実施。

二円錐曲線稿の検算は中心、六加群と三項複体、総周数の有限範囲、21壁、Fricke 補集合の余芯と二つの商を扱う。
