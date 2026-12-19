const normalize = (text) => text.normalize("NFKC").toLowerCase().trim();

document.querySelectorAll("[data-filter-root]").forEach((root) => {
  const input = root.querySelector("[data-filter-query]");
  const items = [...root.querySelectorAll("[data-filter-item]")];
  const category = root.querySelector("[data-filter-category]");
  const status = root.querySelector("[data-filter-status]");
  const sort = root.querySelector("[data-filter-sort]");
  const list = root.querySelector("[data-filter-list]");
  const params = new URLSearchParams(window.location.search);
  input.value = params.get("q") || "";
  const setSelect = (select, value) => {
    if (select && [...select.options].some((option) => option.value === value)) {
      select.value = value;
    }
  };
  setSelect(category, params.get("category") || "");
  setSelect(status, params.get("status") || "");
  setSelect(sort, params.get("sort") || "default");
  const searchable = new Map(items.map((item) => [item, normalize(item.dataset.search || item.textContent)]));
  const update = (writeUrl = true) => {
    const terms = normalize(input.value).split(/\s+/).filter(Boolean);
    let count = 0;
    items.forEach((item) => {
      item.hidden = !terms.every((term) => searchable.get(item).includes(term)) ||
        Boolean(category?.value && item.dataset.category !== category.value) ||
        Boolean(status?.value && item.dataset.status !== status.value);
      if (!item.hidden) count++;
    });
    if (list && sort) {
      [...items].sort((a, b) => {
        if (sort.value === "name") return a.dataset.name.localeCompare(b.dataset.name, "ja");
        if (sort.value === "newest") return b.dataset.date.localeCompare(a.dataset.date) || Number(a.dataset.order) - Number(b.dataset.order);
        return Number(a.dataset.order) - Number(b.dataset.order);
      }).forEach((item) => list.append(item));
    }
    root.querySelector("[data-filter-count]").textContent =
      `${count} / ${items.length} 件`;
    root.querySelector("[data-filter-empty]").hidden = count > 0;
    if (writeUrl) {
      const url = new URL(window.location.href);
      for (const [key, value] of [["q", input.value.trim()], ["category", category?.value], ["status", status?.value], ["sort", sort?.value === "default" ? "" : sort?.value]]) {
        if (value) url.searchParams.set(key, value);
        else url.searchParams.delete(key);
      }
      window.history.replaceState(null, "", url);
    }
  };
  input.addEventListener("input", () => update());
  [category, status, sort].filter(Boolean).forEach((select) => select.addEventListener("change", () => update()));
  root.querySelector("[data-filter-reset]").addEventListener("click", () => {
    input.value = "";
    if (category) category.value = "";
    if (status) status.value = "";
    if (sort) sort.value = "default";
    update();
    input.focus();
  });
  update(false);
});

document.querySelectorAll(".page-toc details").forEach((details) => {
  const media = window.matchMedia("(min-width: 1100px)");
  const resize = () => {
    details.open = media.matches;
  };
  media.addEventListener("change", resize);
  resize();
});

document.querySelectorAll(".table-scroll").forEach((region) => {
  const resize = () => {
    const scrollable =
      region.scrollWidth > region.clientWidth ||
      region.scrollHeight > region.clientHeight;
    if (scrollable) region.tabIndex = 0;
    else region.removeAttribute("tabindex");
  };
  new ResizeObserver(resize).observe(region);
});

const viewer = document.querySelector("#image-viewer");
const full = document.querySelector("#image-full");
const imageStatus = document.querySelector("#image-status");
let origin = null;
full.addEventListener("load", () => {
  imageStatus.hidden = true;
});
full.addEventListener("error", () => {
  imageStatus.textContent =
    "画像を読み込めませんでした。「元画像を開く」から再度お試しください。";
  imageStatus.hidden = false;
});

document.querySelectorAll("main img").forEach((image) => {
  let trigger = image.closest("a");
  if (!trigger) {
    trigger = document.createElement("button");
    trigger.type = "button";
    trigger.className = "image-trigger";
    image.before(trigger);
    trigger.append(image);
  }
  trigger.setAttribute("aria-label", `${image.alt || "画面"}を拡大`);
  trigger.setAttribute("aria-haspopup", "dialog");
  trigger.addEventListener("click", (event) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey)
      return;
    event.preventDefault();
    origin = trigger;
    imageStatus.textContent = "画像を読み込んでいます…";
    imageStatus.hidden = false;
    full.src = image.currentSrc || image.src;
    full.alt = image.alt;
    document.querySelector("#image-title").textContent =
      image.alt || "画面を拡大";
    document.querySelector("#image-original").href = full.src;
    viewer.showModal();
    document.body.classList.add("viewer-open");
  });
});
document
  .querySelector("#image-close")
  .addEventListener("click", () => viewer.close());
viewer.addEventListener("click", (event) => {
  if (event.target === viewer) viewer.close();
});
viewer.addEventListener("close", () => {
  document.body.classList.remove("viewer-open");
  full.removeAttribute("src");
  origin?.focus();
});
