// Unit counters: show one enemy at a time and filter the picker.
// Without this script every enemy stays on the page and the picker links jump to it.
(() => {
  const picker = document.querySelector(".picker");
  if (!picker) return;
  const input = document.getElementById("unit-filter");
  const links = Array.from(picker.querySelectorAll("a[href^='#']"));
  const none = picker.querySelector(".none");
  const notice = document.getElementById("unit-notice");
  const status = document.getElementById("unit-filter-status");
  const nameOf = (id) => links.find((a) => a.hash === `#${id}`).textContent;
  const sections = new Map(
    Array.from(document.querySelectorAll("section.enemy")).map((s) => [s.id, s]),
  );

  function show(id, animate) {
    const missing = id !== "" && !sections.has(id);
    if (!sections.has(id)) id = links[0].hash.slice(1);
    notice.hidden = !missing;
    if (missing) {
      const asked = decodeURIComponent(location.hash.slice(1)).replace(/-/g, " ");
      notice.textContent = `No counter entry for “${asked}” yet. Showing ${nameOf(id)}.`;
    }
    for (const [sid, s] of sections) {
      s.hidden = sid !== id;
      s.classList.remove("entering");
    }
    const current = sections.get(id);
    if (animate) {
      const n = current.querySelectorAll("article.answer").length;
      status.textContent = `Showing counters for ${nameOf(id)}, ${n} answer${n === 1 ? "" : "s"}.`;
      void current.offsetWidth;
      current.classList.add("entering");
    }
    for (const a of links) {
      if (a.hash === `#${id}`) {
        a.setAttribute("aria-current", "true");
        a.scrollIntoView({ block: "nearest", inline: "nearest" });
      } else {
        a.removeAttribute("aria-current");
      }
    }
  }

  links.forEach((a) =>
    a.addEventListener("click", (ev) => {
      ev.preventDefault();
      history.replaceState(null, "", a.hash);
      show(a.hash.slice(1), true);
      const top = document.querySelector(".counters").getBoundingClientRect().top + scrollY;
      if (scrollY > top) scrollTo({ top });
    }),
  );
  addEventListener("hashchange", () => show(location.hash.slice(1), true));

  document.querySelector(".counters").classList.add("single");
  input.hidden = false;
  input.addEventListener("input", () => {
    const q = input.value.trim().toLowerCase();
    let shown = 0;
    for (const a of links) {
      const match = q === "" || a.dataset.name.includes(q);
      a.parentElement.hidden = !match;
      if (match) shown += 1;
    }
    none.hidden = shown > 0;
    status.textContent =
      q === "" ? "" : shown === 0 ? "No units match." : `${shown} unit${shown === 1 ? "" : "s"} match.`;
  });
  input.addEventListener("keydown", (ev) => {
    if (ev.key !== "Enter") return;
    const first = links.find((a) => !a.parentElement.hidden);
    if (first) first.click();
  });

  addEventListener("keydown", (ev) => {
    if (ev.key !== "/" || ev.target.closest("input, textarea")) return;
    ev.preventDefault();
    input.focus();
  });

  show(location.hash.slice(1), false);
})();
