// Import all modules
import { initTheme } from './modules/theme.js';
import { initTyping } from './modules/typing.js';
import { initScroll } from './modules/scroll.js';
import { initReveal } from './modules/reveal.js';
import { initMenu } from './modules/menu.js';
import { initProjects } from './modules/projects.js';
import { initCertModal } from './modules/certModal.js';
import { initContact } from './modules/contact.js';
import { initParticles } from './modules/particles.js';

document.addEventListener("DOMContentLoaded", () => {
  // Render Lucide icons
  if (window.lucide) lucide.createIcons();

  // Initialize all features
  initTheme();
  initTyping();
  initScroll();
  initReveal();
  initMenu();
  initProjects();
  initCertModal();
  initContact();
  initParticles();
});