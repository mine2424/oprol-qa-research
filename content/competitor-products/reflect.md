# Reflect — 機能・導線・出典

公開資料を確認：2026-12-20。一覧への統合：2026-12-20。

[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)

**分類：AIテスト・回帰 / 今回、公開資料を確認**

別名・関連名称：SmartBear Reflect / Reflect by SmartBear / SmartBear

## 今回の確認結果（2026-12-20）

**同日の確認結果を継承**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。

- 今回の再照合に先立って同日に公式資料を確認した記録を継承しました。確認した機能・制約と出典は以下の本文に記載しています。

## 調査範囲

SmartBearのReflectは、自然言語の手順や操作録画からテストを作成するサービス。現行製品ページはWeb、モバイル、API、視覚確認、メール・SMSなどを紹介する。実行結果には再現手順、動画、console・networkログを含め、失敗の調査を支援する。AI手順は操作、assertion、質問を区別し、単なる質問は設定しなければ合否判定にならないとDocsにある。録画ではselectorも取得し、対象を見つけられない場合のAI fallbackを説明しているため、selectorを使わない方式とは表現しない。

SmartBear公式の製品紹介・料金表とReflectのAIテスト作成Docsを確認。製品一般の対応範囲とAI prompt固有の制限を分けて整理した。

## 作業の流れ

- 自然言語の手順を記述するか、ブラウザ操作を録画する。
- 必要なassertion、データ、実行環境やscheduleを設定する。
- 実行結果を動画・ログとともに確認し、失敗を調査する。

## 入力と成果物

### 入力・準備

- 自然言語の操作・assertion・質問
- 操作録画
- テストデータ・対象環境・認証設定
- 必要に応じたAPIやメール等の確認条件

### 得られる成果物

- 作成・管理された自動テスト
- 再現手順と実行結果
- HD動画、console・networkログ
- suite・schedule単位の結果

## 人の担当と比較上の着眼点

- 自然言語の質問と合否判定の区別
- selector失敗時のAI fallbackの扱い
- 動画とログから失敗手順を確認する方法

この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。

## 料金・提供条件

公式料金表はPremium 5,000 credits/月、Advanced 20,000、Enterprise 40,000を掲示するが、金額は問い合わせ。14日間trialあり。モバイルの並列実行等は追加条件があるため、同じcreditsだけで総費用を比較しない。

## 未確認事項・制約

- AI promptではfile upload/download、drag/drop、swipe、文字列highlight、native alert等が非対応とDocsにある。これはAI promptの制約であり、製品全体の全機能の非対応とは区別する。
- 質問の出力は、明示的にassertionへ設定しない限り合否判定とは異なる。
- selectorとAI fallbackを組み合わせる仕組み。完全なvision-only方式とは確認していない。
- Web・モバイル・private environment等の利用範囲と並列数はプラン条件を確認する必要がある。実機実行は未検証。

## 画面・動画・デモ

製品内画面・操作動画は未収録です。公開資料の記述から実操作の成功や品質の判定精度を推定しません。

## 出典

- [SmartBear Reflect公式製品ページ](https://smartbear.com/product/reflect)

- [料金・プラン](https://smartbear.com/product/reflect/pricing/)

- [AI手順の作成と制限](https://support.smartbear.com/reflect/docs/recording/test-with-ai/)
