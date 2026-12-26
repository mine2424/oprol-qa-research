# 掲載漏れの確認と更新結果

一覧更新日：2026-12-26。現在の掲載対象：**210件**。

[製品一覧](index.md)・[比較表](catalog-comparison.md)・[確認結果を含むCSV](catalog.csv)・[出典つきJSON](catalog.json)

件数は製品・サービス・基盤・研究・未同定候補の合計で、競合企業数ではありません。製品ごとの確認日は各詳細ページに記載しています。

<h2 id="update-20261226">2026-12-26：未掲載の対象を追加</h2>

前回の**181件**に**29件**を追加し、この更新後は**210件**になりました。

- 前回の181件と、公式製品ページ・料金・ドキュメント・公開リポジトリを照合し、未掲載の29件を追加しました。すべてがこの期間に新発売されたという意味ではありません。
- 最近の調査で参照した対象も照合しました。今回は過去チャット検索を利用できなかったため、会話で共有されたURLと関連する調査課題で回収できた名称を使い、製品の説明は公式公開資料で確認しています。
- 追加対象はAIテスト、UX調査、テスト管理、QA支援、実行基盤、研究事例に分けています。用途・提供段階・料金条件・未検証事項は各ページに記載しています。
- 既存全181件をこの日に再調査したものではありません。各製品の確認日を保持し、e2eの追加記事のみ新しい確認として記録しました。

| 追加対象 | 分野 | 掲載理由・確認した特徴 |
| --- | --- | --- |
| [SmartBear BearQ](competitor-products/smartbear-bearq.md) | AIテスト・回帰 | 実アプリを探索して画面・フロー・状態を把握し、ユーザージャーニーの検証と変更後の再探索を行うQAエージェント。人が探索範囲や承認箇所を設定できる。既存のReflectとは別製品。 |
| [Shiplight](competitor-products/shiplight.md) | AIテスト・回帰 | コーディングエージェントからブラウザやモバイルを検証し、自然言語に近いYAMLとしてテストをリポジトリに保存するE2E基盤。WebはPlaywright、mobileはAppiumを使い、既知の操作再生とAIによる修復を分ける。 |
| [Minitap／Mini](competitor-products/minitap.md) | AIテスト・回帰 | iOS・Android・Webのテストを、仕様やチケット、ビルドから作成して実行するQA基盤。変更PRの検証、回帰実行、失敗箇所の動画・ログ確認、リリース用レポートをつなぐ。 |
| [Quash](competitor-products/quash.md) | AIテスト・回帰 | Android・iOS・Webを実端末・ブラウザで検証し、画面操作に加えてバックエンドの結果も確認するQA基盤。自然言語のケースをチームがレビューし、Runbookとして繰り返し実行する。 |
| [MobileBoost（AI SDET／PR Test Agent）](competitor-products/mobileboost.md) | AIテスト・回帰 | モバイルの継続回帰を担うAI SDETと、ビルド・変更説明から一度の機能検証を行うPR Test Agentを提供する。実機／仮想端末とMCP・APIを共有し、動画や再現手順を開発エージェントへ返す。 |
| [Ranger](competitor-products/ranger.md) | AIテスト・回帰 | 開発エージェントの変更をブラウザで確認し、画像・録画・traceと判定を返すQA基盤。人が承認したテストをsuiteへ追加し、デプロイ前の選択実行や保守へつなげる。 |
| [ContextQA／Ship](competitor-products/contextqa.md) | AIテスト・回帰 | Web・mobile・API等のテスト基盤ContextQAと、PR影響分析・不具合再現・回帰実行を進めるQAエージェントShip。コード、仕様、チケット、過去の不具合を検証文脈として使う。 |
| [BotGauge（AIエージェント評価）](competitor-products/botgauge.md) | AIテスト・回帰 | 現在の提供範囲はAIエージェントの評価・trace・red-teaming。一般UI検証と異なる隣接製品。 |
| [TestCollab／QA Copilot](competitor-products/testcollab.md) | 要求・品質判断 | テスト管理とAIによる作成・実行支援をまとめる基盤。QA Copilotは要求や自然言語ケースから提案・自動化を作り、外部の開発エージェントの結果もMCP／CLI経由で同じテスト記録へ集約する。 |
| [Autonoma](competitor-products/autonoma.md) | AIテスト・回帰 | リポジトリから自然言語のE2Eテストを生成し、PRごとのpreview環境でブラウザを操作してレビューを返す基盤。実行前後のテストデータをEnvironment Factoryで隔離・作成・削除する構成を説明している。 |
| [Mechasm](competitor-products/mechasm.md) | AIテスト・回帰 | 自然言語のユーザージャーニーを実行可能なブラウザテストへ変換し、変更時の修復や複数ユーザー・タブをまたぐ検証を扱う。CLI・Skillからテスト作成、実行、ログ・証跡の取得ができる。 |
| [Testlio](competitor-products/testlio.md) | QA代行・支援 | AIによる運用支援と人のテスターを組み合わせるマネージドQA。機能・決済・ローカライズ等に加え、AIエージェントのタスク達成やツール利用を人の文脈判断付きで検証する。 |
| [Panto AI QA Testing](competitor-products/panto-ai.md) | AIテスト・回帰 | 開発エージェントからAndroid・iOSの実機を使い、自然言語で検証・結果確認を進めるモバイルQA。端末差の結果、原因分析、レポート、Appium／Maestroのテスト作成・保守を案内している。 |
| [TestDino](competitor-products/testdino.md) | リリース・品質観測 | Playwrightの実行結果・証跡・失敗の分析を集約する品質観測・実行支援基盤。CIの結果、flaky test、PRの品質基準を管理し、MCP経由で開発エージェントから結果の調査や再実行を扱える。 |
| [Sofy](competitor-products/sofy.md) | AIテスト・回帰 | 自然言語によるテスト作成・実行・失敗分析を、Web・モバイル・API・企業向け業務システムで提供するAIテスト基盤。実機を使うモバイル検証と、Webの継続的な回帰検証を比較対象にする。 |
| [SHIFT ASIA AI駆動テスト設計サービス](competitor-products/shift-asia-ai-test-design.md) | QA代行・支援 | 仕様書からAIがテストケースを起こし、SHIFT ASIAのテストエンジニアが確認・補完して設計書を納品するサービス。2026年12月3日発表。顧客によるAIツールの導入・操作を前提としない。 |
| [SQC 生成AIテスト設計支援](competitor-products/sqc-ai-test-design.md) | QA代行・支援 | エス・キュー・シーが、仕様書・要件定義書からのテスト条件リスト作成を生成AIと専門家で支援。観点・因子・水準の洗い出しと、人による業務条件・優先度の補正を組み合わせる。 |
| [ベリサーブ AIDDカイゼンソリューション](competitor-products/veriserve-aidd-kaizen.md) | QA代行・支援 | QA4AIDDの知見をもとに、AI駆動開発の導入、実行環境、プロセス監査、AI生成ソフトウェアの第三者検証を組み合わせる法人向け支援。2026年12月4日に従来サービスを再編して発表。 |
| [NEC ユーザーテストシミュレーション](competitor-products/nec-user-test-simulation.md) | 研究・参考技術 | AIペルソナを用いる開発・運用事例。商用SaaSではなく研究・事例として掲載。 |
| [Delve AI Synthetic Research／AI UX Research](competitor-products/delve-ai-ux-research.md) | UX・ユーザー調査 | 顧客の分析データ・CRM・調査資料などを使ったAIペルソナで、デザインやプロトタイプ、URL上のフローを評価する調査基盤。個別の行動・感情と、集約したジャーニーを確認できる。 |
| [Mockingbird UX Research](competitor-products/mockingbird-ux.md) | UX・ユーザー調査 | 画面・動画・Figma・URLなどを文脈として、AIペルソナがコピー、デザイン、フローの問題を評価するUX調査。公式トップでは招待制のprivate betaと案内されている。 |
| [CanaryUsers](competitor-products/canaryusers.md) | UX・ユーザー調査 | 公開・プレビューURLにAIユーザーと目標を設定して、迷い・離脱・視覚上の不具合を探すUX検証。quickの静的チェックとdeepのブラウザ操作を分け、MCP経由の結果取得も案内する。 |
| [Seldon Finch（Blok系）](competitor-products/seldon-finch.md) | UX・ユーザー調査 | 実ユーザーのクリックストリームや調査文脈で行動エージェントを構成し、プロトタイプ・ステージング・稼働製品のUXを評価する。旧BlokのURLは現在Seldonへ転送される。 |
| [Seldon Wren](competitor-products/seldon-wren.md) | AIテスト・回帰 | 開始場所・タスク・期待結果を平易な英語で指定し、行動モデルを使うエージェントが並列にWebワークフローを検証する。実行の記録と失敗の根拠をたどり、想定外の操作経路も調べる。 |
| [APKSim（aglose/apksim）](competitor-products/apksim.md) | 実行基盤・OSS | 最近の調査で参照したAndroid実行基盤。Googleの同名コマンドとは分けて掲載。 |
| [DeskDive](competitor-products/deskdive.md) | 実行基盤・OSS | 最近の調査で参照したデスクトップ操作ランタイム。仮想OSの提供サービスとは分けて掲載。 |
| [Crawljax](competitor-products/crawljax.md) | 実行基盤・OSS | 探索・状態遷移モデルの比較に関係する、未掲載のWebテスト基盤。 |
| [Fastbot Android](competitor-products/fastbot-android.md) | 実行基盤・OSS | 参照付録の研究候補Fastbot2を、実装・ライセンスを確認してFastbot Androidの本編ページとして補足。 |
| [Android Journeys（Android Studio／CLI）](competitor-products/android-journeys.md) | AIテスト・回帰 | Android Studio／CLIの自然言語E2E検証。既存一覧に未掲載だった公式機能。 |

### 既存項目の更新

| 対象 | 更新内容 |
| --- | --- |
| [e2e](competitor-products/e2e.md) | 12月22日の公式記事から、決定モデルとテキストモデルを分担するdecisionExecutorの構成を追記。別製品として重複追加していない。 |

### 重複・掲載範囲の確認

- Minitap／Mini／Minitest、ContextQA／Shipは製品群として統合しました。旧BlokはSeldon Finchとの関係を記録し、Blokという別カードは増やしていません。
- CanaryUsersと既存Canaryは別製品。SeldonのRookは国防向けであり、既存の未同定Rookへ推測で結びつけていません。
- Mockingbirdは招待制private beta。NECの取り組みは研究・開発事例として扱います。API・CI・端末対応の予告は、提供済みと区別しています。
- APKSim・DeskDiveは実行基盤、Crawljax・Fastbotは探索テストの基盤として掲載し、要求やリリース可否を単独で判断する製品とはしていません。
- Capy、Midscene.js、NOCA、OpenShell、Peach、e2eは既掲載。excalictl等の作図・モデル表現用ツールは今回のQA製品の追加対象外です。
- LaunchQAとMeerkatは今回、現行の公式本文・提供範囲を確認できず追加を保留しました。サイト取得の失敗だけを終了の証拠にはしていません。
- 追加ページは公式資料の読解に基づきます。新規の製品内操作・実行性能の検証・画面や動画の収録は行っていません。
- Fastbot2は従来の参照付録に研究候補名がありました。今回、Fastbot Androidの詳細ページへ結びつけています。付録の構成部品35件とは別の記述のため、その35件の件数は変えていません。

## 2026-12-20：過去の調査との照合

以前の158件には、過去に調査済みの対象の掲載漏れがありました。この照合で**22件**を本編に補い、更新確認で発見した後継製品も追加して、当時の掲載対象は**181件**になりました。Sauce Labsは参照付録からの移動です。

## 確認した範囲

- 検索で取得できた過去チャットを確認。10月6日からの初期比較、10月15日の世界市場39代表例・中国市場、11月の国内QA、12月の追加調査を名称と旧名称で照合しました。
- 保存ライブラリの全247件のメタデータを走査し、関連する競合台帳・市場・品質・代行サービスの文書を読みました。9月22日の競合レポートと12月の代行比較からも不足を補いました。
- 添付された事業・競合資料と、リポジトリの競合・技術調査記録を照合しました。構成部品・研究ベンチマーク・UI参考・営業先は、製品競合と同じ件数に混ぜていません。
- 既存158件のうち125件について公式情報の検索・取得・同定を再試行し、確認できた内容を更新しました。未解決はその状態を明記し、残る33件は直前の同日の公式確認を継承しました。見つかった不足22件と後継製品1件も公式情報を確認しました。

[過去の調査名と掲載先の対応表](coverage-mapping.md)には、初期比較・世界市場・国内調査・9月の台帳で回収した93行の名称と、掲載先・重複・除外の扱いを載せています。同じ製品が複数の調査に出るため、93製品という意味ではありません。

## 全チャットを確認できたか

- 検索可能な履歴と取得できた資料の範囲で照合しました。全チャットの全文を一括で列挙・取得できる手段ではないため、「すべての過去会話を完全に監査した」とは断言できません。
- 10月20日の技術調査報告2件は保存タイトルを確認できたものの、ライブラリから本文を取得できませんでした。関連するリポジトリの統合報告で一部を補いましたが、元の2文書の全内容を取得したものではありません。
- 世界市場39代表例の名称は履歴から回収できましたが、当時の全表・脚注・元URLのすべてを復元できたわけではありません。現在の掲載説明には別途確認した公式資料を使っています。

## 過去の調査から補った対象

| 対象 | 追加の理由・扱い |
| --- | --- |
| [GIHOZ／GIHOZ AI](competitor-products/gihoz.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Sauce Labs（Sauce AI／AURA）](competitor-products/sauce-labs.md) | 参照付録から本編へ移動 |
| [ACCELQ（Autopilot）](competitor-products/accelq.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Leapwork（Play／Flow）](competitor-products/leapwork.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [BugBug](competitor-products/bugbug.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Cerberus Testing](competitor-products/cerberus-testing.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Testin XAgent（云测）](competitor-products/testin-xagent.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Alibaba Cloud 云效（Testhub）](competitor-products/alibaba-yunxiao-testhub.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Huawei CodeArts TestPlan](competitor-products/huawei-codearts-testplan.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Tencent WeTest](competitor-products/tencent-wetest.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [MeterSphere](competitor-products/metersphere.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [ONES テスト管理](competitor-products/ones-test-management.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Apifox](competitor-products/apifox.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Airtest Project](competitor-products/airtest.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [AIQVE ONE テストサービス](competitor-products/aiqve-one.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [QyrusAI](competitor-products/qyrusai.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Keploy](competitor-products/keploy.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [スマートテストプロ-RT（クオリティ・アイ）](competitor-products/smarttestpro-rt.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [AGEST TFACT](competitor-products/agest-tfact.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [2WINS × PTW E2Eテスト設計システム](competitor-products/2wins-ptw-e2e-design.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [DAIJOBU（AI駆動開発QA）](competitor-products/daijobu.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [Radineer AI×テスト自動化代行](competitor-products/radineer-test-automation.md) | 過去の調査にあった本編未掲載の対象を追加 |
| [e2e](competitor-products/e2e.md) | 更新確認で発見した後継製品 |

## 既存掲載分の再確認

「記載を更新」は旧カタログの説明・分類・料金等を修正した件数です。すべてが今回発表された新機能という意味ではありません。機能と料金を別々に確認し、未確認の価格は推定していません。

| 確認結果 | 件数 |
| --- | ---: |
| 記載を更新 | 85 |
| 公開説明を再確認 | 25 |
| 確認が残る | 15 |
| 同日の確認結果を継承 | 33 |

同日の確認結果を継承した項目は、今回の再照合に先立って2026年12月20日に公式資料を確認したものです。同じ資料を二度確認したとは数えていません。

## 主な修正

| 対象 | 修正内容 |
| --- | --- |
| [TesterArmy](competitor-products/testerarmy.md) | 重要：新規登録終了済み、既存利用は 2027-01-15 まで、その後 dashboard 終了。現在の提供状態を修正しました。 / 同チームの e2e は今回の更新調査で判明した後継・関連製品として関連ページに追加。終了告知そのものの掲載日は本文で確認できていない。 |
| [TestDriver](competitor-products/testdriver.md) | トップページの主訴求を managed AI compatibility testing へ更新し、並行して存在する SDK／CLI を残した。 / 料金は現行本文で再確認し、古いキャッシュとの差を解消した。 / 現在の主な案内に合わせ、QA代行・支援の分野へ分類しました。SDK・CLIの説明は残しています。 |
| [TestSprite](competitor-products/testsprite.md) | 4.0、共有メモリ、公開 CLI と現行料金を反映する修正。発売日を今回の確認日と同一視しない。 |
| [Momentic／Mo](competitor-products/momentic.md) | 旧カタログのリポジトリ read-only と受け取れる表現を修正。探索と承認後の YAML／PR 生成を区別した。 / 料金ページの明示更新日 2026-12-18 を確認した。 |
| [QA Wolf Platform](competitor-products/qawolf.md) | desktop の提供説明、現行 Platform 料金、別契約の専門家サービスを旧カタログへ補足しました。 |
| [Grok Build Cloud Agents（旧Cursor Cloud Agents）](competitor-products/cursor-cloud-agents.md) | 料金URLのGrokへの転送を起点に11月30日の公式統合告知を確認。旧名を別名に残し、既存契約の継続と新規料金を分離。 |
| [Autify Pro Service](competitor-products/autify-ai-coworker.md) | 旧AI CoworkerのURLが現行Pro Serviceへ転送されることを確認しました。過去名称を検索用に残し、現在の窓口と提供内容をPro Serviceに更新しました。 |
| [Versive](competitor-products/versive.md) | 従来の「実参加者の調査」という説明だけでは不足していました。公式の2026年8月更新ガイドでAIペルソナによる実ブラウザ操作も確認し、両方式を分けて追記しました。 |
| [RapiQ](competitor-products/rapiq.md) | 再取得で旧Early Access価格と現行問い合わせ制を分離。実在回答者のAIインタビューと確認した。 |
| [パーソルのUAT準備効率化事例](competitor-products/persol-qa.md) | 提供会社不明のQA代行候補を、過去資料の正しい対象である社内UAT事例へ訂正。 |
| [Scarlatti／Synthia（開発中）](competitor-products/scarlatti-synthia.md) | 概要の広い機能紹介とロードマップの提供状態を分離。AIテスト提供済みではなくUX開発中候補に訂正。 |
| [Virtuoso QA／Touchstone](competitor-products/touchstone.md) | Analyst → Architect → Autopilot と承認を挟む基本構造、および Journey 基準の価格体系は確認できた。 / 2026-09-30 の一般提供発表に対して現行 Docs は段階展開・待機リストを案内するため、アカウントごとの利用可否は未解決。Virtuoso QA と Touchstone は同一レコードで扱う。 |

## 現在のカタログで確認が残る対象

公式ページの取得制約、同名製品、提供範囲の不明確さを残しています。取得できないことだけで終了や非対応とは判断していません。

| 対象 | 確認が残る理由 |
| --- | --- |
| [Quell](competitor-products/quell.md) | 公式トップを再取得できず、過去の公式ブログと検索収録の範囲に留まりました。提供終了とは判断せず、現行の利用可否・機能・料金は未確定のまま残します。 |
| [Virtuoso QA／Touchstone](competitor-products/touchstone.md) | Analyst → Architect → Autopilot と承認を挟む基本構造、および Journey 基準の価格体系は確認できた。 / 2026-09-30 の一般提供発表に対して現行 Docs は段階展開・待機リストを案内するため、アカウントごとの利用可否は未解決。Virtuoso QA と Touchstone は同一レコードで扱う。 |
| [Canary](competitor-products/canary.md) | Read → Run → Break → Verify と canary verify の説明は公式検索結果にある。直接本文、一般提供状況、価格は未確認のため未解決行として残す。 |
| [Testsigma／Atto](competitor-products/testsigma.md) | 製品の継続提供と生成・実行・healing の説明は確認できた。Autonomous Testing の一般提供範囲は、トップと料金表の表現が一致せず未解決として残す。 |
| [Orion](competitor-products/orion.md) | 10ex版と開発Agent内のOrion QAを発見。元候補は名称のみのため同一性を保留。 |
| [AnyTest](competitor-products/anytest.md) | 同名衝突を発見。バルテス版の終了をanytest.devへ転用せず、提供元が特定できるまで未同定の候補として維持。 |
| [ClickStorm](competitor-products/clickstorm.md) | 公式ページの検索収録本文ではAIペルソナによるブラウザ操作と買切クレジットを確認しましたが、直接取得したページ本文は空でした。現行画面・利用可否・料金は確定していません。 |
| [FlowLens（UX）](competitor-products/flowlens.md) | 公式ページの直接取得では本文を読めず、検索収録でprivate betaの案内を確認した範囲です。公開デモはUIの説明で、データを送る実テストではないと記載されています。 |
| [PersonaIQ](competitor-products/personaiq.md) | 公式ドメインと過去の機能は特定できた。ライブ取得ができず、現行料金・提供を現行確認済みとは扱わない。 |
| [Neophyte](competitor-products/neophyte.md) | neophyte.runへの公式導線を特定。現行サイト取得ができず候補の扱いを維持。 |
| [Scarlatti／Synthia（開発中）](competitor-products/scarlatti-synthia.md) | 概要の広い機能紹介とロードマップの提供状態を分離。AIテスト提供済みではなくUX開発中候補に訂正。 |
| [Rook](competitor-products/rook.md) | 現行の同名QA製品は発見したが、過去対象を特定する根拠が不足。 |
| [Remy](competitor-products/remy.md) | goremy.aiの公式実体は確認できたが、過去のQA候補とは断定せず候補の扱いを維持。 |
| [ReplayQA.app](competitor-products/replayqa-app.md) | 完全一致の再検索と直接取得を実施したが一次本文が不足。Replay QAとの誤統合を避ける。 |
| [AI Coworker（提供元未特定）](competitor-products/ai-coworker-unidentified.md) | 一般的な製品表現のため供給元を特定できず、既存レコードと別の候補として保持。 |

## 過去の資料と新しい情報の分離

2026年10月27日の40件の詳細調査・画像・動画を保存しています。該当ページでは今回の確認結果を先に表示し、その下に当時の本文を調査日付きで残しています。以前の料金、画面、製品名を現行の条件として読み替えないでください。

同名製品・旧名称は別名と注記で追えるようにしました。QA代行の料金をセルフサービス製品へ流用せず、社内利用の事例を外販サービスとして数えないよう分類を修正しています。
