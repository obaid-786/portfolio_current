export function initTyping() {
  const typingEl = document.getElementById("typing");
  const roles = ["Software Developer", "FastAPI Developer", "AI Engineer", "IoT Developer", "ML Enthusiast"];
  let roleIndex = 0, charIndex = 0, deleting = false;

  function type() {
    if (!typingEl) return;
    const current = roles[roleIndex];
    typingEl.textContent = current.substring(0, charIndex);
    if (!deleting && charIndex < current.length) {
      charIndex++; setTimeout(type, 90);
    } else if (deleting && charIndex > 0) {
      charIndex--; setTimeout(type, 45);
    } else {
      if (!deleting) { deleting = true; setTimeout(type, 1400); }
      else { deleting = false; roleIndex = (roleIndex + 1) % roles.length; setTimeout(type, 300); }
    }
  }
  type();
}