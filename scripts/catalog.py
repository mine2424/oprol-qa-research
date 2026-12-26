"""One inventory for product cards, comparison, detail pages and exports."""

from collections import Counter
import csv
import html
import json
import os
from pathlib import Path
import re
from urllib.parse import urlparse

from media import directory_previews

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
SITE = ROOT / "site"
CATALOG_PATH = CONTENT / "catalog.json"
CATEGORIES = {
    "requirements": "要求・品質判断",
    "direct": "AIテスト・回帰",
    "ux": "UX・ユーザー調査",
    "service": "QA代行・支援",
    "development": "開発・コードレビュー",
    "operations": "リリース・品質観測",
    "framework": "実行基盤・OSS",
    "research": "研究・参考技術",
    "unknown": "製品の同定待ち",
}
STATUSES = {
    "verified": "公開資料を確認済み",
    "documented": "過去の詳細調査あり",
    "historical": "過去の調査を統合",
    "candidate": "追加調査が必要",
}
CHECK_OUTCOMES = {
    "changed": "記載を更新",
    "confirmed": "公開説明を再確認",
    "unresolved": "確認が残る",
    "same_day_review": "同日の確認結果を継承",
    "new_record": "追加対象を確認",
}


def load_catalog():
    catalog = json.loads(CATALOG_PATH.read_text())
    seen = set()
    for product in catalog["products"]:
        slug = product["slug"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            raise ValueError(f"Invalid slug: {slug}")
        if slug in seen:
            raise ValueError(f"Duplicate slug: {slug}")
        seen.add(slug)
        if product["category"] not in CATEGORIES or product["status"] not in STATUSES:
            raise ValueError(f"Invalid category/status: {slug}")
        if not product.get("summary"):
            raise ValueError(f"Missing summary: {slug}")
        for source in product.get("sources", []):
            if urlparse(source["url"]).scheme not in {"http", "https"}:
                raise ValueError(f"Invalid source URL: {slug}")
        if product["status"] == "verified" and not product.get("checked_on"):
            raise ValueError(f"Missing verification date: {slug}")
    return catalog


def relative(path, page):
    return os.path.relpath(SITE / path, page.parent)


def date_label(product):
    check = product.get("current_check", {})
    if check.get("outcome") == "unresolved":
        return f'再確認を試行：{check["checked_on"]}（確認が残る）'
    if check.get("outcome") in {"changed", "confirmed"}:
        return f'公開資料を再確認：{check["checked_on"]}'
    if product.get("checked_on"):
        prefix = "公開資料を確認" if product["status"] == "verified" else "原調査の確認日"
        return f'{prefix}：{product["checked_on"]}'
    if product.get("recorded_on"):
        return f'資料への記録：{product["recorded_on"]}'
    return "確認日：未特定"


def filter_controls(products, prefix):
    categories = Counter(product["category"] for product in products)
    statuses = Counter(product["status"] for product in products)
    category_options = '<option value="">すべての分野</option>' + "".join(
        f'<option value="{key}">{html.escape(label)}（{categories[key]}）</option>'
        for key, label in CATEGORIES.items() if categories[key]
    )
    status_options = '<option value="">すべての確認状況</option>' + "".join(
        f'<option value="{key}">{html.escape(label)}（{statuses[key]}）</option>'
        for key, label in STATUSES.items() if statuses[key]
    )
    return f'''<div class="filter-bar catalog-filters">
<div class="filter-search"><label for="{prefix}-query">製品名・機能・旧名称で検索</label><input id="{prefix}-query" type="search" data-filter-query placeholder="例：Capy、動画、受入条件、MCP"></div>
<div><label for="{prefix}-category">分野</label><select id="{prefix}-category" data-filter-category>{category_options}</select></div>
<div><label for="{prefix}-status">確認状況</label><select id="{prefix}-status" data-filter-status>{status_options}</select></div>
<div><label for="{prefix}-sort">並び順</label><select id="{prefix}-sort" data-filter-sort><option value="default">調査のまとまり順</option><option value="newest">確認日の新しい順</option><option value="name">製品名順</option></select></div>
<div class="filter-actions"><button type="button" data-filter-reset>絞り込みを解除</button><p data-filter-count role="status" aria-live="polite">{len(products)} / {len(products)} 件</p></div>
</div><p class="empty-state" data-filter-empty hidden>該当する製品がありません。検索語や絞り込みを変更してください。</p>'''


def attributes(product, index):
    def searchable_value(value):
        if isinstance(value, list):
            return " ".join(searchable_value(part) for part in value)
        if isinstance(value, dict):
            return " ".join(searchable_value(part) for part in value.values())
        return str(value or "")
    searchable = " ".join([
        product["name"], product["summary"],
        " ".join(product.get("aliases", [])),
        CATEGORIES[product["category"]],
        " ".join(product.get("tags", [])),
        " ".join(product.get("comparison_points", [])),
        searchable_value(product.get("mechanism")),
        searchable_value(product.get("inputs")),
        searchable_value(product.get("outputs")),
    ])
    return (f'data-filter-item data-category="{product["category"]}" '
            f'data-status="{product["status"]}" data-order="{index}" '
            f'data-name="{html.escape(product["name"], quote=True)}" '
            f'data-date="{product.get("checked_on") or product.get("recorded_on") or ""}" '
            f'data-search="{html.escape(searchable, quote=True)}"')


def badges(product):
    return (f'<div class="product-badges"><span class="category-badge">{CATEGORIES[product["category"]]}</span>'
            f'<span class="status-badge status-{product["status"]}">{STATUSES[product["status"]]}</span></div>')


def short_summary(product):
    return product.get("card_summary") or "".join(re.split(r"(?<=。)", product["summary"])[:2])


def directory(poster_paths, page):
    catalog = load_catalog()
    products = catalog["products"]
    cards = []
    for index, product in enumerate(products):
        slug = product["slug"]
        detail = relative(f"competitor-products/{slug}.html", page)
        text = (CONTENT / f"competitor-products/{slug}.md").read_text()
        previews = directory_previews(text, page, poster_paths) if product.get("gallery_slug") else ""
        images, videos = product.get("images", 0), product.get("videos", 0)
        media_label = f"{images}画像／{videos}動画" if images or videos else "画像・動画は未収録"
        links = f'<a href="{detail}" aria-label="{html.escape(product["name"], quote=True)}の調査内容">調査内容を見る</a>'
        if product.get("gallery_slug") and (images or videos):
            gallery = relative("competitor-evidence/2026-10-27/gallery.html", page)
            links += f'<a href="{gallery}#{product["gallery_slug"]}">画像・動画</a>'
        elif product.get("official_url"):
            links += f'<a href="{html.escape(product["official_url"], quote=True)}" target="_blank" rel="noopener noreferrer">公式サイト<span class="sr-only">（新しいタブ）</span> ↗</a>'
        aliases = product.get("aliases", [])
        alias_html = f'<p class="product-aliases">別名・関連名称：{html.escape(" / ".join(aliases))}</p>' if aliases else ""
        cards.append(f'''<li class="directory-card" {attributes(product, index)}>
{badges(product)}<h2><a href="{detail}">{html.escape(product["name"])}</a></h2>
{alias_html}<p class="directory-scope">{html.escape(short_summary(product))}</p>
{previews}<p class="record-date">{date_label(product)}</p><p class="media-count">{media_label}</p>
<div class="directory-links">{links}</div></li>''')
    with_media = sum(bool(p.get("images") or p.get("videos")) for p in products)
    candidates = sum(p["status"] == "candidate" or p.get("current_check", {}).get("outcome") == "unresolved" for p in products)
    comparison = relative("catalog-comparison.html", page)
    inventory = relative("competitor-inventory.html", page)
    audit = relative("coverage-review.html", page)
    latest_update = (catalog.get("update_batches") or [None])[-1]
    update_notice = ""
    if latest_update:
        update_notice = (f'<p class="catalog-intro-links"><strong>{html.escape(latest_update["checked_on"])}：'
                         f'未掲載の{len(latest_update["additions"])}件を追加</strong> '
                         f'<a href="{audit}#update-{latest_update["checked_on"].replace("-", "")}">今回の追加内容を見る →</a></p>')
    return f'''<h1>AI QA・テスト支援ツール比較</h1>
<p class="page-intro">これまで調べた競合、代替サービス、実行基盤を一か所に。機能・作業の流れ・出典から比較できます。</p>
<div class="catalog-summary" aria-label="掲載状況"><p><strong>{len(products)}</strong><span>掲載対象</span></p><p><strong>{with_media}</strong><span>画像・動画あり</span></p><p><strong>{candidates}</strong><span>現行の確認に保留あり</span></p></div>
<p class="catalog-intro-links"><a href="{comparison}">同じ項目で比較する →</a><a href="{audit}">掲載漏れの確認・更新内容</a><a href="{inventory}">掲載範囲・確認状況を見る</a></p>
{update_notice}
<p class="muted">一覧更新 {catalog["updated_on"]}。機能・価格の確認日は各ページに記載しています。候補や研究も含むため、掲載数は競合企業数ではありません。</p>
<div data-filter-root>{filter_controls(products, "directory")}<ul class="directory-grid" data-filter-list>{"".join(cards)}</ul></div>
<p class="muted">画像・動画は公開素材と実操作の記録を区別しています。今回追加した公開資料の読解は、製品の実操作検証を意味しません。</p>'''


def comparison(page):
    catalog = load_catalog()
    products = catalog["products"]
    rows = []
    for index, product in enumerate(products):
        detail = relative(f'competitor-products/{product["slug"]}.html', page)
        sources = product.get("current_check", {}).get("sources") or product.get("sources", [])
        source_links = "<br>".join(f'<a href="{html.escape(s["url"], quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(s.get("label", "出典"))}</a>' for s in sources[:2]) or "一次資料の同定待ち"
        price = product.get("price", "現行価格は未確認。公式の契約条件を確認。")
        if isinstance(price, list):
            price = " / ".join(price)
        rows.append(f'''<tr {attributes(product, index)}><td><a href="{detail}">{html.escape(product["name"])}</a><small>{CATEGORIES[product["category"]]}</small></td><td>{html.escape(short_summary(product))}</td><td>{html.escape(price)}</td><td><span class="status-badge status-{product["status"]}">{STATUSES[product["status"]]}</span><small>{date_label(product)}</small></td><td>{source_links}</td></tr>''')
    export_json = relative("catalog.json", page)
    export_csv = relative("catalog.csv", page)
    return f'''<h1>競合・代替手段を同じ項目で比較</h1><p class="page-intro">何を任せられるか、料金の確認状況、根拠を横並びで確認できます。製品名を開くと、作業の流れ・人の担当・未確認事項を読めます。</p>
<p class="muted">{len(products)}件。提供者の説明と実操作の検証は区別しています。旧情報の価格を現行の見積もりとして扱わないでください。</p>
<p class="catalog-intro-links"><a href="{export_csv}" download>一覧をCSVで保存</a><a href="{export_json}" download>出典つきJSONを保存</a></p>
<div data-filter-root>{filter_controls(products, "comparison")}<div class="table-scroll catalog-comparison" role="region" aria-label="製品比較表。横にスクロールできます" tabindex="0"><table><thead><tr><th scope="col">製品・分野</th><th scope="col">確認した内容</th><th scope="col">料金・提供条件</th><th scope="col">確認状況・日付</th><th scope="col">出典</th></tr></thead><tbody data-filter-list>{"".join(rows)}</tbody></table></div></div>'''


def bullet_lines(value):
    if not value:
        return "追加確認が必要です。"
    if isinstance(value, str):
        return value
    return "\n".join(f"- {item}" for item in value)


def review_document(product, full=False):
    """Show fresh findings without changing the archived research or its dates."""
    check = product.get("current_check")
    if not check:
        return ""
    parts = [f'## 今回の確認結果（{check["checked_on"]}）',
             f'**{CHECK_OUTCOMES.get(check["outcome"], check["outcome"])}**。公開資料の読解であり、製品内での実操作・性能の検証ではありません。',
             bullet_lines(check.get("notes", []))]
    if full:
        parts += ['### 現在の位置づけ', product["summary"],
                  f'分類：{CATEGORIES[product["category"]]} / {STATUSES[product["status"]]}']
        if product.get("mechanism"):
            parts += ['### 作業の流れ', bullet_lines(product["mechanism"])]
        parts += ['### 現在の料金・提供条件', bullet_lines(product.get("price", "現行の料金は未確認です。"))]
        if product.get("limits"):
            parts += ['### 確認が残る点', bullet_lines(product["limits"])]
        parts += ['### 今回の出典']
        parts += [f'- [{s.get("label", "公式資料")}]({s["url"]})' for s in check.get("sources", [])]
        parts += ['[更新・漏れ確認の全体結果](../coverage-review.md)・[同じ項目で比較](../catalog-comparison.md)']
    return "\n\n".join(parts)


def product_document(product):
    status = product["status"]
    sources = product.get("sources", [])
    aliases = " / ".join(product.get("aliases", []))
    scope = product.get("retrieval_scope", "過去の公開情報の調査記録を統合しました。今回、製品の実操作はしていません。")
    if status == "candidate":
        scope = product.get("retrieval_scope", "過去の比較資料に挙がった候補です。公式情報、現行の提供状況、製品の同一性の確認が残っています。")
    parts = [f'# {product["name"]} — 機能・導線・出典',
             f'{date_label(product)}。一覧への追加：{product.get("listed_on", "2026-12-20")}。\n\n[製品一覧](../index.md)・[比較表](../catalog-comparison.md)・[掲載範囲](../competitor-inventory.md)',
             f'**分類：{CATEGORIES[product["category"]]} / {STATUSES[status]}**',
             f'別名・関連名称：{aliases}' if aliases else "",
             review_document(product),
             '## 調査範囲', product["summary"], scope]
    if product.get("mechanism"):
        parts += ['## 作業の流れ', bullet_lines(product["mechanism"])]
    if product.get("inputs") or product.get("outputs"):
        parts += ['## 入力と成果物']
        if product.get("inputs"):
            parts += ['### 入力・準備', bullet_lines(product["inputs"])]
        if product.get("outputs"):
            parts += ['### 得られる成果物', bullet_lines(product["outputs"])]
    parts += ['## 人の担当と比較上の着眼点', bullet_lines(product.get("comparison_points", []))]
    if product.get("comparison_points"):
        parts.append('この節は比較・検証のための着眼点です。製品性能の優劣を実証した評価ではありません。')
    parts += ['## 料金・提供条件', bullet_lines(product.get("price", "現行の公開価格は未確認です。利用枠、実行環境、最低契約、サポート範囲を公式資料で確認してください。")),
              '## 未確認事項・制約', bullet_lines(product.get("limits", [])),
              '## 画面・動画・デモ']
    media_links = product.get("media_links", [])
    if media_links:
        parts.append('以下は公式の紹介・デモへのリンクです。この調査で新しく収録した実操作の証跡ではありません。')
        for item in media_links:
            parts.append(f'- [{item.get("label", "公式の紹介")}]({item["url"]})' + (f' — {item["note"]}' if item.get("note") else ""))
    else:
        parts.append('製品内画面・操作動画は未収録です。公開資料の記述から実操作の成功や品質の判定精度を推定しません。')
    parts += ['## 出典']
    if sources:
        parts += [f'- [{source.get("label", "公式資料")}]({source["url"]})' for source in sources]
    else:
        parts.append('過去の比較資料に名称が残っていますが、対応する一次資料をまだ特定できていません。同名サービスへの推測による紐づけは行っていません。')
    if product.get("related_slugs"):
        parts += ['## 関連する比較対象', "・".join(f'[{label}]({slug}.md)' for slug, label in product["related_slugs"])]
    return "\n\n".join(part for part in parts if part) + "\n"


def sync_documents():
    catalog = load_catalog()
    for product in catalog["products"]:
        if product.get("detail_source") == "catalog":
            target = CONTENT / f'competitor-products/{product["slug"]}.md'
            target.write_text(product_document(product))
    # The comparison view is rendered from the same records as the directory.
    (CONTENT / "catalog-comparison.md").write_text("# 競合・代替手段を同じ項目で比較\n\n一覧は catalog.json から生成します。\n")
    sync_inventory(catalog)
    sync_coverage_review(catalog)
    sync_coverage_mapping(catalog)


def sync_inventory(catalog):
    """Keep published counts and the coverage index consistent after future edits."""
    path = CONTENT / "competitor-inventory.md"
    text = path.read_text()
    products = catalog["products"]
    counts = Counter(product["status"] for product in products)
    text = re.sub(r"一覧更新：[^。]+。", f'一覧更新：{catalog["updated_on"]}。', text, count=1)
    text = text.replace("今回、公開資料を確認", STATUSES["verified"])
    text = text.replace("今回、公式ページなどの公開資料を読解。", "各ページの確認日に、公式ページなどの公開資料を読解。")
    text = re.sub(r"\*\*\d+件\*\*", f"**{len(products)}件**", text, count=1)
    for status, label in STATUSES.items():
        text = re.sub(rf"\| {re.escape(label)} \| \d+ \|", f"| {label} | {counts[status]} |", text)
    groups = ["## 分野別の掲載対象", "分野は比較する仕事を軸にした編集上の分類です。複数分野にまたがる製品も、一つの主分類で表示します。"]
    for category, label in CATEGORIES.items():
        group = [product for product in products if product["category"] == category]
        if group:
            groups += [f"### {label}（{len(group)}件）", "、".join(f'[{product["name"]}](competitor-products/{product["slug"]}.md)' for product in group)]
    text = re.sub(r"## 分野別の掲載対象.*?(?=## 同名製品)", "\n\n".join(groups) + "\n\n", text, flags=re.S)
    path.write_text(text)


def export_catalog():
    catalog = load_catalog()
    (SITE / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    with (SITE / "catalog.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["名称", "別名", "分類", "確認状況", "確認日", "記録日", "概要", "料金・提供条件", "公式URL", "出典URL", "詳細ページ", "再確認日", "再確認結果", "更新・確認メモ"])
        for product in catalog["products"]:
            check = product.get("current_check", {})
            writer.writerow([product["name"], " / ".join(product.get("aliases", [])), CATEGORIES[product["category"]], STATUSES[product["status"]], product.get("checked_on", ""), product.get("recorded_on", ""), product["summary"], product.get("price", "現行価格未確認"), product.get("official_url", ""), " | ".join(s["url"] for s in product.get("sources", [])), f'https://mine2424.github.io/oprol-qa-research/competitor-products/{product["slug"]}.html', check.get("checked_on", ""), CHECK_OUTCOMES.get(check.get("outcome"), ""), " / ".join(check.get("notes", []))])


def sync_coverage_review(catalog):
    review = catalog.get("coverage_review")
    if not review:
        return
    products = catalog["products"]
    by_slug = {p["slug"]: p for p in products}
    additions = review["additions"]
    added_slugs = {item["slug"] for item in additions}
    batches = catalog.get("update_batches", [])
    later_slugs = {item["slug"] for batch in batches for item in batch["additions"]}
    existing = [p for p in products if p["slug"] not in added_slugs | later_slugs]
    counts = review.get("outcome_counts") or Counter(p.get("current_check", {}).get("outcome", "") for p in existing)
    missing = [a for a in additions if a["reason"] != "更新確認で発見した後継製品"]
    unresolved = [p for p in products if p.get("current_check", {}).get("outcome") == "unresolved"]
    def cell(value):
        return str(value).replace("|", "／").replace("\n", " ")
    def product_link(p):
        return f'[{p["name"]}](competitor-products/{p["slug"]}.md)'
    parts = ['# 掲載漏れの確認と更新結果', f'一覧更新日：{catalog["updated_on"]}。現在の掲載対象：**{len(products)}件**。',
             '[製品一覧](index.md)・[比較表](catalog-comparison.md)・[確認結果を含むCSV](catalog.csv)・[出典つきJSON](catalog.json)',
             '件数は製品・サービス・基盤・研究・未同定候補の合計で、競合企業数ではありません。製品ごとの確認日は各詳細ページに記載しています。']
    for batch in reversed(batches):
        parts += [f'<h2 id="update-{batch["checked_on"].replace("-", "")}">{batch["checked_on"]}：未掲載の対象を追加</h2>',
                  f'前回の**{batch["baseline_count"]}件**に**{len(batch["additions"])}件**を追加し、この更新後は**{batch["baseline_count"] + len(batch["additions"])}件**になりました。',
                  bullet_lines(batch.get("scope", [])),
                  '| 追加対象 | 分野 | 掲載理由・確認した特徴 |\n| --- | --- | --- |']
        for item in batch["additions"]:
            p = by_slug[item["slug"]]
            parts.append(f'| {product_link(p)} | {CATEGORIES[p["category"]]} | {cell(item["reason"])} |')
        if batch.get("updated"):
            parts += ['### 既存項目の更新', '| 対象 | 更新内容 |\n| --- | --- |']
            for item in batch["updated"]:
                parts.append(f'| {product_link(by_slug[item["slug"]])} | {cell(item["reason"])} |')
        if batch.get("notes"):
            parts += ['### 重複・掲載範囲の確認', bullet_lines(batch["notes"])]
    parts += [f'## {review.get("checked_on", "2026-12-20")}：過去の調査との照合',
             f'以前の{review["baseline_count"]}件には、過去に調査済みの対象の掲載漏れがありました。この照合で**{len(missing)}件**を本編に補い、更新確認で発見した後継製品も追加して、当時の掲載対象は**{review["baseline_count"] + len(additions)}件**になりました。Sauce Labsは参照付録からの移動です。',
             '## 確認した範囲', bullet_lines(review["source_scope"]),
             '[過去の調査名と掲載先の対応表](coverage-mapping.md)には、初期比較・世界市場・国内調査・9月の台帳で回収した93行の名称と、掲載先・重複・除外の扱いを載せています。同じ製品が複数の調査に出るため、93製品という意味ではありません。',
             '## 全チャットを確認できたか', bullet_lines(review["limitations"]),
             '## 過去の調査から補った対象',
             '| 対象 | 追加の理由・扱い |\n| --- | --- |']
    for item in additions:
        p = by_slug[item["slug"]]
        parts.append(f'| {product_link(p)} | {cell(item["reason"])} |')
    parts += ['## 既存掲載分の再確認',
              '「記載を更新」は旧カタログの説明・分類・料金等を修正した件数です。すべてが今回発表された新機能という意味ではありません。機能と料金を別々に確認し、未確認の価格は推定していません。',
              '| 確認結果 | 件数 |\n| --- | ---: |']
    for key in ('changed','confirmed','unresolved','same_day_review'):
        parts.append(f'| {CHECK_OUTCOMES[key]} | {counts[key]} |')
    parts += ['同日の確認結果を継承した項目は、今回の再照合に先立って2026年12月20日に公式資料を確認したものです。同じ資料を二度確認したとは数えていません。',
              '## 主な修正', '| 対象 | 修正内容 |\n| --- | --- |']
    for slug in review["highlights"]:
        if slug in by_slug:
            p=by_slug[slug]
            notes = review.get("highlight_notes", {}).get(slug, p.get("current_check", {}).get("notes", []))
            parts.append(f'| {product_link(p)} | {cell(" / ".join(notes))} |')
    parts += ['## 現在のカタログで確認が残る対象',
              '公式ページの取得制約、同名製品、提供範囲の不明確さを残しています。取得できないことだけで終了や非対応とは判断していません。',
              '| 対象 | 確認が残る理由 |\n| --- | --- |']
    for p in unresolved:
        parts.append(f'| {product_link(p)} | {cell(" / ".join(p["current_check"].get("notes", [])))} |')
    parts += ['## 過去の資料と新しい情報の分離',
              '2026年10月27日の40件の詳細調査・画像・動画を保存しています。該当ページでは今回の確認結果を先に表示し、その下に当時の本文を調査日付きで残しています。以前の料金、画面、製品名を現行の条件として読み替えないでください。',
              '同名製品・旧名称は別名と注記で追えるようにしました。QA代行の料金をセルフサービス製品へ流用せず、社内利用の事例を外販サービスとして数えないよう分類を修正しています。']
    # Keep table rows adjacent; prose blocks remain separated for Markdown parsing.
    text='\n\n'.join(parts)
    text=re.sub(r'\|\n\n\|', '|\n|', text)
    (CONTENT/'coverage-review.md').write_text(text+'\n')


def sync_coverage_mapping(catalog):
    path = CONTENT / 'coverage-mapping.json'
    if not path.exists():
        return
    data = json.loads(path.read_text())
    products = {p['slug']: p for p in catalog['products']}
    labels = {'already_listed':'既存ページに掲載','alias':'別名・製品群として掲載','new_missing':'今回追加','excluded':'対象外'}
    groups = {}
    for row in data['mapping']:
        groups.setdefault(row['group'], []).append(row)
    parts = ['# 過去の調査名と掲載先の対応表', '確認日：2026-12-20。',
             '[更新・漏れ確認](coverage-review.md)・[製品一覧](index.md)・[対応表CSV](coverage-mapping.csv)',
             data['coverage_note'],
             '異なる調査に同じ製品が登場するため、行数は製品数ではありません。名称の対応付けと現行機能の確認は別の作業です。現在の確認状況はリンク先を参照してください。']
    csv_rows=[]
    for group, rows in groups.items():
        table=['| 過去の調査名 | 掲載先 | 扱い |','| --- | --- | --- |']
        for row in rows:
            links='・'.join(f'[{products[s]["name"]}](competitor-products/{s}.md)' for s in row['slugs']) or '—'
            note=labels.get(row['disposition'],row['disposition'])+('。'+row['note'] if row['note'] else '')
            table.append(f'| {row["name"].replace("|", "／")} | {links} | {note.replace("|", "／")} |')
            csv_rows.append([group,row['name'],labels.get(row['disposition'],row['disposition']),row['note'],' | '.join(f'https://mine2424.github.io/oprol-qa-research/competitor-products/{s}.html' for s in row['slugs'])])
        parts += ['## '+group,'\n'.join(table)]
    (CONTENT/'coverage-mapping.md').write_text('\n\n'.join(parts)+'\n')
    with (SITE/'coverage-mapping.csv').open('w',encoding='utf-8-sig',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['調査のまとまり','過去の名称','扱い','補足','掲載先URL'])
        writer.writerows(csv_rows)
