// Upgrades: filter the unit entries by name; Enter jumps to the first match, "/" focuses the box.
// Without this script the box stays hidden and the jump links work as plain anchors.
(() => {
  const input = document.getElementById("up-filter");
  if (!input) return;
  const nav = input.closest(".jump");
  const none = nav.querySelector(".none");
  const status = document.getElementById("up-filter-status");
  const units = Array.from(document.querySelectorAll("section.up-unit"));
  const chips = new Map(
    Array.from(nav.querySelectorAll("a[href^='#up-']")).map((a) => [a.hash.slice(1), a.parentElement]),
  );

  input.hidden = false;
  input.addEventListener("input", () => {
    const q = input.value.trim().toLowerCase();
    let shown = 0;
    for (const s of units) {
      const match = q === "" || s.dataset.name.includes(q);
      s.hidden = !match;
      chips.get(s.id).hidden = !match;
      if (match) shown += 1;
    }
    none.hidden = shown > 0;
    status.textContent =
      q === "" ? "" : shown === 0 ? "No units match." : `${shown} unit${shown === 1 ? "" : "s"} match.`;
  });
  input.addEventListener("keydown", (ev) => {
    if (ev.key !== "Enter") return;
    const first = units.find((s) => !s.hidden);
    if (first) first.scrollIntoView({ block: "start" });
  });
  addEventListener("keydown", (ev) => {
    if (ev.key !== "/" || ev.target.closest("input, textarea")) return;
    ev.preventDefault();
    input.focus();
  });
})();
