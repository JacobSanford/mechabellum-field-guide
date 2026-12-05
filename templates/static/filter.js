(() => {
  const input = document.getElementById("unit-filter");
  if (!input) return;
  const sections = Array.from(document.querySelectorAll("section.enemy"));
  input.addEventListener("input", () => {
    const q = input.value.trim().toLowerCase();
    for (const s of sections) {
      s.hidden = q !== "" && !s.dataset.name.includes(q);
    }
  });
})();
