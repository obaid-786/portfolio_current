export function initContact() {
  const form = document.getElementById("contact-form");
  const status = document.getElementById("form-status");
  const submitBtn = document.getElementById("submit-btn");

  function showStatus(msg, colorClass) {
    if (!status) return;
    status.textContent = msg;
    status.className = `text-sm text-center ${colorClass}`;
    status.classList.remove("hidden");
  }

  form?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const payload = {
      name: form.name.value.trim(),
      email: form.email.value.trim(),
      subject: form.subject.value.trim(),
      message: form.message.value.trim(),
    };
    submitBtn.disabled = true;
    submitBtn.classList.add("opacity-60");
    showStatus("Sending…", "text-slate-500");

    try {
      const res = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await res.json();
      if (res.ok && data.success) {
        showStatus(data.message, "text-green-500");
        form.reset();
      } else {
        showStatus(data.message || "Failed to send. Try again.", "text-red-500");
      }
    } catch (err) {
      showStatus("Network error. Please try again.", "text-red-500");
    } finally {
      submitBtn.disabled = false;
      submitBtn.classList.remove("opacity-60");
    }
  });
}