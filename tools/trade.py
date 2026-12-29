"""Shared catalogue views for the multi-page Solarlabel site."""
from html import escape as esc
from siteconf import KITS, NAV, SITE

STATES = ('ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA')
FAMILIES = {
    'grid-pv-label-kit': ('Grid-connected PV', '56 pieces', 'Rooftop solar without storage', 'Site map, reflective PV signs, cable tags and switchboard labels.', 'PV sign type, rooftop isolators and string count', 'grid solar rooftop dp sw ac site information book map icons ceiling space dc disconnection point'),
    'battery-bess-label-kit': ('Battery storage', '33 pieces', 'Adding a battery to existing solar', 'ES signs, battery warnings, protective equipment signs and shutdown labels.', 'Battery model, chemistry and backup circuits', 'bess retrofit storage battery ppe danger lithium es'),
    'mixed': ('PV + battery', 'By equipment list', 'Installing solar and storage together', 'Combine PV and battery labels. Flag items already packed with the equipment.', 'Inverter and battery models, switch names and supplied labels', 'solar hybrid combined grid backup bess pv battery'),
    'off-grid-label-kit': ('Off-grid', '18 pieces', 'Stand-alone power systems', 'Numbered isolators, battery warnings and a shutdown procedure for the site.', 'Isolator numbers and approved shutdown steps', 'offgrid off grid stand alone standalone saps storage')
}
PRODUCTS = {k['slug']: k for k in KITS}
HYBRID = '/learn/solar-battery-label-checklist-australia.html'

def state_field():
    return '<label>Australian state or territory<select name="state"><option value="">Not specified</option>' + ''.join(f'<option>{v}</option>' for v in STATES) + '</select></label>'

def masthead(active, kit, wa):
    links = ''.join('<a href="{}"{}>{}</a>'.format(h, ' aria-current="page"' if h == active else '', esc(t)) for h,t in [('/', 'Home'), *NAV, ('/about.html','Our factory')])
    dest = '/quote.html' + ('?kit='+kit if kit else '')
    return f'''<header data-component="site-header" class="mast">
<div class="wrap mast-row"><a class="brand" href="/" aria-label="Solarlabel home"><img src="/assets/solarlabel-logo.svg" alt="Solarlabel" width="230" height="47"></a>
<form class="kit-search" role="search" action="/kits/"><input type="search" name="q" aria-label="Search label kits" placeholder="Search kits or labels" maxlength="70"><button type="submit" aria-label="Search"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M15 15l6 6"/></svg></button></form>
<a class="chat-link" href="{wa}" rel="noopener">WhatsApp</a><a class="btn trade-btn" href="{dest}">Get a quote</a></div>
<div class="nav-band"><div class="wrap"><button type="button" id="nav-trigger" aria-controls="trade-links" aria-expanded="false">Menu</button><nav aria-label="Main" id="trade-links">{links}</nav></div></div>
<script>(()=>{{const b=document.getElementById('nav-trigger'),n=document.getElementById('trade-links');function menu(open){{b.setAttribute('aria-expanded',String(open));b.textContent=open?'Close':'Menu';n.classList.toggle('shown',open)}}b.onclick=()=>menu(!n.classList.contains('shown'));document.addEventListener('keydown',e=>{{if(e.key==='Escape'&&n.classList.contains('shown')){{menu(false);b.focus()}}}})}})()</script></header>'''

def home_intro():
    return '''<section data-component="home-hero" class="intro"><div class="wrap intro-grid">
<div class="intro-copy"><span class="kicker">For Australian installers &amp; wholesalers</span>
<h1>Solar PV &amp; battery<br> label kits</h1><p>Choose a kit for your installation or send us your label list. We print, cut and pack each set to your approved artwork.</p></div>
<div class="showcase" aria-label="Examples of our warning labels">
<img src="/assets/labels/pv-site-information.webp" alt="PV site information map" fetchpriority="high">
<img src="/assets/labels/hero-pv-dp.webp" alt="Reflective PV DP sign">
<img src="/assets/labels/hero-es-sign.webp" alt="ES sign">
<img src="/assets/labels/b7-danger-battery-explosion.webp" alt="Battery danger sign">
<img src="/assets/labels/g56-pv-string-dp.webp" alt="PV string disconnection warning"></div>
<div class="intro-actions"><div class="actions"><a class="btn trade-btn" href="#choose-kit">Find your kit</a><a class="btn btn-y" href="/quote.html?qty=sample">Request a sample</a></div>
<p>Free PDF proof before print · Custom orders from 100 kits</p></div></div></section>'''

def product_card(slug, home):
    title,count,use,contents,check,aliases = FAMILIES[slug]
    product = PRODUCTS.get(slug)
    if product:
        path = '/kits/'+slug+'.html'
        images = [product['img']]
        aliases += ' ' + ' '.join(n for _,n,_ in product['labels'])
    else:
        path = HYBRID
        images = ['/assets/labels/hero-pv-dp.webp','/assets/labels/hero-es-sign.webp']
    media = ''.join(f'<img src="{src}" alt=""'+(' loading="lazy"' if home else '')+'>' for src in images)
    return f'''<article class="family" data-component="kit-card" data-slug="{slug}" data-terms="{esc(aliases)}">
<a class="preview-sheet" href="{path}" aria-label="View {title} details">{media}</a>
<div class="family-text"><span class="kicker">{count}</span><h3><a href="{path}">{title}</a></h3><strong>{use}</strong><p>{contents}</p></div>
<div class="family-actions"><a class="btn trade-btn" href="/quote.html?kit={slug}">Get a quote</a><a class="text-link" href="{path}">{'View kit' if product else 'Checklist'} →</a></div></article>'''

def compare():
    rows = ''.join(f'''<tr><th scope="row">{name}</th><td data-label="Set size">{count}</td><td data-label="Best for">{use}</td><td data-label="Check first">{check}</td><td><a class="text-link" href="/quote.html?kit={slug}" aria-label="Quote {name}">Quote →</a></td></tr>''' for slug,(name,count,use,_,check,_) in FAMILIES.items())
    return f'''<section id="compare" data-component="comparison"><div class="wrap"><h2>Compare label kits</h2><p>Piece counts are per kit. For a combined kit, we check both equipment lists before confirming the count.</p>
<table class="comparison"><thead><tr><th>System</th><th>Set size</th><th>Best for</th><th>Check before ordering</th><th>Enquire</th></tr></thead><tbody>{rows}</tbody></table></div></section>'''

def catalogue(home=False):
    heading = '<h2>Choose by installation</h2>' if home else '<h1>Solar label kits</h1><p>Compare the labels in each set. Choose a starting point, then tell us what needs changing.</p>'
    options = ''.join(f'<option value="{key}">{item[0]}</option>' for key,item in FAMILIES.items())
    controls = '' if home else f'''<div class="filter-row" id="filters" hidden><label>System<select id="family-filter"><option value="">All systems</option>{options}</select></label>
<span id="match-count" role="status"></span><button class="text-link" type="button" id="clear-search" hidden>Clear filters</button></div>'''
    cards = ''.join(product_card(key,home) for key in FAMILIES)
    return f'''<section data-component="catalogue" id="choose-kit" class="catalog"><div class="wrap"><div class="catalog-head"><div>{heading}</div><a class="text-link" href="{'/kits/' if home else ''}#compare">Compare kits ↓</a></div>
{controls}<div class="families">{cards}</div>
<p id="no-kits" hidden>No matching set. Try “PV”, “battery” or a label name, or <a href="/quote.html?kit=custom">request a custom set</a>.</p>
<div class="bespoke"><div><h3>Need your own label mix?</h3><p>Match an existing pack, change the count or add your logo and barcode. Custom production starts at 100 kits.</p></div><a class="btn outline" href="/custom-label-kits.html">Custom &amp; OEM kits →</a></div></div></section>''' + ('' if home else FILTER_JS + compare())

FILTER_JS = r'''<script>(()=>{
 const query=document.querySelector('.kit-search input'),system=document.getElementById('family-filter'),clear=document.getElementById('clear-search');
 const cards=[...document.querySelectorAll('.family')], status=document.getElementById('match-count');
 const normal=s=>s.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
 const index=cards.map(c=>normal(c.dataset.terms+' '+[...c.querySelectorAll('.family-text > *')].map(e=>e.textContent).join(' ')).split(' '));
 const args=new URLSearchParams(location.search);query.value=(args.get('q')||'').slice(0,70);
 system.value=args.get('system')||'';if(!system.value)system.value='';
 function show(){
  const text=query.value.trim(), words=normal(text).split(' ').filter(w=>w&&!['kit','kits','label','labels','stickers'].includes(w));let count=0;
  cards.forEach((c,i)=>{c.hidden=!!((system.value&&system.value!==c.dataset.slug)||!words.every(w=>index[i].some(t=>w.length<3?t===w:t.startsWith(w))));if(!c.hidden)count++});
  status.textContent=count+(count===1?' set':' sets')+(text?' for “'+text+'”':'');
  document.getElementById('no-kits').hidden=count!==0;clear.hidden=!(text||system.value);
  const url=new URL(location.href);for(const [key,v] of [['q',text],['system',system.value]]){if(v)url.searchParams.set(key,v);else url.searchParams.delete(key)}
  history.replaceState(null,'',url);
 }
 document.getElementById('filters').hidden=false;
 query.form.onsubmit=e=>{e.preventDefault();show();document.getElementById('choose-kit').scrollIntoView()};
 query.oninput=system.onchange=show;clear.onclick=()=>{system.value=query.value='';show();query.focus()};show();
})()</script>'''

REAL_PHOTOS = {
    'home': (
        'From our workshop',
        'Real finished kits, engraved plaques and export packing',
        'Every kit is printed, laminated, CNC-engraved and piece-counted in our Dongguan factory before dispatch to Australian wholesalers and installers.',
        [
            ('/assets/img/real-cnc-engraving.webp', 'In-house CNC', 'Engraved ceiling-space & ES plaques', 'Rigid plaques routed and engraved on our own CNC table for outdoor and ceiling-space locations.'),
            ('/assets/img/real-grid-full-kit.webp', 'Finished PV kit', '56-piece grid PV kit laid out', 'Reflective PV DP discs, site information book, switchboard warnings and string cable tags.'),
            ('/assets/img/real-battery-signs-wood.webp', 'Finished BESS kit', 'Battery & BESS warning signs', 'DANGER explosion and toxic fumes signs, restricted access, PPE and reflective ES UN:3480 discs.'),
            ('/assets/img/real-bulk-cartons.webp', 'Export packing', 'Counted & boxed for AU / NZ', 'Individual zip-bagged kits verified by piece count and packed into export cartons for bulk dispatch.'),
        ],
    ),
    'oem': (
        'How bulk & OEM orders leave the factory',
        'Packed by kit, ready for your installers or warehouse shelf',
        'Send your current pack or label schedule. We match the counts, add your logo or SKU barcode, and pack each kit ready to issue on site.',
        [
            ('/assets/img/real-bagged-grid-kit.webp', 'Kit bagging', 'Zip-bagged with 3M backing', 'Each set packed with the site map book, reflective discs and industrial adhesive liners intact.'),
            ('/assets/img/real-cnc-engraving.webp', 'In-house CNC', 'Custom engraved plaques', 'Ceiling-space and outdoor plaques machined to your wording, dimensions and mounting holes.'),
            ('/assets/img/real-bulk-cartons.webp', 'Wholesale cartons', 'Boxed for trade dispatch', 'Bulk orders packed by kit or SKU into export cartons, with approved specs kept on file for reorders.'),
        ],
    ),
    'factory': (
        'Inside production',
        'Printing, CNC engraving and packing under one roof',
        'Real production photos from our Dongguan workshop — from CNC plaque routing to reflective finish checks and carton packing.',
        [
            ('/assets/img/real-cnc-engraving.webp', 'Production', 'CNC routing & engraving', 'Rigid ceiling-space and outdoor warning plaques engraved in-house rather than outsourced.'),
            ('/assets/img/real-bess-reflective-detail.webp', 'Materials', 'Reflective & UV-laminated detail', 'Reflective ES UN:3480 circles, chemical burn signs and switchboard warnings inspected under light.'),
            ('/assets/img/real-bulk-cartons.webp', 'Packing QC', 'Piece-counted export cartons', 'Every kit checked against the approved label schedule before bagging and export carton sealing.'),
        ],
    ),
}

KIT_REAL_PHOTOS = {
    'grid-pv-label-kit': [
        ('/assets/img/real-grid-full-kit.webp', 'Finished 56-piece kit photo'),
        ('/assets/img/real-bagged-grid-kit.webp', 'Zip-bagged kit with 3M backing'),
        ('/assets/img/real-cnc-engraving.webp', 'CNC engraved ceiling-space plaque'),
    ],
    'battery-bess-label-kit': [
        ('/assets/img/real-bess-full-kit.webp', 'Finished 33-piece battery kit photo'),
        ('/assets/img/real-battery-signs-wood.webp', 'Battery DANGER, PPE & ES signs photo'),
        ('/assets/img/real-bess-reflective-detail.webp', 'Reflective ES & warning close-up'),
    ],
    'off-grid-label-kit': [
        ('/assets/img/real-cnc-engraving.webp', 'Engraved plaques in production'),
        ('/assets/img/real-bulk-cartons.webp', 'Packed export cartons'),
    ],
}

def real_gallery(variant='home'):
    kicker, title, lead, items = REAL_PHOTOS[variant]
    cols = 'real-grid-4' if len(items) == 4 else 'real-grid-3'
    cards = ''.join(
        f'''<figure class="real-card"><div class="real-media"><img src="{src}" alt="{esc(heading)}" width="1200" height="900" loading="lazy"><span class="real-tag">{esc(tag)}</span></div>
<figcaption class="real-cap"><h3>{esc(heading)}</h3><p>{esc(desc)}</p></figcaption></figure>'''
        for src, tag, heading, desc in items
    )
    return f'''<section class="real-sec" data-component="real-gallery"><div class="wrap">
<div class="real-head"><span class="kicker">{esc(kicker)}</span><h2>{esc(title)}</h2><p class="lead">{esc(lead)}</p></div>
<div class="real-grid {cols}">{cards}</div></div></section>'''

def product_intro(k, crumbs, wa):
    slug = k['slug']
    name,count,use,contents,check,_=FAMILIES[slug]
    heading, lead = {
        'grid-pv-label-kit': ('Grid-connected solar PV label kit', 'For rooftop PV without storage. Specify the sign type and how many strings need marking.'),
        'battery-bess-label-kit': ('Battery &amp; BESS label kit', 'Adding storage? Tell us the battery model and chemistry so we can prepare the ES sign for your review.'),
        'off-grid-label-kit': ('Off-grid label kit', 'For stand-alone power systems. Match the isolator numbers to the shutdown sequence on your site.')
    }[slug]
    reals = KIT_REAL_PHOTOS.get(slug, [])
    need_labels = max(1, 4 - len(reals))
    choices = [(k['img'], 'Full artwork layout')] + reals + [('/assets/labels/'+file, label) for file, label, _ in k['labels'][:need_labels]]
    thumbs = ''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}" aria-label="{esc(label)}" title="{esc(label)}"><img src="{img}" alt=""></button>' for i,(img,label) in enumerate(choices))
    return f'''<section class="product-view" data-component="product-summary"><div class="wrap">{crumbs}<div class="product-split"><div>
<a id="sheet" href="{k['img']}" target="_blank" rel="noopener" aria-label="Open image at full size"><img src="{k['img']}" fetchpriority="high" alt="{esc(k['name'])} layout"></a>
<div class="thumb-bar"><span id="view-cap" class="view-cap">Full artwork layout</span><a href="{k['img']}" target="_blank" rel="noopener" class="text-link" id="zoom">Enlarge ↗</a></div>
<div class="thumbs">{thumbs}</div></div>
<div><span class="kicker">{count} per kit</span><h1>{heading}</h1><p class="lead">{lead}</p><p>{contents} <a href="#contents">See what’s inside ↓</a></p>
<form class="brief" action="/quote.html"><input type="hidden" name="kit" value="{slug}">{state_field()}
<div class="actions"><button class="btn trade-btn">Get trade pricing</button><button class="btn btn-y" name="qty" value="sample">Request a sample</button></div></form>
<p class="muted">Free PDF proof before printing. Custom production from 100 kits.</p>
<div class="actions"><a class="text-link" href="/kits/#compare">Compare kits</a><a class="text-link" href="{wa}">Ask on WhatsApp</a></div></div></div></div></section>''' + GALLERY_JS

GALLERY_JS = '''<script>(()=>{const sheet=document.getElementById('sheet'),cap=document.getElementById('view-cap'),thumbs=document.querySelectorAll('.thumbs button');thumbs.forEach(b=>b.onclick=()=>{
 thumbs.forEach(t=>t.setAttribute('aria-pressed',String(t===b)));const lbl=b.getAttribute('aria-label');sheet.firstElementChild.alt=lbl;if(cap)cap.textContent=lbl;
 document.getElementById('zoom').href=sheet.href=sheet.firstElementChild.src=b.firstElementChild.src;
})})()</script>'''

def oem_intro(crumbs,wa):
    return f'''<section class="product-view" data-component="custom-brief"><div class="wrap">{crumbs}<div class="product-split">
<img class="packed" src="/assets/img/photo-packaged-kits.webp" alt="PV and battery labels packed together for dispatch">
<div><span class="kicker">Custom &amp; OEM · From 100 kits</span><h1>Private-label solar &amp; battery kits</h1>
<p>Send your current pack or build a new one. Check the label list, wording and bag artwork on a free PDF proof before printing.</p>
<form class="brief" action="/quote.html"><input name="kit" type="hidden" value="custom"><label>What do you need?<select name="brief"><option>Match an existing kit</option><option>Add our logo and barcode</option><option>Build a new label list</option></select></label>
<div class="actions"><button class="btn trade-btn">Get OEM pricing</button><button class="btn btn-y" name="qty" value="sample">Ask about samples</button></div></form>
<a class="text-link" href="{wa}">Send a kit photo on WhatsApp →</a></div></div></div></section>'''
