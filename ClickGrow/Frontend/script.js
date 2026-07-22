/* Lightweight interactions: navigation menu and stat counters. */
document.addEventListener('DOMContentLoaded', () => {
  lucide.createIcons({ attributes: { 'stroke-width': 1.8 } });
  const button = document.getElementById('menu-button');
  const menu = document.getElementById('mobile-menu');
  button.addEventListener('click', () => {
    const open = menu.classList.toggle('hidden') === false;
    button.setAttribute('aria-expanded', open);
    button.textContent = open ? '×' : '☰';
  });
  menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => { menu.classList.add('hidden'); button.setAttribute('aria-expanded', 'false'); button.textContent = '☰'; }));
  const counters = document.querySelectorAll('[data-counter]');
  const observer = new IntersectionObserver(entries => entries.forEach(entry => {
    if (!entry.isIntersecting || entry.target.dataset.done) return;
    const element = entry.target, goal = Number(element.dataset.counter), start = performance.now(), duration = 1200;
    const tick = now => { const progress = Math.min((now - start) / duration, 1); const value = goal * (1 - Math.pow(1 - progress, 3)); element.textContent = (goal % 1 ? value.toFixed(1) : Math.floor(value)) + element.dataset.suffix; if (progress < 1) requestAnimationFrame(tick); };
    element.dataset.done = 'true'; requestAnimationFrame(tick);
  }), { threshold: .35 });
  counters.forEach(counter => observer.observe(counter));
});
