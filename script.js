(() => {
  const root = document.documentElement;
  const button = document.querySelector('.theme-toggle');
  if (!button) return;

  const applyTheme = (theme) => {
    root.dataset.theme = theme;
    button.textContent = theme === 'dark' ? 'Light' : 'Dark';
    button.setAttribute('aria-label', `Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`);
  };

  let theme = 'light';
  try {
    if (localStorage.getItem('theme') === 'dark') theme = 'dark';
  } catch { /* The page remains usable when browser storage is unavailable. */ }
  applyTheme(theme);
  button.hidden = false;
  button.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem('theme', next); } catch { /* Keep the session preference. */ }
  });
})();

(() => {
  const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (motionPreference.matches || !('IntersectionObserver' in window)) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(({ target, isIntersecting }) => {
      if (!isIntersecting) return;
      if (!motionPreference.matches && !target.contains(document.activeElement)) {
        target.classList.add('scroll-enter');
      }
      observer.unobserve(target);
    });
  }, { threshold: 0, rootMargin: '0px 0px -24px 0px' });

  document.querySelectorAll('.profile, .research, .section h2, .news-list li, .publication, .experience-list li, .education-list li')
    .forEach((element) => {
      // The research heading already moves with its section.
      if (element.matches('.research h2')) return;
      observer.observe(element);
    });
})();
