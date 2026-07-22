/* AJAX form behaviour keeps marketing submissions fast without losing CSRF protection. */
document.addEventListener("DOMContentLoaded", () => {
  const setupApiForm = (form, endpoint, successReset = true) => {
    if (!form) return;
    const message = form.querySelector(".form-message");
    form.addEventListener("submit", async (event) => {
    event.preventDefault();
    message.className = "form-message";
    message.textContent = "Sending…";
    try {
      const response = await fetch(endpoint, { method: "POST", headers: { "X-CSRFToken": form.querySelector("[name=csrfmiddlewaretoken]").value }, body: new FormData(form) });
      const data = await response.json();
      if (response.ok) { if (successReset) form.reset(); message.textContent = data.message; return; }
      message.classList.add("error");
      message.textContent = Object.values(data.errors || {}).flat().map(error => error.message || error).join(" ") || "Please check your details and try again.";
    } catch (_) { message.classList.add("error"); message.textContent = "Connection issue. Please try again."; }
    });
  };
  setupApiForm(document.querySelector("#strategy-form"), "/api/strategy-calls/");
  setupApiForm(document.querySelector("#newsletter-form"), "/api/newsletter/");
});
