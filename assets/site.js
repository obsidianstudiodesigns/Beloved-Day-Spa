(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  /* Header: transparent over the hero, solid once the hero has scrolled away */
  const top = $("[data-top]");
  const hero = $(".hero");
  const dock = $("[data-dock]");
  if (top && hero && "IntersectionObserver" in window) {
    new IntersectionObserver(([entry]) => {
      const past = !entry.isIntersecting;
      top.classList.toggle("is-solid", past);
      if (dock) dock.classList.toggle("is-on", past);
    }, { rootMargin: "-72px 0px 0px 0px", threshold: 0 }).observe(hero);
  } else if (top) {
    top.classList.add("is-solid");
    if (dock) dock.classList.add("is-on");
  }

  /* Hide the booking dock while the footer or booking section is on screen, so it never covers links */
  if (dock && "IntersectionObserver" in window) {
    const covers = $$(".foot, #book");
    const seen = new Set();
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => (en.isIntersecting ? seen.add(en.target) : seen.delete(en.target)));
      dock.toggleAttribute("data-away", seen.size > 0);
    });
    covers.forEach((c) => io.observe(c));
  }

  /* Mobile menu */
  const btn = $("[data-menu]");
  const nav = $("#nav");
  if (btn && nav) {
    const set = (open) => {
      btn.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("is-open", open);
      top.classList.toggle("menu-open", open);
    };
    btn.addEventListener("click", () => set(btn.getAttribute("aria-expanded") !== "true"));
    nav.addEventListener("click", (ev) => { if (ev.target.closest("a")) set(false); });
    document.addEventListener("keydown", (ev) => {
      if (ev.key === "Escape" && nav.classList.contains("is-open")) { set(false); btn.focus(); }
    });
    matchMedia("(min-width: 861px)").addEventListener("change", (m) => { if (m.matches) set(false); });
  }

  /* Treatment tabs (WAI-ARIA tabs pattern, arrow keys move between groups) */
  const list = $("[role=tablist]");
  if (list) {
    const tabs = $$("[role=tab]", list);
    const select = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        const panel = document.getElementById(t.getAttribute("aria-controls"));
        panel.hidden = !on;
        if (on) { panel.classList.remove("is-in"); void panel.offsetWidth; panel.classList.add("is-in"); }
      });
      if (focus) tab.focus();
      tab.scrollIntoView({ block: "nearest", inline: "nearest", behavior: "smooth" });
    };
    tabs.forEach((t, i) => {
      t.addEventListener("click", () => select(t, false));
      t.addEventListener("keydown", (ev) => {
        let n = null;
        if (ev.key === "ArrowRight") n = (i + 1) % tabs.length;
        if (ev.key === "ArrowLeft") n = (i - 1 + tabs.length) % tabs.length;
        if (ev.key === "Home") n = 0;
        if (ev.key === "End") n = tabs.length - 1;
        if (n !== null) { ev.preventDefault(); select(tabs[n], true); }
      });
    });
  }

  /* Recent work lightbox */
  const box = $("[data-lightbox]");
  if (box && typeof box.showModal === "function") {
    const pic = $("[data-lb-img]", box);
    let opener = null;
    $$(".tile").forEach((tile) => tile.addEventListener("click", () => {
      opener = tile;
      pic.src = tile.dataset.full;
      pic.alt = tile.dataset.alt;
      box.showModal();
    }));
    $("[data-close]", box).addEventListener("click", () => box.close());
    box.addEventListener("click", (ev) => { if (ev.target === box) box.close(); });
    box.addEventListener("close", () => { if (opener) opener.focus(); });
  } else {
    $$(".tile").forEach((tile) => tile.addEventListener("click", () => window.open(tile.dataset.full, "_blank", "noopener")));
  }
})();
