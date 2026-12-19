# Applitools Autonomous — 機能・導線・出典

公開資料を確認：2026-12-20。一覧への統合：2026-12-20。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：AIテスト・回帰 / 今回、公開資料を確認**

## 調査範囲

Webテストをページ巡回、操作録画、自然言語から作成するApplitoolsの製品。ホームページ、URL一覧、sitemapから視覚チェック付きの初期テストを作り、録画した操作を編集可能な文章の手順へ変換できる。Visual AIによる画面確認に加え、機能的なassertion、API手順、PDF確認も紹介される。現行ページは、LLMによる作成とDeterministic Language Modelによる実行を区別して説明している。再現性に関する文言は同社の訴求として扱い、独立検証済みの性能値とはしない。

公式AutonomousページとPlatform料金表を確認。紹介されるDLM・Visual AIの性能を実測したものではない。

## 作業の流れ

- URL・sitemapの巡回、操作録画、または自然言語からケースを作成する。
- 機能確認・Visual AI確認・API手順等を組み合わせて実行する。
- 差分と失敗をレビューし、意図した変更を承認・更新する。

## 入力と成果物

### 入力・準備

- WebアプリのURL、URL一覧、sitemap
- 操作録画または自然言語の手順
- 期待する画面・動作・API応答などの条件

### 得られる成果物

- 編集可能なテスト手順とsuite
- 視覚差分・機能テストの結果
- レビューと更新の対象となるチェックポイント

## 人の担当と比較上の着眼点

- 自然言語で作成したテストの実行時の仕組み
- 視覚差分のレビューと意図した変更の承認
- 機能確認・API・PDFを同じsuiteに含める範囲

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

Autonomousの全機能に対応する固定価格は公開資料から確定できず要確認。Platform Starterは年払い換算$667/月と表示されるが、NLP作成・AI機能テスト・codeless API等はProfessionalの説明にあるため、この額をAutonomousの最低価格として比較しない。

## 未確認事項・制約

- Deterministic Language Modelや再現性の説明はベンダーの設計・性能に関する主張。誤検知率や完走率は未検証。
- PDF検査はスキャン画像のPDFをサポートしないと説明される。
- AutonomousのWeb向け機能と、Applitools Eyes等の別製品の対応環境を合算しない。
- 料金はPlatform全体の区分と機能対応の確認が必要。

## 画面・動画・デモ

製品内画面・操作動画は未収録です。公開資料の記述から実操作の成功や品質の判定精度を推定しません。

## 出典

- [Autonomous公式製品ページ](https://applitools.com/platform/autonomous/)

- [Platform料金と機能区分](https://applitools.com/platform-pricing/)
