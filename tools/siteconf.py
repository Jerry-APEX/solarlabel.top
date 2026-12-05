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
    "ga4_id": "",            # e.g. "G-XXXXXXX"
    "google_ads_id": "",     # e.g. "AW-123456789"
    "gsc_verification": "",  # Google Search Console meta token
}

# Factory facts: taken from the Solarlabel site draft (Nov 2026). Confirm before going live.
FACTORY = [
    ("20,000", "kits per month capacity"),
    ("4,000 m²", "factory floor, 57 staff"),
    ("15 yrs", "printing experience"),
    ("28", "machines: laser, die-cut, digital"),
]

L = "/assets/labels/"

KITS = [
    {
        "slug": "grid-pv-label-kit",
        "tag": "PV · GRID-CONNECT",
        "tagc": "",
        "name": "Grid-connected PV Label Kit",
        "short": "Everything a rooftop PV install needs: site information, PV DP sign, disconnection point, ceiling-space, switchboard and shutdown labels.",
        "img": "/assets/img/photo-pv-white-layout.webp",
        "example": "Reference build: 15 designs · 43 pieces (solar-only pack). Count adjustable.",
        "title": "Grid-connected Solar PV Label Kit for Australia | Solarlabel",
        "desc": "Factory-direct grid-connected PV warning label kit for Australian installs: PV DP reflective sign, PV string disconnection point, ceiling-space D.C. sign, multiple supplies and shutdown labels. Proof before print.",
        "points": ["Ø100 mm reflective green PV sign (DP / SW / AC)", "PV string disconnection point signs, 10 mm min. letters", "Loads-must-be-isolated cable tags for + and −", "Ceiling-space hazardous D.C. voltage sign (SIGN13)", "Multiple supplies + main switch labels", "PV site information / site map sheet"],
        "labels": [
            ("pv-site-information.webp", "PV (Solar) Site Information", "Site map with key. Meter box / main switchboard."),
            ("pv-dp-sign.png", "PV DP reflective sign", "Ø ≥100 mm, green reflective. At the meter panel and main switchboard."),
            ("warning-pv-string-disconnection-point.webp", "PV String Disconnection Point", "Within 300 mm of the DP. Letters ≥10 mm."),
            ("warning-loads-must-be-isolated.webp", "Loads Must Be Isolated", "On both + and − cables, within 100 mm of the DP."),
            ("warning-ceiling-space-dc-cables.webp", "Hazardous D.C. Voltage – ceiling space", "At the ceiling or floor access point (SIGN13)."),
            ("warning-multiple-supplies.webp", "Multiple Supplies", "Prominent on the switchboard."),
        ],
    },
    {
        "slug": "battery-bess-label-kit",
        "tag": "BATTERY · BESS",
        "tagc": "g",
        "name": "Battery / BESS Label Kit",
        "short": "ES sign with the correct UN number, DANGER signs at 175 mm+, restricted access, multiple mode inverter, alternative supply and battery shutdown labels.",
        "img": "/assets/img/photo-battery-kit.webp",
        "example": "Reference builds: 33 pcs battery kit · 25 designs / 48 pieces battery + backup pack.",
        "title": "Battery & BESS Warning Label Kit (ES UN 3480) | Solarlabel",
        "desc": "Battery storage label kit for Australian installs: ES reflective sign with UN 3480 for lithium-ion, DANGER signs ≥175 × 175 mm, restricted access, multiple mode inverter, alternative supply and shutdown procedure labels.",
        "points": ["ES reflective sign, UN number to suit chemistry (lithium-ion: UN 3480)", "DANGER signs at 175 × 175 mm minimum", "Restricted access / PPE signs", "Multiple mode inverter + alternative supply warnings", "Battery system rating label with fill-in fields", "Battery + backup shutdown procedure"],
        "labels": [
            ("es-sign-un3480.png", "ES reflective sign – UN 3480", "Ø ≥100 mm. Meter panel and main switchboard."),
            ("danger-battery-explosion.webp", "DANGER – Risk of battery explosion", "≥175 × 175 mm. On or beside the battery."),
            ("danger-toxic-fumes.webp", "DANGER – Toxic fumes", "≥175 × 175 mm. Battery area entry."),
            ("restricted-access.webp", "Restricted Access", "Battery room / enclosure door."),
            ("warning-multiple-mode-inverter.webp", "Multiple Mode Inverter Connected", "Switchboard with backup circuits."),
            ("warning-alternative-supply.webp", "Alternative Supply Circuits", "Switchboard / backup sub-board."),
            ("shutdown-procedure-pv-battery.webp", "Shutdown Procedure – PV + battery", "Adjacent to the inverter / battery."),
            ("battery-system-rating.webp", "Battery System rating", "Short-circuit current and max D.C. voltage, filled on site."),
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
        "desc": "Off-grid / stand-alone solar and battery label kit: DANGER signs, ES sign, battery and PV D.C. isolator warnings, numbered isolator labels and a 3-step off-grid shutdown procedure. Built to your schedule.",
        "points": ["DANGER battery explosion + toxic fumes (180 × 180 mm)", "Restricted access sign", "ES sign ×2", "Battery and PV array D.C. isolator warnings", "Numbered isolator labels that match the shutdown steps", "Off-grid shutdown procedure with supplier/contact fields"],
        "labels": [
            ("off-grid-shutdown-procedure.webp", "Off-grid Shutdown Procedure", "Numbered steps match the isolator labels."),
            ("numbered-isolator-labels.webp", "Numbered isolator labels", "1 AC output · 2 PV array · 3 Battery."),
            ("warning-battery-dc-isolators.webp", "Battery D.C. isolators warning", "Beside the battery D.C. isolator."),
            ("restricted-access.webp", "Restricted Access", "Battery enclosure."),
        ],
    },
]

NAV = [("/kits/", "Label Kits"), ("/custom-label-kits.html", "Custom & OEM"), ("/saa-labelling-requirements.html", "SAA Guide"),
       ("/installation-guide.html", "Install Guide"), ("/learn/", "Learn"), ("/faq.html", "FAQ")]

FAQ = [
    ("Do your kits follow the current SAA labelling guidance?",
     "We check every Australian kit against SAA Labelling Support – Grid-connected Systems v1.2 (1 September 2026) and SIGN13 v1.1 before we send the proof. You approve every label before printing. The installer remains responsible for compliance on site."),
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
     "Custom kits start from 100 kits. Sample kits are usually ready in about 2 days and bulk orders in about 7 days after proof approval, depending on quantity."),
    ("Are you affiliated with Solar Accreditation Australia?",
     "No. Solarlabel is an independent manufacturer. We reference SAA's public documents so buyers can check the requirements themselves."),
]
