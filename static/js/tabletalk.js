// The browser's own <dialog> handles focus, Escape and returning to the book.
(() => {
  document.querySelectorAll("[data-dialog]").forEach((book) => {
    book.addEventListener("click", () => document.getElementById(book.dataset.dialog).showModal());
  });
  // A click on the backdrop lands on the dialog itself, outside its content.
  document.querySelectorAll("dialog").forEach((dialog) => {
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close();
    });
  });
})();
