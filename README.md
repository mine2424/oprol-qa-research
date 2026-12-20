# Oprol QA Research

競合・代替手段の調査資料をブラウザで閲覧するための静的サイトです。

公開URL: https://mine2424.github.io/oprol-qa-research/

## 更新

`content/catalog.json` が掲載対象・分類・確認状況・出典の正本です。製品本体のコード・社内の資金計画は含めません。競合の公開情報は各ページの確認日を基準とし、一覧の更新日とは分けています。

Node.js 20以上とPython 3を用意し、以下を実行します。Markdownはローカルで生成するため、GitHubへのログインは不要です。

```bash
npm ci
npm run build
npm run check
```

`marked` のバージョンはロックファイルで固定しています。画像・動画と出典は `site/competitor-evidence/` にあります。既存のposterがない動画を追加するときだけ、poster生成にffmpegが必要です。

### 製品を追加・更新する

1. `content/catalog.json` の `products` に、一意の `slug`、名称、主分類、確認状況、概要、出典を追加します。新しい詳細ページは `detail_source: "catalog"` を指定します。
2. 公開資料の実読が済んだものだけ `status: "verified"` と確認日 `checked_on` を設定します。過去調査は `historical`、一次資料の同定・確認が残るものは `candidate` とし、資料への記録日は `recorded_on` に記載します。
3. 入力・成果物・作業の流れ・人の担当・料金・制約は、確認できた項目のみ入力します。提供者の説明と、こちらで実行して確かめた結果を区別します。旧名称は `aliases`、関連する別製品は `related_slugs` へ記載します。ベータ・段階提供・終了予定も明記し、公開文書の確認を一般提供や実行成功と同一視しません。
4. ビルドすると、一覧・比較表・個別ページ・CSV・JSONが同じ台帳から生成されます。`npm run check` で件数、リンク、出典と旧メディアの整合を確認します。

再確認時は `current_check` に `checked_on`、`outcome`、`notes`、`sources` を残します。`changed` は旧掲載の説明を更新、`confirmed` は公開説明を再確認、`unresolved` は同名衝突・取得制約等が残ることを示します。`same_day_review` は直前の同日の確認を継承し、二度確認したとは数えません。過去の確認日は `previous_checked_on` と元の詳細本文に保存します。

既存40件の詳細本文は `content/competitor-products/` のMarkdownを使い、`detail_source: "markdown"` としています。このMarkdownと画像・動画は当時の記録として保持し、ビルド時に台帳の最新確認を先頭へ表示します。追加ページのMarkdownは台帳から生成されるため、本文の修正は台帳で行います。`content/competitor-inventory.md` と `content/coverage-review.md` の集計も台帳から更新されます。

### 掲載対象の範囲

2026年12月20日に、既存サイトの40件、過去の競合調査と候補台帳、12月の追加調査を統合しました。続く再照合で世界・中国市場の過去調査、9月の台帳、国内代行の調査から掲載漏れを補いました。確認範囲と未回収部分は公開サイトの「更新・漏れ確認」に記録しています。製品・サービス・基盤・研究・未確認候補を含むため、件数を直接競合の企業数として扱いません。Sauce Labsは付録から本編へ移し、残る実行環境・操作部品35件は参照付録に整理しています。画像・動画のギャラリーは2026年10月27日の記録として保存しています。

同名のSynthetic Users（.com／.io）、Replay QA／未特定のReplayQA.app、製品とQA代行、Autifyの旧製品と現在の統合契約を区別しています。既存の除外対象は維持します。

`source` は管理用、`gh-pages` は `site/` の内容だけを置く公開用ブランチです。GitHub Pagesは `gh-pages` のルートから公開します。

各社の画面・映像など第三者素材の権利は各権利者に帰属します。出典は各製品ページと証跡一覧に記載しています。このリポジトリは第三者素材への利用許諾を付与しません。
