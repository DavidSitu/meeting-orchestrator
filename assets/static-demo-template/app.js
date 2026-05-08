const buttons = Array.from(document.querySelectorAll("[data-view]"));
const views = Array.from(document.querySelectorAll(".view"));
const form = document.querySelector("#reviewForm");
const primaryAction = document.querySelector("#primaryAction");

function showView(viewId) {
  buttons.forEach((button) => {
    button.classList.toggle("is-active", button.dataset.view === viewId);
  });

  views.forEach((view) => {
    view.classList.toggle("is-visible", view.id === viewId);
  });
}

buttons.forEach((button) => {
  button.addEventListener("click", () => showView(button.dataset.view));
});

if (primaryAction) {
  primaryAction.addEventListener("click", () => showView("workflow"));
}

if (form) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const status = form.querySelector(".form-status");
    const note = new FormData(form).get("note");
    status.textContent = note
      ? "Feedback saved locally for this demo session."
      : "Add a note before saving feedback.";
  });
}
