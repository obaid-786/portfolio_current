export function initProjects() {
  // Filtering
  const filterBtns = document.querySelectorAll(".filter-btn");
  const projectCards = document.querySelectorAll(".project-card");
  
  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const filter = btn.dataset.filter;
      filterBtns.forEach((b) => {
        b.classList.remove("bg-brand", "text-white");
        b.classList.add("glass");
      });
      btn.classList.add("bg-brand", "text-white");
      btn.classList.remove("glass");
      
      projectCards.forEach((card) => {
        const match = filter === "all" || card.dataset.category === filter;
        card.style.display = match ? "flex" : "none";
      });
    });
  });

  // Card Click to navigate
  document.querySelectorAll(".project-card[data-href]").forEach((card) => {
    card.addEventListener("click", () => {
      window.location.href = card.dataset.href;
    });
  });
}