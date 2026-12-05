export function initReveal() {
  // Reveal on scroll
  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        revealObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  document.querySelectorAll(".reveal").forEach((el) => revealObserver.observe(el));

  // Counters
  const counterObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const target = +el.dataset.target;
      let count = 0;
      const step = Math.max(1, Math.ceil(target / 60));
      const tick = () => {
        count += step;
        if (count >= target) { el.textContent = target; }
        else { el.textContent = count; requestAnimationFrame(tick); }
      };
      tick();
      counterObserver.unobserve(el);
    });
  }, { threshold: 0.5 });
  document.querySelectorAll(".counter").forEach((el) => counterObserver.observe(el));

  // Footer Year
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();
}