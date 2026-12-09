// Keep the ribbon tip aligned with the first news headline across font metrics.
(() => {
  const news = document.getElementById('news');
  const headline = news?.querySelector('.news-entry .news-copy h3');
  const title = headline?.querySelector('a');
  if (!news || !title) return;

  let pending = 0;
  const schedule = () => {
    cancelAnimationFrame(pending);
    pending = requestAnimationFrame(() => {
      const section = news.getBoundingClientRect();
      const text = title.getBoundingClientRect();
      if (section.width <= 0 || text.width <= 0) return;
      const width = Math.min(section.width, Math.max(124, text.right - section.left));
      news.style.setProperty('--news-ribbon-width', `${width}px`);
    });
  };

  if (typeof ResizeObserver !== 'undefined') {
    const observer = new ResizeObserver(schedule);
    observer.observe(news);
    observer.observe(headline);
  }
  window.addEventListener('resize', schedule, { passive: true });
  document.fonts?.ready.then(schedule);
  schedule();
})();
