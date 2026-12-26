// Light and dark for the reading pages. Loaded in <head> so the right one is
// in place before the page is drawn. The choice is remembered on this device.
(() => {
  const root = document.documentElement;
  const key = "reading-theme";
  let saved = null;
  try { saved = localStorage.getItem(key); } catch { /* storage is blocked */ }
  root.dataset.theme = saved || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme-switch");
    const label = () => {
      const other = root.dataset.theme === "dark" ? "Light" : "Dark";
      button.textContent = other;
      button.setAttribute("aria-label", `Switch to ${other.toLowerCase()} page`);
    };
    button.addEventListener("click", () => {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      try { localStorage.setItem(key, root.dataset.theme); } catch { /* not remembered */ }
      label();
    });
    label();
    button.hidden = false;
  });
})();
