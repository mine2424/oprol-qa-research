# Theta（Weight Space Labs） — 機能・導線・出典

公開資料を確認：2026-12-20。一覧への統合：2026-12-20。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：研究・参考技術 / 今回、公開資料を確認**

別名・関連名称：Theta / Weight Space Labs / Weight-Space Labs Theta

## 今回の確認結果（2026-12-20）

**同日の確認結果を継承**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。

- 今回の再照合に先立って同日に公式資料を確認した記録を継承しました。確認した機能・制約と出典は以下の本文に記載しています。

## 調査範囲

ニューラルネットワークの重みを潜在表現に変換し、比較・再構成・最適化を研究するモデル群。モデルを入力として扱う研究であり、アプリの画面を操作するQA製品ではない。

公式発表とREADMEを確認。Notebookの案内を確認したが、実験は実行していない。

## 作業の流れ

- PyTorchモデルの重みと、必要に応じた層・タスクの文脈を入力する。
- encoderで重みを潜在表現へ変換する。
- 潜在表現を比較・最適化し、decoderで重みへ戻す。
- 元モデルと再構成後の品質を個別の評価で確かめる。

## 入力と成果物

### 入力・準備

- PyTorchモデルと重み
- 必要に応じたLAPE・タスク記述
- Thetaのcheckpointと計算環境

### 得られる成果物

- モデルの潜在embedding
- 再構成されたstate_dict
- 研究実験の評価結果

## 人の担当と比較上の着眼点

- 将来の専用モデル最適化に関する研究候補
- 重みの比較・検索・再構成の評価方法
- QAの実行品質・コストへの寄与を別途測る必要

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

コードはMIT。checkpoint固有の条件は各モデルカードを確認する。GPU等の計算費用は別途必要。商用APIや定額QAサービスの価格は確認していない。

## 未確認事項・制約

- 公開実験の結果は対象タスク・モデル・設定の範囲内。QA特化モデルへの適用や推論コスト削減を実証したものではない。
- 公式実験では再構成後の精度が元のモデルを下回る例もある。重みを圧縮できることを品質維持と同一視しない。
- この調査ではモデルの実行、再構成、最適化を再現していない。

## 画面・動画・デモ

以下は公式の紹介・デモへのリンクです。この調査で新しく収録した実操作の証跡ではありません。

- [公式の再現用Notebook](https://github.com/weightspacelabs/theta/tree/main/notebooks) — READMEに記載された研究実験の入口。製品画面・動画の証跡としては数えない。

## 出典

- [公式発表](https://weightspacelabs.ai/theta/)

- [公式コード](https://github.com/weightspacelabs/theta)

- [公開checkpoint](https://huggingface.co/collections/weightspacelabs/theta)

- [Quickstart notebook](https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb)
