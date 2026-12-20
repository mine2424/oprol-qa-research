# NVIDIA NOCA — 機能・導線・出典

公開資料を確認：2026-12-20。一覧への統合：2026-12-20。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：研究・参考技術 / 今回、公開資料を確認**

別名・関連名称：NVIDIA NOCA / NOCA Lite / NOCA / NVIDIA Open Computer Agent

## 今回の確認結果（2026-12-20）

**同日の確認結果を継承**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。

- 今回の再照合に先立って同日に公式資料を確認した記録を継承しました。確認した機能・制約と出典は以下の本文に記載しています。

## 調査範囲

デスクトップ、ブラウザ、ターミナルを扱うエージェントの実験用ツールキット。Planner・Executor・Assessorを分け、モデルを変えながら隔離した対象環境で実行し、承認や行動記録を調べる。

公式リポジトリの現行READMEを確認。VM起動・エージェント実行・実験の再現は行っていない。

## 作業の流れ

- CLIで対象VMまたはSSH接続先と操作サービスを用意する。
- OpenShellのエージェント用sandboxを作り、対象マシンへ接続する。
- Plannerが手順を決め、Executorが画面・ブラウザ・ターミナルを操作し、Assessorが結果を評価する。
- タスク状態・イベント・承認要求・成果物を保存し、CLIで確認する。

## 入力と成果物

### 入力・準備

- 自然言語のタスク、入力ファイル、期待結果
- 対象VMまたはSSH接続先
- PlannerとExecutorに使うOpenAI互換モデル接続
- ツール許可、sandbox policy、必要に応じたMCP接続

### 得られる成果物

- タスクの回答・成果物
- 実行イベント・行動記録・ログ
- 承認・入力要求の記録とタスク状態

## 人の担当と比較上の着眼点

- 計画・実行・評価の役割分離
- モデルを切り替えた比較実験
- 操作対象の隔離と、行動・承認・成果物の追跡

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

NVIDIA作成コードはApache-2.0。モデルの重みは付属せず、モデル推論・VM等の費用は別途。マネージドQAサービスとしての価格は確認していない。

## 未確認事項・制約

- 公式READMEがexperimental toolkitと明記する研究用基盤。商用QA SaaSや品質保証サービスとして数えない。
- エージェントsandboxと操作対象マシンは別物で、対象側は対象ユーザーのセッションを操作する。
- 公開デモは個別の実験例。再生動画や単一タスクの成功を一般的なQA精度としない。
- 公式からリンクされたOSWorld tracesにはアクセス制限があり、記録全体を検証していない。

## 画面・動画・デモ

以下は公式の紹介・デモへのリンクです。この調査で新しく収録した実操作の証跡ではありません。

- [8台のVM・8つのsandboxを並列実行するCLIデモ](https://github.com/user-attachments/assets/e2138b01-bcf1-4cb4-9120-080ea8edf0b7) — 公式READMEの埋め込み動画URLと説明を確認。動画ファイルの再生は未検証。

- [写真の撮影場所を調べる公式デモ](https://github.com/user-attachments/assets/2f68761d-dc42-4a77-93a1-262c21661948) — 公式READMEの埋め込み動画URLと説明を確認。新規実行の証跡ではない。

## 出典

- [公式リポジトリ](https://github.com/NVIDIA/NOCA)

- [公式ドキュメント](https://nvidia-noca.docs.buildwithfern.com/noca/docs/overview)

- [再現可能な実験例](https://github.com/NVIDIA/NOCA/tree/main/examples/demos)

- [公式の構成説明](https://github.com/NVIDIA/NOCA/blob/main/docs/architecture.md)

- [OpenShell](https://github.com/ai-openshell/openshell)

## 関連する比較対象

[OpenShell](openshell.md)
