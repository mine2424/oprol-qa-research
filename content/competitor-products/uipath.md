# UiPath Autonomous Testing — 機能・導線・出典

公開資料を確認：2026-12-20。一覧への統合：2026-12-20。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：AIテスト・回帰 / 今回、公開資料を確認**

別名・関連名称：UiPath Test Cloud / UiPath Autonomous Testing / UiPath Autonomous Exploration

## 今回の確認結果（2026-12-20）

**同日の確認結果を継承**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。

- 今回の再照合に先立って同日に公式資料を確認した記録を継承しました。確認した機能・制約と出典は以下の本文に記載しています。

## 調査範囲

UiPath Test CloudのAutonomous Explorationは、要件、チャーター、ユーザーストーリーを起点に探索を行う機能。事前に固定したテストスクリプトを用意せず、同じセッション内で学習、テスト設計、実行を進めるとDocsは説明する。利用者は制限時間や追加指示を指定し、探索中に一時停止や誘導ができる。結果は構造化された発見事項のレポートとして扱われる。公開Docsの具体的な実行対象は単一のWebサイトで、desktopアプリは対象外である。

UiPathのAutonomous Exploration公開Docsで機能・前提条件・実行制限を確認。ライセンスページへの公式導線を確認したが、見積もりやアカウント別消費条件は確認していない。

## 作業の流れ

- 要件等から探索を作成し、時間・対象サイト・追加指示・認証を設定する。
- Cloud Robot等で時間制限付きの探索を実行し、必要時に人が誘導する。
- 構造化された発見事項をレビューする。

## 入力と成果物

### 入力・準備

- 要件、探索チャーター、ユーザーストーリー
- 対象Webサイトと実行環境
- 追加指示・時間制限
- Orchestrator assets等を通した認証設定

### 得られる成果物

- 探索セッションの結果
- 構造化された発見事項のレポート
- 必要に応じて確認できる実行中のライブ表示

## 人の担当と比較上の着眼点

- 要件から探索へ進める入力形式
- 人が探索中に誘導できる操作
- テスト管理と探索実行の結び付き

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

Test Cloud専用で、App Test Platform Units bundle（SKU TSTPLTU1K）およびTestManager.AutonomousTestingの権限が必要とDocsに記載。公開情報から契約金額は確定できず要確認。

## 未確認事項・制約

- 現行Docsの具体的な対象範囲は単一Webサイト。desktopアプリはサポート外。
- 同一要件では一度に1探索。ブラウザは実行マシンの既定設定が使われ、選択を個別設定できない。
- serverless実行には10〜15分の上限があり、超過で失敗するとの制約がある。
- 実行対象の広さを説明する宣伝表現より、Docsの具体的な制限を優先した。自前実行は未実施。

## 画面・動画・デモ

製品内画面・操作動画は未収録です。公開資料の記述から実操作の成功や品質の判定精度を推定しません。

## 出典

- [Autonomous Exploration公式Docs](https://docs.uipath.com/test-manager/automation-cloud/latest/user-guide/autonomous-exploration)

- [ライセンスと消費量の公式Docs](https://docs.uipath.com/test-manager/automation-cloud/latest/user-guide/licensing-and-consumption-for-autonomous-testing)
