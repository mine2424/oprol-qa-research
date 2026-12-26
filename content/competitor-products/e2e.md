# e2e — 機能・導線・出典

公開資料を再確認：2026-12-26。一覧への追加：2026-12-20。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：実行基盤・OSS / 公開資料を確認済み**

別名・関連名称：e2e.com / e2e-inc/e2e

## 今回の確認結果（2026-12-26）

**記載を更新**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。

- 2026-12-22の公式記事で、decisionExecutorを使い、操作・対象選択をTypeSafe Jev、入力文字列の生成を別モデルに分担する構成を確認。既存製品への追加情報として扱う。

## 調査範囲

TesterArmy の終了告知から確認した同じチームの後継・関連プロジェクト。TypeScript の E2E テストで、決定的な locator・assertion と自然言語のエージェント操作を組み合わせる OSS runner。ローカル環境・自分の CI で Web と mobile を検証する。

公式 e2e.com の説明と TesterArmy の終了・後継案内を確認。GitHub URL は公式サイトからのリンクを確認したもの。リポジトリの独立監査・インストール・製品内実行・新規収録は行っていない。 2026年12月26日は公式のSystem Oneモデル記事を追加確認。既存の全機能・料金を同日に再検証したものではない。

## 作業の流れ

TypeScript に locator・assertion と agent の目標を記述 → ローカルまたは CI で Web／mobile を操作 → 結果・証跡を確認 → 再現テストで問題を確かめる。検証済みの agent.act の操作は cache から再生できるが、agent.assert／waitFor／extract はモデルで評価する。 2026年12月22日の公式記事では、decisionExecutorで操作・対象選択を決定モデル、入力文字列の生成を別モデルへ分担する構成を紹介している。

## 入力と成果物

### 入力・準備

- TypeScript のテストと期待値
- Web の browser 環境、または iOS／Android の simulator・emulator・実機
- 利用するモデルと API 設定、対象アプリ・認証・テストデータ

### 得られる成果物

- ローカル／CI で保有・実行するテストコード
- 実行結果、JSON、screenshots、traces、logs
- 探索で見つけた問題の期待値・観測結果・再現手順
- 再現を確かめる失敗テスト

## 人の担当と比較上の着眼点

- 既存 TesterArmy の手順を TypeScript へ移すコスト
- 決定的な assertion とモデルを使う評価の分担
- ローカル・CI・端末・モデルの運用責任と費用

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

公式は Apache 2.0 の OSS と案内。フレームワーク自体と、別途必要なモデル API・端末・CI の費用を分ける。モデル・実行基盤を含む一律の無料サービスではない。

## 未確認事項・制約

- 今回の更新調査で判明した TesterArmy の後継・関連製品として追加。既存 TesterArmy の利用契約や証跡をこの製品へ置き換えない。
- TesterArmy は e2e への自動移行はなく TypeScript への書き直しが必要と案内する。
- 確認できた具体的なセットアップは Web と mobile。トップの broader desktop 表現だけで任意の native desktop に全面対応と断定しない。
- agent.act の cache と、常に live 評価する agent.assert／waitFor／extract を区別する。
- 公式サイト・終了告知の公開説明のみ確認。コードをインストール・実行したり、モデルへ接続したりしていない。
- System Oneモデルの記事は著者が作成した9件のE2Eテストでの比較。全アプリでの速度・費用・成功率の優位を保証するものではない。

## 画面・動画・デモ

製品内画面・操作動画は未収録です。公開資料の記述から実操作の成功や品質の判定精度を推定しません。

## 出典

- [e2e 公式サイト](https://e2e.com/)

- [公式サイトから案内された GitHub リポジトリ](https://github.com/e2e-inc/e2e)

- [TesterArmy 公式終了告知・後継案内](https://tester.army/)

- [System Oneモデルをe2eで使う公式記事（2026-12-22）](https://e2e.com/blog/system-one-models-with-e2e)

## 関連する比較対象

[TesterArmy（終了予定と移行条件）](testerarmy.md)
