# Midscene.js — 機能・導線・出典

公開資料を確認：2026-12-20。一覧への統合：2026-12-20。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：実行基盤・OSS / 今回、公開資料を確認**

別名・関連名称：Midscene / Midscene.js / Midscene Test

## 今回の確認結果（2026-12-20）

**同日の確認結果を継承**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。

- 今回の再照合に先立って同日に公式資料を確認した記録を継承しました。確認した機能・制約と出典は以下の本文に記載しています。

## 調査範囲

画面を視覚モデルで読み、自然言語の指示からWeb・モバイル・デスクトップを操作するE2Eテスト基盤。JavaScript SDKとMidscene Testを提供し、YAMLの意図とTypeScriptの処理を組み合わせられる。

現行READMEをGitHub connectorで取得し、公式Docsと導入ページを確認。サンプルの公開レポートはリンクを確認したが、配信元を取得できず再生内容は未確認。

## 作業の流れ

- 対象プラットフォームとモデル接続を設定する。
- YAMLまたはSDKで操作、待機、視覚的な検証、情報抽出を記述する。
- 画面を読みながら操作し、実行結果と再生可能なHTMLレポートを保存する。
- 既存のPlaywright Test・Vitest等、または専用のMidscene Testで継続実行する。

## 入力と成果物

### 入力・準備

- 自然言語の目標・操作・検証条件
- モデル接続とAPI利用環境
- Web、ADB、WebDriverAgent等のプラットフォーム接続
- 必要に応じてTypeScript Nodesによるデータ準備・API処理

### 得られる成果物

- 操作・検証・抽出の結果
- Plan・Locate・スクリーンショットを含むHTML replay
- Midscene Testのsummary.json・result.md等の成果物

## 人の担当と比較上の着眼点

- 視覚による判定と決定的な処理を同じテストに混ぜる設計
- Web・モバイル・デスクトップの共通API
- 実行レポートとCI失敗箇所への直接リンク

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

MITライセンスのOSS。モデルAPI、端末・実行環境の費用は別途必要。サイトの試算は参照価格と画像サイズに基づく推定であり、自社テスト1件の実測原価ではない。

## 未確認事項・制約

- 調査は公式Docsと現行READMEの確認。特定アプリでの成功率は未検証。
- モデル・画面・接続環境に依存する。公開ベンチマークの値を個別業務のQA精度へ転用しない。
- 実行基盤としての機能と、要求レビュー・人の承認・リリース判断の運用を分けて比較する。
- Webに残る旧READMEのキャッシュではなく、2026-12-20に取得した現行READMEを採用。

## 画面・動画・デモ

以下は公式の紹介・デモへのリンクです。この調査で新しく収録した実操作の証跡ではありません。

- [Web・iOS・Android等の公式Showcases](https://midscenejs.com/showcases) — 紹介ページ本文と公開レポートへの導線を確認。動画再生は未確認。

- [Web Playgroundの導入ガイド](https://www.midscenejs.com/get-started?platform=web&scene=playground) — 設定ガイド。ブラウザ上ですぐ実行できる公開デモとしては数えない。

## 出典

- [公式リポジトリ](https://github.com/web-infra-dev/midscene)

- [公式ドキュメント](https://www.midscenejs.com/)

- [Midscene Testの実行と成果物](https://www.midscenejs.com/midscene-test/running)

- [導入ガイド](https://www.midscenejs.com/get-started)

- [公開例](https://midscenejs.com/showcases)
