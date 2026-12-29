"""Site-wide settings and product data. Edit here, then run: python3 tools/build.py"""

SITE = {
    "name": "Solarlabel",
    "url": "https://www.solarlabel.top",
    "email": "jerry@solarlabel.top",
    "whatsapp": "8619120719547",
    "whatsapp_display": "+86 191 2071 9547",
    "contact": "Jerry",
    "tagline": "Solar PV & battery warning label kits for Australia",
    # Fill these in when the Google accounts are ready; empty = not rendered.
    "gtm_id": "GTM-N2FRTP5V",  # Google Tag Manager container
    "ga4_id": "G-R56TWHTDW8",  # GA4 measurement ID
    "google_ads_id": "AW-18622914066",  # Google Ads conversion ID (customer 936-528-6645)
    "gsc_verification": "lz97xGKbGTt5EddoJL7EIC6NB9zta8Dd0qC0Ahbo21k",  # Google Search Console meta token
    "bing_verification": "",  # Bing Webmaster Tools meta token
    # Google Ads conversion labels (Ads > Goals > Conversions > tag setup), e.g. "AbC-D_efG-hIjk".
    "ads_label_quote": "WPpfCK7X2cgdEJK8jLBF",    # Quote form submitted (primary conversion)
    "ads_label_contact": "IkmuCLHX2cgdEJK8jLBF",  # WhatsApp / email click (secondary conversion)
    # Quote form delivery. The form posts JSON from the browser; no server needed on GitHub Pages.
    # Both endpoint and key must be set, otherwise the form falls back to opening the
    # visitor's email app with everything pre-filled (never breaks, never shows an error).
    #   Web3Forms  - web3forms.com, enter your email, access key arrives by email (free, 250/month)
    #                endpoint: "https://api.web3forms.com/submit"   key: your access_key
    #   Formspree  - formspree.io, create a form, copy the endpoint (free, 50/month)
    #                endpoint: "https://formspree.io/f/XXXXXXXX"    key: leave empty
    #   formsubmit - currently returns HTTP 521 from its own origin; do not use until it recovers
    "form_endpoint": "https://api.web3forms.com/submit",
    "form_key": "458d3bfb-56c5-461a-9da1-2cfd37f0001f",
}

# Factory facts: confirmed by the owner (Dec 2026). Machine count and certificates NOT confirmed - do not add.
FACTORY = [
    ("20,000", "kits per month capacity"),
    ("4,000 m²", "factory floor"),
    ("56", "staff in the factory"),
    ("15+ yrs", "printing experience"),
]

L = "/assets/labels/"

KITS = [
    {
        "slug": "grid-pv-label-kit",
        "tag": "PV · GRID-CONNECT · 56 PCS",
        "tagc": "",
        "name": "Grid Label Kit – 56 pcs",
        "short": "56 labels per set for a grid-connected rooftop PV install: site information book, PV DP signs, string disconnection point, loads-isolated tags, ceiling-space sign, switchboard and shutdown labels.",
        "img": "/assets/labels/g56-kit-sheet.webp",
        "example": "Standard build: 56 pcs per set (signs, stickers and cable markers). Count, wording and brand adjustable.",
        "title": "Grid-connected Solar PV Label Kit – 56 pcs | Solarlabel",
        "desc": "56-piece grid-connected PV label kit: PV DP signs, string disconnection point, loads must be isolated, ceiling-space D.C. sign and shutdown labels.",
        "points": ["PV (Solar) site information book with site map and map key", "Reflective green PV DP signs, plus SW / AC stickers", "4 × PV string disconnection point signs", "8 × loads-must-be-isolated cable tags for + and −", "Ceiling-space hazardous D.C. voltage sign", "Multiple supplies, main switch, isolator and shutdown / energise labels"],
        "labels": [
            ("g56-site-information-book.webp", "PV (Solar) Site Information book", "Site map, map key and sticker sheet. Meter box / main switchboard."),
            ("g56-pv-dp.webp", "PV DP reflective sign", "Green reflective. Meter panel and main switchboard."),
            ("g56-pv-string-dp.webp", "Warning: PV String Disconnection Point", "At each PV string disconnection point."),
            ("g56-loads-isolated.webp", "Loads Must Be Isolated", "On + and − cables at the disconnection point."),
            ("g56-ceiling-space-dc.webp", "Hazardous D.C. Voltage – ceiling space", "At the ceiling or floor access point."),
            ("g56-solar-dc-cable.webp", "Solar DC Cable markers", "Along the D.C. cable route."),
            ("g56-shutdown-energise-inverter.webp", "Shutdown / Energise Inverter", "Adjacent to the inverter, with signature line."),
            ("g56-multiple-supplies.webp", "Warning – Multiple Supplies", "Switchboards and distribution boards."),
            ("g56-multiple-dc-sources.webp", "Multiple D.C. sources / D.C. disconnection", "Beside the inverter and D.C. isolators."),
            ("g56-inverter-isolation.webp", "Isolation of the inverter will not de-energise the PV array", "On or beside the inverter."),
            ("g56-pv-array-dc-isolators.webp", "PV Array D.C. isolators – do not de-energise", "Beside the PV array D.C. isolators."),
            ("g56-generating-system.webp", "Premises contains an electricity generating system", "Meter box / main switchboard."),
            ("g56-solar-array-located.webp", "Solar array located / Voc / Isc", "Filled in on site at the switchboard."),
            ("g56-main-switch-labels.webp", "Main Switch labels", "Grid, inverter, alternative and other supplies."),
            ("g56-isolator-labels.webp", "Isolator labels", "Main isolator, inverter A.C. isolator, PV array D.C. isolator."),
            ("g56-sw-ac.webp", "SW / AC stickers", "Switch and A.C. points on the site map."),
        ],
    },
    {
        "slug": "battery-bess-label-kit",
        "tag": "BATTERY · BESS · 33 PCS",
        "tagc": "g",
        "name": "Battery Label Kit – 33 pcs",
        "short": "33 labels per set for battery storage: DANGER and restricted access signs, PPE signs, electrolyte burns first aid, ES signs, multiple mode IES, arc flash, battery rating and shutdown labels.",
        "img": "/assets/labels/b7-kit-sheet.webp",
        "example": "Standard build: 33 pcs per set (paper, stickers and signs). Count, wording and brand adjustable.",
        "title": "Battery & BESS Warning Label Kit – 33 pcs | Solarlabel",
        "desc": "33-piece battery label kit: ES signs (UN 3480 for lithium-ion), DANGER signs, restricted access, PPE, multiple mode IES and shutdown labels.",
        "points": ["DANGER – risk of battery explosion and toxic fumes signs", "Restricted access, face shield and protective clothing signs", "2 × ES signs, UN number to suit chemistry (lithium-ion: UN 3480)", "Electrolyte burns first-aid sign", "Multiple mode IES, arc flash and do-not-disconnect warnings", "Battery supply / BESS rating labels and 2 × shutdown procedures"],
        "labels": [
            ("b7-es-sign.webp", "ES sign", "UN number to suit chemistry (lithium-ion: UN 3480)."),
            ("b7-danger-battery-explosion.webp", "DANGER – Risk of battery explosion", "On or beside the battery system."),
            ("b7-danger-toxic-fumes.webp", "DANGER – Toxic fumes", "Battery room / area entry."),
            ("b7-restricted-access.webp", "Restricted Access", "Battery room / enclosure door."),
            ("b7-face-shield.webp", "Face shield must be worn", "PPE sign at the battery area."),
            ("b7-protective-clothing.webp", "Protective clothing must be worn", "PPE sign at the battery area."),
            ("b7-electrolyte-burns.webp", "Electrolyte burns – first aid", "Near batteries with liquid electrolyte."),
            ("b7-multiple-mode-ies.webp", "Multiple mode IES connected", "Switchboard with backup circuits."),
            ("b7-battery-pv-dc-isolators.webp", "Battery system & PV array D.C. isolators", "Beside the D.C. isolators."),
            ("b7-arc-flash.webp", "Warning – Arc flash hazard", "On the battery system equipment."),
            ("b7-do-not-disconnect.webp", "Do not disconnect under load", "On battery D.C. connectors / isolators."),
            ("b7-multiple-battery-systems.webp", "Multiple battery systems", "Where more than one battery system is installed."),
            ("b7-battery-system-rating.webp", "Battery system rating", "Short-circuit current and max D.C. voltage, filled on site."),
            ("b7-multiple-bess-supplies.webp", "Multiple BESS supplies", "BESS number, short-circuit current and max D.C. voltage."),
            ("b7-shutdown-procedure.webp", "Shutdown procedure", "Adjacent to the inverter / battery, with supplier contact."),
            ("b7-cec-shutdown-advice.webp", "Shutdown advice notice", "Paper notice supplied with the kit."),
            ("b7-main-switch-alternative.webp", "Main switch / isolator labels", "Alternative supply, battery supply and backup circuits."),
        ],
    },
    {
        "slug": "off-grid-label-kit",
        "tag": "OFF-GRID",
        "tagc": "y",
        "name": "Off-grid System Label Kit",
        "short": "Compact kit for stand-alone power systems: DANGER signs, ES sign, D.C. isolator warnings, numbered isolators and an off-grid shutdown procedure.",
        "img": "/assets/labels/off-grid-kit-overview.webp",
        "example": "Reference build: 17 designs · 18 pieces per kit.",
        "title": "Off-grid Solar & Battery Label Kit | Solarlabel",
        "desc": "Off-grid label kit: DANGER signs, ES sign, PV and battery D.C. isolator warnings, numbered isolators and a 3-step off-grid shutdown procedure.",
        "points": ["DANGER battery explosion + toxic fumes (180 × 180 mm)", "Restricted access sign", "ES sign ×2", "Battery and PV array D.C. isolator warnings", "Numbered isolator labels that match the shutdown steps", "Off-grid shutdown procedure with supplier/contact fields"],
        "labels": [
            ("off-grid-shutdown-procedure.webp", "Off-grid Shutdown Procedure", "Numbered steps match the isolator labels."),
            ("numbered-isolator-labels.webp", "Numbered isolator labels", "1 AC output · 2 PV array · 3 Battery."),
            ("warning-battery-dc-isolators.webp", "Battery D.C. isolators warning", "Beside the battery D.C. isolator."),
            ("restricted-access.webp", "Restricted Access", "Battery enclosure."),
        ],
    },
]

NAV = [("/kits/", "Label Kits"), ("/custom-label-kits.html", "Custom & OEM"), ("/technical-guides.html", "Technical Guides"),
       ("/installation-guide.html", "Install Guide"), ("/learn/", "Learn"), ("/faq.html", "FAQ")]

FAQ = [
    ("Which standards are your Australian kits designed around?",
     "Our kits are designed around the labelling clauses of AS/NZS 5033 (PV arrays), AS/NZS 5139 (battery systems), AS/NZS 4777.1 (inverter connection) and AS/NZS 3000 (wiring rules). We also use the public SAA labelling support guide as a reference when preparing proofs. You approve every label before printing; the installer remains responsible for compliance on site."),
    ("Which UN number goes on the ES sign for lithium batteries?",
     "The ES sign must show the UN number for the primary battery chemistry. For lithium-ion batteries that is UN 3480. The SAA guide shows UN 2794 only as an example (lead-acid, wet filled)."),
    ("What size do the DANGER signs need to be?",
     "SAA guidance states the minimum size of a danger sign is 175 mm × 175 mm. Our standard battery DANGER signs are made at or above that size."),
    ("Can you match the kit we sell today?",
     "Yes. Send photos, a PDF or your label list. We match wording, sizes, count and packing, correct obvious errors, and send a full proof."),
    ("Can you remove or add our brand and phone number?",
     "Yes. We print generic kits with no brand, or add your logo, product code, barcode and an installer contact card."),
    ("What materials do you offer?",
     "Printed self-adhesive vinyl with UV-resistant lamination, reflective film for PV/ES/EV signs, and engraved 1.5 mm phenolic plaques for outdoor locations. Ask for the material matching each location."),
    ("What is the minimum order and lead time?",
     "Sample and trial packs (<100 kits) are available first so your team can check wording, materials and adhesive in hand — usually ready in about 2 days. Custom and private-label production starts from 100 kits, with tiered factory price breaks at 100, 300, 500 and 1,000+ kits, and bulk orders ready in about 7 days after proof approval."),
    ("Are you affiliated with Solar Accreditation Australia?",
     "No. Solarlabel is an independent manufacturer. We reference SAA's public documents so buyers can check the requirements themselves."),
]
