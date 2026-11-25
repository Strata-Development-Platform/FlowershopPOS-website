'use strict';
(() => {
  const menu = document.querySelector('.menu-toggle');
  const nav = document.getElementById('site-nav');
  const narrow = window.matchMedia('(max-width: 1000px)');
  if (menu && nav) {
    const setMenu = open => { menu.setAttribute('aria-expanded', String(open)); nav.dataset.collapsed = String(narrow.matches && !open); };
    menu.hidden = false;
    setMenu(false);
    menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
    narrow.addEventListener('change', () => setMenu(false));
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') { setMenu(false); menu.focus(); } });
    nav.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  }
  document.querySelectorAll('[data-enhance]').forEach(el => { el.hidden = false; });
  const showcase = document.querySelector('[data-workflow-showcase]');
  if (showcase) {
    const tabs = [...showcase.querySelectorAll('[data-workflow-tab]')];
    const panels = [...showcase.querySelectorAll('[data-workflow-panel]')];
    showcase.querySelector('nav').setAttribute('role', 'tablist');
    const select = (index, focus = false) => {
      tabs.forEach((tab, i) => {
        tab.setAttribute('aria-selected', String(i === index));
        tab.tabIndex = i === index ? 0 : -1;
        panels[i].hidden = i !== index;
      });
      if (focus) tabs[index].focus();
    };
    tabs.forEach((tab, index) => {
      tab.id = 'tab-' + tab.dataset.workflowTab;
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-controls', panels[index].id);
      panels[index].setAttribute('role', 'tabpanel');
      panels[index].setAttribute('aria-labelledby', tab.id);
      tab.addEventListener('click', event => {event.preventDefault(); select(index);});
      tab.addEventListener('keydown', event => {
        let next;
        if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
        if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
        if (event.key === 'Home') next = 0;
        if (event.key === 'End') next = tabs.length - 1;
        if (next !== undefined) {event.preventDefault(); select(next, true);}
      });
    });
    const fromHash = tabs.findIndex(tab => '#' + tab.dataset.workflowTab === location.hash);
    select(fromHash < 0 ? 0 : fromHash);
  }
  const normalize = text => text.toLocaleLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
  const matches = (text, query) => query.trim().split(/\s+/).filter(Boolean).every(term => normalize(text).includes(normalize(term)));
  const featureSearch = document.getElementById('feature-search');
  if (featureSearch) {
    let category = 'all';
    const cards = [...document.querySelectorAll('[data-feature]')];
    const filter = () => {
      let count = 0;
      cards.forEach(card => { card.hidden = !(matches(card.textContent + ' ' + card.dataset.keywords, featureSearch.value) && (category === 'all' || card.dataset.group === category)); if (!card.hidden) count++; });
      document.getElementById('feature-status').textContent = `${count} of ${cards.length} features`;
      document.getElementById('feature-empty').hidden = count !== 0;
    };
    featureSearch.addEventListener('input', filter);
    document.querySelectorAll('[data-filter]').forEach(button => button.addEventListener('click', () => {
      category = button.dataset.filter;
      document.querySelectorAll('[data-filter]').forEach(other => other.setAttribute('aria-pressed', String(other === button)));
      filter();
    }));
    filter();
  }
  const search = document.getElementById('manual-search');
  if (!search) return;
  const articles = [...document.querySelectorAll('[data-article]')];
  const groups = [...document.querySelectorAll('[data-manual-group]')];
  const status = document.getElementById('manual-status');
  const normalOpen = new Set();
  let searching = false;
  const detailsFor = article => article.querySelector('details');
  const filter = () => {
    const query = search.value.trim();
    if (query && !searching) { normalOpen.clear(); articles.forEach(a => { if (detailsFor(a).open) normalOpen.add(a.id); }); }
    const leavingSearch = searching && !query;
    searching = Boolean(query);
    let count = 0;
    articles.forEach(a => {
      a.hidden = !matches(a.textContent + ' ' + a.dataset.keywords, query);
      if (!a.hidden) count++;
      if (searching && !a.hidden) detailsFor(a).open = true;
      else if (leavingSearch) detailsFor(a).open = normalOpen.has(a.id);
    });
    groups.forEach(group => {
      group.hidden = ![...group.querySelectorAll('[data-article]')].some(a => !a.hidden);
      document.querySelector(`[data-toc="${group.id}"]`).hidden = group.hidden;
    });
    status.textContent = searching ? `${count} of ${articles.length} tasks match` : `${articles.length} tasks available`;
    document.getElementById('manual-empty').hidden = count !== 0;
  };
  search.addEventListener('input', filter);
  document.getElementById('clear-search').addEventListener('click', () => { search.value = ''; filter(); search.focus(); });
  document.getElementById('expand-all').addEventListener('click', () => articles.filter(a => !a.hidden).forEach(a => { detailsFor(a).open = true; }));
  document.getElementById('collapse-all').addEventListener('click', () => articles.forEach(a => { detailsFor(a).open = false; }));
  const revealHash = () => {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target = document.getElementById(id);
    if (!target) return;
    if (target.matches('[data-article]')) { search.value = ''; filter(); detailsFor(target).open = true; }
    document.querySelectorAll('[data-toc]').forEach(link => link.removeAttribute('aria-current'));
    const group = target.closest('[data-manual-group]');
    if (group) document.querySelector(`[data-toc="${group.id}"]`).setAttribute('aria-current', 'location');
    if (target.matches('[data-article], [data-manual-group]')) target.scrollIntoView({block:'start', behavior:'instant'});
  };
  window.addEventListener('hashchange', revealHash);
  document.querySelectorAll('a[href^="#"]').forEach(link => link.addEventListener('click', () => { if (link.hash === location.hash) revealHash(); }));
  let printState;
  const preparePrint = () => {
    if (printState) return;
    printState = articles.map(a => [a, a.hidden, detailsFor(a).open]);
    articles.forEach(a => { a.hidden = false; detailsFor(a).open = true; });
    groups.forEach(group => { group.hidden = false; });
  };
  const restorePrint = () => {
    if (!printState) return;
    printState.forEach(([a, hidden, open]) => { a.hidden = hidden; detailsFor(a).open = open; });
    groups.forEach(group => { group.hidden = ![...group.querySelectorAll('[data-article]')].some(a => !a.hidden); });
    printState = undefined;
  };
  window.addEventListener('beforeprint', preparePrint);
  window.addEventListener('afterprint', restorePrint);
  document.getElementById('print-manual').addEventListener('click', () => { preparePrint(); try { window.print(); } finally { restorePrint(); } });
  filter();
  revealHash();
})();
