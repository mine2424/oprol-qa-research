"""Check catalog coverage and real local navigation in the generated site."""

from collections import Counter
import csv
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from catalog import CATEGORIES, STATUSES, CHECK_OUTCOMES, load_catalog

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids = set()
        self.links = []
        self.items = []
        self.h1_count = 0
        self.feed(path.read_text())

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "h1":
            self.h1_count += 1
        if "data-filter-item" in attrs:
            self.items.append(attrs)
        for attribute in ("href", "src", "poster"):
            if attrs.get(attribute):
                self.links.append((tag, attribute, attrs[attribute]))


def check():
    catalog = load_catalog()
    products = catalog["products"]
    errors = []
    slugs = {product["slug"] for product in products}
    pages = {path.resolve(): Page(path) for path in SITE.rglob("*.html")}
    actual_slugs = {path.stem for path in (SITE / "competitor-products").glob("*.html") if path.stem != "README"}
    if actual_slugs != slugs:
        errors.append(f"Detail pages do not match catalog: missing={slugs - actual_slugs}, extra={actual_slugs - slugs}")
    for path, page in pages.items():
        if page.h1_count != 1:
            errors.append(f"{path.relative_to(SITE)}: expected one h1, got {page.h1_count}")
        for tag, attribute, url in page.links:
            parts = urlsplit(url)
            if parts.scheme or parts.netloc:
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(SITE):
                errors.append(f"{path.relative_to(SITE)}: link outside site: {url}")
            elif not target.exists():
                errors.append(f"{path.relative_to(SITE)}: missing {attribute}: {url}")
            elif parts.fragment and target.suffix == ".html" and unquote(parts.fragment) not in pages[target].ids:
                errors.append(f"{path.relative_to(SITE)}: missing anchor: {url}")
    for name in ("index.html", "catalog-comparison.html", "competitor-products/README.html"):
        page = pages[(SITE / name).resolve()]
        if len(page.items) != len(products):
            errors.append(f"{name}: count {len(page.items)} != {len(products)}")
        names = Counter(item.get("data-name") for item in page.items)
        if names != Counter(product["name"] for product in products):
            errors.append(f"{name}: inventory differs from catalog")
        for product, item in zip(products, page.items):
            if item.get("data-category") != product["category"] or item.get("data-status") != product["status"]:
                errors.append(f"{name}: incorrect filter metadata: {product['slug']}")
            for alias in product.get("aliases", []):
                if alias not in item.get("data-search", ""):
                    errors.append(f"{name}: alias not searchable: {alias}")
    exported = json.loads((SITE / "catalog.json").read_text())
    if exported != catalog:
        errors.append("JSON export differs from source catalog")
    with (SITE / "catalog.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if [row["名称"] for row in rows] != [product["name"] for product in products]:
        errors.append("CSV inventory differs from source catalog")
    for product in products:
        if product["status"] == "verified" and (not product.get("checked_on") or not product.get("sources")):
            errors.append(f"Verified record lacks date or source: {product['slug']}")
        for related_slug, _ in product.get("related_slugs", []):
            if related_slug not in slugs:
                errors.append(f"Missing related product: {product['slug']} -> {related_slug}")
        check = product.get("current_check", {})
        if catalog.get("coverage_review") and (not check.get("checked_on") or check.get("outcome") not in CHECK_OUTCOMES or not check.get("notes")):
            errors.append(f"Incomplete recheck record: {product['slug']}")
    review = catalog.get("coverage_review")
    if review:
        added = [row["slug"] for row in review["additions"]]
        batches = catalog.get("update_batches", [])
        total = review["baseline_count"] + len(added)
        known_additions = set(added)
        if len(known_additions) != len(added) or not known_additions <= slugs:
            errors.append("Coverage audit additions do not reconcile with the catalog")
        for batch in batches:
            batch_slugs = [row["slug"] for row in batch["additions"]]
            if batch["baseline_count"] != total or len(set(batch_slugs)) != len(batch_slugs) or known_additions.intersection(batch_slugs) or not set(batch_slugs) <= slugs:
                errors.append(f"Update batch does not reconcile: {batch['checked_on']}")
            for slug in batch_slugs:
                product = next((p for p in products if p["slug"] == slug), None)
                if product is None:
                    continue
                if product.get("listed_on") != batch["checked_on"]:
                    errors.append(f"Addition date differs from batch: {slug}")
            known_additions.update(batch_slugs)
            total += len(batch_slugs)
        if total != len(products):
            errors.append("Audit history total differs from current catalog")
    serialized = json.dumps(catalog, ensure_ascii=False)
    if re.search(r"libfile_|/workspace/|mine2424/QA-Mesh|\"provenance\"", serialized):
        errors.append("Internal source identifiers found in public catalog")
    # Regression: preserve recorded media, all referenced files and their sections.
    legacy = [product for product in products if product.get("gallery_slug")]
    if len(legacy) != 40:
        errors.append(f"Expected the 40 original gallery records, got {len(legacy)}")
    gallery = pages[(SITE / "competitor-evidence/2026-10-27/gallery.html").resolve()]
    for product in legacy:
        if product["gallery_slug"] not in gallery.ids:
            errors.append(f"Missing archived gallery section: {product['slug']}")
        if product.get("current_check"):
            body = (SITE / f"competitor-products/{product['slug']}.html").read_text()
            if "今回の確認結果" not in body or 'id="archived-research"' not in body or "2026年10月27日" not in body:
                errors.append(f"Current review or dated legacy detail missing: {product['slug']}")
    if errors:
        print("Validation failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(f"Validated {len(products)} catalog entries, {len(pages)} HTML pages, all local files/anchors, CSV/JSON and 40 preserved gallery sections.")
    print("Statuses: " + ", ".join(f"{STATUSES[status]}={count}" for status, count in Counter(product['status'] for product in products).items()))
    return 0


if __name__ == "__main__":
    sys.exit(check())
