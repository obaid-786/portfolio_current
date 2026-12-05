export function initCertModal() {
  const certModal = document.getElementById("cert-modal");
  const certModalImg = document.getElementById("cert-modal-img");
  const certModalClose = document.getElementById("cert-modal-close");

  function openCertModal(src) {
    if (!src || !certModal || !certModalImg) return;
    certModalImg.src = src;
    certModal.classList.remove("hidden");
    certModal.classList.add("flex");
    document.body.style.overflow = "hidden";
  }
  
  function closeCertModal() {
    if (!certModal) return;
    certModal.classList.add("hidden");
    certModal.classList.remove("flex");
    if (certModalImg) certModalImg.src = "";
    document.body.style.overflow = "";
  }

  document.querySelectorAll(".cert-card").forEach((card) => {
    card.addEventListener("click", () => {
      const full = card.dataset.full || card.dataset.thumb;
      openCertModal(full);
    });
  });

  certModalClose?.addEventListener("click", closeCertModal);
  certModal?.addEventListener("click", (e) => {
    if (e.target === certModal) closeCertModal();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeCertModal();
  });
}