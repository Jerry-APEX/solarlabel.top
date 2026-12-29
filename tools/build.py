#!/usr/bin/env python3
"""Static site builder for solarlabel.top.
Usage:  python3 tools/build.py
Daily content: add a Markdown file to content/learn/ (copy _template.md), then rebuild.
Output is written to the repo root (GitHub Pages serves it as-is)."""
import os, re, json, glob, html, datetime
from md import convert, front_matter
from siteconf import SITE, KITS, FAQ, FACTORY
from trade import masthead, catalogue, home_intro, product_intro, oem_intro, state_field, real_gallery

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today().isoformat()
PAGES = []  # (path, lastmod, priority)
E = html.escape
WA = f"https://wa.me/{SITE['whatsapp']}?text=" + "Hi%20Solarlabel%2C%20I%20need%20a%20quote%20for%20solar%20label%20kits."

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Solarlabel", "url": SITE["url"],
       "logo": SITE["url"] + "/assets/solarlabel-logo.svg", "email": SITE["email"],
       "description": "Independent factory in Dongguan, China making solar PV and battery warning label kits for Australian installers, wholesalers and distributors.",
       "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": SITE["email"], "telephone": "+" + SITE["whatsapp"], "areaServed": ["AU", "NZ"], "availableLanguage": ["English", "Chinese"]}}

def gtm_noscript():
    gtm = SITE.get("gtm_id", "")
    if not gtm: return ""
    return (f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={gtm}" height="0" width="0" '
            f'style="display:none;visibility:hidden"></iframe></noscript>')

def head(title, desc, path, extra="", ogimg="/assets/img/og-cover.jpg", noindex=False):
    url = SITE["url"] + path
    tags = ""
    if SITE.get("bing_verification"):
        tags += f'<meta name="msvalidate.01" content="{SITE["bing_verification"]}">'
    if SITE["gsc_verification"]:
        tags += f'<meta name="google-site-verification" content="{SITE["gsc_verification"]}">'
    # Google Tag Manager wins when a container is set: the container already loads GA4,
    # so adding a second direct gtag config would double-count page views.
    gtm = SITE.get("gtm_id", "")
    gid = SITE["ga4_id"] or SITE["google_ads_id"]
    if gtm:
        tags += (f'<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{"gtm.start":(new Date()).getTime(),event:"gtm.js"}});'
                 f'var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!=="dataLayer"?"&l="+l:"";j.async=true;'
                 f'j.src="https://www.googletagmanager.com/gtm.js?id="+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,"script","dataLayer","{gtm}");</script>')
        # The GTM container already sends GA4 page views, so only the Ads ID is configured here.
        # Without this the AW- conversion events have nothing to send to.
        aw = SITE["google_ads_id"]
        if aw:
            tags += (f'<script async src="https://www.googletagmanager.com/gtag/js?id={aw}"></script>'
                     f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}'
                     f'gtag("js",new Date());gtag("config","{aw}");</script>')
    elif gid:
        cfg = "".join(f"gtag('config','{i}');" for i in (SITE["ga4_id"], SITE["google_ads_id"]) if i)
        tags += f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());{cfg}</script>'
    return f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="website"><meta property="og:site_name" content="Solarlabel">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE['url']}{ogimg}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/solarlabel-mark.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/site.css">
<link rel="alternate" type="application/rss+xml" title="Solarlabel Learn" href="{SITE['url']}/learn/feed.xml">
{tags}{ld(ORG)}{extra}</head><body>{gtm_noscript()}'''

def quote_url(kit='', qty=''):
    params = []
    if kit: params.append('kit=' + kit)
    if qty: params.append('qty=' + qty)
    return '/quote.html' + ('?' + '&'.join(params) if params else '')

def tier_bar(oem=False):
    items = [
        ('Free PDF proof', 'Check artwork and packaging' if oem else 'Check sizes, wording and count'),
        ('Sample or trial', 'Ask about runs under 100 kits'),
        ('Compare quotes', '100, 300, 500 or 1,000+ kits'),
        ('Production time', 'Typically 7 days after approval, depending on volume'),
    ]
    cells = "".join(f'<div class="tier-item"><b>{a}</b><span>{b}</span></div>' for a, b in items)
    return f'<div class="tier-bar"><div class="wrap">{cells}</div></div>'

def header(active, kit=''):
    return masthead(active, kit, WA)

def track_js():
    aw = SITE["google_ads_id"]
    lq, lc = SITE.get("ads_label_quote", ""), SITE.get("ads_label_contact", "")
    via_gtm = bool(SITE.get("gtm_id"))
    js = ("(function(){var q=new URLSearchParams(location.search),k=['gclid','utm_source','utm_medium','utm_campaign','utm_term'],o={};"
          "k.forEach(function(x){if(q.get(x))o[x]=q.get(x)});if(Object.keys(o).length){o.landing=location.pathname;try{localStorage.setItem('sl_src',JSON.stringify(o))}catch(e){}}})();"
          "function slSrc(){try{var o=JSON.parse(localStorage.getItem('sl_src')||'{}');return Object.keys(o).map(function(k){return k+'='+o[k]}).join(' ')||'direct/organic'}catch(e){return 'unknown'}}\n"
          "function slLead(m){window.dataLayer=window.dataLayer||[];")
    if via_gtm:
        # GTM owns the GA4 tags: push one event and let the container route it to GA4.
        js += "window.dataLayer.push({event:'generate_lead',method:m,lead_method:m});"
    else:
        js += "if(!window.gtag)return;gtag('event','generate_lead',{method:m});"
    # Ads conversion goes out over gtag in both modes: when GTM is present the head also
    # loads the AW- tag, and the container holds no Ads conversion tag of its own.
    # Guarded: an ad blocker can leave window.gtag undefined, and a thrown error here would
    # skip the caller's success state and let the visitor submit the quote form twice.
    if aw:
        js += (f"try{{if(window.gtag){{var l=m==='quote_form'?'{lq}':'{lc}';"
               f"if(l)window.gtag('event','conversion',{{send_to:'{aw}/'+l}});}}}}catch(e){{}}")
    js += "}"
    return js

def footer(kit=''):
    kits = "".join(f'<a href="/kits/{k["slug"]}.html">{k["name"]}</a>' for k in KITS)
    TRACK_JS = track_js()
    return f'''<footer><div class="wrap"><div class="cols">
<div><a class="brand" href="/" aria-label="Solarlabel home"><img src="/assets/solarlabel-logo-white.svg" alt="Solarlabel" width="230" height="47"></a>
<p style="margin-top:14px">Factory-direct solar PV and battery label kits for Australian installers, wholesalers and distributors. Printed, cut and packed in our own factory in Dongguan, China.</p>
<a href="mailto:{SITE['email']}">{SITE['email']}</a><a href="{WA}" rel="noopener">WhatsApp {SITE['whatsapp_display']}</a></div>
<div><h4>Label kits</h4>{kits}<a href="/custom-label-kits.html">Custom &amp; OEM kits</a></div>
<div><h4>Resources</h4><a href="/technical-guides.html">Technical guides (PDF)</a><a href="/saa-labelling-requirements.html">Labelling requirements summary</a><a href="/installation-guide.html">Where each label goes</a><a href="/downloads.html">Downloads</a><a href="/learn/">Learn</a></div>
<div><h4>Company</h4><a href="/about.html">Factory &amp; quality</a><a href="/faq.html">FAQ</a><a href="{quote_url(kit)}">Get a quote</a></div>
</div><div class="legal">© {datetime.date.today().year} Solarlabel. Independent manufacturer, not affiliated with Solar Accreditation Australia (SAA), the Clean Energy Regulator or any inverter or battery brand. Kits are designed around the labelling clauses of the AS/NZS standards; the installer remains responsible for compliance on site.</div></div></footer>
<a class="wa" href="{WA}" rel="noopener">WhatsApp</a>
<script>{TRACK_JS}
document.addEventListener('click',function(e){{
  const a=e.target.closest('a[href^="mailto:"],a[href^="https://wa.me/"]');
  if(a)slLead(a.href.startsWith('mailto:')?'email':'whatsapp');
}});</script>
</body></html>'''

def crumbs(items):
    h = " / ".join(f'<a href="{u}">{t}</a>' if u else t for t, u in items)
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, **({"item": SITE["url"] + u} if u else {})} for i, (t, u) in enumerate(items)]}
    return f'<div class="crumbs">{h}</div>', ld(data)

def faq_ld(pairs):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]})

def faq_html(pairs):
    return "".join(f'<details><summary>{E(q)}</summary><div>{E(a)}</div></details>' for q, a in pairs)

def cta(title="Send your label list. Get a full proof and a factory price.", text="Email or WhatsApp your current kit, label schedule or photos. We reply with a PDF proof of every label and tiered pricing.", kit=''):
    return f'''<section><div class="wrap"><div class="cta"><div><span class="eyebrow">Free proof</span><h2>{title}</h2><p>{text}</p></div>
<div class="acts"><a class="btn btn-y" href="{quote_url(kit)}">Request a quote</a><a class="btn btn-o" href="{WA}" rel="noopener">WhatsApp {SITE['whatsapp_display']}</a>
<a class="btn btn-o" href="mailto:{SITE['email']}?subject=Solar%20label%20kit%20quote">{SITE['email']}</a></div></div></div></section>'''

def lab_cards(labels):
    return '<div class="labels">' + "".join(
        f'<div class="lab"><div class="im"><img src="/assets/labels/{f}" alt="{E(n)} label" loading="lazy"></div><b>{E(n)}</b><small>{E(w)}</small></div>'
        for f, n, w in labels) + '</div>'

def write(path, content, prio="0.7", lastmod=TODAY):
    fp = os.path.join(ROOT, path.lstrip("/"))
    if fp.endswith("/"): fp += "index.html"
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)
    PAGES.append((path, lastmod, prio))

# ---------------------------------------------------------------- articles
def load_articles():
    arts = []
    for f in sorted(glob.glob(os.path.join(ROOT, "content/learn/*.md"))):
        if os.path.basename(f).startswith("_"): continue
        meta, body = front_matter(open(f, encoding="utf-8").read())
        if meta.get("draft") == "true": continue
        meta["slug"] = os.path.splitext(os.path.basename(f))[0]
        meta["body"] = body
        arts.append(meta)
    arts.sort(key=lambda a: a.get("updated", a.get("date", "")), reverse=True)
    return arts

def post_cards(arts, n=None):
    return '<div class="grid g3">' + "".join(f'''<a class="post" href="/learn/{a['slug']}.html"><span class="meta">{a.get('category','Guide')} · Updated {a.get('updated', a.get('date'))}</span>
<h3>{E(a['title'])}</h3><p>{E(a['description'])}</p></a>''' for a in arts[:n]) + '</div>'

ARTS = []

def rel_guides(slugs, title="Related guides", lead=""):
    """Render article cards by slug; silently skips slugs that do not exist."""
    by = {a["slug"]: a for a in ARTS}
    picked = [by[s] for s in slugs if s in by]
    if not picked: return ""
    head_ = f'<div class="head"><h2>{E(title)}</h2>' + (f'<p class="lead">{E(lead)}</p>' if lead else "") + '</div>'
    cards = '<div class="grid g3">' + "".join(f'''<a class="post" href="/learn/{a['slug']}.html"><span class="meta">{E(a.get('category','Guide'))}</span>
<h3>{E(a['title'])}</h3><p>{E(a['description'])}</p></a>''' for a in picked) + '</div>'
    return f'<section class="alt"><div class="wrap">{head_}{cards}</div></section>'

# ---------------------------------------------------------------- pages
def page_home(arts):
    stats = "".join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in FACTORY)
    body = f'''{header('/')}
{home_intro()}
{catalogue(home=True)}
{real_gallery('home')}
<section><div class="wrap split"><div>
<span class="eyebrow">Before printing</span><h2>What to check on your label proof</h2>
<p class="lead">Compare the proof with your equipment list and shutdown procedure. Use the <a href="/installation-guide.html">illustrated installation guide</a> to check which labels go together.</p>
<ul class="checks">
<li><b>ES sign.</b> Confirm the battery chemistry and UN number against the safety data sheet.</li>
<li><b>Right sizes.</b> DANGER signs ≥175 × 175 mm, PV / ES / EV reflectors Ø ≥100 mm, DP sign letters ≥10 mm.</li>
<li><b>Consistent terminology.</b> Switch and isolator labels use the exact words in the shutdown procedure.</li>
<li><b>Spelling checked.</b> No “ISOLATER”, “DE_ENERGIZE” or “OGG GRID” on your installs.</li>
<li><b>Durable materials.</b> UV-resistant, indelible, engraved options for outdoor locations.</li>
</ul><a class="btn btn-d" href="/saa-labelling-requirements.html">Read the labelling requirements summary</a></div>
<img class="ph" src="/assets/img/photo-bess-layout.webp" alt="Battery label kit laid out for inspection" loading="lazy"></div></section>
<section class="dark"><div class="wrap"><div class="head"><span class="eyebrow" style="color:#86efac">Made in our own factory</span><h2 style="color:#fff">Printing, cutting, engraving and packing under one roof.</h2>
<p class="lead">No middleman. Approved artwork, material, colour, size and packing stay on file, so every reorder is the same kit.</p></div>
<div class="stats">{stats}</div></div></section>
<section><div class="wrap"><div class="head"><span class="eyebrow">How ordering works</span><h2>Four steps from label list to delivered kits.</h2></div>
<div class="steps"><div class="step"><h3>Send your list</h3><p>Label schedule, current kit photos or artwork, system types and quantity.</p></div>
<div class="step"><h3>Get a full proof</h3><p>A PDF of every label with size, count and any wording corrections marked.</p></div>
<div class="step"><h3>Sample kit</h3><p>Check wording, material and adhesive in hand. About 2 days to make.</p></div>
<div class="step"><h3>Bulk &amp; repeat</h3><p>Production in about 7 days, packed by set, SKU or your brand with barcodes.</p></div></div></div></section>
<section><div class="wrap"><div class="head"><span class="eyebrow">Technical guides · free PDF</span><h2>Learn where every label goes</h2>
<p class="lead">Two reference documents we share with installers and wholesalers: our area-by-area label location guide and the SAA labelling support guide that summarises the AS/NZS requirements.</p></div>
{guide_cards()}<p style="margin-top:22px"><a class="btn btn-l" href="/technical-guides.html">All technical guides →</a></p></div></section>
<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">Learn</span><h2>Solar labelling guides, updated regularly</h2><p class="lead">Plain-English answers for installers and wholesalers, based on the AS/NZS standards and current industry guidance.</p></div>
{post_cards(arts, 3)}<p style="margin-top:24px"><a class="btn btn-l" href="/learn/">All guides →</a></p></div></section>
<section><div class="wrap"><div class="head"><span class="eyebrow">FAQ</span><h2>Quick answers</h2></div>{faq_html(FAQ[:5])}<p><a href="/faq.html">More questions →</a></p></div></section>
{cta()}{footer()}'''
    extra = faq_ld(FAQ[:5]) + ld({"@context": "https://schema.org", "@type": "WebSite", "name": "Solarlabel", "url": SITE["url"]})
    write("/", head("Solar Label Kits Australia: PV & Battery | Solarlabel",
                    "Compare 56-piece grid and 33-piece battery label kits for Australian installers. Request a PDF proof or a custom kit quote from 100 sets.", "/", extra) + body, "1.0")

def page_kits_index():
    c, cl = crumbs([("Home", "/"), ("Label kits", None)])
    body = f'''{header('/kits/')}{catalogue()}
<section class="alt"><div class="wrap"><h2>Ordering for different sites?</h2><p>Include your state or territory and mark any differences in the installer’s label schedule. For a PV job, specify the PV sign and any ceiling-space sign material. For a battery job, tell us the model and chemistry.</p><a class="btn trade-btn" href="/quote.html?kit=custom">Request a tailored set</a></div></section>{footer()}'''
    write("/kits/", head("Solar PV, Battery & Off-grid Label Kits | Solarlabel", "Compare Solarlabel grid-connected PV, battery/BESS and off-grid warning label kits for Australian installs, or build a custom kit with your brand.", "/kits/", cl) + body, "0.9")

KIT_GUIDES = {
    "grid-pv-label-kit": ["solar-site-information-sign", "pv-reflective-sign-ac-dp-sw", "commercial-three-phase-solar-bess-label-kits-australia",
                          "solar-battery-labelling-differences-by-australian-state", "ceiling-space-dc-cable-sign-sign13",
                          "pv-string-disconnection-point-labels", "main-switch-labels-solar-battery",
                          "solar-label-material-reflective-vinyl-engraved"],
    "battery-bess-label-kit": ["cer-battery-labelling-photo-requirements-2026", "australia-cheaper-home-batteries-program-2027-label-stock",
                               "sigenergy-sigenstor-battery-label-kit-australia", "tesla-powerwall-3-label-kit-checklist-australia",
                               "sungrow-goodwe-hybrid-solar-battery-label-kits", "es-sign-un-number-lithium-battery"],
    "off-grid-label-kit": ["es-sign-un-number-lithium-battery", "battery-danger-sign-size",
                           "solar-battery-labelling-differences-by-australian-state",
                           "main-switch-labels-solar-battery", "shutdown-procedure-label-terminology"],
}

def page_kit(k):
    c, cl = crumbs([("Home", "/"), ("Label kits", "/kits/"), (k["name"], None)])
    pts = "".join(f"<li>{E(p)}</li>" for p in k["points"])
    prod = ld({"@context": "https://schema.org", "@type": "Product", "name": k["name"], "description": k["desc"], "brand": {"@type": "Brand", "name": "Solarlabel"},
               "image": SITE["url"] + k["img"], "manufacturer": {"@type": "Organization", "name": "Solarlabel"}, "category": "Safety signs and labels"})
    kit = k['slug']
    briefing = {
        'grid-pv-label-kit': 'Tell us which PV sign your design calls for and how many string disconnection points you have. Check the cable tag count against your layout before approving the proof.',
        'battery-bess-label-kit': 'Tell us the battery make, model and chemistry. Check the ES sign against the battery safety data sheet and compare the switch names with your shutdown procedure. <a href="/quote.html?kit=mixed">Adding solar panels too? Request a combined quote.</a>',
        'off-grid-label-kit': 'Send your approved shutdown procedure and the isolator names. Check that each numbered label matches the corresponding device before you sign off the artwork.'
    }[kit]
    body = f'''{header('/kits/', kit)}{product_intro(k, c, WA)}
{tier_bar()}
<section id="contents"><div class="wrap split"><div><h2>What’s in the kit</h2><ul class="checks">{pts}</ul></div>
<div><h2>Check your layout</h2><p>{briefing}</p><p class="note">{k['example']}</p><a class="text-link" href="{quote_url(kit)}">Request a PDF proof →</a></div></div></section>
<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">Label designs</span><h2>Key labels and where they go</h2><p class="lead">Artwork shown from our production files. Final wording is confirmed in your proof.</p></div>{lab_cards(k['labels'])}
<p style="margin-top:22px"><a href="/installation-guide.html">See the full installation location guide →</a></p></div></section>
{rel_guides(KIT_GUIDES.get(kit, []), "Related guides for this kit")}
{cta(kit=kit)}{footer(kit)}'''
    write(f"/kits/{k['slug']}.html", head(k["title"], k["desc"], f"/kits/{k['slug']}.html", cl + prod, k["img"] if k["img"].endswith(".jpg") else "/assets/img/og-cover.jpg") + body, "0.9")

def page_custom():
    c, cl = crumbs([("Home", "/"), ("Custom & OEM kits", None)])
    pairs = [("Can you copy our existing kit?", "Yes. Send photos or the PDF. We match it, flag wording or size problems against the AS/NZS requirements, and send a proof."),
             ("Can the kit carry our brand?", "Yes. Logo, product code, barcode, bag label and an installer contact card can all be added."),
             ("What is the minimum order?", "Sample and trial packs (<100 kits) are available first so you can test materials and wording in ~2 days. Custom private-label production starts from 100 kits, with volume breaks at 100, 300, 500 and 1,000+ kits.")]
    body = f'''{header('/custom-label-kits.html', 'custom')}{oem_intro(c, WA)}
{tier_bar(oem=True)}
<section class="alt"><div class="wrap"><h2>What to send for an OEM quote</h2><p class="lead">Email a photo of a laid-out kit or a label schedule. If you sell several models, mark which labels stay the same and which change with the inverter or battery.</p>
<ul class="checks"><li><b>Per model:</b> equipment model, approved switch names and shutdown wording.</li><li><b>Per pack:</b> label sizes, quantities, materials and any labels already supplied with the equipment.</li><li><b>Per order:</b> number of kits for each version, product codes, barcode artwork and bag branding.</li></ul>
<p>Have a file ready? <a href="mailto:{SITE['email']}">Email your kit photos or PDF</a> with the quantity for each version.</p></div></section>
<section><div class="wrap"><div class="grid g3">
<div class="card"><div class="ico">📋</div><h3>Match your current kit</h3><p>Send photos or artwork. We rebuild each label, keep your counts and fix spelling, size or wording issues we find.</p></div>
<div class="card"><div class="ico">🏷️</div><h3>Your brand on every bag</h3><p>Logo, product code, barcode and bag label. Optional installer contact card with phone and licence fields.</p></div>
<div class="card"><div class="ico">🔋</div><h3>Brand-specific wording</h3><p>Shutdown procedures and isolator names that match the inverter and battery you sell.</p></div>
<div class="card"><div class="ico">📐</div><h3>Any size and count</h3><p>From 10 mm cable markers to 300 mm ceiling-space signs. Kits from a few pieces to 50+ pieces.</p></div>
<div class="card"><div class="ico">☀️</div><h3>Right material per location</h3><p>UV-laminated vinyl, reflective film, engraved phenolic plaques, cable tags with eyelets.</p></div>
<div class="card"><div class="ico">🔁</div><h3>Same spec on reorder</h3><p>Approved artwork and packing are kept on file. Reorders are identical unless you change them.</p></div>
</div></div></section>
{real_gallery('oem')}
<section class="alt"><div class="wrap split"><div><span class="eyebrow">What we check in your artwork</span><h2>We point out problems before printing</h2>
<ul class="checks"><li>Wrong UN number on the ES sign (lithium-ion = UN 3480)</li><li>DANGER signs smaller than 175 × 175 mm</li><li>Disconnection point text below 10 mm letter height</li><li>Switch names that do not match the shutdown procedure, or names not used by AS/NZS 4777.1</li><li>Spelling: ISOLATER, DE_ENERGIZE, CIRCUCITS, OGG GRID…</li><li>Missing labels for the system type (e.g. multiple mode inverter wording)</li></ul></div>
<img class="ph" src="/assets/img/photo-packaged-kits.webp" alt="Packed custom solar label kits" loading="lazy"></div></section>
<section><div class="wrap"><div class="head"><h2>Custom kit FAQ</h2></div>{faq_html(pairs)}</div></section>{cta(kit='custom')}{footer('custom')}'''
    write("/custom-label-kits.html", head("Custom Solar Label Kits: OEM & Private Label | Solarlabel", "Order custom PV and battery warning labels from 100 kits. Choose label counts, logos and barcodes. Send a kit photo for a quote and PDF proof.", "/custom-label-kits.html", cl + faq_ld(pairs)) + body, "0.9")

REQ = [
    ("PV reflective sign", "Green reflective circle, Ø ≥100 mm, “PV” plus AC / DP / SW", "On or immediately adjacent to the main metering panel and main switchboard", "AS/NZS 5033:2021 cl 5.4"),
    ("ES reflective sign", "Green reflective circle, Ø ≥100 mm, “ES” plus the UN number of the primary chemistry (lithium-ion: UN 3480)", "Main metering panel and main switchboard", "AS/NZS 5139:2019 cl 7.3"),
    ("EV reflective sign", "Green reflective circle, Ø ≥100 mm, “EV”", "Meter box and main switchboard, where EV equipment can export", "AS/NZS 4777.1:2024 cl 6.11.2"),
    ("DANGER signs", "Minimum 175 × 175 mm", "Battery location", "SAA Labelling Support v1.2"),
    ("Loads must be isolated", "“WARNING: LOADS MUST BE ISOLATED AND CIRCUIT MUST BE TESTED FOR THE ABSENCE OF CURRENT BEFORE UNPLUGGING”", "On both + and − cables, within 100 mm of the disconnection point", "AS/NZS 5033:2021 cl 5.5.2.2"),
    ("PV string disconnection point", "“WARNING: PV STRING DISCONNECTION POINT”, letters ≥10 mm", "On the module or structure, within 300 mm of the disconnection point", "AS/NZS 5033:2021 cl 5.5.2.2"),
    ("Ceiling / floor space D.C. sign", "“WARNING: HAZARDOUS d.c. VOLTAGE … ceiling space …” full text", "Adjacent to the access point", "AS/NZS 5033:2021 cl 5.3.1.2 · SIGN13"),
    ("Battery cable marking", "Coloured labels marked “BATTERY”", "Along the cable at intervals not exceeding 2 m", "AS/NZS 5139:2019 cl 7.14"),
    ("Multiple supplies", "“WARNING / MULTIPLE SUPPLIES / ISOLATE ALL SUPPLIES BEFORE WORKING ON THIS SWITCHBOARD”", "Prominent position on the switchboard", "AS/NZS 4777.1:2024"),
    ("Shutdown procedure", "Clear steps; device labels use the same terminology", "Adjacent to and visible from the equipment", "AS/NZS 5033:2021 cl 5.7"),
]

def page_saa():
    c, cl = crumbs([("Home", "/"), ("Labelling requirements", None)])
    rows = "".join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(cc)}</td><td>{E(d)}</td></tr>" for a, b, cc, d in REQ)
    pairs = [FAQ[1], FAQ[2], ("What lettering size should labels use?", "SAA guidance notes that sign lettering should be sized with uppercase letters 5 mm high and lowercase 4 mm high per metre of viewing distance, unless otherwise specified."),
             ("Do outdoor labels need to be engraved?", "AS/NZS 4777.1 requires labels installed outdoors to be physically engraved, embossed or etched with durable markings and UV resistant. All labels must be durable, indelible and legible.")]
    body = f'''{header('/saa-labelling-requirements.html')}<section class="page-hero"><div class="wrap">{c}<span class="eyebrow">Compliance guide · Updated {TODAY}</span>
<h1>Solar &amp; battery labelling requirements (AS/NZS): a quick summary</h1><p class="lead">The sizes, wording and locations installers ask about most under AS/NZS 5033, AS/NZS 5139, AS/NZS 4777.1 and AS/NZS 3000, as summarised in SAA Labelling Support – Grid-connected Systems v1.2 (1 September 2026) and SIGN13 v1.1.</p></div></section>
<section><div class="wrap"><div class="tldr"><b>Key points</b>Reflective PV / ES / EV signs are Ø ≥100 mm. DANGER signs are ≥175 × 175 mm. The ES sign carries the UN number of the battery chemistry (lithium-ion: UN 3480). PV string disconnection point text is ≥10 mm high. Device labels must match the shutdown procedure wording.</div>
<div class="tblwrap"><table class="tbl"><tr><th>Label</th><th>Requirement</th><th>Location</th><th>Reference</th></tr>{rows}</table></div>
<p class="note" style="margin-top:18px">This is a summary for planning label kits. Always read the current official documents and the standards. Solarlabel is not affiliated with SAA.</p></div></section>
<section class="alt"><div class="wrap"><div class="head"><h2>General rules for every label</h2></div><div class="grid g3">
<div class="card"><h3>Durable &amp; indelible</h3><p>Designed to last at least the service life of the system and not fade or be removable.</p></div>
<div class="card"><h3>UV resistant outdoors</h3><p>Outdoor labels exposed to sunlight must be UV resistant; for AS/NZS 4777.1 labels, engraved, embossed or etched.</p></div>
<div class="card"><h3>Legible size</h3><p>As a guide, 5 mm uppercase and 4 mm lowercase letter height per metre of viewing distance.</p></div>
</div></div></section>
<section><div class="wrap"><div class="head"><h2>Official documents</h2><p class="lead">Download copies here or open the latest version on the SAA website.</p></div>{docs_html()}</div></section>
<section class="alt"><div class="wrap"><div class="head"><h2>FAQ</h2></div>{faq_html(pairs)}</div></section>{cta()}{footer()}'''
    art = ld({"@context": "https://schema.org", "@type": "Article", "headline": "Solar & battery labelling requirements (AS/NZS): a quick summary", "dateModified": TODAY, "author": {"@type": "Organization", "name": "Solarlabel"}, "publisher": {"@type": "Organization", "name": "Solarlabel"}})
    write("/saa-labelling-requirements.html", head("AS/NZS Solar & Battery Labelling Requirements | Solarlabel",
          "SAA Labelling Support v1.2 summary: PV/ES/EV signs at Ø100 mm, DANGER signs at 175 mm, ES UN 3480 for lithium, 10 mm letters and SIGN13.",
          "/saa-labelling-requirements.html", cl + faq_ld(pairs) + art) + body, "0.9")

DOCS = [
    ("SAA-Labelling-Support-Grid-connected-Systems-v1.2.pdf", "SAA Labelling Support – Grid-connected Systems v1.2", "SAA · 1 Sep 2026. Label requirements and examples for PV, battery and PV + battery systems.", "https://saaustralia.com.au/wp-content/uploads/2026/09/SAA-Labelling-Support-Grid-connected-Systems-v1.2.pdf"),
    ("SIGN13-v1.1.pdf", "SIGN13 information sheet v1.1 – ceiling-space D.C. sign", "SAA · 1 Sep 2026. Key requirements for the ceiling / floor space warning sign.", "https://saaustralia.com.au/wp-content/uploads/2026/09/SIGN13-v1.1.pdf"),
    ("SAA-Labelling-Checklist-Grid-connected-Systems.pdf", "SAA Labelling Checklist – Grid-connected Systems", "SAA checklist to use alongside the labelling support document.", "https://saaustralia.com.au/wp-content/uploads/2026/02/SAA-Labelling-Checklist-Grid-connected-Systems.pdf"),
    ("10-common-PV-labelling-non-compliances-v1.1.pdf", "10 common PV labelling non-compliances v1.1", "SAA · the PV labelling issues most often found in inspections.", "https://saaustralia.com.au/wp-content/uploads/2026/09/10-common-PV-labelling-non-compliances-v1.1.pdf"),
    ("10-most-common-battery-labelling-non-compliances.pdf", "10 most common battery labelling non-compliances", "SAA · battery labelling issues most often found in inspections.", "https://saaustralia.com.au/wp-content/uploads/2026/02/10-most-common-battery-labelling-non-compliances.pdf"),
    ]

FEATURED = [
    ("Solarlabel-Label-Location-Guide-EN.pdf", "guide", 12, "Australian PV &amp; Battery Label Location Guide", "Solarlabel · English · 12 pages",
     "Where each label in our grid and battery kits goes, area by area: meter box, main switchboard, inverter and isolators, D.C. cable route and ceiling access, PV string disconnection point, battery and battery room entrance.", None),
    ("SAA-Labelling-Support-Grid-connected-Systems-v1.2.pdf", "saa", 20, "SAA Labelling Support – Grid-connected Systems v1.2", "Solar Accreditation Australia · 1 Sep 2026 · 20 pages",
     "Covers the labelling requirements of AS/NZS 3000, AS/NZS 4777.1, AS/NZS 5033 and AS/NZS 5139: sizing, materials, colours, durability and specific labels for the meter panel, switchboards, inverter, PV array, wiring and battery system.",
     "https://saaustralia.com.au/wp-content/uploads/2026/09/SAA-Labelling-Support-Grid-connected-Systems-v1.2.pdf"),
]

def guide_cards():
    return '<div class="grid g2">' + "".join(f'''<div class="card guide"><a class="gcov" href="/assets/docs/{f}" target="_blank" rel="noopener"><img src="/assets/docs/preview/{k}-01.webp" alt="{t} cover" loading="lazy"></a>
<div><span class="eyebrow">{m}</span><h3>{t}</h3><p>{d}</p><p class="gbtn"><a class="btn btn-d" href="/assets/docs/{f}" target="_blank" rel="noopener">Read online</a> <a class="btn btn-l" href="/assets/docs/{f}" download>Download PDF</a></p></div></div>''' for f, k, n, t, m, d, u in FEATURED) + '</div>'

def page_guides():
    c, cl = crumbs([("Home", "/"), ("Technical guides", None)])
    secs = ""
    for f, k, n, t, m, d, u in FEATURED:
        th = "".join(f'<a href="/assets/docs/{f}#page={i}" target="_blank" rel="noopener"><img src="/assets/docs/preview/{k}-{i:02d}.webp" alt="{t} page {i}" loading="lazy"><span>p.{i}</span></a>' for i in range(1, n + 1))
        src = f' <a class="btn btn-l" href="{u}" rel="noopener">Latest on SAA website</a>' if u else ""
        secs += f'''<section class="{'alt' if k=='saa' else ''}"><div class="wrap"><div class="head"><span class="eyebrow">{m}</span><h2>{t}</h2><p class="lead">{d}</p>
<p><a class="btn btn-d" href="/assets/docs/{f}" target="_blank" rel="noopener">Read online</a> <a class="btn btn-l" href="/assets/docs/{f}" download>Download PDF</a>{src}</p></div><div class="pages">{th}</div></div></section>'''
    body = f'''{header('/technical-guides.html')}<section class="page-hero"><div class="wrap">{c}<span class="eyebrow">Technical guides · Free PDF</span><h1>Solar &amp; battery labelling technical guides</h1>
<p class="lead">Reference documents for installers, wholesalers and distributors: where each label goes, and what the AS/NZS 5033, 5139, 4777.1 and 3000 labelling clauses ask for. Click any page to open it.</p></div></section>
{secs}<section><div class="wrap"><div class="head"><h2>More reference documents</h2></div>{docs_html()}
<p class="note" style="margin-top:18px">The SAA documents are published by Solar Accreditation Australia and shared here for reference; check the SAA website for the latest version. Solarlabel is an independent manufacturer and is not affiliated with SAA.</p></div></section>{cta()}{footer()}'''
    write("/technical-guides.html", head("Solar & Battery Label Guides (Free PDF) | Solarlabel",
          "Free PDF guides: the Australian PV and battery label location guide, plus SAA Labelling Support v1.2 covering AS/NZS 5033, 5139 and 4777.1.", "/technical-guides.html", cl) + body, "0.9")

def docs_html():
    return '<div class="grid g2">' + "".join(f'''<div class="doc"><span class="pdf">PDF</span><div><h3>{E(t)}</h3><p>{E(d)}</p>
<a href="/assets/docs/{f}" download>Download</a>{f'<a href="{u}" rel="noopener">Latest on SAA website</a>' if u else ''}</div></div>''' for f, t, d, u in DOCS) + '</div>'

def page_downloads():
    c, cl = crumbs([("Home", "/"), ("Downloads", None)])
    body = f'''{header('')}<section class="page-hero"><div class="wrap">{c}<span class="eyebrow">Downloads</span><h1>Labelling documents &amp; certificates</h1>
<p class="lead">Technical guides, SAA reference documents, and our product and factory documents.</p></div></section>
<section><div class="wrap"><div class="head"><h2>Technical guides</h2></div>{guide_cards()}<div class="head" style="margin-top:36px"><h2>SAA reference documents</h2></div>{docs_html()}</div></section>
<section class="alt"><div class="wrap"><div class="head"><h2>Material test reports &amp; certificates</h2><p class="lead">Available on request with your quote: UV-resistance / material test reports and adhesive data sheets for the materials in your kit.</p></div>
<a class="btn btn-d" href="mailto:{SITE['email']}?subject=Request%20material%20test%20reports">Request documents by email</a></div></section>{cta()}{footer()}'''
    write("/downloads.html", head("Solar Labelling Downloads: SAA Docs & Guides | Solarlabel", "Download SAA Labelling Support v1.2, SIGN13 v1.1, labelling checklists, non-compliance guides and the Solarlabel label location guide.", "/downloads.html", cl) + body, "0.7")

AREAS = [
    ("1. Meter box / main switchboard – outside", ["g56-pv-dp.webp", "b7-es-sign.webp", "g56-generating-system.webp"], "PV and ES reflective signs (Ø ≥100 mm) on or immediately adjacent to the main metering panel and main switchboard, readily visible to emergency workers. Add the PV site information book here or at the switchboard."),
    ("2. Main switchboard – inside", ["g56-multiple-supplies.webp", "b7-multiple-mode-ies.webp", "g56-main-switch-labels.webp"], "Multiple supplies warning in a prominent position. Main switch labels for grid, inverter and, with batteries, alternative supply. Multiple mode IES warning where backup circuits exist."),
    ("3. Inverter, isolators &amp; shutdown", ["g56-shutdown-energise-inverter.webp", "g56-inverter-isolation.webp", "b7-shutdown-procedure.webp"], "Shutdown procedure adjacent to and visible from the equipment. Isolator labels must use the same names as the procedure."),
    ("4. Battery location", ["b7-danger-battery-explosion.webp", "b7-danger-toxic-fumes.webp", "b7-restricted-access.webp", "b7-battery-system-rating.webp"], "DANGER signs at least 175 × 175 mm, plus restricted access / PPE signs as required by the battery installation. Battery rating label filled in on site. BATTERY cable markers every ≤2 m on unenclosed battery cabling."),
    ("5. Ceiling space &amp; D.C. cables", ["g56-ceiling-space-dc.webp", "g56-solar-dc-cable.webp"], "Ceiling / floor space hazardous D.C. voltage sign adjacent to the access point (SIGN13). Solar D.C. cable markers along the route."),
    ("6. PV array – disconnection point", ["g56-pv-string-dp.webp", "g56-loads-isolated.webp"], "PV string disconnection point sign within 300 mm of the DP, letters ≥10 mm. Loads-must-be-isolated tag on both + and − cables within 100 mm of the DP."),
]

def page_install():
    c, cl = crumbs([("Home", "/"), ("Installation guide", None)])
    blocks = "".join(f'''<div class="card location-card" style="display:grid;grid-template-columns:1fr 1.3fr;gap:26px;align-items:center;margin-bottom:22px"><div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center">
{''.join(f'<img src="/assets/labels/{i}" alt="" loading="lazy" style="max-height:150px;width:auto;filter:drop-shadow(0 4px 8px rgba(0,0,0,.12))">' for i in imgs)}</div>
<div><h3>{t}</h3><p>{d}</p></div></div>''' for t, imgs, d in AREAS)
    howto = ld({"@context": "https://schema.org", "@type": "HowTo", "name": "Where to install solar and battery warning labels in Australia",
                "step": [{"@type": "HowToStep", "name": re.sub('&amp;', '&', t), "text": d} for t, _, d in AREAS]})
    body = f'''{header('/installation-guide.html')}<section class="page-hero"><div class="wrap">{c}<span class="eyebrow">Installation guide</span><h1>Where each solar &amp; battery label goes</h1>
<p class="lead">Match the labels on your list to the meter box, switchboard, inverter and battery area. Download the 12-page illustrated guide or compare the kits below.</p>
<div class="hero-cta"><a class="btn btn-y" href="/assets/docs/Solarlabel-Label-Location-Guide-EN.pdf" download>Download PDF guide</a><a class="btn btn-o" href="/kits/">Compare kits</a></div></div></section>
<section class="alt"><div class="wrap"><h2>Match the guide to your job</h2><p>For a grid-connected system, start with the <a href="/kits/grid-pv-label-kit.html">56-piece solar PV kit</a>. Adding storage? Compare the <a href="/kits/battery-bess-label-kit.html">33-piece battery kit</a> with the labels supplied with your equipment.</p><p>For a stand-alone system, use the <a href="/kits/off-grid-label-kit.html">off-grid kit</a> and check the numbered isolators against your shutdown procedure. For a new hybrid system, see the <a href="/learn/solar-battery-label-checklist-australia.html">PV and battery checklist</a>.</p></div></section>
<section><div class="wrap">{blocks}<p class="note">Requirements depend on the system. Check the AS/NZS standards and current guidance for your installation.</p></div></section>{cta()}{footer()}'''
    write("/installation-guide.html", head("Where to Install Solar & Battery Labels (AU) | Solarlabel", "Area-by-area guide to solar and battery label locations: meter box, switchboard, inverter, battery, ceiling space and PV disconnection point. Free PDF.", "/installation-guide.html", cl + howto) + body, "0.8")

def page_faq():
    c, cl = crumbs([("Home", "/"), ("FAQ", None)])
    body = f'''{header('/faq.html')}<section class="page-hero"><div class="wrap">{c}<span class="eyebrow">FAQ</span><h1>Frequently asked questions</h1></div></section>
<section><div class="wrap" style="max-width:860px">{faq_html(FAQ)}</div></section>{cta()}{footer()}'''
    write("/faq.html", head("Solar Label Kit FAQ: AS/NZS, UN 3480, MOQ | Solarlabel", "Answers about Solarlabel kits: AS/NZS labelling, ES UN 3480 for lithium, DANGER sign size, materials, MOQ, lead time and custom branding.", "/faq.html", cl + faq_ld(FAQ)) + body, "0.7")

def page_about():
    c, cl = crumbs([("Home", "/"), ("Factory & quality", None)])
    stats = "".join(f'<div class="stat"><b style="color:var(--ink)">{a}</b><span style="color:var(--mute)">{b}</span></div>' for a, b in FACTORY)
    body = f'''{header('')}<section class="page-hero"><div class="wrap">{c}<span class="eyebrow">Factory &amp; quality</span><h1>An independent label factory focused on solar</h1>
<p class="lead">Solarlabel is the solar label line of a printing factory in Dongguan, China. We make PV, battery and off-grid label kits for Australian installers, wholesalers and distributors.</p></div></section>
<section><div class="wrap"><div class="stats">{stats}</div></div></section>
{real_gallery('factory')}
<section class="alt"><div class="wrap split"><div><h2>Quality checks on every kit</h2><ul class="checks"><li>Wording checked against the AS/NZS labelling requirements at proof stage</li><li>Size and letter-height check on every label</li><li>Colour checked against approved sample</li><li>Piece count checked per kit before packing</li><li>Approved artwork and spec kept on file for reorders</li></ul></div>
<img class="ph" src="/assets/img/photo-warning-plaque-layout.webp" alt="Solar warning plaques in production" loading="lazy"></div></section>
<section><div class="wrap split"><img class="ph" src="/assets/img/jerry.jpg" alt="Jerry, Solarlabel sales" style="max-width:360px" loading="lazy"><div><h2>Talk to Jerry</h2><p class="lead">Send your label list or current kit. You get a proof of every label and a tiered factory price.</p>
<p><a class="btn btn-d" href="mailto:{SITE['email']}">{SITE['email']}</a> <a class="btn btn-l" href="{WA}" rel="noopener">WhatsApp</a></p></div></div></section>
<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">How a kit is made</span><h2>From your label list to a packed kit</h2><p class="lead">Every kit follows the same five steps, whether it is a standard build or your own artwork.</p></div>
<div class="grid g3">
<div class="card"><div class="ico">1</div><h3>Label list and system type</h3><p>You send your current kit, photos or a written list. We confirm which labels the system actually needs: PV only, PV plus battery, or off-grid.</p></div>
<div class="card"><div class="ico">2</div><h3>Wording and size check</h3><p>Each label is checked against the wording, letter height and sign size in the AS/NZS labelling requirements before anything is printed.</p></div>
<div class="card"><div class="ico">3</div><h3>Proof you approve</h3><p>You receive a PDF proof showing every label at its real proportions. Nothing goes to print until you approve it.</p></div>
<div class="card"><div class="ico">4</div><h3>Print, laminate, cut</h3><p>UV-laminated vinyl, reflective film for PV/ES/EV signs, and engraved phenolic plaques where a sticker will not last.</p></div>
<div class="card"><div class="ico">5</div><h3>Count, pack, dispatch</h3><p>Piece count is verified per kit before packing. Approved artwork and packing are kept on file so reorders match.</p></div>
<div class="card"><div class="ico">✉️</div><h3>Ask a labelling question</h3><p>Not sure which labels a system needs? Send the inverter and battery model and we will tell you what we would include.</p></div>
</div></div></section>
{rel_guides(["how-to-order-custom-solar-label-kit", "solar-battery-label-checklist-australia", "main-switch-labels-solar-battery"], "Start with these guides")}
{footer()}'''
    write("/about.html", head("About Solarlabel: Solar Label Kit Factory in Dongguan", "Solarlabel prints, cuts, engraves and packs solar PV and battery label kits in its own factory. Proof before print, repeat orders to the same spec.", "/about.html", cl) + body, "0.6")

QUOTE_JS = """
(function(){
  var f=document.getElementById('qf');if(!f)return;
  var st=document.getElementById('qst'), ep="__EP__";
  var qs=new URLSearchParams(location.search), p=qs.get('kit'), qp=qs.get('qty');
  var s=document.getElementById('k'), qi=document.getElementById('q'), sub=f.querySelector('button[type=submit]');
  if(p && Array.from(s.options).some(function(o){return o.value===p;}))s.value=p;
  var hints={
    'grid-pv-label-kit':'PV sign type, string disconnection points and any extra cable tags',
    'battery-bess-label-kit':'Battery make, model and chemistry, plus any backup circuits',
    'mixed':'Inverter and battery models, switch names and labels already supplied',
    'off-grid-label-kit':'Isolator names and numbering from your shutdown procedure',
    'custom':'Changes to your current label list, logo, barcode and packing',
    'unsure':'What are you installing? Tell us what you know so far.'
  };
  var state=f.elements.namedItem('state'),country=document.getElementById('ct');
  if(qs.get('state') && Array.from(state.options).some(o=>o.value===qs.get('state'))){state.value=qs.get('state');document.getElementById('site-options').open=true;}
  if(s.value==='custom' && ['Match an existing kit','Add our logo and barcode','Build a new label list'].includes(qs.get('brief')))document.getElementById('m').value=qs.get('brief');
  function updateHint(){
    document.getElementById('m').placeholder=hints[s.value]||hints.unsure;
    state.parentElement.hidden=country.value!=='Australia';
    document.getElementById('pv-options').hidden=s.value==='battery-bess-label-kit';
    document.getElementById('selection').textContent=[s.value==='unsure'?'Help me choose a kit':kitName(),state.parentElement.hidden?'':state.value,qi.value.trim()].filter(Boolean).join(' · ');
  }
  country.onchange=state.onchange=updateHint;
  s.addEventListener('change',updateHint);updateHint();
  var chips=Array.from(f.querySelectorAll('.qchip'));
  function defaultBtnText(){
    return (qi.value && qi.value.toLowerCase().indexOf('sample')!==-1)?'Request sample & PDF proof':'Get tiered quote & PDF proof';
  }
  function syncChips(){
    updateHint();
    chips.forEach(function(c){const selected=c.dataset.q===qi.value;c.classList.toggle('on',selected);c.setAttribute('aria-pressed',String(selected));});
    if(sub && !sub.disabled)sub.textContent=defaultBtnText();
  }
  chips.forEach(function(c){
    function pick(){qi.value=c.getAttribute('data-q');syncChips();}
    c.addEventListener('click',pick);
    c.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();pick();}});
  });
  qi.addEventListener('input',syncChips);
  if(qp==='sample'){qi.value='Sample / Trial (<100 kits)';syncChips();}
  function v(id){return document.getElementById(id).value;}
  function kitName(){return document.getElementById('k').selectedOptions[0].text;}
  var KEY="__KEY__";
  function payload(){
    var d={_subject:'Quote request - '+(v('co')||v('n')), _template:'table', _captcha:'false',
      Name:v('n'), Company:v('co'), Email:v('em'), Country:v('ct'),
      Kit:kitName(), Quantity:v('q')||'Not specified (send tiered breaks)', Notes:v('m'), Source:slSrc(), Page:location.href};
    const details=[];
    for(const [name,label] of Object.entries({state:'State',phase:'Phase',isolators:'Rooftop isolators',ceiling:'Ceiling-space sign'})){
      const field=f.elements.namedItem(name);
      if(field.value&&!field.closest('[hidden]'))details.push(label+': '+field.value);
    }
    d.Notes=[details.join('; '),d.Notes].filter(Boolean).join('\\n');
    if(KEY)d.access_key=KEY;
    return d;
  }
  function mailBody(d){
    return 'Name: '+d.Name+'\\nCompany: '+d.Company+'\\nEmail: '+d.Email+'\\nCountry: '+d.Country+
           '\\nKit: '+d.Kit+'\\nQuantity: '+d.Quantity+'\\n\\n'+d.Notes+'\\n\\n--\\nSource: '+d.Source;
  }
  function mailLink(d){
    return 'mailto:__MAIL__?subject='+encodeURIComponent(d._subject)+'&body='+encodeURIComponent(mailBody(d));
  }
  function say(msg,cls){if(!st)return;st.className='qmsg '+(cls||'');st.innerHTML=msg;st.hidden=false;}
  function reenable(t){var b=f.querySelector('button[type=submit]');b.disabled=false;b.textContent=t||defaultBtnText();}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var d=payload();
    if(!ep){ window.location.href=mailLink(d); slLead('email'); return; }
    var button=f.querySelector('button[type=submit]');
    if(button.disabled)return;
    button.disabled=true;button.textContent='Sending...';
    if(st){st.hidden=true;}
    fetch(ep,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)})
      .then(function(r){if(!r.ok)throw new Error('not accepted');return r.json();})
      .then(function(j){
        if(!j || !(j.success===true||j.success==='true'))throw new Error('not accepted');
        try{slLead('quote_form');}catch(err){}
        document.getElementById('qfields').hidden=true;
        document.getElementById('qdone').hidden=false;
        if(st){st.hidden=true;}
        try{document.getElementById('qdone').scrollIntoView({block:'center'});}catch(err){}
      })
      .catch(function(){
        reenable();
        say('We could not send the form just now. Please <a href="'+mailLink(d)+'">email the same details</a>'+
            ' or <a href="__WA__" rel="noopener">message us on WhatsApp</a> - both reach the same inbox.','warn');
      });
  });
})();
"""

def page_quote():
    kits = "".join(f'<option value="{k["slug"]}">{k["name"]}</option>' for k in KITS)
    ep = SITE.get("form_endpoint", "")
    js = (QUOTE_JS.replace("__EP__", ep).replace("__KEY__", SITE.get("form_key", ""))
                .replace("__MAIL__", SITE["email"]).replace("__WA__", WA))
    tiers = [
        ("Sample / Trial (<100 kits)", "Sample / Trial (<100)"),
        ("100 kits", "100 kits"),
        ("300 kits", "300 kits"),
        ("500 kits", "500 kits"),
        ("1,000+ kits", "1,000+ kits"),
    ]
    chips = "".join(f'<span class="qchip" role="button" tabindex="0" data-q="{E(val)}">{E(lbl)}</span>' for val, lbl in tiers)
    body = f'''{header('')}<section class="hero quote-hero" style="padding:0"><div class="wrap" style="align-items:start">
<div><span class="kicker">Trade enquiries</span><h1>Request a quote or sample</h1>
<p id="selection" aria-live="polite">Choose a kit below or ask us to help.</p>
<p class="quote-info">Custom printing starts at 100 kits. For a smaller trial, ask us to confirm sample and freight costs. We’ll send a free PDF proof before printing.</p>
<div class="actions"><a class="text-link" href="{WA}">WhatsApp a photo</a><a class="text-link" href="mailto:{SITE['email']}">Email a label list</a></div></div>
<form class="form" id="qf" data-component="quote-form">
<div id="qfields">
<h2 style="margin:0;font-size:20px">Your details</h2>
<small>Only your name and email are required.</small>
<div class="row"><div><label for="n">Name *</label><input id="n" name="Name" required autocomplete="name"></div><div><label for="em">Email *</label><input id="em" name="Email" type="email" required autocomplete="email"></div></div>
<div class="row"><div><label for="co">Company</label><input id="co" name="Company" autocomplete="organization"></div><div><label for="ct">Country</label><select id="ct" name="Country"><option>Australia</option><option>New Zealand</option><option>Other</option></select></div></div>
<div class="row"><div><label for="k">Kit</label><select id="k" name="Kit"><option value="unsure">Not sure yet</option>{kits}<option value="custom">Custom / OEM kit</option><option value="mixed">PV + battery combined</option></select></div><div><label for="q">Quantity or stage</label><input id="q" name="Quantity" placeholder="Tap a tier below or type qty"></div></div>
<div class="qty-chips" role="group" aria-label="Quick quantity tiers">{chips}</div>
<details id="site-options"><summary>Site details (optional)</summary><div>
<div class="row">{state_field()}<label>System phase<select name="phase"><option value="">Not sure</option><option>Single phase</option><option>Three phase</option></select></label></div>
<div class="row" id="pv-options"><label>Rooftop isolators<select name="isolators"><option value="">Not sure</option><option>Fitted</option><option>Not fitted</option></select></label><label>Ceiling-space sign<select name="ceiling"><option value="">Not specified</option><option>Engraved plaque</option><option>Other (see notes)</option></select></label></div>
<small>We use these details to prepare your proof. Confirm the final label list with your installer.</small></div></details>
<label for="m">Notes (optional)</label><textarea id="m" name="Notes" placeholder="Inverter / battery brand, label list, branding…"></textarea>
<button class="btn btn-y" type="submit">Get tiered quote &amp; PDF proof</button>
<small>Free PDF proof included. Need to attach photos or a PDF? Email <a href="mailto:{SITE['email']}">{SITE['email']}</a> or use WhatsApp.</small>
</div>
<div id="qdone" hidden>
<h3 style="margin:0">Request sent</h3>
<p style="margin-top:12px">Thank you. We’ll reply within one business day to confirm your requirements and the next steps for pricing or samples.</p>
<p>Want to add photos or your current kit PDF? Send them on <a href="{WA}" rel="noopener">WhatsApp {SITE['whatsapp_display']}</a> or <a href="mailto:{SITE['email']}">{SITE['email']}</a> and we will attach them to the same request.</p>
</div>
<div id="qst" class="qmsg" hidden></div>
</form></div></section>
<script>{js}</script>
<section class="alt"><div class="wrap"><div class="head"><span class="eyebrow">After you send</span><h2>What happens next</h2></div>
<div class="grid g3">
<div class="card"><div class="ico">1</div><h3>Reply within 1 business day</h3><p>We confirm the system type, the label count and the quantity band, and ask for anything missing.</p></div>
<div class="card"><div class="ico">2</div><h3>PDF proof of every label</h3><p>Each label is shown at its real proportions with the final wording, so you can check before printing.</p></div>
<div class="card"><div class="ico">3</div><h3>Tiered price and lead time</h3><p>Price per kit at your quantity, plus sample and bulk timing. No obligation until you approve the proof.</p></div>
</div></div></section>
<section><div class="wrap" style="max-width:860px"><div class="head"><h2>Before you request a quote</h2></div>
<p>If you are not sure which labels a system needs, the <a href="/installation-guide.html">label location guide</a> lists every location from the meter box to the ceiling space, and the <a href="/saa-labelling-requirements.html">AS/NZS summary</a> gives the size and wording rules behind each one. For a battery install, check the <a href="/learn/es-sign-un-number-lithium-battery.html">ES sign UN number</a> first: lithium-ion is UN 3480, not the lead-acid example shown in some guides.</p>
<p>Buying for a wholesaler or an installer group? <a href="/custom-label-kits.html">Custom and OEM kits</a> carry your logo, product code and barcode, from 100 kits, with the same template kept on file for reorders.</p></div></section>
{footer()}'''
    write("/quote.html", head("Get a Factory Quote for Solar Label Kits | Solarlabel", "Request a quote for solar PV, battery or off-grid warning label kits. Proof before print, AS/NZS labelling, from 100 kits, samples in about 2 days.", "/quote.html") + body, "0.8")

def page_learn(arts):
    c, cl = crumbs([("Home", "/"), ("Learn & Industry News", None)])
    cats = []
    for a in arts:
        cat = a.get('category', 'Guide')
        if cat not in cats:
            cats.append(cat)
    pills = '<button type="button" class="cat-pill on" data-cat="">All (' + str(len(arts)) + ')</button>' + "".join(
        f'<button type="button" class="cat-pill" data-cat="{E(cat)}">{E(cat)}</button>' for cat in cats
    )
    cards = '<div class="grid g3" id="learn-grid">' + "".join(
        f'''<a class="post" data-cat="{E(a.get('category','Guide'))}" href="/learn/{a['slug']}.html"><span class="cat">{E(a.get('category','Guide'))}</span>
<h3>{E(a['title'])}</h3><p>{E(a['description'])}</p></a>''' for a in arts
    ) + '</div>'
    filter_js = '''<script>(()=>{const bs=document.querySelectorAll('.cat-pill'),ps=document.querySelectorAll('#learn-grid .post');bs.forEach(b=>b.onclick=()=>{bs.forEach(x=>x.classList.toggle('on',x===b));const c=b.dataset.cat;ps.forEach(p=>{p.hidden=!!(c&&p.dataset.cat!==c);});});})()</script>'''
    body = f'''{header('/learn/')}<section class="page-hero"><div class="wrap">{c}<span class="eyebrow">Learn &amp; industry updates</span><h1>Solar &amp; battery labelling guides &amp; news</h1>
<p class="lead">Practical guides and Australian industry updates on AS/NZS 5033, 5139, 4777.1 and 3000 labelling, CER battery photo checks, rebate timelines and wholesale OEM ordering.</p></div></section>
<section><div class="wrap"><div class="cat-bar" role="group" aria-label="Filter articles by topic">{pills}</div>{cards}</div></section>{filter_js}{cta()}{footer()}'''
    write("/learn/", head("Solar & Battery Labelling Guides & Industry News | Solarlabel", "Australian solar and battery labelling guides and 2026–2027 industry updates: CER battery photo checks, Cheaper Home Batteries changes, state differences and OEM specs.", "/learn/", cl) + body, "0.8")
    for a in arts:
        h, pairs, heads = convert(a["body"])
        c2, cl2 = crumbs([("Home", "/"), ("Learn", "/learn/"), (a["title"], None)])
        upd = a.get("updated", a.get("date"))
        slug = a['slug']
        kit = {'PV labels': 'grid-pv-label-kit', 'Battery labels': 'battery-bess-label-kit',
               'Industry news': 'battery-bess-label-kit', 'Ordering': 'custom'}.get(a.get('category'), '')
        if slug == 'solar-battery-label-checklist-australia':
            kit = 'mixed'
        prompt = {'grid-pv-label-kit': ('Need a PV label kit?', 'Check the 56-piece set against your array layout and cable tag count.'),
                  'battery-bess-label-kit': ('Need a battery label kit?', 'Include the battery model and chemistry with your request for the 33-piece kit.'),
                  'custom': ('Matching an existing kit?', 'Tell us the quantity and any changes to your artwork. Custom orders start at 100 kits.'),
                  'mixed': ('Installing PV and storage?', 'Ask for a combined set with switch names that match your shutdown procedure.')}.get(kit, ('Need a label kit?', 'Send your label list. We proof every label before printing.'))
        related = {s for group in KIT_GUIDES.values() if slug in group for s in group}
        others = sorted((o for o in arts if o['slug'] != slug), key=lambda o: (
            o['category'] != a['category'], o['slug'] not in related))[:3]
        rel = "".join(f'<a class="post" href="/learn/{o["slug"]}.html"><h3 style="font-size:16px;margin:0">{E(o["title"])}</h3></a>' for o in others)
        art = ld({"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"],
                  "inLanguage": "en-AU", "articleSection": a.get("category", "Guide"),
                  "image": SITE["url"] + "/assets/img/og-cover.jpg",
                  "datePublished": a.get("date"), "dateModified": upd,
                  "author": {"@type": "Organization", "name": "Solarlabel"}, "publisher": {"@type": "Organization", "name": "Solarlabel", "logo": {"@type": "ImageObject", "url": SITE["url"] + "/assets/solarlabel-logo.svg"}},
                  "mainEntityOfPage": SITE["url"] + f"/learn/{a['slug']}.html"})
        tl = f'<div class="tldr"><b>Short answer</b>{E(a["summary"])}</div>' if a.get("summary") else ""
        body = f'''{header('/learn/', kit)}<section class="page-hero"><div class="wrap">{c2}<span class="eyebrow">{E(a.get('category','Guide'))}</span><h1>{E(a['title'])}</h1>
<p class="meta">Published {a.get('date')} · Updated {upd} · By Solarlabel</p></div></section>
<section><div class="wrap layout"><article class="article">{tl}{h}</article>
<aside class="aside"><div class="card"><h3>{prompt[0]}</h3><p>{prompt[1]}</p><p style="margin-top:14px;display:flex;flex-direction:column;gap:8px"><a class="btn trade-btn" href="{quote_url(kit)}">Get trade pricing</a><a class="btn btn-y" href="{quote_url(kit, 'sample')}">Request a sample</a></p></div>
<div><h4 style="margin:0 0 10px">Related guides</h4><div style="display:flex;flex-direction:column;gap:10px">{rel}</div></div></aside></div></section>{footer(kit)}'''
        write(f"/learn/{a['slug']}.html", head(a.get("seo_title", a["title"] + " | Solarlabel"), a["description"], f"/learn/{a['slug']}.html", cl2 + art + (faq_ld(pairs) if pairs else "")) + body, "0.7", upd)

def page_404():
    open(os.path.join(ROOT, "404.html"), "w").write(head("Page not found | Solarlabel", "Page not found", "/404.html", noindex=True) + header('') +
        '<section><div class="wrap"><h1>Page not found</h1><p><a class="btn btn-d" href="/">Go to home</a></p></div></section>' + footer())

def seo_files(arts):
    sm = "".join(f"<url><loc>{SITE['url']}{p}</loc><lastmod>{m}</lastmod><priority>{pr}</priority></url>" for p, m, pr in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /tools/\nDisallow: /content/\n\nSitemap: {SITE['url']}/sitemap.xml\n")
    items = "".join(f"<item><title>{E(a['title'])}</title><link>{SITE['url']}/learn/{a['slug']}.html</link><description>{E(a['description'])}</description><pubDate>{a.get('date')}</pubDate></item>" for a in arts)
    open(os.path.join(ROOT, "learn/feed.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Solarlabel Learn</title><link>{SITE["url"]}/learn/</link><description>Solar labelling guides</description>{items}</channel></rss>')
    kits = "\n".join(f"- [{k['name']}]({SITE['url']}/kits/{k['slug']}.html): {k['short']}" for k in KITS)
    learn = "\n".join(f"- [{a['title']}]({SITE['url']}/learn/{a['slug']}.html): {a['description']}" for a in arts)
    facts = "\n".join(f"- {a}: {b}" for a, b in FAQ)
    open(os.path.join(ROOT, "llms.txt"), "w").write(f"""# Solarlabel

> Solarlabel is an independent factory in Dongguan, China that makes solar PV, battery (BESS) and off-grid warning label kits for Australian installers, wholesalers and distributors. Kits are designed around the labelling clauses of AS/NZS 5033, AS/NZS 5139, AS/NZS 4777.1 and AS/NZS 3000. Not affiliated with SAA.

Contact: {SITE['email']} · WhatsApp {SITE['whatsapp_display']} · Quote: {SITE['url']}/quote.html

## Label kits
{kits}
- [Custom & OEM kits]({SITE['url']}/custom-label-kits.html): kits made to the buyer's label schedule and brand, from 100 kits.

## Reference
- [Technical guides (PDF)]({SITE['url']}/technical-guides.html): label location guide and SAA Labelling Support v1.2
- [Labelling requirements summary (AS/NZS)]({SITE['url']}/saa-labelling-requirements.html)
- [Where each label goes]({SITE['url']}/installation-guide.html)
- [Downloads]({SITE['url']}/downloads.html)

## Factory & production capabilities
- Location: Dongguan, China (4,000 m² facility, 56 staff, 15+ years printing experience, 20,000 kits/month capacity)
- In-house processes: UV-laminated outdoor vinyl, green reflective film (PV / ES / EV signs), CNC-engraved rigid Traffolyte/acrylic plaques, 3M 468MP adhesive backing, piece-counted zip bagging and export carton packing
- Lead times & tiers: Free PDF proof within 1 business day; sample / trial packs (<100 kits) in ~2 days; custom & private-label OEM from 100 kits with volume tiers at 100, 300, 500 and 1,000+ kits (bulk ready in ~7 days after proof approval)

## 2026–2027 Australian industry context
- CER battery labelling photo checks: from 1 March 2026, accredited installers must submit photo evidence of solar battery labelling for every solar battery installed under the SRES (per SAA & CER guidance)
- Cheaper Home Batteries Program: DCCEEW announced proposed 2027 STC factor adjustments on 11 December 2026 (stepping down from 1 Jan, 1 Mar and 1 Apr 2027), increasing Q1 2027 demand for battery and hybrid label kit inventory
- Common Australian configurations supported (independent third-party label manufacturer, not affiliated with inverter/battery brands): residential single-phase & commercial three-phase PV/BESS, hybrid PV + battery packs (including checklists for Sigenergy SigenStor, Tesla Powerwall 3, Sungrow and GoodWe setups), and state-tailored wholesale SKUs across NSW, VIC, QLD, WA, SA, TAS, ACT and NT

## Guides & industry news
{learn}

## Key facts
{facts}
""")

def main():
    global ARTS
    arts = load_articles()
    ARTS = arts
    page_home(arts); page_kits_index()
    for k in KITS: page_kit(k)
    page_custom(); page_saa(); page_install(); page_guides(); page_downloads(); page_faq(); page_about(); page_quote(); page_learn(arts); page_404()
    seo_files(arts)
    print(f"Built {len(PAGES)} pages, {len(arts)} articles.")

if __name__ == "__main__":
    main()
