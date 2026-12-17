/* Tables remain readable and downloadable without JavaScript. */
for (const section of document.querySelectorAll(".catalogue")) {
  const form = section.querySelector("form");
  const output = section.querySelector("output");
  const normalise = value => value.normalize("NFD").replace(/\p{M}/gu, "").toLocaleLowerCase().trim();
  const items = Array.from(section.querySelectorAll("tbody tr"), row => ({
    row, text: normalise(Array.from(row.cells, cell => cell.textContent).join(" "))
  }));
  const parameters = new URLSearchParams(location.search);
  for (const control of form.elements) {
    if (control.name && parameters.has(control.name)) {
      control.value = parameters.get(control.name);
      if (control.selectedIndex === -1) control.value = "";
    }
  }
  function apply(writeURL = true) {
    const params = new URLSearchParams();
    for (const [name, value] of new FormData(form)) if (value) params.set(name, value);
    const query = normalise(params.get("find") || "");
    const facets = Array.from(params).filter(([name]) => name !== "find");
    let count = 0;
    for (const {row, text} of items) {
      row.hidden = !text.includes(query) || facets.some(([key, value]) => row.dataset[key] !== value);
      if (!row.hidden) count++;
    }
    output.textContent = count.toLocaleString() + " of " + items.length.toLocaleString() + " records";
    section.querySelector(".no-match").hidden = count !== 0;
    if (writeURL && location.protocol !== "file:") {
      const url = new URL(location.href);
      url.search = params.toString();
      history.replaceState(history.state, "", url);
    }
  }
  form.addEventListener("submit", event => event.preventDefault());
  form.addEventListener("input", () => apply());
  form.addEventListener("reset", () => requestAnimationFrame(() => apply()));
  form.hidden = false;
  apply(false);
}
