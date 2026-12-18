"""Generates the inner pages of the Chikara LLC prototype.
Run:  python3 _build/pages.py   (from the site folder)"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'https://www.chikarausedvehicles.jp'

def page(fname, title, page_key, body, script='', desc=''):
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{html.escape(title)} | Chikara LLC</title>
<meta name="description" content="{html.escape(desc or title + ' – Chikara LLC, Japanese used vehicle exporter.')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&family=IBM+Plex+Sans:wght@400;500;600;700&family=Noto+Sans+JP:wght@400;900&display=swap" rel="stylesheet">
<link rel="icon" href="{S}/images/favicon.ico">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body data-page="{page_key}">
<div id="site-header"></div>
<main>
{body}
</main>
<div id="site-footer"></div>
<script src="assets/js/data.js"></script>
<script src="assets/js/site.js"></script>
{('<script>' + script + '</script>') if script else ''}
</body>
</html>
'''
    with open(os.path.join(ROOT, fname), 'w', encoding='utf-8') as f:
        f.write(out)

SUBS = {}
def head(title, crumbs, ov=None, sub=None):
    c = ''.join(f'<span data-icon="chevronRight"></span>' + (f'<a href="{u}">{l}</a>' if u else f'<span>{l}</span>') for l, u in crumbs)
    ov = ov or SUBS.get(title, (None, None))[0]
    sub = sub or SUBS.get(title, (None, None))[1]
    o = f'<div class="ov light" style="margin-top:18px">{ov}</div>' if ov else ''
    s = f'<p class="sub">{sub}</p>' if sub else ''
    return f'<section class="page-head"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a>{c}</div>{o}<h1{" style=\"margin-top:10px\"" if ov else ""}>{title}</h1>{s}</div></section>'


SUBS.update({
 'Company Profile': ('About us', 'A trusted Japanese exporter of used cars, buses, trucks, machinery, motorcycles and parts, based in Saitama since 2020.'),
 'Why Choose Us': ('About us', 'Fair prices, checked vehicles and one team from your first message to delivery.'),
 'Photo Gallery': ('About us', 'Our yard, our office and vehicles on their way to customers.'),
 'Our Team': ('About us', 'The people who will answer your messages and look after your order.'),
 'Customer Voice': ('Customer reviews', 'Real buyers, real deliveries, from around the world.'),
 'Latest News': ('News & guides', 'Buying advice, market updates and company news.'),
 'Bank Information': ('Payment', 'We accept Telegraphic Transfer (T/T). Confirm details with our team before sending money.'),
 'How To Buy': ('Guides', 'Six steps from choosing a vehicle to collecting it at your port.'),
 'FAQ': ('Guides', 'Answers about buying, payment, documents and shipping.'),
 'Japan Auto Auction': ('Buy from auction', 'Any vehicle from Japan\u2019s auctions, bought for you. We check the sheets, bid to your limit and ship.'),
 'Auction Calendar': ('Buy from auction', 'Which auction halls run on which days.'),
 'Auction Terms': ('Buy from auction', 'Membership, deposits and how bidding works.'),
 'Contact Us': ('Contact', 'WhatsApp is usually fastest. We reply during Japan office hours.'),
 'Car Inquiry': ('Stock', 'Tell us what you need and we\u2019ll find it in stock or at auction.'),
 'Countries We Serve': ('Countries', 'Choose your country to see prices with shipping to your port.'),
 'Compare Vehicles': ('Stock', 'Side by side, up to four vehicles.'),
 'Privacy Policy and Terms': ('Legal', None),
 'Sitemap': ('Help', None),
 'My Account': ('Account', 'Saved vehicles, inquiries and email alerts.'),
})

ABOUT_TABS = [('Company Profile','about.html'),('Bank Details','bank.html'),('Why Choose Us','why-choose-us.html'),('Photo Gallery','photo-gallery.html'),('Our Team','our-team.html'),('Testimonial','testimonials.html'),('Contact Us','contact.html')]
AUC_TABS = [('Free Services','auction.html'),('How to Buy From Auction','auction.html#how'),('Auction Calendar','auction-calendar.html'),('Auction Terms','auction-terms.html')]
STOCK_TABS = [('All Stock','stock.html'),('Discount Car','stock.html?cat=discounted'),('Car Inquiry','inquiry.html'),('FAQ','faq.html'),('How to Buy From Stock','how-to-buy.html')]
def sub(tabs, cur):
    return '<nav class="subnav"><div class="wrap">' + ''.join(f'<a href="{u}" class="{"on" if u == cur else ""}">{l}</a>' for l, u in tabs) + '</div></nav>'

def cta():
    return '''<section class="sec-sm" style="background:var(--ink2)"><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;color:#fff">
<div><h2 style="color:#fff;font-size:28px">Looking for a specific vehicle?</h2><p style="margin:6px 0 0;color:var(--on-dark-muted)">Tell us what you need and our team will find it in stock or at auction.</p></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-lg btn-red" href="inquiry.html">Send a car inquiry</a><a class="btn btn-lg btn-green" data-wa href="#"><span data-icon="whatsapp"></span>WhatsApp us</a></div></div></section>'''

WA_FIX = "$$('[data-wa]').forEach(a=>{a.href=waLink('Hello Chikara LLC');a.target='_blank';a.rel='noopener';});"

def contact_form(msg_placeholder='How can we help?', extra=''):
    return f'''<form class="form" data-demo>
  <div class="row"><div class="field"><label>Name <b>*</b></label><div style="display:grid;grid-template-columns:96px 1fr;gap:8px"><select aria-label="Title"><option>Select Title</option><option>Mr.</option><option>Ms.</option><option>Mrs.</option></select><input required aria-label="Name"></div></div>
  <div class="field"><label>Email <b>*</b></label><input type="email" required></div></div>
  <div class="row"><div class="field"><label>Country <b>*</b></label><select required data-countries></select></div><div class="field"><label>Phone / WhatsApp <b>*</b></label><input required></div></div>
  {extra}
  <div class="field"><label>Message <b>*</b> <span style="font-weight:400;color:var(--muted)">(max 250 characters)</span></label><textarea required maxlength="250" placeholder="{msg_placeholder}"></textarea></div>
  <div class="field"><label>Security <b>*</b></label><div data-captcha></div></div>
  <label class="check"><input type="checkbox" required> I agree to the <a class="red" href="privacy.html">privacy policy</a>.</label>
  <div><button class="btn btn-red btn-lg" type="submit"><span data-icon="send"></span>Send</button></div>
  <div class="form-ok">Thank you. Our sales team will reply within one business day (Japan time).</div>
</form>'''

FORM_FIX = "$$('[data-countries]').forEach(s=>s.innerHTML=optionList(COUNTRIES.concat(['Other country']),'Select Country'));$$('[data-captcha]').forEach(c=>c.outerHTML=captchaHtml());" + WA_FIX

# ---------------- About ----------------
page('about.html', 'Company Profile', 'about', head('Company Profile', [('About Us', None)]) + sub(ABOUT_TABS, 'about.html') + f'''
<section class="sec"><div class="wrap two" style="align-items:center">
  <div class="prose">
    <div class="navy" style="font-weight:600">WELCOME TO</div>
    <h2 class="h-big" style="margin:4px 0 16px">Chikara <span>LLC</span></h2>
    <p>Chikara LLC is a trusted global exporter of both brand-new and pre-owned automobiles. Led by our Director, <b>Yoshiki Kitada</b>, we specialise in delivering a wide range of vehicles including used cars, luxury models, brand-new units, heavy machinery, agricultural equipment, and automotive components.</p>
    <p>Our strong export network spans key markets such as Japan, the United Kingdom, Korea, the United Arab Emirates, and many other regions, so you have access to vehicles from around the world.</p>
    <p>Whatever you’re looking for, we’ve got you covered. Our continually updated inventory offers a broad selection, and we’re fully equipped to handle custom orders with expert attention. We respect your time and make sure every shipment is handled with care.</p>
    <a class="btn btn-red chev2" href="stock.html">Browse Our Stock</a>
  </div>
  <div><img src="{S}/images/aboutUsImg.jpeg" alt="Chikara LLC" style="width:100%;max-height:520px;object-fit:cover;border-radius:4px"></div>
</div></section>
<section class="sec sec-grey"><div class="wrap two">
  <div class="card"><h3>Company Information</h3><table class="tbl">
    <tr><th>Company name</th><td>Chikara LLC</td></tr><tr><th>Director</th><td>Yoshiki Kitada</td></tr><tr><th>Established</th><td>2020</td></tr>
    <tr><th>Address</th><td>1607-13 Kamekubo, Fujimino City, Saitama, Japan, 356-0051</td></tr>
    <tr><th>Phone / WhatsApp</th><td>+81-70-6437-0854</td></tr><tr><th>Fax</th><td>+81-4-9210-5255</td></tr>
    <tr><th>Business</th><td>Export of used and new vehicles, buses, trucks, motorcycles, construction machinery and auto parts</td></tr>
    <tr><th>Member of</th><td>Chamber Of Commerce – Yokohama (Membership No. 663504)<br>JCT Gold Member</td></tr>
    <tr><th>Websites</th><td>www.chikarausedvehicles.jp<br>www.chikarausedvehicles.com</td></tr></table></div>
  <div class="card"><img src="{S}/images/aboutCoreImg.jpg" alt="" style="width:100%;border-radius:3px;margin-bottom:16px"><h3>Our Core Values</h3>
    <p style="color:#444">Quality vehicles, fair prices and honest communication, from the first inquiry until your vehicle reaches your port.</p>
    <div style="display:grid;gap:10px;margin-top:10px">
      <div class="check"><span data-icon="check" style="color:var(--green)"></span>Every vehicle checked before shipping</div>
      <div class="check"><span data-icon="check" style="color:var(--green)"></span>FOB prices shown on every listing</div>
      <div class="check"><span data-icon="check" style="color:var(--green)"></span>Export documents handled by our team</div>
      <div class="check"><span data-icon="check" style="color:var(--green)"></span>Support before and after delivery</div></div></div>
</div></section>''' + cta(), WA_FIX + "function initPage(){}")

# ---------------- Why choose us ----------------
page('why-choose-us.html', 'Why Choose Us', 'about', head('Why Choose Us', [('About Us','about.html'),('Why Choose Us', None)]) + sub(ABOUT_TABS, 'why-choose-us.html') + '''
<section class="sec why"><div class="inner wrap"><div class="k">Why Choose Us</div><h2>Connecting <span>Japan's</span> Best Cars to the World</h2><div class="why-grid" id="why"></div></div></section>
<section class="sec"><div class="wrap four" id="extra"></div></section>''' + cta(), WA_FIX + '''
function initPage(){
 const WHY=[['Price',2,136,36,36,'At Chikara LLC, we provide high-quality vehicles from around the world at competitive prices, ensuring every purchase delivers the best value for your investment.'],['Quality',44,136,36,36,'We deliver top-quality, reliable vehicles, rigorously inspected daily to ensure peak performance and your complete satisfaction.'],['Delivery and Shipping',86,136,63,36,'We partner with global clients to provide flexible, reliable, and efficient delivery solutions, ensuring seamless supply chain success.'],['Efficiency',154,136,36,36,'We deliver top-quality, reliable vehicles, rigorously inspected daily to ensure peak performance and your complete satisfaction.']];
 $('#why').innerHTML=WHY.map(([t,x,y,w,h,d])=>`<div class="why-item"><h4>${sprite(x,y,w,h)}${t}</h4><p>${d}</p></div>`).join('');
 const X=[['award','JCT Gold Member','Recognised seller on JapaneseCarTrade.com.'],['users','Yokohama Chamber of Commerce','Member No. 663504.'],['globe','Worldwide shipping','RoRo and container shipping to ports around the world.'],['help','24/7 team support','Our team is here for you, whenever you need us.']];
 $('#extra').innerHTML=X.map(([i,t,d])=>`<div class="card" style="text-align:center">${icon(i,'')}<h3 style="margin:10px 0 6px;font-size:17px">${t}</h3><p style="color:#555;margin:0;font-size:14px">${d}</p></div>`).join('');
 $$('#extra .i').forEach(e=>{e.style.width='36px';e.style.height='36px';e.style.color='var(--red)';});
}''')

# ---------------- Gallery ----------------
page('photo-gallery.html', 'Photo Gallery', 'about', head('Photo Gallery', [('About Us','about.html'),('Photo Gallery', None)]) + sub(ABOUT_TABS, 'photo-gallery.html') + '''
<section class="sec"><div class="wrap"><div class="gal" id="gal"></div></div></section>''', '''
function initPage(){
 const L=GALLERY.map(n=>`${SITE}/images/gallery/small/${n}.jpg`);
 $('#gal').innerHTML=L.map((u,i)=>`<button data-i="${i}" aria-label="Open photo ${i+1}"><img loading="lazy" src="${u}" alt="Chikara LLC photo ${i+1}"></button>`).join('');
 $$('#gal button').forEach(b=>b.onclick=()=>openLightbox(L,+b.dataset.i));
}''')

# ---------------- Team ----------------
page('our-team.html', 'Our Team', 'about', head('Our Team', [('About Us','about.html'),('Our Team', None)]) + sub(ABOUT_TABS, 'our-team.html') + '''
<section class="sec"><div class="wrap three" id="team"></div></section>''' + cta(), WA_FIX + '''
function initPage(){
 $('#team').innerHTML=TEAM.map(([n,r,p,img])=>`<div class="card team"><img src="${SITE}/images/ourTeam/${img}" alt="${n}"><h3>${n}</h3><div class="role">${r}</div>
  <div class="c"><a class="btn btn-green" href="https://wa.me/${p.replace(/[^\\d]/g,'')}" target="_blank" rel="noopener">${icon('whatsapp')}${p}</a><a class="btn btn-ghost" href="contact.html">${icon('mail')}Send Email</a></div></div>`).join('');
}''')

# ---------------- Testimonials ----------------
page('testimonials.html', 'Customer Voice', 'about', head('Customer Voice', [('About Us','about.html'),('Testimonials', None)]) + sub(ABOUT_TABS, 'testimonials.html') + '''
<section class="sec"><div class="wrap">
 <div class="toolbar"><div>Total Records : <b id="tn">0</b></div><div class="ctl"><select id="tc" aria-label="Country"></select></div></div>
 <div id="tl"></div>
 <div class="card" style="margin-top:24px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap"><div><h3 style="margin:0">Bought from us?</h3><p style="margin:4px 0 0;color:#555">Share your experience and a photo of your vehicle.</p></div><a class="btn btn-red" href="contact.html">Write a Review</a></div>
</div></section>''', '''
function initPage(){
 const cs=[...new Set(TESTIMONIALS.map(t=>t[2]))].sort();
 $('#tc').innerHTML=optionList(cs,'Select Country');
 const draw=()=>{const c=$('#tc').value;const L=TESTIMONIALS.filter(t=>!c||t[2]===c);$('#tn').textContent=L.length;
  $('#tl').innerHTML=L.map((t,i)=>`<article class="tcard"><img src="${TIMG}${t[0]}.jpg" alt="${t[1]}, ${t[2]}"><div><div class="stars">${icon('star').repeat(5)}</div><h3>${t[3]}</h3><p style="color:#444">${t[4]}</p><div class="who">${t[1]} <small>· ${t[2]}</small></div><small style="color:var(--muted)">${['18-11-2026','11-11-2026','06-11-2026','28-10-2026','21-10-2026'][i]||''}</small></div></article>`).join('');};
 $('#tc').onchange=draw; draw();
}''')

# ---------------- News ----------------
page('news.html', 'Latest News', 'about', head('Latest News', [('About Us','about.html'),('News', None)]) + '''
<section class="sec"><div class="wrap"><div class="three" id="news"></div>
<div class="pager"><a class="on" href="#">1</a><a href="#">2</a><a href="#">3</a><a href="#">4</a><a href="#">5</a><a href="#">Next »</a></div></div></section>''', '''
function initPage(){
 $('#news').innerHTML=NEWS.map((n,i)=>`<a class="ncard" href="news-post.html?n=${i}"><img loading="lazy" src="${NEWSIMG}${n[0]}.jpg" alt=""><div class="b"><span class="date">${n[2]}</span><h3>${n[1]}</h3><p>${n[3]}</p><span class="more">Read More »</span></div></a>`).join('');
}''')

page('news-post.html', 'News', 'about', '<div id="post"></div>', '''
function initPage(){
 const i=+new URLSearchParams(location.search).get('n')||0, n=NEWS[i]||NEWS[0];
 document.title=n[1]+' | Chikara LLC';
 const rel=STOCK.filter(v=>v.group==='latest').slice(0,5);
 $('#post').innerHTML=pageHead(n[1],[['News','news.html'],'Article'])+`
 <section class="sec"><div class="wrap" style="display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:34px" id="pw">
  <article class="prose" style="max-width:none"><img src="${NEWSIMG}${n[0]}.jpg" alt="" style="width:100%;border-radius:4px;margin-bottom:18px"><span class="date red" style="font-weight:600">${n[2]}</span>
   <p style="font-size:17px;margin-top:10px">${n[3]}</p>
   <h2>What to look for</h2><p>Full article text loads from the news manager. This template shows the reading width, image and heading styles.</p>
   <div class="card" style="background:var(--navy);color:#fff;border:0;display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;margin:24px 0"><div><h3 style="color:#fff;margin:0">Ready to buy from Japan?</h3><p style="margin:4px 0 0;color:#cfcff2">Browse our stock or ask our team for help.</p></div><div style="display:flex;gap:8px"><a class="btn btn-red" href="stock.html">View Stock</a><a class="btn btn-green" href="${waLink('Hello, I read your article: '+n[1])}" target="_blank" rel="noopener">${icon('whatsapp')}WhatsApp</a></div></div>
   <h2>Next steps</h2><p>Send us an inquiry with your destination port and budget, and we’ll send you a CIF quote.</p>
  </article>
  <aside><div class="card"><h3>Latest News</h3>${NEWS.filter((x,j)=>j!==i).slice(0,4).map((x,j)=>`<a href="news-post.html?n=${NEWS.indexOf(x)}" style="display:grid;grid-template-columns:80px 1fr;gap:10px;margin-bottom:12px;font-size:13.5px;font-weight:600;color:#333"><img src="${NEWSIMG}${x[0]}.jpg" alt="" style="aspect-ratio:16/10;object-fit:cover;border-radius:3px">${x[1]}</a>`).join('')}</div></aside>
 </div></section>
 <section class="sec sec-grey"><div class="wrap"><div class="cat-head" style="margin-top:0"><h3>Latest Vehicles</h3><a href="stock.html">View All</a></div><div class="grid5">${rel.map(card).join('')}</div></div></section>`;
 if(matchMedia('(max-width:900px)').matches) $('#pw').style.gridTemplateColumns='1fr';
}''')

# ---------------- Bank ----------------
page('bank.html', 'Bank Information', 'bank', head('Bank Information', [('Bank Information', None)]) + sub(ABOUT_TABS, 'bank.html') + f'''
<section class="sec"><div class="wrap">
 <div class="note" style="margin-bottom:22px"><b>Please note:</b> we accept payment by Telegraphic Transfer (T/T) only. Always confirm bank details with our sales team before you send money, and send us a copy of the remittance slip after payment.</div>
 <div class="two">
  <div class="bank"><div class="bh"><span><span data-icon="bank"></span> USD Account (Wise)</span><span style="font-weight:500;font-size:13px">Currency: USD</span></div><table class="tbl">
   <tr><th>Receive USD</th><td>From the US and 150+ countries</td></tr><tr><th>Name</th><td>CHIKARA LLC</td></tr><tr><th>Account Number</th><td>630162627793689</td></tr>
   <tr><th>Account Type</th><td>Deposit (only used for domestic transfers)</td></tr><tr><th>Routing Number / Clearing Code</th><td>084009519 (provided to Wise by Column Bank, our partner)</td></tr><tr><th>SWIFT / BIC</th><td>TRWIUS35XXX</td></tr></table></div>
  <div class="bank"><div class="bh"><span><span data-icon="bank"></span> Japan Bank Account</span><img src="{S}/images/mizuhoBankImg.png" alt="Mizuho Bank"></div><table class="tbl">
   <tr><th>Account Name</th><td>YOSHIKI KITADA</td></tr><tr><th>Bank Name</th><td>Mizuho Bank</td></tr><tr><th>Account Number</th><td>3046722</td></tr><tr><th>SWIFT Code (SWIFT/BIC)</th><td>MHCBJPJT</td></tr>
   <tr><th>Bank Address</th><td>12-1 Hiyoshi-cho, Tokorozawa-shi, Saitama, Japan</td></tr><tr><th>Postal Code</th><td>359-1123</td></tr></table></div>
 </div>
 <div class="three" style="margin-top:26px">
  <a class="card" href="stock.html" style="text-align:center"><h3 style="margin:0">Used Cars Stock</h3></a><a class="card" href="inquiry.html" style="text-align:center"><h3 style="margin:0">Car Inquiry</h3></a><a class="card" href="contact.html" style="text-align:center"><h3 style="margin:0">Contact Us</h3></a>
 </div></div></section>''', "function initPage(){$$('.bh [data-icon]').forEach(e=>e.style.color='#fff');}")

# ---------------- How to buy ----------------
HTB = [('search','Inventory','Explore Our Stock Inventory','Begin by browsing our extensive inventory of vehicles, including cars, buses, and construction machinery. Each listing provides detailed information, high-resolution images, and inspection reports to help you make an informed decision.'),
 ('mail','Inquiry','Submit an Inquiry','Once you’ve identified a vehicle of interest, fill out the inquiry form associated with the listing. Provide your contact details and any specific questions or requirements you may have. Our sales team will respond promptly with additional information and guidance.'),
 ('file','Invoice','Receive a Proforma Invoice','After confirming the availability and details of the vehicle, we’ll issue a proforma invoice outlining the total cost, including the vehicle price, shipping fees, and any applicable charges. This document serves as a formal quotation for your review.'),
 ('card','Payment','Make Payment','Proceed with the payment as per the instructions provided in the proforma invoice. Once the payment is confirmed, we’ll initiate the export process.'),
 ('ship','Shipping','Vehicle Preparation and Shipping','Our team conducts a final inspection to ensure the vehicle meets all quality standards. We then handle all necessary documentation and arrange for shipping to your designated port. You’ll receive tracking information and estimated delivery timelines.'),
 ('car','Receive','Receive Your Vehicle','Upon arrival at your port, you’ll receive all required documents to facilitate customs clearance and registration in your country. Our support team remains available to assist you with any post-delivery inquiries.')]
steps_html = '<div class="steps">' + ''.join(f'<div class="step"><div class="ico" data-icon="{i}"></div><small>STEP {n+1}</small><b>{s}</b></div>' for n,(i,s,t,d) in enumerate(HTB)) + '</div>'
detail_html = ''.join(f'<div class="step-detail"><div class="n">{n+1}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for n,(i,s,t,d) in enumerate(HTB))
page('how-to-buy.html', 'How to Buy From Stock', 'stock', head('How To Buy', [('Stock','stock.html'),('How to Buy', None)]) + sub(STOCK_TABS, 'how-to-buy.html') + f'''
<section class="sec"><div class="wrap">{steps_html}<div class="prose" style="max-width:900px;margin:30px auto 0">{detail_html}</div>
<div style="display:flex;gap:10px;justify-content:center;margin-top:30px;flex-wrap:wrap"><a class="btn btn-red btn-lg" href="stock.html">Stock List</a><a class="btn btn-navy btn-lg" href="bank.html">Bank Details</a><a class="btn btn-ghost btn-lg" href="auction.html#how">How to Buy from Auction</a></div></div></section>''')

# ---------------- FAQ ----------------
FAQ = [('General',[('Can I buy a vehicle as a private buyer?','Yes, you can. We always welcome both professional and private buyers. We suggest you consult a C&F agent in your country about customs regulations before placing the order.'),
  ('Can I buy a vehicle which is not listed on your stock list?','Yes, you can. Please send us the details of the vehicle(s) you are looking for through the inquiry form on the Inquiry page, or by email or fax.'),
  ('Do you give any warranty for the vehicles?','No, we do not offer a warranty. Every vehicle is sold as-is at the time of sale. We provide all the information and data for the vehicle, so please study it carefully before placing your order.'),
  ('Do you accept cancellation?','If you cancel the deal after confirming the order, we will refund 50% of your deposit, minus all bank charges. Please be sure before you decide to buy.'),
  ('How can I see the price of a vehicle at the auction site?','Auction rules do not allow prices to be shown online. Please ask us for an estimated price and we will send you the results.')]),
 ('Payment',[('How do I make payment?','We accept Telegraphic Transfer (T/T) only. We do not accept credit cards, cheques or other methods. All bank charges outside Japan are paid by the buyer.'),
  ('Which foreign currencies can I pay in?','USD (US Dollar), JPY (Japanese Yen), CAD (Canadian Dollar), EUR and GBP (British Pound).'),
  ('How can I see prices in my currency?','Use the currency selector on the stock pages, or a currency converter such as xe.com.')]),
 ('Search vehicles',[('How can I find a vehicle?','You can search for any vehicle in our stock. If you need help, please contact us.'),
  ('Can I find left-hand drive Japanese vehicles?','All Japanese vehicles are right-hand drive. A small number of left-hand drive vehicles made in America or Europe are available at auto auctions.'),
  ('What does the price on your website mean?','All prices on our website are export prices on an FOB basis. Tell us your port and we will quote the freight.'),
  ('Are the photos and inspection results genuine?','Yes. Every photo of our stock is genuine, and inspection results are reported by our own nationally certified inspectors.'),
  ('Can I reserve a car I want to buy?','Yes. Pay 20% of the car price and the balance within 6 days, and we will reserve the car for you. We ship as soon as we receive the balance.')]),
 ('Shipment',[('How fast can you ship my vehicle?','We arrange shipment as soon as we confirm full payment.')])]
faq_html = ''.join(f'<h2 style="font-size:22px;margin:26px 0 12px" id="{g.lower().replace(" ","-")}">{g}</h2>' + ''.join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q,a in qs) for g,qs in FAQ)
page('faq.html', 'FAQ', 'stock', head('FAQ', [('Stock','stock.html'),('FAQ', None)]) + sub(STOCK_TABS, 'faq.html') + f'''
<section class="sec"><div class="wrap" style="display:grid;grid-template-columns:240px 1fr;gap:34px" id="fw">
 <aside><div class="card" style="position:sticky;top:96px"><h3>Topics</h3>{''.join(f'<a href="#{g.lower().replace(" ","-")}" style="display:block;padding:6px 0;color:#333">{g}</a>' for g,_ in FAQ)}<a class="btn btn-red btn-block" style="margin-top:12px" href="contact.html">Ask a Question</a></div></aside>
 <div class="faq">{faq_html}</div></div></section>''', "function initPage(){if(matchMedia('(max-width:900px)').matches)$('#fw').style.gridTemplateColumns='1fr';}")

# ---------------- Auction ----------------
ADV = [('tag','Best Deals','We charge the lowest commission on vehicles purchased from auctions, so you get vehicles at the best price.'),('car','Wide Range of Vehicles','More than 100,000 high-quality vehicles are updated daily in Japan Auto Auctions.'),('file','Auction Sheet Translation','We provide English translations of the inspection sheet so you understand the vehicle’s condition.'),('check','Accurate Information','When buying from auctions you get exactly what you see. Auction sheets are very accurate.'),('shield','Complete Transparency','We are completely transparent in all our deals and share all details and documents with you.'),('help','24/7 Team Support','Our team is here for you 24/7, ready to help whenever you need.')]
HTBA = [('user','Register','Register with Chikara LLC','Create an account with us. Registration gives you access to our network of over 200 auction houses across Japan, including USS, TAA and JU.'),
 ('search','Vehicles','Browse and Select Vehicles','Search for vehicles that match your preferences: make, model, year, mileage or condition.'),
 ('file','Auc. Sheets','Review Auction Sheets','Every vehicle comes with an auction sheet detailing its condition. Our team provides English translations and expert insights.'),
 ('tag','Bid','Place Your Bid','Decide on your maximum bid. Our experienced agents bid for you during the auction.'),
 ('card','Secure Payment','Secure the Vehicle and Pay','If your bid is successful, we notify you and issue an invoice for the vehicle cost, auction fees and our service charges.'),
 ('shield','Inspection','Inspection and Documentation','We inspect the vehicle and handle all documents, including de-registration and export certificates.'),
 ('ship','Shipping','Shipping and Delivery','We arrange RoRo or container shipping, with tracking details and estimated arrival times.'),
 ('car','Receive','Receive Your Vehicle','You receive all documents for customs clearance and registration. Our team stays available after delivery.')]
page('auction.html', 'Japan Auto Auction', 'auction', head('Japan Auto Auction', [('Auction', None)]) + sub(AUC_TABS, 'auction.html') + f'''
<section class="sec"><div class="wrap two" style="align-items:center">
 <div class="prose"><h2 class="h-big" style="margin:0 0 12px">Buy Directly from <span>Japan Auto Auctions</span></h2>
  <p>We believe Japan is the best place to buy used cars. To meet customer requirements, we buy at trusted used car auction sites throughout Japan, and help you import high-quality Japanese vehicles at the lowest cost.</p>
  <p style="font-weight:700;color:var(--navy);font-size:18px">ACCESS OVER 100,000+ USED CARS FROM JAPAN AUTO AUCTIONS!</p>
  <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-red btn-lg chev2" href="register.html">Register Free</a><a class="btn btn-navy btn-lg" href="login.html">Access Live Auction</a></div></div>
 <div class="auction-band" style="min-height:0;padding:30px;grid-template-columns:1fr;border-radius:4px"><div><p style="font-weight:600">Chikara LLC is a member of all major auction halls in Japan: USS, JAA, TAA, AUCNET, JU, ARAI, HONDA, LAA and more.</p><div class="alogos" id="alogos"></div></div></div>
</div></section>
<section class="sec sec-grey"><div class="wrap"><h2 class="h-big" style="text-align:center;margin-bottom:26px">Advantages of Buying from <span>Auctions</span></h2>
 <div class="three">{''.join(f'<div class="card"><div class="ico" style="width:52px;height:52px;border-radius:50%;background:var(--red-soft);color:var(--red);display:flex;align-items:center;justify-content:center;margin-bottom:10px" data-icon="{i}"></div><h3 style="font-size:18px;margin-bottom:6px">{t}</h3><p style="margin:0;color:#555;font-size:14px">{d}</p></div>' for i,t,d in ADV)}</div></div></section>
<section class="sec" id="how"><div class="wrap"><h2 class="h-big" style="text-align:center;margin-bottom:26px">How To Buy From <span>Auction</span></h2>
 <div class="steps" style="grid-template-columns:repeat(8,1fr)" id="hsteps">{''.join(f'<div class="step"><div class="ico" data-icon="{i}"></div><small>STEP {n+1}</small><b>{s}</b></div>' for n,(i,s,t,d) in enumerate(HTBA))}</div>
 <div class="prose" style="max-width:900px;margin:30px auto 0">{''.join(f'<div class="step-detail"><div class="n">{n+1}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for n,(i,s,t,d) in enumerate(HTBA))}</div></div></section>
<section class="sec sec-grey"><div class="wrap two">
 <div class="prose"><h2 class="h-big" style="margin:0 0 12px">Request a Vehicle from <span>Auction</span></h2><p>Tell us what you want and your budget. We’ll search the auctions, send you the auction sheets, and bid up to your limit.</p><a class="red" href="auction-terms.html" style="font-weight:600">Read the auction terms »</a></div>
 <div class="card">''' + contact_form('Make, model, year range, mileage, colour and budget', '<div class="row"><div class="field"><label>Make</label><select data-makes></select></div><div class="field"><label>Budget (USD)</label><input placeholder="e.g. 15,000"></div></div>') + '''</div>
</div></section>''', FORM_FIX + '''
function initPage(){$('#alogos').innerHTML=AUCTION_LOGOS.map(([x,y])=>sprite(x,y,82,35)).join('');$$('[data-makes]').forEach(s=>s.innerHTML=optionList(MAKES,'Any make'));
 const m=matchMedia('(max-width:1150px)');if(m.matches)$('#hsteps').style.gridTemplateColumns='repeat(4,1fr)';if(matchMedia('(max-width:640px)').matches)$('#hsteps').style.gridTemplateColumns='repeat(2,1fr)';}''')

# ---------------- Auction calendar ----------------
CAL = [["Honda Hokkaido~Hokkaido","SAA Sapporo~Hokkaido","USS Sapporo~Hokkaido","Sapporo Nyusatsu~Hokkaido","JU Sapporo~Hokkaido","TAA Yokohama~Hokkaido"],["Honda Sendai~Tohoku","Tomakomai Nyusatsu~Hokkaido","JU Akita~Tohoku","TAA Hokkaido~Hokkaido","JU Miyagi~Tohoku","USS Gunma~Kanto"],["Honda Tokyo~Tohoku","ARAI Sendai~Tohoku","USS Niigata~Tohoku","ARAI Oyama~Kanto","JU Niigata~Tohoku","USS Shizuoka~Kanto"],["Honda Nagoya~Chubu","CAA Tohoku~Tohoku","Isuzu Makuhari~Kanto","JU Gunma~Kanto","USS Hokuriku~Tohoku","JU Gifu~Chubu"],["Honda Kansai~Kinki","JU Nagano~Tohoku","JU Ibaraki~Kanto","JU Kanagawa~Kanto","ARAI Bayside~Kanto","NAA Nagoya Nyusatsu~Chubu"],["Honda Kyusyu~Kyusyu","NPS Sendai Nyusatsu~Tohoku","ORIX Atsugi Nyusatsu~Kanto","TAA Kantou~Kanto","JU Chiba~Kanto","HAA Kobe~Kinki"],["Aucnet","ORIX Sendai~Tohoku","smap Tokyo Nyusatsu~Kanto","USS Tokyo~Kanto","JU Tochigi~Kanto","JU Nara~Kinki"],["LAA Challenge","CAA Tokyo~Kanto","CAA Chubu~Chubu","JU Aichi~Chubu","NAA Tokyo~Kanto","USS Okayama~Kinki"],["","JU Saitama~Kanto","JU Ishikawa~Chubu","SAA Hamamatsu~Chubu","USS Saitama~Kanto","ARAI Oyama VT~Kanto"],["","JU Shizuoka~Kanto","BAYAUC~Kinki","SLC Nagoya~Chubu","USS Nagoya~Chubu","NAA Tokyo Nyusatsu~Kanto"],["","JU Yamanashi~Kanto","KAA Kyoto~Kinki","TAA Chubu~Chubu","Isuzu Kobe~Kinki","NAA Osaka Nyusatsu"],["","SLC Tokyo~Kanto","USS Kobe~Kinki","LAA Kansai~Kinki","USS Osaka~Kinki","NAA Nagoya Nyu~Chubu"],["","NPS Tokyo Nyusatsu~Kanto","LAA Shikoku~Kinki","NAA Osaka~Kinki","LAA Okayama~Kinki",""],["","USS Yokohama~Kanto","KCAA Minami Kyushu~Kyusyu","Kobe Nyusatsu~Kinki","JU Fukuoka~Kyusyu","JU Yamagata~Tohoku"],["","CAA Gifu~Chubu","USS Fukuoka~Kyusyu","ZIP Osaka~Kinki","",""],["","JU Mie~Chubu","BCN~Kanto","JU Hiroshima~Tyuugoku Shikoku","",""],["","NPS Gifu~Chubu","JAA~Kanto","KCAA Fukuoka~Kyusyu","",""],["","TAA Kinki~Kinki","","","",""],["","TAA Shikoku~Kinki","","","",""],["","TAA Hiroshima~Tyuugoku Shikoku","","","",""],["","NAA Fukuoka~Kyusyu","","","",""]]
def cell(c):
    if not c: return '<td></td>'
    n, _, r = c.partition('~')
    return f'<td><span>{n}{f" <small>· {r}</small>" if r else ""}</span></td>'
cal_html = '<table class="tbl cal"><thead><tr>' + ''.join(f'<th>{d}</th>' for d in ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(cell(c) for c in r) + '</tr>' for r in CAL) + '</tbody></table>'
page('auction-calendar.html', 'Auction Calendar', 'auction', head('Auction Calendar', [('Auction','auction.html'),('Auction Calendar', None)]) + sub(AUC_TABS, 'auction-calendar.html') + f'''
<section class="sec"><div class="wrap">
 <div class="prose" style="max-width:900px;margin-bottom:20px"><p>Chikara LLC is a member of all major auction halls in Japan, for example USS, JAA, TAA, AUCNET, JU, ARAI, HONDA and LAA. We can source vehicles for you from different auction venues. Japan auto auctions are held at different venues on specific days.</p></div>
 <h2 style="font-size:22px;margin-bottom:12px">Japan Cars Auction Calendar</h2>
 <div style="overflow-x:auto">{cal_html}</div>
 <p style="color:var(--muted);font-size:13px;margin-top:10px">Showing the main venues. The full calendar loads from the auction data feed.</p>
</div></section>''')

# ---------------- Auction terms ----------------
page('auction-terms.html', 'Auction Terms', 'auction', head('Auction Terms', [('Auction','auction.html'),('Auction Terms', None)]) + sub(AUC_TABS, 'auction-terms.html') + f'''
<section class="sec"><div class="wrap two">
 <div class="prose">
  <h2 style="margin-top:0">Auction Membership Registration</h2>
  <p>Free access is granted to clients registered on our website for vehicles available in Japan Auto Auctions. <b>Membership registration is free</b>: sign up and get access to more than 100,000 vehicles at auction.</p>
  <p>Your information is safe with us and is only used for invoices and the documentation required for vehicle export. Client information is never disclosed to anyone else.</p>
  <h2>Advance Deposit</h2>
  <p>An advance deposit is required before bidding on any vehicle in Japan car auctions, depending on the price of the vehicle.</p>
  <table class="tbl"><thead><tr><th>Car Price</th><th>Deposit</th></tr></thead><tbody>
   <tr><td>Under US$ 10,000</td><td>US$ 1,000</td></tr><tr><td>US$ 10,000 – 20,000</td><td>US$ 1,600</td></tr><tr><td>US$ 20,000 – 30,000</td><td>US$ 2,500</td></tr><tr><td>US$ 30,000 – 40,000</td><td>US$ 3,500</td></tr></tbody></table>
  <p style="margin-top:12px">The deposit is refundable at any time before a bid succeeds. <i>Bank charges on both sides will be deducted.</i></p>
  <div class="note red"><b>Note:</b> to buy any vehicle from auction, please send a deposit of US$1,000 before any bidding. All payments must be made to our Japan bank account only. Other charges may apply on request: inspection (JAVIC, JAAI, EAA) and packing for containers. If you cancel a car after a successful bid, a cancellation fee applies according to the table above.</div>
 </div>
 <div><img src="{S}/images/auctionTerms.jpg" alt="Auction terms" style="width:100%;border-radius:4px;margin-bottom:20px">
  <div class="card"><h3>Buy Now in 5 Easy Steps</h3>
   {''.join(f'<div class="step-detail" style="grid-template-columns:52px 1fr;padding:12px 0"><div class="n" style="width:44px;height:44px;font-size:16px;background:var(--red)">0{n+1}</div><div><h3 style="font-size:16px;margin-bottom:2px">{t}</h3><p style="font-size:14px">{d}</p></div></div>' for n,(t,d) in enumerate([("Prepayment Deposit","Fully refundable initial deposit, to prevent last-minute cancellations after a vehicle is purchased."),("Bid Now","Find your vehicle and submit a bid request. We bid for you in the live Japan auto auction."),("Total Payment","When your bid succeeds, transfer the remaining payment as per the invoice to our Japan bank account."),("Shipment","Once we receive your payment, we arrange shipment to your port."),("Receive Your Vehicle","You receive the documents to clear customs and collect your vehicle.")]))}
   <a class="btn btn-red btn-block" href="register.html" style="margin-top:10px">Register Free</a></div></div>
</div></section>''')

# ---------------- Contact ----------------
page('contact.html', 'Contact Us', 'contact', head('Contact Us', [('Contact Us', None)]) + sub(ABOUT_TABS, 'contact.html') + f'''
<section class="sec"><div class="wrap two" style="grid-template-columns:1.3fr 1fr">
 <div class="card"><h3>Send us a message</h3>{contact_form()}</div>
 <div style="display:grid;gap:20px;align-content:start">
  <div class="card"><h3>Chikara LLC</h3>
   <div class="fct"><span data-icon="pin"></span><span>1607-13 Kamekubo, Fujimino City, Saitama, Japan, 356-0051</span></div>
   <a class="fct big" data-wa href="#"><span data-icon="whatsapp"></span><span>+81-70-6437-0854 <small style="font-weight:500;font-size:13px;color:#555">(Mobile/WhatsApp)</small></span></a>
   <div class="fct"><span data-icon="printer"></span><span>+81-4-9210-5255</span></div>
   <div class="fct"><span data-icon="clock"></span><span>Japan time: <b data-jst></b></span></div>
   <div class="fct"><span data-icon="globe"></span><span>www.chikarausedvehicles.jp<br>www.chikarausedvehicles.com</span></div>
   <div class="socials" style="margin-top:6px"><a href="#" aria-label="Facebook" data-icon="facebook"></a><a href="#" aria-label="Instagram" data-icon="instagram"></a><a href="#" aria-label="YouTube" data-icon="youtube"></a><a href="#" aria-label="TikTok" data-icon="tiktok"></a></div>
  </div>
  <iframe class="map" title="Chikara LLC location" loading="lazy" src="https://maps.google.com/maps?q=1607-13%20Kamekubo%2C%20Fujimino%2C%20Saitama%2C%20Japan&z=14&output=embed"></iframe>
 </div></div></section>''', FORM_FIX + "function initPage(){if(matchMedia('(max-width:900px)').matches)$('.two').style.gridTemplateColumns='1fr';}")

# ---------------- Inquiry ----------------
page('inquiry.html', 'Car Inquiry', 'stock', head('Car Inquiry', [('Stock','stock.html'),('Car Inquiry', None)]) + sub(STOCK_TABS, 'inquiry.html') + '''
<section class="sec"><div class="wrap two" style="grid-template-columns:1fr 1.4fr">
 <div class="prose"><h2 class="h-big" style="margin:0 0 12px">Can’t find the <span>right vehicle?</span></h2><p>Tell us what you’re looking for. We’ll check our stock and Japan’s auctions and come back to you with options and prices.</p>
  <div style="display:grid;gap:10px;margin:18px 0"><div class="check"><span data-icon="check" style="color:var(--green)"></span>Access to 100,000+ vehicles at auction</div><div class="check"><span data-icon="check" style="color:var(--green)"></span>Free quote, delivered to your port</div><div class="check"><span data-icon="check" style="color:var(--green)"></span>Reply within one business day</div></div>
  <a class="btn btn-green" data-wa href="#"><span data-icon="whatsapp"></span>Prefer WhatsApp? Chat now</a></div>
 <div class="card"><h3>Vehicle details</h3>''' + contact_form('Anything else we should know?', '''<div class="row"><div class="field"><label>Make</label><select data-makes></select></div><div class="field"><label>Model</label><input placeholder="e.g. Coaster"></div></div>
  <div class="row"><div class="field"><label>Year from</label><select data-years></select></div><div class="field"><label>Year to</label><select data-years></select></div></div>
  <div class="row"><div class="field"><label>Budget (USD)</label><input placeholder="e.g. 15,000"></div><div class="field"><label>Destination port</label><input placeholder="e.g. Mombasa"></div></div>''') + '''</div>
</div></section>''', FORM_FIX + "function initPage(){$$('[data-makes]').forEach(s=>s.innerHTML=optionList(MAKES,'Any make'));$$('[data-years]').forEach(s=>s.innerHTML=optionList(YEARS,'Any'));if(matchMedia('(max-width:900px)').matches)$('.two').style.gridTemplateColumns='1fr';}")

# ---------------- Countries ----------------
page('countries.html', 'Countries We Serve', 'about', head('Countries We Serve', [('Countries We Serve', None)]) + '''
<section class="sec"><div class="wrap">
 <p style="max-width:760px;color:#444">Choose your country to see prices with shipping to your port. We’ll remember your choice on this device.</p>
 <div class="field" style="max-width:420px;margin:16px 0 24px"><input id="cq" placeholder="Search for your country"></div>
 <div class="country-grid" id="cg"></div>
 <div class="card" style="margin-top:28px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;background:var(--navy-soft);border:0"><div><h3 style="margin:0">Don’t see your country?</h3><p style="margin:4px 0 0;color:#444">Ask us. We may still be able to ship to you.</p></div><a class="btn btn-navy" href="inquiry.html">Ask about my country</a></div>
</div></section>''', '''
function initPage(){
 const draw=()=>{const q=$('#cq').value.toLowerCase();$('#cg').innerHTML=COUNTRIES.filter(c=>c.toLowerCase().includes(q)).map(c=>`<a href="#" data-c="${c}">${c}${icon('chevronRight')}</a>`).join('');};
 $('#cq').oninput=draw;draw();
 $('#cg').onclick=e=>{const a=e.target.closest('[data-c]');if(!a)return;e.preventDefault();try{localStorage.setItem('ck_country',a.dataset.c);}catch(x){}$$('[data-country]').forEach(x=>x.textContent=a.dataset.c);toast('Shipping to '+a.dataset.c+'. Prices will include shipping to your port.');};
}''')

# ---------------- Auth + account ----------------
page('login.html', 'Login', '', '''<div class="wrap"><div class="auth"><h1>Login</h1><p style="color:#555">Access your watchlist, inquiries and live auctions.</p>
<form class="form" data-demo="Logged in (demo)"><div class="field"><label>Email</label><input type="email" required></div><div class="field"><label>Password</label><input type="password" required></div>
<div style="display:flex;justify-content:space-between;font-size:13.5px"><label class="check"><input type="checkbox"> Remember me</label><a class="red" href="#">Forgot password?</a></div>
<button class="btn btn-red btn-lg btn-block">Login</button><div class="or">or</div><a class="btn btn-ghost btn-block" href="account.html">Continue with Google</a></form>
<div class="alt">New to Chikara LLC? <a href="register.html">Register free</a></div></div></div>''', "function initPage(){$('form').addEventListener('submit',()=>setTimeout(()=>location.href='account.html',600));}")
page('register.html', 'Register', '', '''<div class="wrap"><div class="auth"><h1>Register Free</h1><p style="color:#555">Save vehicles, track inquiries and get access to 100,000+ auction vehicles.</p>
<form class="form" data-demo="Account created (demo)"><div class="field"><label>Full name</label><input required></div><div class="field"><label>Email</label><input type="email" required></div>
<div class="row"><div class="field"><label>Country</label><select data-countries required></select></div><div class="field"><label>Phone / WhatsApp</label><input required></div></div>
<div class="field"><label>Password</label><input type="password" required minlength="8"><div class="help">At least 8 characters</div></div>
<label class="check"><input type="checkbox" required> I agree to the <a class="red" href="privacy.html#terms">terms</a> and <a class="red" href="privacy.html">privacy policy</a>.</label>
<label class="check"><input type="checkbox"> Email me new stock and offers</label>
<button class="btn btn-red btn-lg btn-block">Create Account</button></form><div class="alt">Already registered? <a href="login.html">Login</a></div></div></div>''', FORM_FIX + "function initPage(){}")

page('account.html', 'My Account', '', head('My Account', [('My Account', None)]) + '''
<section class="sec"><div class="wrap acct-layout">
 <aside class="acct-nav"><div class="u"><b>James M.</b><small>you@example.com</small></div>
  <a href="#saved" class="on" data-t="saved"><span data-icon="heart"></span>Saved vehicles</a><a href="#inq" data-t="inq"><span data-icon="inbox"></span>My inquiries</a><a href="#alerts" data-t="alerts"><span data-icon="bell"></span>Email alerts</a><a href="#profile" data-t="profile"><span data-icon="user"></span>Profile</a><a href="login.html"><span data-icon="logout"></span>Logout</a></aside>
 <div>
  <section data-p="saved"><h2 style="font-size:24px;margin-bottom:14px">Saved vehicles</h2><div class="grid5" id="saved" style="grid-template-columns:repeat(auto-fill,minmax(200px,1fr))"></div></section>
  <section data-p="inq" hidden><h2 style="font-size:24px;margin-bottom:14px">My inquiries</h2><table class="tbl"><thead><tr><th>Inquiry</th><th>Vehicle</th><th>Date</th><th>Status</th></tr></thead><tbody>
   <tr><td>#1042</td><td>Toyota Coaster (2000)</td><td>01 Dec 2026</td><td><span class="status g">Replied</span></td></tr><tr><td>#1037</td><td>Auction request: Hino Liesse</td><td>24 Nov 2026</td><td><span class="status a">In progress</span></td></tr><tr><td>#1021</td><td>Honda Vezel (2019)</td><td>09 Nov 2026</td><td><span class="status x">Closed</span></td></tr></tbody></table></section>
  <section data-p="alerts" hidden><h2 style="font-size:24px;margin-bottom:14px">Email alerts</h2><div class="card" style="display:grid;gap:12px">
   <label class="check"><input type="checkbox" checked> Price drops on my saved vehicles</label><label class="check"><input type="checkbox" checked> New vehicles matching my searches</label><label class="check"><input type="checkbox" checked> Replies to my inquiries</label><label class="check"><input type="checkbox"> News and offers</label><button class="btn btn-navy" style="justify-self:start" onclick="toast('Saved')">Save</button></div></section>
  <section data-p="profile" hidden><h2 style="font-size:24px;margin-bottom:14px">Profile</h2><form class="card form" data-demo="Profile saved"><div class="row"><div class="field"><label>Name</label><input value="James M."></div><div class="field"><label>Email</label><input value="you@example.com"></div></div><div class="row"><div class="field"><label>Country</label><select data-countries></select></div><div class="field"><label>Phone / WhatsApp</label><input value="+254 ..."></div></div><button class="btn btn-navy" style="justify-self:start">Save changes</button><hr style="border:0;border-top:1px solid var(--line);width:100%"><button type="button" class="btn btn-outline" style="justify-self:start" onclick="toast('Account deletion would be confirmed here')">Delete my account</button></form></section>
 </div></div></section>''', FORM_FIX + '''
function initPage(){
 const draw=()=>{const f=store.get('fav');const L=(f.length?f.map(vById).filter(Boolean):STOCK.filter(v=>v.group==='buses').slice(0,3));$('#saved').innerHTML=L.map(card).join('')+(f.length?'':'<p style="grid-column:1/-1;color:var(--muted);font-size:13px">Sample saved vehicles. Tap the heart on any vehicle to save it.</p>');syncActs();};
 draw();
 $$('.acct-nav [data-t]').forEach(a=>a.onclick=e=>{e.preventDefault();$$('.acct-nav a').forEach(x=>x.classList.toggle('on',x===a));$$('[data-p]').forEach(s=>s.hidden=s.dataset.p!==a.dataset.t);});
}''')

# ---------------- Compare ----------------
page('compare.html', 'Compare Vehicles', 'stock', head('Compare Vehicles', [('Stock','stock.html'),('Compare', None)]) + '''<section class="sec"><div class="wrap" style="overflow-x:auto"><div id="cmp"></div></div></section>''', '''
function initPage(){
 let ids=store.get('cmp');let L=ids.map(vById).filter(Boolean);const demo=!L.length;if(demo)L=STOCK.filter(v=>v.group==='buses').slice(0,3);
 const rows=[['Photo',v=>`<img src="${v.img}" alt="" style="width:180px;aspect-ratio:4/3;object-fit:cover">`],['Vehicle',v=>`<a class="red" href="vehicle.html?id=${v.id}"><b>${v.title}</b></a>`],['FOB Price',v=>`<b>${usd(v.price)}</b>`],['Stock No.',v=>v.id],['Year',v=>v.year],['Mileage',v=>v.km+' KM'],['Engine',v=>v.cc+' CC'],['Transmission',v=>v.trans],['Fuel',v=>v.fuel],['Drive',v=>v.drive],['Steering',v=>v.steering],['',v=>`<a class="btn btn-red" href="vehicle.html?id=${v.id}#quote">Get Free Quote</a>`]];
 $('#cmp').innerHTML=(demo?'<p class="note" style="margin-bottom:14px">Sample comparison. Use the compare icon on any vehicle photo to add up to 4 vehicles.</p>':'')+`<table class="tbl">${rows.map(([l,f])=>`<tr><th style="width:160px">${l}</th>${L.map(v=>`<td>${f(v)}</td>`).join('')}</tr>`).join('')}</table>`;
}''')

# ---------------- Legal + sitemap ----------------
page('privacy.html', 'Privacy Policy', '', head('Privacy Policy and Terms', [('Privacy', None)]) + '''
<section class="sec"><div class="wrap prose">
 <p class="note">Final wording to be supplied by Chikara LLC. This page sets out the layout only.</p>
 <h2>Privacy Policy</h2><p>How Chikara LLC collects, uses and protects your personal information, including details you send through inquiry forms, WhatsApp and your account.</p>
 <h3>Cookies</h3><p>Which cookies the site uses and how to change your cookie settings.</p>
 <h2 id="terms">Terms of Use</h2><p>Terms for using this website, placing orders, deposits, cancellations and shipping.</p>
 <h2 id="disclaimer">Disclaimer</h2><p>All vehicles are sold as-is. Prices are FOB unless stated otherwise and may change without notice.</p>
</div></section>''')
SITEMAP = [('Main',[('Home','index.html'),('Stock List','stock.html'),('Discount Cars','stock.html?cat=discounted'),('Vehicle Details (sample)','vehicle.html'),('Compare','compare.html'),('Car Inquiry','inquiry.html'),('How to Buy','how-to-buy.html'),('FAQ','faq.html')]),
 ('Company',[('Company Profile','about.html'),('Why Choose Us','why-choose-us.html'),('Photo Gallery','photo-gallery.html'),('Our Team','our-team.html'),('Testimonials','testimonials.html'),('Latest News','news.html'),('News Article','news-post.html'),('Bank Information','bank.html'),('Countries We Serve','countries.html'),('Contact Us','contact.html')]),
 ('Auction',[('Free Services','auction.html'),('How to Buy From Auction','auction.html#how'),('Auction Calendar','auction-calendar.html'),('Auction Terms','auction-terms.html')]),
 ('Account',[('Login','login.html'),('Register','register.html'),('My Account','account.html'),('Privacy & Terms','privacy.html')])]
page('sitemap.html', 'Sitemap', '', head('Sitemap', [('Sitemap', None)]) + '<section class="sec"><div class="wrap four">' + ''.join(f'<div class="card"><h3>{g}</h3><ul style="padding-left:18px;margin:0;line-height:2">' + ''.join(f'<li><a class="red" href="{u}">{l}</a></li>' for l,u in items) + '</ul></div>' for g, items in SITEMAP) + '</div></section>')


# ---------------- Services (from the Figma design) ----------------
SV_STEPS=[('Inquiry','Tell us what you need, or send a stock number.'),('Quote','Receive an FOB and CIF price for your port.'),('Inspection','We check the vehicle before it leaves Japan.'),('Payment','Pay by bank transfer (T/T) against the invoice.'),('Shipping','We book RoRo or container space.'),('Documents','Export papers go out by courier.'),('Delivery','Collect at your port or through your clearing agent.')]
timeline=''.join(f'<div class="step-detail"><div class="n">{n+1:02d}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for n,(t,d) in enumerate(SV_STEPS))
def opt(icon_,t,d,pros,cons,when):
    return (f'<div class="card opt"><h3><span data-icon="{icon_}" style="color:var(--link)"></span>{t}</h3><p style="color:var(--muted)">{d}</p>'
      '<div class="ov" style="color:var(--wa);margin:14px 0 8px">Pros</div><div class="ok-list">'+''.join(f'<div><span data-icon="check"></span>{x}</div>' for x in pros)+'</div>'
      '<div class="ov" style="margin:14px 0 8px">Cons</div><div class="ok-list bad-list">'+''.join(f'<div><span data-icon="x"></span>{x}</div>' for x in cons)+'</div>'
      f'<div style="background:var(--paper);border-radius:var(--r-sm);padding:12px;margin-top:14px;font-size:14px"><b>Used when</b><br><span style="color:var(--muted)">{when}</span></div></div>')
svc_cards=''.join(f'<div class="card"><span data-icon="{i}" style="color:var(--link);width:28px;height:28px"></span><h3 style="font-size:19px;margin:12px 0 6px">{t}</h3><p style="color:var(--muted);margin:0;font-size:15px">{d}</p></div>' for i,t,d in [('file','Export consulting','Help with documents and the import rules of your country.'),('search','Vehicle sourcing','We find a specific model outside our stock, at auction or from dealers.'),('wrench','Auto parts','Used and new parts, shipped with a vehicle or on their own.'),('users','After-sales support','Help after delivery from the team who sold you the vehicle.')])
page('services.html', 'Services', 'services', head('From first inquiry to delivery at your port', [('Services', None)], 'Services', 'Inspection, shipping, paperwork and support, handled by one team in Japan.') + f"""
<section class="sec"><div class="wrap two" style="align-items:start">
 <div><div class="kicker">Export process</div><h2 class="h-big" style="font-size:34px;line-height:40px">How Chikara LLC works</h2><p style="color:var(--muted);margin-top:12px">One team handles every step, so you always know who to ask.</p>
  <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:20px"><a class="btn btn-red" href="stock.html">Search stock</a><a class="btn btn-green" data-wa href="#"><span data-icon="whatsapp"></span>Ask on WhatsApp</a></div></div>
 <div>{timeline}</div>
</div></section>
<section class="sec sec-white"><div class="wrap two" style="align-items:center">
 <div><div class="kicker">Inspection</div><h2 class="h-big" style="font-size:34px;line-height:40px">Every vehicle checked before it ships</h2>
  <p style="color:var(--muted);margin-top:12px">Our team checks each vehicle against the same list before it leaves Japan, and tells you about anything we find.</p>
  <div class="ok-list" style="margin-top:16px"><div><span data-icon="check"></span>Engine, transmission and test drive</div><div><span data-icon="check"></span>Body, paint and repair history</div><div><span data-icon="check"></span>Interior, electrics and air conditioning</div><div><span data-icon="check"></span>Underbody, tyres and brakes</div><div><span data-icon="check"></span>Photos of any faults found</div></div>
  <p style="color:var(--muted);margin-top:16px;font-size:14px">Third-party inspections (JAVIC, JAAI, EAA) can be arranged on request.</p></div>
 <div><img src="https://www.chikarausedvehicles.jp/images/home/banner-7.jpg" alt="Vehicle inspection at Chikara LLC" style="border-radius:var(--r-md);width:100%;aspect-ratio:4/3;object-fit:cover"></div>
</div></section>
<section class="sec"><div class="wrap"><div class="kicker">Shipping</div><h2 class="h-big" style="font-size:34px;line-height:40px;margin-bottom:28px">RoRo or container?</h2>
 <div class="two">{opt('ship','RoRo','The vehicle is driven onto a specialist ship and secured on deck.',['Usually the lowest cost','Frequent sailings'],['Vehicle must run','No loose items allowed'],'A single running vehicle is going to a RoRo port.')}{opt('box','Container','The vehicle is loaded and secured inside a shipping container.',['Extra protection','Can share with other vehicles or parts'],['Usually costs more','Fewer sailings to some ports'],'You need extra protection, or the vehicle does not run.')}</div>
</div></section>
<section class="sec sec-white"><div class="wrap"><div class="kicker">More ways we help</div><h2 class="h-big" style="font-size:34px;line-height:40px;margin-bottom:28px">Consulting and other services</h2><div class="four">{svc_cards}</div></div></section>""" + cta(), WA_FIX + "function initPage(){}")

print('pages written')
