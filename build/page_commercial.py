# -*- coding: utf-8 -*-
"""Commercial & Industrial grounds maintenance page.

Primary target: "Commercial Grounds Maintenance Melbourne".
Secondary: strata gardening services, commercial landscaping Melbourne,
commercial property maintenance Melbourne.

No keyword overlap with the five service pages, which target the service terms,
or with /services/garden-maintenance/, which targets the service. This page
targets the buyer: the facility, strata and centre managers who buy a contract.

Every factual claim is grounded: credentials from the client's own site, and
contract mechanics verbatim from their commercial terms in terms_content.py.
Do not add a number here that is not true of the business.
"""

from gfdata import (SITE_URL, BUSINESS, OWNER, PHONE, PHONE_E164, EMAIL, ABN,
                    SUBURBS, img, alt, local_business_node)
import layout as L

PATH = "/commercial/"
NAV = "Commercial"
KEYWORD = "Commercial Grounds Maintenance Melbourne"

# Buyer-side questions, answered in 40–60 words for snippet and voice
# eligibility. Contract answers match the commercial terms exactly.
FAQS = [
    ("What does commercial grounds maintenance include?",
     "A commercial grounds maintenance contract with Green Fern covers scheduled mowing and edging, hedge and shrub work, garden bed care and weed control, mulching, and seasonal leaf and storm clean-ups. Softfall and sandpit maintenance is included on childcare and school sites. Services and frequency are set out in the quote."),
    ("Are you insured for commercial sites?",
     "Yes. Green Fern Gardening Services carries $10M public liability insurance, and a certificate of currency is available on request. Every crew member holds a current Working With Children Check, and we operate under a JSEA and Safe Work Method Statement on every commercial, school and childcare site."),
    ("Can you work around our trading hours or school timetable?",
     "Yes. Visits are scheduled around access windows, trading hours, session times and school terms, and that schedule is agreed before the first visit. On childcare and school grounds it means working when children are not in the area."),
    ("How long is a commercial grounds maintenance contract?",
     "The initial term is six months, then it continues month to month. Either party can end the agreement with 30 days' written notice. There is no long lock-in, and you stay liable only for services actually performed up to the end date."),
    ("How does billing work for commercial clients?",
     "Commercial work is invoiced in arrears and payable within 30 days. Pricing may be reviewed once a year, with 30 days' written notice before any change takes effect. Work outside the agreed scope is quoted and approved separately, so the contract price stays predictable."),
    ("What happens if weather stops a scheduled visit?",
     "Visits may be rescheduled for unsafe weather or site conditions, at no charge, to the next practicable date. Overall frequency does not change without discussing it with you first, so the grounds still get the number of visits the contract covers."),
    ("Do you provide documentation for tenders and owners' corporation meetings?",
     "Yes. We can supply a certificate of currency, Working With Children Check details, and the JSEA and SWMS for your site, along with a written scope and schedule. Owners' corporations and facility managers generally need these for approval, so ask when you request the quote."),
    ("Which Melbourne suburbs do you cover for commercial work?",
     "Green Fern maintains commercial and industrial grounds across fourteen northern suburbs: Craigieburn, Glenroy, Thomastown, Preston, Roxburgh Park, Greenvale, Lalor, Epping, Mill Park, Campbellfield, Broadmeadows, Reservoir, Tullamarine and Northcote. Multi-site clients across those suburbs run on a single contract with one invoice and one point of contact."),
]

PROPERTY_TYPES = [
    ("Childcare centres",
     "Softfall top-ups and levelling, sandpit maintenance, playground surface checks and garden beds, "
     "scheduled around session times. Every crew member holds a current Working With Children Check."),
    ("Schools",
     "Ovals, garden beds, hedges and frontages kept to standard across a full term, timed around "
     "timetables, holidays and events, with a JSEA and SWMS filed for the site."),
    ("Strata &amp; owners’ corporations",
     "Common areas, entryways, driveways and shared turf kept consistent across every lot, on one "
     "contract with one invoice and one point of contact."),
    ("Commercial &amp; retail",
     "Office parks, retail frontages and car park landscaping kept presentable on a schedule that "
     "works around trading hours."),
    ("Industrial sites",
     "Factory and warehouse surrounds, fence lines and vacant ground — slashing, weed control and "
     "clearing on a cycle that keeps the site tidy and access clear."),
]


def _fact_cards():
    items = [
        ("$10M", "public liability cover", "Certificate of currency on request."),
        ("100%", "crew hold WWC Checks", "Current Working With Children Check, every crew member."),
        ("Every site", "JSEA &amp; SWMS", "Filed before the first visit on commercial, school and childcare sites."),
        ("30 days", "notice either way", "Six-month initial term, then month to month."),
    ]
    return "\n".join(
        """      <div class="fact" data-reveal data-reveal-delay="{d}">
        <span class="fact-num">{num}</span>
        <span class="fact-lab">{lab}</span>
        <span class="fact-note">{note}</span>
      </div>""".format(d=(i % 4) + 1, num=n, lab=l, note=o)
        for i, (n, l, o) in enumerate(items))


# Hero rail: the five segments Green Fern serves, shown in the hero's second
# column. Every item stays in the DOM (crawlable, and the whole list is still
# readable with motion off); only the highlight moves. Desktop-only, because
# below 960px the hero is a single column and Jay asked for it kept short.
RAIL = [
    ("childcare", "Childcare centres", "Softfall, sandpits, session-time access"),
    ("school", "Schools", "Ovals, frontages, term-time scheduling"),
    ("strata", "Strata &amp; owners\u2019 corps", "Common areas, one invoice"),
    ("retail", "Commercial &amp; retail", "Office parks, car parks, frontages"),
    ("industrial", "Industrial sites", "Factory surrounds, fence lines, slashing"),
]

_ICONS = {
    "childcare": '<circle cx="12" cy="6.5" r="2.6"/><path d="M7.5 21v-3.6a4.5 4.5 0 0 1 9 0V21"/><path d="M3.5 21h17"/>',
    "school": '<path d="M2.5 9 12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11.2V16c0 1.5 2.5 2.7 5.5 2.7s5.5-1.2 5.5-2.7v-4.8"/>',
    "strata": '<rect x="3" y="8.5" width="7" height="12.5" rx="1"/><rect x="13" y="4" width="8" height="17" rx="1"/><path d="M5.5 11.8h2M5.5 15.2h2M15.6 7.6h2.8M15.6 11h2.8M15.6 14.4h2.8"/>',
    "retail": '<path d="M4.2 9.6V20.5h15.6V9.6"/><path d="M2.8 9.6 4.7 4.5h14.6l1.9 5.1z"/><path d="M9.8 20.5v-5.4h4.4v5.4"/>',
    "industrial": '<path d="M3 21v-9.2l5 3.1v-3.1l5 3.1v-3.1l5 3.1V21z"/><path d="M17.4 11.9V4.4h3.6v7.5"/><path d="M2 21h20"/>',
}


def _hero_rail():
    items = "\n".join(
        '''        <li class="rail-item{first}" data-rail-item>
          <span class="rail-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icon}</svg></span>
          <span class="rail-text"><strong>{name}</strong><span>{detail}</span></span>
        </li>'''.format(first=" is-active" if i == 0 else "", icon=_ICONS[key], name=name, detail=detail)
        for i, (key, name, detail) in enumerate(RAIL))
    return '''<div class="hero-rail" data-rail>
      <span class="rail-label">Sites we maintain</span>
      <ul class="rail-list">
{items}
      </ul>
      <p class="rail-foot">Every site run on a written scope and schedule.</p>
    </div>'''.format(items=items)


def build():
    trail = [("Home", "/"), ("Commercial", PATH)]

    page = {
        "path": PATH,
        "title": "Commercial Grounds Maintenance Melbourne | Green Fern",
        "description": ("Commercial grounds maintenance in Melbourne’s north for strata, childcare, "
                        "schools, retail and industrial sites. $10M insured, WWC checked. "
                        "Call 0420 462 848."),
        "og_photo": "strata-driveway",
        "og_alt": alt("strata-driveway"),
        "schema": [{
            "@context": "https://schema.org",
            "@graph": [
                local_business_node(),
                L.breadcrumb_schema(trail),
                {
                    "@type": "Service",
                    "@id": SITE_URL + PATH + "#service",
                    "name": KEYWORD,
                    "serviceType": "Commercial and industrial grounds maintenance",
                    "description": ("Scheduled grounds maintenance contracts for strata, childcare, "
                                    "school, retail, office and industrial properties across "
                                    "Melbourne’s northern suburbs."),
                    "provider": {"@id": SITE_URL + "/#business"},
                    "url": SITE_URL + PATH,
                    "image": img("strata-driveway", 1200),
                    "areaServed": [{"@type": "City", "name": s} for s in SUBURBS],
                    "audience": [
                        {"@type": "BusinessAudience", "audienceType": "Owners’ corporations and strata managers"},
                        {"@type": "BusinessAudience", "audienceType": "Facility and property managers"},
                        {"@type": "BusinessAudience", "audienceType": "Childcare centre directors"},
                        {"@type": "BusinessAudience", "audienceType": "School business managers"},
                    ],
                    "hasOfferCatalog": {
                        "@type": "OfferCatalog",
                        "name": "Commercial grounds maintenance",
                        "itemListElement": [
                            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}}
                            for n in ["Scheduled commercial lawn mowing", "Hedge and shrub maintenance",
                                      "Garden bed care and weed control", "Softfall and sandpit maintenance",
                                      "Seasonal and storm clean-ups", "Block slashing and site clearing"]
                        ],
                    },
                    "termsOfService": SITE_URL + "/terms/commercial/",
                },
                {
                    "@type": "WebPage",
                    "@id": SITE_URL + PATH + "#webpage",
                    "url": SITE_URL + PATH,
                    "name": "Commercial Grounds Maintenance Melbourne | Green Fern",
                    "primaryImageOfPage": img("strata-driveway", 1200),
                    "inLanguage": "en-AU",
                    "about": {"@id": SITE_URL + "/#business"},
                },
                L.faq_schema(FAQS),
            ],
        }],
    }

    types_html = "\n".join(
        """        <article class="card" data-reveal data-reveal-delay="{d}">
          <h3>{name}</h3>
          <p>{body}</p>
        </article>""".format(d=(i % 3) + 1, name=n, body=b)
        for i, (n, b) in enumerate(PROPERTY_TYPES))

    html = [L.head(page), L.header(PATH)]
    html.append(L.page_head(
        trail,
        "Strata · Schools · Childcare · Retail · Industrial",
        "Commercial Grounds Maintenance Melbourne",
        "Scheduled grounds maintenance for strata, childcare centres, schools, retail and industrial "
        "sites. One contractor, one schedule, one invoice — with the insurance, checks and site "
        "paperwork already in place before the first visit.",
        '<button class="btn btn--call" type="button" data-modal-open="quote-modal">Request a site quote</button>'
        '<a class="btn btn--ghost" href="tel:%s">Call %s</a>' % (PHONE_E164, PHONE),
        bg_photo="strata-driveway", extra=_hero_rail()))

    html.append('<main id="main">\n')

    # ---- Intro: the primary keyword section ----
    html.append("""<section class="section">
  <div class="wrap">
    <div class="split">
      <div class="prose" data-reveal>
        <h2>Commercial grounds maintenance across Melbourne’s north</h2>
        <p>Commercial grounds are judged before anyone reads a sign. A strata entrance, a school frontage, a childcare playground or a retail car park is the first thing a resident, parent or customer sees, and it is the first thing they notice when it slips.</p>
        <p>Green Fern Gardening Services holds scheduled grounds maintenance contracts across Melbourne’s northern suburbs. The work is set out in writing before it starts: what gets done, how often, and what it costs. Services and frequency are fixed in the quote, and anything outside that scope is quoted separately rather than appearing on an invoice afterwards.</p>
        <p>It is owner-operated by {owner}, so the person who quotes the site is the person accountable for it. There is no call centre and no rotating list of subcontractors.</p>
      </div>
      <div data-reveal data-reveal-delay="1">
        <div class="split-media">
          <img src="{photo}" width="720" height="540" loading="lazy" decoding="async" alt="{photo_alt}">
        </div>
      </div>
    </div>
  </div>
</section>
""".format(owner=OWNER, photo=img("strata-driveway", 720), photo_alt=alt("strata-driveway")))

    # ---- Credentials: the citable block (GEO) ----
    html.append("""<section class="section section--deep">
  <div class="wrap">
    <span class="eyebrow" data-reveal>Compliance</span>
    <h2 data-reveal>The paperwork is done before we start</h2>
    <p class="lede" data-reveal>Most of what slows a commercial engagement down is documentation. Green Fern supplies it up front rather than after someone asks.</p>
    <div class="facts" style="margin-top:32px">
{facts}
    </div>
    <p class="lede" style="margin-top:28px" data-reveal>Ask when you request the quote and we will send the certificate of currency, Working With Children Check details and the site JSEA and SWMS with it — the documents an owners’ corporation or facility manager usually needs before approving a contractor.</p>
  </div>
</section>
""".format(facts=_fact_cards()))

    # ---- Property types ----
    html.append("""<section class="section">
  <div class="wrap">
    <span class="eyebrow" data-reveal>Who we maintain grounds for</span>
    <h2 data-reveal>Five kinds of site, one standard</h2>
    <p class="lede" data-reveal>Childcare and school grounds set the bar — compliance-aware, worked around active sites. Every other property we maintain gets the same systems.</p>
    <div class="grid grid--3" style="margin-top:34px">
{types}
    </div>
  </div>
</section>
""".format(types=types_html))

    # ---- What a contract covers ----
    html.append("""<section class="section section--tint">
  <div class="wrap">
    <div class="split split--flip">
      <div class="split-media" data-reveal>
        <img src="{photo}" width="720" height="540" loading="lazy" decoding="async" alt="{photo_alt}">
      </div>
      <div class="prose" data-reveal data-reveal-delay="1">
        <span class="eyebrow">Scope</span>
        <h2>What a commercial contract covers</h2>
        <ul>
          <li><strong>Scheduled mowing and edging</strong> across turf, ovals, verges and common areas, with clippings cleared from hard surfaces</li>
          <li><strong>Hedges, shrubs and screening</strong> trimmed on a cycle so they stay dense and in shape rather than needing a restoration cut</li>
          <li><strong>Garden beds and weed control</strong> through beds, fence lines, paving joints and gravel</li>
          <li><strong>Mulch</strong> checked and topped up to hold moisture and suppress weed germination</li>
          <li><strong>Softfall and sandpit maintenance</strong> on childcare and school sites, including levelling, top-ups and surface inspection</li>
          <li><strong>Seasonal and storm clean-ups</strong> — autumn leaf litter, spring growth, debris after weather</li>
          <li><strong>Site reporting</strong> on anything that needs attention: drainage, dieback, damaged edging or play surfaces</li>
        </ul>
        <p>One-off project work — bed renovations, hedge reductions, tree removal up to 8 metres, block slashing — is quoted separately from the ongoing contract.</p>
      </div>
    </div>
  </div>
</section>
""".format(photo=img("childcare-beds", 720), photo_alt=alt("childcare-beds")))

    # ---- How the contract works (grounded in the commercial terms) ----
    html.append("""<section class="section">
  <div class="wrap">
    <span class="eyebrow" data-reveal>How the contract works</span>
    <h2 data-reveal>Plain terms, written down</h2>
    <p class="lede" data-reveal>The full wording is in our <a href="/terms/commercial/">commercial terms</a>. The short version:</p>
    <div class="grid grid--2" style="margin-top:32px">
      <article class="card" data-reveal>
        <h3>Term and notice</h3>
        <p>Six-month initial term, then month to month. Either party can end it with 30 days’ written notice. You remain liable only for services performed up to the end date.</p>
      </article>
      <article class="card" data-reveal data-reveal-delay="1">
        <h3>Price and payment</h3>
        <p>Invoiced in arrears, payable within 30 days. Pricing may be reviewed once a year, with 30 days’ written notice before any change applies.</p>
      </article>
      <article class="card" data-reveal data-reveal-delay="2">
        <h3>Scope and variations</h3>
        <p>Services and frequency are set out in the quote. Work outside that scope — clean-ups, renovations, extra visits — is quoted and approved separately.</p>
      </article>
      <article class="card" data-reveal data-reveal-delay="3">
        <h3>Weather and access</h3>
        <p>Unsafe weather or site conditions move a visit to the next practicable date at no charge. You provide safe, clear access and tell us about underground services and hazards in writing.</p>
      </article>
    </div>
  </div>
</section>
""")

    # ---- Process ----
    html.append("""<section class="section section--tint">
  <div class="wrap">
    <span class="eyebrow" data-reveal>Getting started</span>
    <h2 data-reveal>From enquiry to first visit</h2>
    <ol class="steps" style="margin-top:34px">
      <li data-reveal data-reveal-delay="1">
        <h3>Site walkthrough</h3>
        <p>{owner} walks the property, measures the real scope, checks access, gates and hazards, and talks through how often the site needs attention.</p>
      </li>
      <li data-reveal data-reveal-delay="2">
        <h3>Written scope and schedule</h3>
        <p>You get a quote setting out the services, the frequency and the price per visit, with the insurance and compliance documents attached if you need them for approval.</p>
      </li>
      <li data-reveal data-reveal-delay="3">
        <h3>Contract starts</h3>
        <p>Accept the quote and the schedule begins. Visits run to the agreed cycle, and anything the crew spots on site gets reported back to you.</p>
      </li>
    </ol>
  </div>
</section>
""".format(owner=OWNER))

    html.append(L.areas_section(
        "Green Fern maintains commercial and industrial grounds right across Melbourne’s northern "
        "corridor, anchored on Craigieburn, Glenroy, Thomastown and Preston. Multi-site clients are "
        "run on one contract and one invoice."))

    html.append(L.faq_section(
        FAQS,
        heading="Commercial grounds maintenance questions",
        lede="What facility managers, strata committees and centre directors ask before appointing a contractor."))

    html.append(L.cta_band(
        "Get a quote for your site",
        "A walkthrough, a written scope and schedule, and the compliance documents you need for "
        "approval. Strata, childcare, schools, retail and industrial across Melbourne’s north."))

    html.append("</main>\n")
    html.append(L.footer())
    html.append(L.tail())
    return "".join(html)
