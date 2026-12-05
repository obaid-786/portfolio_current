export function initScroll() {
  const progress = document.getElementById("scroll-progress");
  const scrollTopBtn = document.getElementById("scroll-top");
  const navbar = document.getElementById("navbar");
  const sections = document.querySelectorAll("section[id]");

  function highlightNav() {
    const scrollPos = window.scrollY + 120;
    sections.forEach((sec) => {
      const link = document.querySelector(`.nav-link[href="#${sec.id}"]`);
      if (!link) return;
      if (scrollPos >= sec.offsetTop && scrollPos < sec.offsetTop + sec.offsetHeight) {
        document.querySelectorAll(".nav-link").forEach((l) => l.classList.remove("active"));
        link.classList.add("active");
      }
    });
  }

  window.addEventListener("scroll", () => {
    const scrollTop = window.scrollY;
    const height = document.documentElement.scrollHeight - window.innerHeight;
    if (progress) progress.style.width = `${(scrollTop / height) * 100}%`;

    if (scrollTopBtn) {
      scrollTopBtn.classList.toggle("hidden", scrollTop < 400);
      scrollTopBtn.classList.toggle("flex", scrollTop >= 400);
    }
    navbar?.classList.toggle("scrolled", scrollTop > 20);
    highlightNav();
  });

  scrollTopBtn?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
  
  // Loader screen
  const loader = document.getElementById("loader");
  window.addEventListener("load", () => {
    setTimeout(() => loader && loader.classList.add("opacity-0", "pointer-events-none"), 400);
    setTimeout(() => loader && (loader.style.display = "none"), 900);
  });
}