'use strict';
const one = (selector, root = document) => root.querySelector(selector);
const all = (selector, root = document) => [...root.querySelectorAll(selector)];
// Local measurement hooks only. Do not include form contents, URLs or user identifiers.
function buyerAction(action) {
  const detail = {event: 'florist_' + action, page: document.body.dataset.page};
  document.dispatchEvent(new CustomEvent('flowershop:action', {detail}));
  if (Array.isArray(window.dataLayer)) window.dataLayer.push(detail);
}
document.addEventListener('click', event => {
  const link = event.target.closest('a[href]');
  if (!link) return;
  if (link.hostname === 'demo-shop.stratadevplatform.com') buyerAction('demo_click');
  else if (link.protocol === 'mailto:') {
    const intent = link.closest('#review') ? 'migration' : link.hasAttribute('data-quote') ? 'quote' : 'email';
    buyerAction(intent + '_click');
  } else if (link.protocol === 'tel:' && link.closest('footer')) buyerAction('phone_click');
  else if (link.hasAttribute('download')) buyerAction('worksheet_click');
});

const menu = one('#menu');
const portal = one('.portal');
function closeMenu() {
  portal.open = false;
  menu.setAttribute('aria-expanded', 'false');
}
document.addEventListener('click', event => {
  if (event.target.closest('#menu')) {
    portal.open = false;
    menu.setAttribute('aria-expanded', String(menu.getAttribute('aria-expanded') !== 'true'));
  } else if (!event.target.closest('.portal summary')) {
    closeMenu();
  }
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape' || one('dialog[open]')) return;
  if (portal.open) {
    portal.open = false;
    one('summary',portal).focus();
  } else if (menu.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    menu.focus();
  }
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('.site-head')) closeMenu();
  else if (!portal.contains(event.target)) portal.open = false;
});
matchMedia('(max-width:1000px)').addEventListener('change',closeMenu);

function watchOnce(elements, margin, callback) {
  if (!('IntersectionObserver' in window)) {
    elements.forEach(callback);
    return;
  }
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      observer.unobserve(entry.target);
      callback(entry.target);
    }
  }, {rootMargin:margin});
  elements.forEach(element => observer.observe(element));
}
function loadPhoto(img) {
  if (!img.dataset.lazy) return;
  img.classList.remove('loaded');
  img.onload = () => img.classList.add('loaded');
  img.src = img.dataset.lazy;
  delete img.dataset.lazy;
}
watchOnce(all('img[data-lazy]'), '250px 0px', loadPhoto);
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  watchOnce(all('[data-reveal]'), '0px 0px -12px', node => node.classList.add('revealing'));
}
function showImage(button, path, alt) {
  const img = one('img', button);
  button.dataset.full = path;
  img.alt = alt;
  if (img.getAttribute('src') === path) return;
  img.dataset.lazy = path;
  loadPhoto(img);
}

const viewer = one('#viewer');
const zoomButton = one('#zoom-toggle');
function zoom(active) {
  zoomButton.setAttribute('aria-pressed', String(active));
  zoomButton.setAttribute('aria-label', active ? 'Zoom out' : 'Zoom in');
  one('.view-area').scrollTo(0,0);
}
zoomButton.addEventListener('click', () => zoom(zoomButton.getAttribute('aria-pressed') !== 'true'));
viewer.addEventListener('close', () => zoom(false));
document.addEventListener('click', event => {
  const closer = event.target.closest('[data-close]');
  if (closer) closer.closest('dialog').close();
  const trigger = event.target.closest('[data-full]');
  if (!trigger || !viewer.showModal || event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  const label = trigger.dataset.alt || one('img', trigger).alt;
  one('#view-label').textContent = label;
  one('img', viewer).alt = label;
  one('img', viewer).src = trigger.dataset.full;
  viewer.showModal();
});
all('dialog').forEach(dialog => {
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right ||
        event.clientY < box.top || event.clientY > box.bottom) dialog.close();
  });
});

function featureExplorer() {
  const compact = matchMedia('(max-width:760px)');
  const rows = all('.feature-picker details');
  const figure = one('.showcase');
  const shot = one('.screen-shot');
  function positionFigure() {
    const active = rows.find(row => row.open);
    const parent = compact.matches && active ? active : one('.workspace');
    if (figure.parentElement !== parent) parent.append(figure);
  }
  function select(row) {
    for (const other of rows) if (other !== row) other.open = false;
    positionFigure();
    const label = one('summary',row).textContent;
    const src = 'assets/demo/pos-demo-' + row.dataset.image + '.jpg';
    if (shot.dataset.full !== src) showImage(shot, src, 'Sample shop · ' + label);
    shot.setAttribute('aria-label', 'Enlarge ' + label);
    one('#caption').textContent = 'Sample shop · ' + label;
  }
  function followBookmark() {
    const target = document.getElementById(location.hash.slice(1));
    const row = target?.closest('.feature-picker details');
    if (!row) return;
    row.open = true;
    select(row);
    row.scrollIntoView({block:'start', behavior:'instant'});
  }
  positionFigure();
  followBookmark();
  window.addEventListener('hashchange',followBookmark);
  compact.addEventListener('change',positionFigure);
  for (const row of rows) {
    one('summary',row).addEventListener('keydown', event => {
      const index = rows.indexOf(row);
      const jump = {ArrowDown:(index+1) % rows.length, ArrowUp:(index+rows.length-1) % rows.length,
                    Home:0, End:rows.length-1};
      if (!Object.hasOwn(jump, event.key)) return;
      event.preventDefault();
      const next = rows[jump[event.key]];
      next.open = true;
      one('summary',next).focus();
    });
    row.addEventListener('toggle', () => { if (row.open) select(row); });
  }
  for (const link of all('[data-show]')) {
    link.addEventListener('click',event => {
      const row = one('#show-' + link.dataset.show);
      row.open = true;
      select(row);
      if (compact.matches) {
        event.preventDefault();
        one('summary',row).focus({preventScroll:true});
        row.scrollIntoView({block:'start'});
      }
    });
  }
  one('#enlarge').addEventListener('click', () => shot.click());
}

function wireExamples() {
  // Use the catalog photo and ingredient list. The monetary example is fictional.
  const samples = {
    grand: {code:one('#code').textContent, recipe:one('#ingredients').textContent,
      alt:one('#product-photo img').alt, items:130, fee:20},
    ruby: {code:'CH0110123', recipe:'Red gerberas, roses, spray roses, tulips, lily and hypericum, green hydrangea, Green Trick dianthus, calathea leaves, genestra and red ornaments in a bubble bowl.',
      alt:'Robust Ruby in a glass bubble bowl', items:120, fee:15}
  };
  const price = new Intl.NumberFormat('en-US', {style:'currency',currency:'USD'});
  const controls = all('[data-product]');
  for (const control of controls) {
    control.addEventListener('click', () => {
      const key = control.dataset.product;
      const item = samples[key];
      controls.forEach(choice => choice.setAttribute('aria-pressed',String(choice === control)));
      showImage(one('#product-photo'), 'assets/' + key + '.webp',item.alt);
      one('#code').textContent = item.code;
      one('#product').textContent = control.textContent;
      one('#ingredients').textContent = item.recipe;
      one('#items').textContent = price.format(item.items);
      one('#fee').textContent = price.format(item.fee);
      one('#payout').textContent = price.format((item.items + item.fee) * 0.8);
    });
  }
}

function deliveryProof() {
  one('#print-proof').addEventListener('click', async () => {
    const img = one('#delivery img');
    img.loading = 'eager';
    loadPhoto(img);
    try { await img.decode(); } catch { /* The signature and receipt can still be printed. */ }
    document.body.classList.add('proof-print');
    window.print();
  });
  window.addEventListener('afterprint', () => document.body.classList.remove('proof-print'));
}

function guidedTour() {
  const tour = one('#tour');
  const stage = one('.sample-stage .zoom');
  const steps = [
    ['today','getting-started','Start with Today','Two deliveries are due. Check which ticket is already in progress, then look at the delivery run before promising another stop.'],
    ['register','counter-sales','Ring up a walk-in','A shopper adds a card and a plant to an arrangement. Read back the three items and check the total with tax before you take payment.'],
    ['ticket','take-order','Read the ticket','The buyer and recipient may be different people. Check the address and the card message, then print the florist ticket for the design bench.'],
    ['deliveries','dispatch','Plan the route','Start with ready orders. Group nearby stops, check service times and give the driver a list they can finish on time.'],
    ['delivery-log','mobile-delivery','Record the handoff','Open the right stop and confirm who received the flowers. Add a note, photo and signature when appropriate, then mark the delivery complete.'],
    ['delivery-report','delivery-reports','Answer the sender','When someone calls, find the ticket in the shared log. Review the time, notes and any proof the driver saved before answering.'],
    ['wire-services','fsn-inbox','Review a wire','Check the requested date, value and delivery instructions before accepting. Once confirmed, compare the product photo and recipe on the ticket when FSN provides them.'],
    ['accounts','house-accounts','Apply a payment','A regular customer wants to pay part of the bill. Find their open invoices, preview how the payment will be applied and confirm the balance.'],
    ['events','event-proposals','Plan a celebration','A couple has a date and venue in mind. Start a wedding proposal, separate the ceremony flowers from the reception pieces and preview the estimate together.']
  ];
  let current = 0;
  const previous = one('#previous');
  const next = one('#next');
  const dots = steps.map((step,index) => {
    const dot = document.createElement('button');
    dot.setAttribute('aria-label', (index+1) + '. ' + step[2]);
    dot.addEventListener('click', () => move(index));
    one('#stations').append(dot);
    return dot;
  });
  function move(index) {
    if (!steps[index]) return;
    current = index;
    const [file, task, heading, copy] = steps[index];
    showImage(stage, 'assets/demo/pos-demo-' + file + '.jpg','Demo · ' + file.replaceAll('-',' '));
    one('#position').textContent = 'Step ' + (index + 1) + ' of ' + steps.length;
    one('#tour-title').textContent = heading;
    one('#tour-text').textContent = copy;
    one('#task-link').href = 'manual.html#' + task;
    previous.disabled = index === 0;
    next.textContent = index === steps.length - 1 ? 'Finish' : 'Next';
    dots.forEach((dot,i) => dot.setAttribute('aria-pressed',String(i === index)));
    tour.scrollTop = 0;
  }
  previous.addEventListener('click', () => move(current-1));
  next.addEventListener('click', () => {
    if (current < steps.length - 1) return move(current + 1);
    tour.close();
    buyerAction('tour_finish_click');
  });
  tour.addEventListener('keydown', event => {
    if (event.key === 'Home' || event.key === 'End') {
      event.preventDefault();
      move(event.key === 'Home' ? 0 : steps.length-1);
    }
    if (event.key === 'ArrowRight') move(current+1);
    if (event.key === 'ArrowLeft') move(current-1);
  });
  for (const entry of all('[data-tour]')) entry.addEventListener('click',event => {
    event.preventDefault();
    move(Number(entry.dataset.tour));
    tour.showModal();
    buyerAction('tour_open');
  });
}

function manual() {
  const search = one('#search');
  const role = one('#role');
  const chapters = all('.chapter');
  const tasks = all('.task');
  const normalize = value => value.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
  const ignored = new Set(['a','an','the','how','to','i','do','can','my','for','with','is','on']);
  const docs = tasks.map(task => {
    const title = one('h2',task.closest('.chapter')).textContent;
    const body = all('summary,.task-path,p,li',task).map(part => part.textContent).join(' ');
    return {task, text:normalize([title,task.id,task.dataset.keywords,body].join(' '))};
  });
  let beforeSearch;
  function filter() {
    const terms = normalize(search.value).split(' ').filter(term => term && !ignored.has(term));
    const searching = terms.length > 0;
    if (searching && !beforeSearch) beforeSearch = new Set(tasks.filter(task => task.open));
    let hits = 0, sections = 0;
    for (const {task,text} of docs) {
      const rightRole = !role.value || task.dataset.role === role.value || task.dataset.role === 'All staff';
      task.hidden = !rightRole || !terms.every(term => text.includes(term));
      if (!task.hidden) hits++;
      if (searching && !task.hidden) task.open = true;
      else if (!searching && beforeSearch) task.open = beforeSearch.has(task);
    }
    if (!searching) beforeSearch = undefined;
    for (const chapter of chapters) {
      chapter.hidden = !one('.task:not([hidden])',chapter);
      one('.guide-nav a[href="#' + chapter.id + '"]').hidden = chapter.hidden;
      if (!chapter.hidden) sections++;
    }
    one('#count').textContent = hits + (hits === 1 ? ' task in ' : ' tasks in ') +
      sections + (sections === 1 ? ' chapter' : ' chapters');
    one('#no-results').hidden = hits > 0;
  }
  function clear() { search.value = role.value = ''; filter(); }
  function openAnchor() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target || !target.matches('.chapter,.task')) return;
    if (target.hidden) clear();
    if (target.matches('.task')) target.open = true;
    const chapter = target.closest('.chapter');
    all('.guide-nav a').forEach(link => {
      if (link.hash === '#' + chapter.id) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    target.scrollIntoView({block:'start',behavior:'instant'});
  }
  search.value = new URLSearchParams(location.search).get('q') || '';
  search.addEventListener('input',filter);
  role.addEventListener('change',filter);
  one('#reset').addEventListener('click',() => { clear(); search.focus(); });
  filter();
  openAnchor();
  window.addEventListener('hashchange',openAnchor);

  for (const link of all('a[href^="#"]')) link.addEventListener('click', () => {
    if (link.hash === location.hash) openAnchor();
  });
  one('#expand-all').addEventListener('click', () => {
    for (const task of tasks) if (!task.hidden) task.open = true;
  });
  one('#collapse-all').addEventListener('click', () => {
    for (const task of tasks) task.open = false;
  });
  let openBeforePrint;
  one('#print-all').addEventListener('click',() => window.print());
  all('[data-print-task]').forEach(button => button.addEventListener('click',() => {
    document.body.classList.add('single');
    button.closest('.task').classList.add('selected-print');
    window.print();
  }));
  window.addEventListener('beforeprint',() => {
    if (openBeforePrint) return;
    openBeforePrint = tasks.filter(task => task.open);
    for (const chapter of chapters) chapter.hidden = false;
    for (const task of tasks) {
      task.hidden = false;
      task.open = !document.body.classList.contains('single') || task.classList.contains('selected-print');
    }
    one('#no-results').hidden = true;
  });
  window.addEventListener('afterprint',() => {
    if (!openBeforePrint) return;
    document.body.classList.remove('single');
    filter();
    for (const task of tasks) {
      task.open = openBeforePrint.includes(task);
      task.classList.remove('selected-print');
    }
    openBeforePrint = undefined;
  });
}

if (one('.feature-picker')) featureExplorer();
if (one('#product-photo')) wireExamples();
if (one('#print-proof')) deliveryProof();
if (one('#tour')?.showModal) guidedTour();
if (one('#search')) manual();
all('[data-enhance]').forEach(el => { el.hidden = false; });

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

// Without JavaScript, the three sample order stages stay in reading order.
const stages = one('.order-stages');
if (stages) {
  const controls = all('button', stages);
  function selectStage(active) {
    for (const button of controls) {
      const selected = button === active;
      button.setAttribute('aria-pressed', String(selected));
      document.getElementById(button.getAttribute('aria-controls')).hidden = !selected;
    }
  }
  controls.forEach(button => button.addEventListener('click', () => selectStage(button)));
  selectStage(controls[0]);
  stages.hidden = false;
}

function setupEstimate(planner) {
  const plan = one('#plan', planner);
  const design = one('#custom-design', planner);
  const total = one('#year-one', planner);
  const inquiry = one('[data-quote]', planner);
  const dollars = new Intl.NumberFormat('en-US', {style:'currency',currency:'USD',maximumFractionDigits:0});
  function refresh() {
    const option = plan.selectedOptions[0];
    const monthly = Number(option.dataset.monthly);
    design.disabled = plan.value !== 'storefront';
    if (design.disabled) design.checked = false;
    const once = design.checked ? Number(planner.dataset.design) : 0;
    const amount = document.createElement('strong');
    amount.textContent = dollars.format(12 * monthly + once) + ' in year one';
    const breakdown = dollars.format(monthly) + ' × 12 months' + (once ? ' + ' + dollars.format(once) + ' design' : '');
    total.replaceChildren(breakdown,amount);
    const subject = 'Flower Shop POS quote — ' + option.textContent + (once ? ' with custom design' : '');
    inquiry.href = 'mailto:hello@stratadevplatform.com?subject=' + encodeURIComponent(subject);
  }
  planner.addEventListener('change', () => {refresh(); buyerAction('estimate_change');});
  window.addEventListener('pageshow',refresh);
  refresh();
  planner.dataset.ready = 'true';
}
if (one('.planner')) setupEstimate(one('.planner'));

function setupScorecard(form) {
  const products = all('.system-fields input',form);
  const results = one('#review-counts',form);
  const finished = new Set();
  function summarize() {
    const summaries = products.map((input,i) => {
      const name = input.value.trim() || 'System ' + (i + 1);
      all('[data-vendor="' + (i+1) + '"]',form).forEach(label => { label.textContent = name; });
      const choices = all('[data-system="' + (i+1) + '"]',form);
      const marked = choices.filter(item => item.value).length;
      const count = value => choices.filter(item => item.value === value).length;
      const row = document.createElement('p');
      const title = document.createElement('strong');
      title.textContent = name;
      row.append(title, ' · ' + marked + '/' + choices.length + ' marked · ' +
        count('Shown') + ' shown · ' + count('Verify later') + ' to verify · ' +
        count('Gap') + (count('Gap') === 1 ? ' gap · ' : ' gaps · ') + count('Doesn’t apply') + ' skipped');
      if (marked === choices.length && !finished.has(i)) {
        finished.add(i);
        buyerAction('worksheet_column_complete');
      }
      return row;
    });
    results.replaceChildren(...summaries);
  }
  form.addEventListener('submit', e => e.preventDefault());
  form.addEventListener('input',summarize);
  const print = one('[data-print-scores]', form);
  print.hidden = false;
  print.addEventListener('click',()=>window.print());
  window.addEventListener('pageshow',summarize);
  summarize();
}
if (one('#vendor-comparison')) setupScorecard(one('#vendor-comparison'));

// Count only links we distribute. Never copy arbitrary query parameters to an event.
const campaign = new URLSearchParams(location.search);
const referral = campaign.get('utm_source');
if (campaign.get('utm_campaign') === 'florist_guide' &&
    ['g2','capterra','association','educator'].includes(referral)) {
  buyerAction('referral_' + referral);
}
const copyWorkshop = one('[data-copy-workshop]');
if (copyWorkshop && navigator.clipboard?.writeText) {
  copyWorkshop.hidden = false;
  copyWorkshop.addEventListener('click', async () => {
    const status = one('#copy-status');
    try {
      await navigator.clipboard.writeText(one('#share-workshop').href);
      status.textContent = 'Link copied.';
      buyerAction('workshop_link_copied');
    } catch {
      status.textContent = 'Select and copy the workshop link above.';
    }
  });
}
