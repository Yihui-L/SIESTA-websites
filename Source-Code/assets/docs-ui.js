(() => {
  "use strict";
  const normalizePath = path => path.replace(/index\.html$/, "");
  const localLinks = [...document.querySelectorAll(".side-toc li a")].filter(link =>
    normalizePath(link.pathname) === normalizePath(location.pathname));
  const defaultLink = localLinks.find(link => link.hasAttribute("aria-current"));
  function markSection() {
    const target = document.getElementById(location.hash.slice(1));
    const selected = localLinks.find(link => {
      if (!link.hash || !target) return false;
      return document.getElementById(link.hash.slice(1))?.contains(target);
    }) || defaultLink;
    for (const link of localLinks) {
      if (link === selected) link.setAttribute("aria-current", link.hash ? "location" : "page");
      else link.removeAttribute("aria-current");
    }
  }
  window.addEventListener("hashchange", markSection);
  markSection();
  const reference = document.querySelector("#parameter-reference");
  if (reference) {
    const query = reference.querySelector("#param-query");
    const count = reference.querySelector("#param-count");
    const rows = [...reference.querySelectorAll("tr[data-param]")];
    const groups = [...reference.querySelectorAll("#parameter-tables section")];
    const normalize = str => str.normalize("NFKC").toLowerCase().trim();
    function filterRows() {
      const words = normalize(query.value).split(/\s+/u).filter(Boolean);
      let matches = 0;
      for (const row of rows) {
        const name = normalize(row.dataset.param);
        const text = normalize(row.textContent + " " + row.closest("section").querySelector("h2").textContent);
        row.hidden = !words.every(word => text.includes(word) ||
          name.replaceAll("_", "").includes(word.replaceAll("_", "")));
        if (!row.hidden) matches++;
      }
      for (const group of groups) {
        group.hidden = !group.querySelector("tr[data-param]:not([hidden])");
      }
      count.textContent = matches ? matches + " / " + rows.length + " 个参数" : "没有匹配的参数，请尝试其他关键词。";
    }
    function clearQuery() {
      query.value = "";
      filterRows();
    }
    function revealTarget() {
      const target = document.getElementById(location.hash.slice(1));
      if (target && reference.contains(target) && target.closest("[hidden]")) {
        clearQuery();
        target.scrollIntoView();
      }
    }
    query.addEventListener("input", filterRows);
    reference.querySelector("#param-clear").addEventListener("click", () => {
      clearQuery();
      query.focus();
    });
    reference.querySelector(".param-index").addEventListener("click", event => {
      if (event.target.closest("a")) clearQuery();
    });
    window.addEventListener("hashchange", revealTarget);
    reference.querySelector(".parameter-filter").hidden = false;
    filterRows();
    revealTarget();
  }
  const form = document.querySelector("#doc-search");
  const items = document.querySelector("#doc-search-items");
  const status = document.querySelector("#doc-search-status");
  if (!form || !items || !status) return;
  const input = form.querySelector("input");
  const clean = value => value.normalize("NFKC").toLowerCase().trim();
  function search() {
    const query = input.value.trim();
    const terms = clean(query).split(/\s+/u).filter(Boolean);
    items.replaceChildren();
    const corpus = window.SIESTA_SEARCH_INDEX || [];
    if (!terms.length) {status.textContent = "输入关键词查找手册、参数和算例。"; return;}
    const matches = corpus.map(entry => {
      const title = clean(entry.title), text = clean(entry.text + " " + entry.section);
      const exact = title.split(" · ")[0] === clean(query);
      return {entry, score: exact ? 1000 : terms.every(term => title.includes(term) || text.includes(term))
        ? terms.reduce((n, term) => n + (title.includes(term) ? 3 : 1), 0) : 0};
    }).filter(match => match.score).sort((a,b) => b.score-a.score);
    status.textContent = matches.length ? "匹配 " + matches.length + " 条" + (matches.length > 40 ? "（显示前 40 条）" : "") : "没有匹配结果。";
    for (const {entry} of matches.slice(0, 40)) {
      const row = document.createElement("li"), link = document.createElement("a"), desc = document.createElement("p");
      link.href = entry.url;
      link.textContent = entry.title;
      const value = clean(entry.text);
      const offset = value.indexOf(terms[0]);
      const start = offset > 32 ? offset - 32 : 0;
      desc.textContent = (start ? "…" : "") + entry.text.slice(start, start + 130) + (entry.text.length > start + 130 ? "…" : "");
      if (entry.section && entry.section !== entry.title) {
        const section = document.createElement("span");
        section.className = "search-section";
        section.textContent = entry.section;
        row.append(section);
      }
      row.append(link, desc); items.append(row);
    }
  }
  form.addEventListener("submit", e => e.preventDefault());
  input.addEventListener("input", search);
  input.value = new URLSearchParams(location.search).get("q") || "";
  search();
})();
