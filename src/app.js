(() => {
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.nav-links');
  if (menu && nav) {
    document.documentElement.classList.add('menu-ready');
    function setMenu(open) {
      menu.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('is-open', open);
    }
    menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
    nav.addEventListener('click', () => setMenu(false));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        menu.focus();
      }
    });
    window.matchMedia('(min-width: 741px)').addEventListener('change', () => setMenu(false));
  }

  const filters = document.querySelector('.topic-filters');
  if (filters) {
    const cards = [...document.querySelectorAll('[data-project-area]')];
    const buttons = [...filters.querySelectorAll('[data-filter]')];
    const status = document.getElementById('filter-status');
    filters.hidden = false;
    for (const button of buttons) {
      button.addEventListener('click', () => {
        const topic = button.dataset.filter;
        let visible = 0;
        for (const card of cards) {
          card.hidden = topic !== 'all' && !card.dataset.projectArea.split(' ').includes(topic);
          if (!card.hidden) visible++;
        }
        for (const tab of buttons) tab.setAttribute('aria-pressed', String(tab === button));
        status.textContent = visible + (visible === 1 ? ' project shown' : ' projects shown');
      });
    }
  }

  let timer;
  function announce(message) {
    let toast = document.querySelector('.toast');
    if (!toast) {
      toast = document.createElement('div');
      toast.className = 'toast';
      toast.setAttribute('role', 'status');
      document.body.append(toast);
    }
    clearTimeout(timer);
    toast.hidden = false;
    toast.textContent = message;
    timer = setTimeout(() => { toast.hidden = true; }, 3500);
  }
  document.querySelectorAll('[data-copy-citation]').forEach(button => {
    button.addEventListener('click', async () => {
      const citation = document.getElementById(button.dataset.copyCitation);
      if (!citation) return;
      try {
        await navigator.clipboard.writeText(citation.textContent.trim());
        announce('Citation copied.');
      } catch {
        const details = citation.closest('details');
        if (details) details.open = true;
        const range = document.createRange();
        range.selectNodeContents(citation);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        announce('Citation selected. Use your browser’s Copy command.');
      }
    });
  });
  document.querySelectorAll('[data-print]').forEach(button => button.addEventListener('click', () => window.print()));
})();
