/* Filters, bookmarks and keyboard-accessible column sorting for Great Tables. */
for (const section of document.querySelectorAll(".catalogue")) {
  const bibliography = section.classList.contains("bibliography");
  const form = section.querySelector("form");
  const output = section.querySelector("output");
  const frame = section.querySelector(".table-frame");
  const tbody = frame.querySelector("tbody");
  const headers = [...section.querySelectorAll("thead th")];
  const normalise = value => value.normalize("NFD").replace(/\p{M}/gu, "").toLocaleLowerCase().trim();
  const items = [...tbody.rows].map((row, index) => {
    const cells = Array.from(row.cells, cell => cell.textContent.trim());
    if (bibliography) cells[0] = row.querySelector("summary").textContent.trim();
    const text = normalise([...cells,...Object.values(row.dataset),
      ...(bibliography ? [row.querySelector(".meta").textContent] : [])].join(" "));
    return {row, index, cells, text};
  });
  const parameters = new URLSearchParams(location.search);
  // Preserve bookmarks for the original search and screening register.
  if (bibliography && (parameters.get("comparison") === "Agency" ||
      ["search","original","search_result"].some(key => parameters.has(key)))) {
    location.replace("seed-register.html" + location.search + location.hash);
    continue;
  }
  for (const control of form.elements) {
    if (control.name && parameters.has(control.name)) {
      control.value = parameters.get(control.name);
      if (control.selectedIndex === -1) control.value = "";
    }
  }
  const collator = new Intl.Collator("en-GB", {numeric:true, sensitivity:"base"});
  function compare(a, b) {
    const number = s => Number(s.replace(/[,%]/g, ""));
    if (Number.isFinite(number(a)) && Number.isFinite(number(b))) return number(a) - number(b);
    return collator.compare(a,b);
  }
  let order = 0;
  function sortBy(value) {
    order = Number.isInteger(value) && Math.abs(value)<=headers.length ? value : 0;
    const key = Math.abs(order)-1;
    headers.forEach((h,i) => h.setAttribute("aria-sort",i===key ? (order>0 ? "ascending" : "descending") : "none"));
    const ordered = [...items].sort((a,b) => {
      if (!order) return a.index-b.index;
      const x = a.cells[key], y = b.cells[key];
      if (x==="·" || y==="·") return Number(x==="·") - Number(y==="·");
      return Math.sign(order)*compare(x,y) || a.index-b.index;
    });
    tbody.replaceChildren(...ordered.map(item => item.row));
    frame.scrollTop = 0;
  }
  function matches(row, key, value) {
    if (bibliography && key === "comparison") {
      const badges = row.dataset.comparison.split(" ");
      return value === "Both" ? badges.includes("Agent") && badges.includes("Style") : badges.includes(value);
    }
    if (key==="search" && value==="Any root") return Boolean(row.dataset.search);
    if (key==="search" && value.endsWith(" incl. shared"))
      return row.dataset.search === "Both" || row.dataset.search === value.split(" ")[0];
    return row.dataset[key] === value;
  }
  function apply(writeURL = true) {
    const params = new URLSearchParams();
    for (const [name, value] of new FormData(form)) if (value) params.set(name, value);
    const query = normalise(params.get("find") || "");
    const facets = Array.from(params).filter(([name]) => name !== "find");
    let count = 0;
    for (const {row, text} of items) {
      row.hidden = !text.includes(query) || facets.some(([key, value]) => !matches(row,key,value));
      if (!row.hidden) count++;
    }
    output.textContent = bibliography
      ? count.toLocaleString() + (count === 1 ? " work" : " works")
      : count.toLocaleString() + " of " + items.length.toLocaleString() + " records";
    section.querySelector(".no-match").hidden = count !== 0;
    frame.scrollTop = 0;
    if (order) params.set("sort",order);
    if (writeURL && location.protocol !== "file:") {
      const url = new URL(location.href);
      url.search = params.toString();
      history.replaceState(history.state, "", url);
    }
  }
  headers.forEach((th,i) => {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = th.textContent.trim();
    button.title = "Sort by "+button.textContent;
    button.addEventListener("click", () => {
      sortBy(order===i+1 ? -order : i+1);
      apply();
    });
    th.replaceChildren(button);
  });
  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("input", () => apply());
  form.addEventListener("reset", () => requestAnimationFrame(() => {sortBy(0); apply();}));
  form.hidden = false;
  sortBy(Number(parameters.get("sort")));
  apply(false);
}
