// Stops a second letter being sent while the first is on its way.
(() => {
  const form = document.querySelector("form.letter");
  if (!form) return;
  const button = form.querySelector("[type=submit]");
  const label = button.textContent;
  form.addEventListener("submit", () => {
    button.disabled = true;
    button.textContent = "Sending your letter";
  });
  window.addEventListener("pageshow", () => {
    button.disabled = false;
    button.textContent = label;
  });
  const wrong = form.querySelector("[aria-invalid=true]");
  if (wrong) wrong.focus();
})();
