# Android Journeys（Android Studio／CLI） — 機能・導線・出典

公開資料を確認：2026-12-26。一覧への追加：2026-12-26。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：AIテスト・回帰 / 公開資料を確認済み**

別名・関連名称：Journeys for Android Studio / Android CLI Journeys / Google Journeys

## 今回の確認結果（2026-12-26）

**追加対象を確認**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。

- 未掲載の対象として追加。機能・提供条件は公式公開情報に基づき、実行検証とは区別しています。

## 調査範囲

自然言語で書いたAndroidのE2Eフローと期待結果を、選択したAIエージェントが実機・エミュレーター上で実行するGoogleの検証機能。StudioとCLIから利用する。

公式の公開説明・文書を確認。インストール、製品内の実行、独立した性能評価は行っていない。

## 作業の流れ

自然言語の操作と期待結果をjourneyファイルに記述 → エージェントがアプリを起動して端末を操作 → 見えている結果を検証 → ステップごとの結果・コマンド・スクリーンショットを報告する。

## 入力と成果物

### 入力・準備

- 対象Androidアプリと接続端末・エミュレーター
- 自然言語の操作・期待結果を含む.journey.xml
- Android StudioまたはAndroid CLIと、利用するAIエージェント

### 得られる成果物

- Journey全体と各ステップの合否
- 実行コマンドとエージェントのコメント
- スクリーンショットへのリンクを含むレポート

## 人の担当と比較上の着眼点

- 自然言語の期待結果と視覚的な検証
- Android開発環境に統合された作成・実行・報告
- CLIによる継続実行と未対応操作

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

参照したJourneys公式ページに独立した定額料金はない。選択するエージェントの契約・推論利用、端末・CIの費用と条件は別途確認する。

## 未確認事項・制約

- 対象はAndroid。Web／iOS／任意のデスクトップアプリへ同一機能が提供されるとは記載していない。
- Studio Rabbit 3以降のエージェント実行と、Rabbit 2以前のStudio Labs／AGPテストスイート方式を区別する。
- 公式は複数指ジェスチャーを未対応、数量のカウントを不安定になり得る機能と記載。
- CLIでCI/CDに組み込めることと、任意の対象で無人・安定実行できることは別。実行検証は未実施。

## 画面・動画・デモ

製品内画面・操作動画は未収録です。公開資料の記述から実操作の成功や品質の判定精度を推定しません。

## 出典

- [Journeys for Android Studio](https://developer.android.com/studio/gemini/journeys)

- [Android CLI support for Journeys](https://developer.android.com/tools/agents/android-cli/journeys)

- [Android CLIの概要](https://developer.android.com/tools/agents/android-cli)
