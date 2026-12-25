// The text is in the page even offline. Open linked sections and print the full text.
(() => {
  const parts = [...document.querySelectorAll("details.reading-section")];
  const mode = document.querySelector("#reading-mode");
  // Keep the direct links usable for full-screen viewing and CSV downloads.
  // Input tables use the full browser window for their filters and columns.
  const fullPageTables = new Set([
    "design-seed.html", "agent-decision-seed.html", "zotero-additional-design-inputs.html",
    "overton-inputs.html", "confirmed-policy-documents.html"
  ]);
  function addTableViews() {
    for (const link of document.querySelectorAll('li a[href*="tables/"][href$=".html"]')) {
      if (!link.textContent.startsWith("Table ") || link.closest(".method")) continue;
      if (fullPageTables.has(link.pathname.split("/").pop())) continue;
      const item = link.closest("li");
      const button = document.createElement("button");
      button.type = "button";
      button.className = "show-table";
      button.textContent = "Show here";
      button.setAttribute("aria-label", "Show " + link.textContent + " here");
      button.setAttribute("aria-expanded", "false");
      button.addEventListener("click", () => {
        let frame = item.querySelector(":scope > iframe");
        if (!frame) {
          frame = document.createElement("iframe");
          frame.title = link.textContent;
          frame.className = "inline-table";
          frame.src = link.href;
          frame.hidden = true;
          item.append(frame);
        }
        frame.hidden = !frame.hidden;
        button.setAttribute("aria-expanded", String(!frame.hidden));
        button.textContent = frame.hidden ? "Show here" : "Hide table";
        button.setAttribute("aria-label", frame.hidden ? "Show " + link.textContent + " here" : "Hide " + link.textContent);
      });
      link.after(button);
    }
  }
  function reveal() {
    if (!location.hash) return;
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!target) return;
    for (let node = target; node; node = node.parentElement) {
      if (node.tagName === "DETAILS") node.open = true;
    }
    target.scrollIntoView();
  }
  function display() {
    const url = new URL(location.href);
    const full = url.searchParams.get("view") === "full";
    parts.forEach(part => part.open = full);
    if (full) addTableViews();
    if (full) url.searchParams.delete("view");
    else url.searchParams.set("view", "full");
    url.hash = "";
    mode.textContent = full ? "Compact view" : "Read in full";
    mode.href = url.href;
    reveal();
  }
  window.addEventListener("hashchange", reveal);
  // A reader can close a directory, then select the same bookmark again.
  document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener("click", () => {
      if (link.hash === location.hash) reveal();
    });
  });
  let saved;
  window.addEventListener("beforeprint", () => {
    saved = parts.map(part => part.open);
    parts.forEach(part => part.open = true);
  });
  window.addEventListener("afterprint", () => {
    if (saved) parts.forEach((part, i) => part.open = saved[i]);
    saved = null;
  });
  display();
})();
