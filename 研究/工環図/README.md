正本（Notion）: このリポジトリの[学校の入口](../../README.md)から LDRT-01 知的工具箱を参照。

# 工環図（こうかんず）

2026-12-31 22:03 JST時点の図版。天乱の着想、共同研究での照合、ルアーによる図示と再現用コード。これは認知負荷に基づく仮説図であり、数学的な網羅性や唯一性は未証明。

![工環図](工環図.svg)

## 収録物

- [工環図.svg](工環図.svg)：8工具、4軸、距離1〜4、周回性を表した編集可能な図。
- [verify.py](verify.py)：図の幾何学的関係、型付きの仮の等式系の計数、確率によるコピーの対照検査、前条件の有限検査を再現するPythonコード。依存パッケージなし。

```sh
python3 verify.py
```

このコードの結果は、コードに記載された有限モデルや仮定の下での結果であって、全ての数学的操作が8工具に一意に分類されるという予想の証明ではない。

## 先行研究を読むための入口

既存の研究と照合するときの公開文献。工環図そのものの出典や、工環図が証明されたことを示すものではない。

- G. Spencer-Brown, *Laws of Form* (1969)：区別、初期算術、代数。
- B. Banaschewski, [On G. Spencer Brown's Laws of Form](https://doi.org/10.1305/ndjfl/1093888028) (1977)：primary algebra とブール代数の等式理論。
- C. A. R. Hoare, [An Axiomatic Basis for Computer Programming](https://doi.org/10.1145/363235.363259) (1969)：前提条件と事後条件。
- G. Pólya, [How to Solve It](https://doi.org/10.1515/9781400828678-004) (1945)：数学的な発見の手。
- I. Lakatos, *Proofs and Refutations* (1976)：証明と反例を通じた仮説の更新。
- T. Fritz, [A synthetic approach to Markov kernels](https://arxiv.org/abs/1908.07021)：コピー、消去、決定性。
- [Kuratowski monoids of n-topological spaces](https://arxiv.org/abs/1508.07703)：閉包と補集合の合成。

## 更新の方針

1. 仮説、定義、確認済みの結果、反例を区別する。
2. 図の説明と数学的な証明を区別する。
3. 図版・検算コードは同じファイルを更新し、版の変遷はコミット履歴で残す。
4. 学校の正本を優先し、このリポジトリを非公開のまま維持する。

先行研究から学び、検証可能な形を次の研究者に渡すための入口。
