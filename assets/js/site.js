/* Chikara LLC – shared front-end behaviour (static prototype, no backend) */

/* ---------- icons (Lucide-style, inline SVG) ---------- */
const ICONS = {
  search:'<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
  chevronDown:'<path d="m6 9 6 6 6-6"/>', chevronRight:'<path d="m9 18 6-6-6-6"/>', chevronLeft:'<path d="m15 18-6-6 6-6"/>',
  menu:'<path d="M4 6h16M4 12h16M4 18h16"/>', x:'<path d="M18 6 6 18M6 6l12 12"/>',
  heart:'<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
  share:'<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51 6.83 3.98M15.41 6.51l-6.82 3.98"/>',
  phone:'<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
  mail:'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
  globe:'<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
  pin:'<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
  clock:'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>', check:'<path d="M20 6 9 17l-5-5"/>',
  user:'<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
  login:'<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4M10 17l5-5-5-5M15 12H3"/>',
  logout:'<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>',
  sliders:'<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
  grid:'<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/>',
  list:'<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
  download:'<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
  upload:'<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12"/>',
  plus:'<path d="M12 5v14M5 12h14"/>',
  copy:'<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>',
  eye:'<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
  scale:'<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1ZM2 16l3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1ZM7 21h10M12 3v18M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
  ship:'<path d="M2 21c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1 .6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1M19.38 20A11.6 11.6 0 0 0 21 14l-9-4-9 4c0 2.9.94 5.34 2.81 7.76M19 13V7a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v6M12 10v4M12 2v3"/>',
  file:'<path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
  shield:'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/>',
  truck:'<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2M15 18H9M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
  car:'<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2M9 17h6"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
  arrowRight:'<path d="M5 12h14M12 5l7 7-7 7"/>',
  expand:'<path d="M8 3H5a2 2 0 0 0-2 2v3M21 8V5a2 2 0 0 0-2-2h-3M3 16v3a2 2 0 0 0 2 2h3M16 21h3a2 2 0 0 0 2-2v-3"/>',
  zoom:'<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3M11 8v6M8 11h6"/>',
  camera:'<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
  calendar:'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
  gauge:'<path d="m12 14 4-4M3.34 19a10 10 0 1 1 17.32 0"/>',
  engine:'<path d="M10 4h4M12 4v3M5 9h3l2-2h6l2 3h1a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2h-2l-2 2H8l-3-3V9ZM2 11v4M5 13H2"/>',
  fuel:'<path d="M3 22h12M4 9h10M14 13h2a2 2 0 0 1 2 2v2a2 2 0 0 0 2 2 2 2 0 0 0 2-2V9.83a2 2 0 0 0-.59-1.42L18 5M4 22V4a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v18"/>',
  gear:'<circle cx="6" cy="6" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="12" cy="18" r="2"/><path d="M6 8v8M12 8v8M18 8v4H6"/>',
  palette:'<circle cx="13.5" cy="6.5" r=".5"/><circle cx="17.5" cy="10.5" r=".5"/><circle cx="8.5" cy="7.5" r=".5"/><circle cx="6.5" cy="12.5" r=".5"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.93 0 1.65-.75 1.65-1.69 0-.44-.18-.84-.44-1.13-.29-.29-.44-.65-.44-1.13a1.64 1.64 0 0 1 1.67-1.67h2c3.05 0 5.56-2.5 5.56-5.55C21.97 6.01 17.46 2 12 2z"/>',
  hash:'<path d="M4 9h16M4 15h16M10 3 8 21M16 3l-2 18"/>',
  wrench:'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
  drive:'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="3"/><path d="M12 2v7M3.5 16.5l6-3M20.5 16.5l-6-3"/>',
  bell:'<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
  quote:'<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 15l2 2 4-4"/>',
  help:'<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3M12 17h.01"/>',
  tag:'<path d="M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"/><circle cx="7.5" cy="7.5" r="1"/>',
  link:'<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
  printer:'<path d="M6 9V2h12v7M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
  languages:'<path d="m5 8 6 6M4 14l6-6 2-3M2 5h12M7 2h1M22 22l-5-10-5 10M14 18h6"/>',
  users:'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
  inbox:'<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/>',
  bank:'<path d="M3 22h18M6 18v-7M10 18v-7M14 18v-7M18 18v-7M12 2l8 5H4z"/>',
  card:'<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
  send:'<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
  award:'<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
  box:'<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5M12 22V12"/>',
  lock:'<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
  image:'<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.09-3.09a2 2 0 0 0-2.82 0L6 21"/>',
  facebook:'<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
  instagram:'<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
  youtube:'<path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/>',
  tiktok:'<path d="M9 12a4 4 0 1 0 4 4V2h3a5 5 0 0 0 5 5"/>'
};
const FILLED = {
  whatsapp:'<path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.47-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.21-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.69.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.89 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.41z"/>',
  star:'<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26"/>',
  play:'<polygon points="6 3 20 12 6 21"/>',
  heartF:'<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>'
};
function icon(name, cls = '') {
  const f = FILLED[name];
  const body = f ? `<svg viewBox="0 0 24 24" fill="currentColor">${f}</svg>`
                 : `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${ICONS[name] || ''}</svg>`;
  return `<span class="i ${cls}" aria-hidden="true">${body}</span>`;
}
const sprite = (x, y, w, h, url = SPRITE_MID) => `<span class="sp" style="width:${w}px;height:${h}px;background-image:url('${url}');background-position:-${x}px -${y}px"></span>`;
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const usd = n => n ? n.toLocaleString('en-US') + ' USD' : 'ASK';
const waLink = (msg) => `https://wa.me/${CONTACT.whatsapp}?text=${encodeURIComponent(msg)}`;
const vById = id => STOCK.find(v => v.id === id);
const PAGE = document.body.dataset.page || '';

/* ---------- storage helpers (watchlist / compare, per browser only) ---------- */
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem('ck_' + k)) || []; } catch (e) { return []; } },
  set(k, v) { try { localStorage.setItem('ck_' + k, JSON.stringify(v)); } catch (e) {} }
};

/* ---------- header ---------- */
const NAV = [
  ['stock', 'Stock', 'stock.html', [['All stock','stock.html'],['Cars & vans','stock.html?cat=cars'],['Buses','stock.html?cat=buses'],['Trucks','stock.html?cat=trucks'],['Bikes','stock.html?cat=bikes'],['Machinery','stock.html?cat=machinery'],['Discount cars','stock.html?cat=discounted'],['Compare vehicles','compare.html'],['Car inquiry','inquiry.html']]],
  ['auction', 'Buy from Auction', 'auction.html', [['Free services','auction.html'],['How to buy from auction','auction.html#how'],['Auction calendar','auction-calendar.html'],['Auction terms','auction-terms.html']]],
  ['countries', 'Countries', 'countries.html'],
  ['services', 'Services', 'services.html'],
  ['reviews', 'Reviews', 'testimonials.html'],
  ['guides', 'Guides', 'how-to-buy.html', [['How to buy from stock','how-to-buy.html'],['How to buy from auction','auction.html#how'],['FAQ','faq.html'],['Bank & payment','bank.html']]],
  ['news', 'News', 'news.html'],
  ['about', 'About', 'about.html', [['Company profile','about.html'],['Why choose us','why-choose-us.html'],['Our team','our-team.html'],['Photo gallery','photo-gallery.html'],['Bank information','bank.html']]],
  ['contact', 'Contact', 'contact.html']
];
function getCountry() { try { return localStorage.getItem('ck_country'); } catch (e) { return null; } }
function renderHeader() {
  const h = $('#site-header'); if (!h) return;
  const nav = NAV.map(([k, label, href, sub]) => `<li class="${PAGE === k ? 'active' : ''}"><a href="${href}">${label}${sub ? icon('chevronDown', 'caret') : ''}</a>${sub ? `<ul class="dd">${sub.map(([l, u]) => `<li><a href="${u}">${l}</a></li>`).join('')}</ul>` : ''}</li>`).join('');
  const country = getCountry();
  h.innerHTML = `
  <div class="topbar-outer topbar"><div class="wrap">
    <div class="left">
      <span class="it hide-m jst">${icon('clock')}<span>Japan time <span data-jst>--</span></span></span>
      <a class="it hide-m" href="${waLink('Hello Chikara LLC')}" target="_blank" rel="noopener">${icon('phone')}<span>${CONTACT.phone}</span></a>
      <a class="it hide-m" href="contact.html">${icon('mail')}<span>Send mail</span></a>
    </div>
    <div class="right">
      <a class="it on-w" href="countries.html">${icon('globe')}<span><span class="hide-m">Shipping to: </span><span data-country>${country || 'Select country'}</span></span>${icon('chevronDown')}</a>
      <span class="it lang">${icon('languages')}<a href="#" class="on">EN</a>/<a href="#" data-ja>日本語</a></span>
    </div>
  </div></div>
  <header class="header"><div class="wrap">
    <a class="logo" href="index.html"><img src="${SITE}/images/logo.png" alt="Chikara LLC" width="342" height="60"></a>
    <ul class="nav">${nav}</ul>
    <div class="account">
      <a class="ic" href="account.html#saved" aria-label="Saved vehicles">${icon('heart')}</a>
      <a class="ic" href="login.html" aria-label="Login or register">${icon('user')}</a>
      <a class="btn btn-green hide-t" href="${waLink('Hello Chikara LLC, I have a question.')}" target="_blank" rel="noopener">${icon('whatsapp')}WhatsApp</a>
      <button class="burger" aria-label="Open menu">${icon('menu')}</button>
    </div>
  </div></header>
  <div class="drawer" id="drawer"><div class="scrim"></div><div class="panel">
    <div class="top"><img src="${SITE}/images/logo.png" alt="Chikara LLC"><button class="burger" style="display:block" data-close aria-label="Close menu">${icon('x')}</button></div>
    ${NAV.map(([k, label, href, sub]) => sub ? `<details><summary>${label}${icon('chevronDown')}</summary>${sub.map(([l, u]) => `<a href="${u}">${l}</a>`).join('')}</details>` : `<a class="lnk" href="${href}">${label}${icon('chevronRight')}</a>`).join('')}
    <a class="lnk" href="account.html">My account${icon('chevronRight')}</a>
    <div class="sel"><select aria-label="Shipping to" data-country-sel>${optionList(COUNTRIES, 'Shipping to: select country')}</select><select aria-label="Language"><option>English</option><option>日本語</option></select></div>
    <div class="acct"><a class="btn btn-red" style="flex:1" href="register.html">Register</a><a class="btn btn-ghost" style="flex:1" href="login.html">Login</a></div>
  </div></div>`;
  $$('.burger', h).forEach(b => b.addEventListener('click', () => $('#drawer').classList.toggle('open')));
  $('#drawer .scrim').addEventListener('click', () => $('#drawer').classList.remove('open'));
  $('[data-ja]', h).addEventListener('click', e => { e.preventDefault(); toast('The Japanese version opens here (translation in progress).'); });
  const cs = $('[data-country-sel]', h); if (country) cs.value = country;
  cs.addEventListener('change', () => setCountry(cs.value));
  const tick = () => { const d = new Date(); const t = d.toLocaleTimeString('en-US', { timeZone: 'Asia/Tokyo', hour: 'numeric', minute: '2-digit' }); const day = d.toLocaleDateString('en-US', { timeZone: 'Asia/Tokyo', weekday: 'short' }); $$('[data-jst]').forEach(e => e.textContent = `${t}, ${day}`); };
  tick(); setInterval(tick, 30000);
}
function setCountry(c) {
  try { localStorage.setItem('ck_country', c); } catch (e) {}
  $$('[data-country]').forEach(x => x.textContent = c);
  toast('Shipping to ' + c + '. We\u2019ll quote prices to your nearest port.');
}

/* ---------- footer ---------- */
function renderFooter() {
  const f = $('#site-footer'); if (!f) return;
  const col = (t, items) => `<div><h5>${t}</h5><ul>${items.map(([l, u]) => `<li><a href="${u}">${l}</a></li>`).join('')}</ul></div>`;
  f.innerHTML = `
  <section class="newsletter"><div class="wrap">
    <div><h3>New stock and offers, first</h3><p>A short email when vehicles matching your market arrive.</p></div>
    <form data-demo="Thanks! You're on the list.">
      <input type="email" required placeholder="Your email address" aria-label="Email address"><button class="btn btn-red" type="submit">Sign up</button>
      <label><input type="checkbox" required> I agree to receive updates and offers.</label>
    </form>
  </div></section>
  <footer class="footer"><div class="wrap cols">
    <div>
      <a class="flogo" href="index.html"><img src="${SITE}/images/logo.png" alt="Chikara LLC"></a>
      <div class="fct">${icon('pin')}<span>${CONTACT.address}</span></div>
      <a class="fct big" href="${waLink('Hello Chikara LLC')}" target="_blank" rel="noopener">${icon('whatsapp')}<span>${CONTACT.phone}</span></a>
      <a class="fct" href="contact.html">${icon('mail')}<span>Send mail</span></a>
      <div class="fct">${icon('printer')}<span>${CONTACT.fax} (fax)</span></div>
      <a class="fct" href="https://${CONTACT.web1}" target="_blank" rel="noopener">${icon('globe')}<span>${CONTACT.web1}</span></a>
      <a class="fct" href="https://${CONTACT.web2}" target="_blank" rel="noopener">${icon('globe')}<span>${CONTACT.web2}</span></a>
    </div>
    ${col('Stock', [['All stock','stock.html'],['Cars & vans','stock.html?cat=cars'],['Buses','stock.html?cat=buses'],['Trucks','stock.html?cat=trucks'],['Bikes','stock.html?cat=bikes'],['Machinery','stock.html?cat=machinery'],['Discount cars','stock.html?cat=discounted']])}
    ${col('Buy', [['Buy from auction','auction.html'],['Auction calendar','auction-calendar.html'],['Auction terms','auction-terms.html'],['Car inquiry','inquiry.html'],['Countries we serve','countries.html'],['Bank information','bank.html']])}
    ${col('Company', [['About us','about.html'],['Services','services.html'],['Why choose us','why-choose-us.html'],['Our team','our-team.html'],['Photo gallery','photo-gallery.html'],['Customer reviews','testimonials.html'],['News','news.html'],['Contact us','contact.html']])}
    <div>
      <h5>Member of</h5>
      <div class="members">
        <a class="jct" href="${CONTACT.jctLink}" target="_blank" rel="noopener" title="JCT Gold Member – view Chikara LLC on JapaneseCarTrade.com" aria-label="JCT Gold Member: Chikara LLC on JapaneseCarTrade.com"></a>
        <div class="chamber"><img src="${SITE}/images/home/yokohama-chamber-logo.png" alt="Yokohama Chamber of Commerce"><span>${CONTACT.chamber}</span><span>Membership No.: ${CONTACT.membership}</span></div>
      </div>
      <h5 style="margin-top:28px">Follow us</h5>
      <div class="socials"><a href="#" aria-label="Facebook">${icon('facebook')}</a><a href="#" aria-label="Instagram">${icon('instagram')}</a><a href="#" aria-label="YouTube">${icon('youtube')}</a><a href="#" aria-label="TikTok">${icon('tiktok')}</a></div>
    </div>
  </div>
  <div class="legal"><div class="wrap"><span>© 2026 Chikara LLC. All rights reserved.</span><div class="links"><a href="privacy.html">Privacy policy</a><a href="#" data-cookies>Cookie settings</a><a href="privacy.html#terms">Terms</a><a href="privacy.html#disclaimer">Disclaimer</a><a href="sitemap.html">Sitemap</a></div></div></div>
  </footer>
  <a class="float-wa" href="${waLink('Hello Chikara LLC, I found you on your website.')}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">${icon('whatsapp')}</a>
  <button class="to-top" aria-label="Back to top">${icon('chevronDown')}</button>
  <div class="tray" id="tray"><span style="display:flex;gap:6px;align-items:center">${icon('scale')} Compare <b data-cmp-n>0</b></span><div class="thumbs"></div><a class="btn btn-red" href="compare.html">Compare now</a><button class="btn btn-ondark" data-cmp-clear>Clear</button></div>
  <div class="cookie" id="cookie" hidden><h4>We use cookies</h4><p>Necessary cookies keep the site working. With your OK, analytics cookies help us improve it.</p><div class="row2"><button class="btn btn-navy btn-sm" data-ck="all">Accept all</button><button class="btn btn-ghost btn-sm" data-ck="nec">Necessary only</button><a class="btn btn-link btn-sm" href="privacy.html">Privacy policy</a></div></div>
  <div class="toast" id="toast"></div>
  <div class="lightbox" id="lightbox"><button class="x" aria-label="Close">${icon('x')}</button><button class="p" aria-label="Previous">${icon('chevronLeft')}</button><img alt=""><button class="n" aria-label="Next">${icon('chevronRight')}</button></div>`;
  const top = $('.to-top');
  addEventListener('scroll', () => top.classList.toggle('show', scrollY > 600), { passive: true });
  top.addEventListener('click', () => scrollTo({ top: 0, behavior: 'smooth' }));
  $('[data-cmp-clear]').addEventListener('click', () => { store.set('cmp', []); updateTray(); syncActs(); });
  const ck = $('#cookie'); let seen = null; try { seen = localStorage.getItem('ck_cookie'); } catch (e) {}
  if (!seen && !navigator.webdriver) ck.hidden = false;
  $$('[data-ck]', ck).forEach(b => b.addEventListener('click', () => { try { localStorage.setItem('ck_cookie', b.dataset.ck); } catch (e) {} ck.hidden = true; }));
  $('[data-cookies]').addEventListener('click', e => { e.preventDefault(); ck.hidden = false; });
}

/* ---------- toast ---------- */
let _tt;
function toast(msg) { const t = $('#toast'); if (!t) return; t.textContent = msg; t.classList.add('show'); clearTimeout(_tt); _tt = setTimeout(() => t.classList.remove('show'), 2200); }

/* ---------- image action icons (compare / views / watchlist / copy / share) ---------- */
function acts(v, small) {
  return `<div class="acts ${small ? 'sm' : ''}" data-id="${v.id}">
    <button class="act" data-act="cmp" aria-label="Add to compare">${icon('scale')}<span class="tip">Compare</span></button>
    <button class="act" data-act="views" aria-label="Views">${icon('eye')}<span class="badge">${v.views}</span><span class="tip">${v.views} views</span></button>
    <button class="act" data-act="fav" aria-label="Add to watchlist">${icon('heart')}<span class="tip">Watchlist</span></button>
    <button class="act" data-act="copy" aria-label="Copy link">${icon('copy')}<span class="tip">Copy link</span></button>
    <button class="act" data-act="share" aria-label="Share">${icon('share')}<span class="tip">Share</span></button>
  </div>`;
}
function syncActs() {
  const fav = store.get('fav'), cmp = store.get('cmp');
  $$('.acts').forEach(a => {
    const id = a.dataset.id;
    a.querySelector('[data-act=fav]')?.classList.toggle('on', fav.includes(id));
    a.querySelector('[data-act=cmp]')?.classList.toggle('on', cmp.includes(id));
  });
  $$('[data-fav-btn]').forEach(b => { const on = fav.includes(b.dataset.favBtn); b.style.color = on ? 'var(--accent)' : ''; b.querySelector('span:last-child').textContent = on ? 'In watchlist' : 'Add to watchlist'; });
}
function updateTray() {
  const cmp = store.get('cmp'), tray = $('#tray'); if (!tray) return;
  $('[data-cmp-n]').textContent = cmp.length;
  $('.thumbs', tray).innerHTML = cmp.map(id => { const v = vById(id); return v ? `<img src="${v.img}" alt="${v.name}">` : ''; }).join('');
  tray.classList.toggle('show', cmp.length > 0);
}
function vehicleUrl(v) { return `vehicle.html?id=${v.id}`; }
document.addEventListener('click', e => {
  const b = e.target.closest('.act');
  if (!b) { if (!e.target.closest('.share-pop')) $$('.share-pop').forEach(p => p.remove()); return; }
  e.preventDefault();
  const id = b.closest('.acts').dataset.id, v = vById(id), act = b.dataset.act;
  if (act === 'fav') { let f = store.get('fav'); f = f.includes(id) ? f.filter(x => x !== id) : [...f, id]; store.set('fav', f); toast(f.includes(id) ? 'Added to your watchlist' : 'Removed from your watchlist'); syncActs(); }
  if (act === 'cmp') { let c = store.get('cmp'); if (c.includes(id)) c = c.filter(x => x !== id); else { if (c.length >= 4) { toast('You can compare up to 4 vehicles'); return; } c = [...c, id]; } store.set('cmp', c); updateTray(); syncActs(); }
  if (act === 'views') toast(`${v.views} people viewed this ${v.name}`);
  if (act === 'copy') { const url = new URL(vehicleUrl(v), location.href).href; (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(() => toast('Link copied'), () => toast('Link: ' + url)); }
  if (act === 'share') {
    $$('.share-pop').forEach(p => p.remove());
    const url = new URL(vehicleUrl(v), location.href).href, txt = `${v.title} – ${usd(v.price)} FOB at Chikara LLC`;
    const pop = document.createElement('div'); pop.className = 'share-pop';
    pop.innerHTML = `<a href="https://wa.me/?text=${encodeURIComponent(txt + ' ' + url)}" target="_blank" rel="noopener" style="background:#25D366" aria-label="Share on WhatsApp">${icon('whatsapp')}</a>
      <a href="https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(url)}" target="_blank" rel="noopener" style="background:#1877F2" aria-label="Share on Facebook">${icon('facebook')}</a>
      <a href="mailto:?subject=${encodeURIComponent(txt)}&body=${encodeURIComponent(url)}" style="background:#555" aria-label="Share by email">${icon('mail')}</a>`;
    document.body.appendChild(pop);
    const r = b.getBoundingClientRect();
    pop.style.left = Math.max(8, Math.min(innerWidth - 130, r.left + scrollX - 50)) + 'px';
    pop.style.top = (r.top + scrollY - 48) + 'px';
  }
});

/* ---------- vehicle card (home grid, 5 per row) ---------- */
function statusTag(v) {
  if (v.status === 'Reserved') return '<span class="tag reserved">Reserved</span>';
  if (v.status === 'Sold') return '<span class="tag sold">Sold</span>';
  if (v.was) return '<span class="tag reduced">Price reduced</span>';
  if (v.group === 'latest' && v.isNew) return '<span class="tag new">New arrival</span>';
  return '<span class="tag available">Available</span>';
}
function specLine(v) {
  const p = [v.year, v.km === '--' ? '' : v.km + ' km', v.cc === '--' ? '' : v.cc + ' cc', v.trans === '--' ? '' : v.trans, v.fuel].filter(Boolean);
  return p.join(' · ');
}
function waMsg(v) { return waLink(`Hello Chikara LLC, I'm interested in ${v.title}, stock no. ${v.id}.`); }
function card(v) {
  const price = v.was ? `<span class="price"><span class="was">${usd(v.was)}</span><span class="disc">${usd(v.price)}</span></span>` : `<span class="price">${usd(v.price)}</span>`;
  return `<article class="vcard">
    <a class="ph" href="${vehicleUrl(v)}">${statusTag(v)}<img loading="lazy" src="${v.img}" alt="${v.title}"></a>
    ${acts(v, true)}
    <div class="bd">
      <span class="stk">Stock no. ${v.id}</span>
      <a class="nm" href="${vehicleUrl(v)}" title="${v.title}">${v.name}</a>
      <div class="specs">${specLine(v)}</div>
      <div class="foot">${price}${v.price ? '<span class="fobn">FOB Japan</span>' : ''}</div>
      <div class="btns"><a class="btn btn-ghost" href="${vehicleUrl(v)}#quote">Inquire</a><a class="btn btn-green" href="${waMsg(v)}" target="_blank" rel="noopener">${icon('whatsapp')}WhatsApp</a></div>
    </div>
  </article>`;
}

/* ---------- list row (stock page) ---------- */
function row(v) {
  return `<article class="lrow">
    <div>
      <div class="ph">${statusTag(v)}<div class="ph-tools"><button data-zoom="${v.id}" aria-label="View large photo">${icon('expand')}</button></div>
        <a href="${vehicleUrl(v)}"><img loading="lazy" src="${v.img}" alt="${v.title}"></a></div>
      ${acts(v)}
    </div>
    <div class="bd">
      <div class="top">
        <div><div class="meta">Stock no. <b>${v.id}</b><span>${icon('pin')} ${v.location}</span></div>
          <h3><a href="${vehicleUrl(v)}">${v.title}</a></h3></div>
        <div class="fob">${v.was ? `<s>${usd(v.was)}</s>` : ''}<b>${usd(v.price)}</b><span>FOB Japan · CIF on request</span></div>
      </div>
      <div class="spec3">
        <div>${icon('engine')}${v.cc === '--' ? '--' : v.cc + ' cc'}</div>
        <div>${icon('gauge')}<span class="${v.km === '--' ? 'ask' : ''}">${v.km === '--' ? 'ASK' : v.km + ' km'}</span></div>
        <div>${icon('gear')}${v.trans}</div>
        <div>${icon('fuel')}${v.fuel}</div>
        <div>${icon('drive')}${v.drive}</div>
        <div>${icon('palette')}${v.colour}</div>
        <div>${icon('hash')}<span class="ask">${v.chassis}</span></div>
        <div>${icon('wrench')}${v.cat[0].toUpperCase() + v.cat.slice(1)}</div>
        <div>${icon('calendar')}${v.year}</div>
      </div>
      <div class="lbtns">
        <a class="btn btn-green" href="${waMsg(v)}" target="_blank" rel="noopener">${icon('whatsapp')}WhatsApp now</a>
        <a class="btn btn-red" href="${vehicleUrl(v)}#quote">${icon('quote')}Get free quote</a>
        <button class="btn btn-ghost" data-notify="${v.id}">${icon('bell')}Notify me</button>
        <a class="btn btn-ghost" href="${vehicleUrl(v)}">View detail ${icon('arrowRight')}</a>
      </div>
    </div>
  </article>`;
}

document.addEventListener('click', e => {
  const n = e.target.closest('[data-notify]'); if (n) { toast('We’ll let you know if the price changes.'); }
  const z = e.target.closest('[data-zoom]'); if (z) { const v = vById(z.dataset.zoom); openLightbox([v.img], 0); }
});

/* ---------- lightbox ---------- */
let LB = { list: [], i: 0 };
function openLightbox(list, i) { LB = { list, i }; const lb = $('#lightbox'); $('img', lb).src = list[i]; lb.classList.add('open'); }
document.addEventListener('click', e => {
  const lb = e.target.closest('#lightbox'); if (!lb) return;
  if (e.target.closest('.x') || e.target === lb) lb.classList.remove('open');
  if (e.target.closest('.p')) { LB.i = (LB.i - 1 + LB.list.length) % LB.list.length; $('img', lb).src = LB.list[LB.i]; }
  if (e.target.closest('.n')) { LB.i = (LB.i + 1) % LB.list.length; $('img', lb).src = LB.list[LB.i]; }
});
document.addEventListener('keydown', e => { if (e.key === 'Escape') { $('#lightbox')?.classList.remove('open'); $('#drawer')?.classList.remove('open'); $('.filters')?.classList.remove('open'); } });

/* ---------- demo forms (no backend) ---------- */
document.addEventListener('submit', e => {
  const f = e.target; if (!f.matches('form[data-demo]')) return;
  e.preventDefault();
  const cap = f.querySelector('.captcha .box'); if (cap && !cap.classList.contains('ok')) { toast('Please tick the security check'); return; }
  const ok = f.querySelector('.form-ok');
  if (ok) { ok.classList.add('show'); ok.scrollIntoView({ behavior: 'smooth', block: 'center' }); } else toast(f.dataset.demo || 'Sent');
  f.reset(); cap && cap.classList.remove('ok');
});
document.addEventListener('click', e => { const c = e.target.closest('.captcha .box'); if (c) c.classList.toggle('ok'); });

/* ---------- helpers for pages ---------- */
function optionList(arr, first) { return (first ? `<option value="">${first}</option>` : '') + arr.map(x => `<option>${x}</option>`).join(''); }
const MAKES = [...new Set(STOCK.map(v => v.make))].sort();
const YEARS = Array.from({ length: 37 }, (_, i) => String(2026 - i));
function captchaHtml() { return `<div class="captcha"><span class="box" role="checkbox" aria-label="I'm not a robot" tabindex="0"></span>I'm not a robot ${icon('shield')}</div>`; }
function pageHead(title, crumbs, ov, sub) {
  return `<section class="page-head"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a>${crumbs.map(c => `${icon('chevronRight')}${Array.isArray(c) ? `<a href="${c[1]}">${c[0]}</a>` : `<span>${c}</span>`}`).join('')}</div>${ov ? `<div class="ov light" style="margin-top:18px">${ov}</div>` : ''}<h1 ${ov ? 'style="margin-top:10px"' : ''}>${title}</h1>${sub ? `<p class="sub">${sub}</p>` : ''}</div></section>`;
}

const ABOUT_TABS = [['Company Profile','about.html'],['Bank Details','bank.html'],['Why Choose Us','why-choose-us.html'],['Photo Gallery','photo-gallery.html'],['Our Team','our-team.html'],['Testimonial','testimonials.html'],['Contact Us','contact.html']];
function subnav(tabs, current) { return `<nav class="subnav"><div class="wrap">${tabs.map(([l, u]) => `<a href="${u}" class="${u === current ? 'on' : ''}">${l}</a>`).join('')}</div></nav>`; }

/* ---------- boot ---------- */
document.addEventListener('DOMContentLoaded', () => {
  renderHeader(); renderFooter();
  $$('[data-icon]').forEach(el => { el.insertAdjacentHTML('afterbegin', icon(el.dataset.icon)); });
  if (typeof initPage === 'function') initPage();
  syncActs(); updateTray();
});
