#!/usr/bin/env python3
"""Generate the multi-page academic website for Elie Mweze Biayi.

All pages share one header/footer and one stylesheet (assets/css/site.css).
Publications are data below: add a dict to PUBS to add a paper.
"""
import math, os, sys

OUT = sys.argv[1]

EMAIL = "elie.mweze@unikin.ac.cd"
ORCID = "https://orcid.org/0009-0008-4173-3661"
RG = "https://www.researchgate.net/profile/Elie-B"
RG_RESEARCH = "https://www.researchgate.net/profile/Elie-B/research"
LINKEDIN = "https://linkedin.com/in/elie-mweze825341236"
SSRN_AUTHOR = "https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=11670813"
CV = "contact.html#request"  # CV is shared on request only (no PDF is published)
SITE_BASE = "/eliemwezebiayi/"  # GitHub Pages project path, used by 404.html
CERT_PDF = "assets/certificates/IEEE-NPSS-Nuclear-Engineering-Summer-School-2026.pdf"
CERT_IMG = "assets/certificates/ieee-npss-summer-school-2026.jpg"
PORTRAIT = "assets/portrait-2026.jpg"

# ---------------------------------------------------------------- icons
I = {
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "down": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg>',
 "ext": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
 "quote": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 9h8M8 13h5M5 4h14a1 1 0 0 1 1 1v11a1 1 0 0 1-1 1h-6l-4 3v-3H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1z"/></svg>',
 "mail": '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/></svg>',
 "orcid": '<svg class="ico ico--orcid" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="currentColor"/><text x="12" y="16.2" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10.5" fill="#fff">iD</text></svg>',
 "rg": '<svg class="ico ico--rg" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="3" fill="currentColor"/><text x="12" y="16.3" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10" fill="#fff">RG</text></svg>',
 "li": '<svg class="ico ico--li" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="3" fill="currentColor"/><text x="12" y="16.5" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="11" fill="#fff">in</text></svg>',
 "pin": '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 21s7-6.1 7-12a7 7 0 0 0-14 0c0 5.9 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
 "uni": '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5"/></svg>',
 "cv": '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
 "ssrn": '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 19V5a1 1 0 0 1 1-1h10l5 5v10a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"/><path d="M8 12h8M8 16h5"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 # research-area pictograms
 "a_kin": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 24h5l3-14 4 18 4-12 3 8h7"/></svg>',
 "a_neu": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="16" cy="16" r="3"/><ellipse cx="16" cy="16" rx="13" ry="5"/><ellipse cx="16" cy="16" rx="13" ry="5" transform="rotate(60 16 16)"/><ellipse cx="16" cy="16" rx="13" ry="5" transform="rotate(120 16 16)"/></svg>',
 "a_des": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="16" cy="16" r="13"/><circle cx="16" cy="16" r="2.2"/><circle cx="16" cy="9" r="2.2"/><circle cx="16" cy="23" r="2.2"/><circle cx="10" cy="12.5" r="2.2"/><circle cx="22" cy="12.5" r="2.2"/><circle cx="10" cy="19.5" r="2.2"/><circle cx="22" cy="19.5" r="2.2"/></svg>',
 "a_mat": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M16 3 27 9.5v13L16 29 5 22.5v-13z"/><path d="M16 3v26M5 9.5l22 13M27 9.5 5 22.5"/></svg>',
}

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#0f2a47"/>'
        '<g fill="none" stroke="#57c1f2" stroke-width="1.6"><ellipse cx="16" cy="16" rx="11" ry="4.5"/>'
        '<ellipse cx="16" cy="16" rx="11" ry="4.5" transform="rotate(60 16 16)"/>'
        '<ellipse cx="16" cy="16" rx="11" ry="4.5" transform="rotate(120 16 16)"/></g>'
        '<circle cx="16" cy="16" r="2.6" fill="#57c1f2"/></svg>')

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230f2a47'/%3E"
           "%3Cg fill='none' stroke='%2357c1f2' stroke-width='1.6'%3E%3Cellipse cx='16' cy='16' rx='11' ry='4.5'/%3E%3Cellipse cx='16' cy='16' rx='11' ry='4.5' transform='rotate(60 16 16)'/%3E"
           "%3Cellipse cx='16' cy='16' rx='11' ry='4.5' transform='rotate(120 16 16)'/%3E%3C/g%3E%3Ccircle cx='16' cy='16' r='2.6' fill='%2357c1f2'/%3E%3C/svg%3E")

def core_art():
    """A TRIGA-like core lattice (hexagonal rings of fuel rods) used as page-header art."""
    parts = ['<svg class="pagehead__art" viewBox="0 0 400 400" aria-hidden="true">',
             '<circle cx="200" cy="200" r="190" fill="none" stroke="#d3ccbc" stroke-width="1"/>',
             '<circle cx="200" cy="200" r="172" fill="none" stroke="#e3ddd0" stroke-width="10"/>']
    pitch = 26
    for ring in range(0, 6):
        n = max(1, 6 * ring)
        for k in range(n):
            if ring == 0:
                x, y = 200, 200
            else:
                side, pos = divmod(k, ring)
                a0 = math.radians(60 * side - 90); a1 = math.radians(60 * (side + 1) - 90)
                x0, y0 = ring * pitch * math.cos(a0), ring * pitch * math.sin(a0)
                x1, y1 = ring * pitch * math.cos(a1), ring * pitch * math.sin(a1)
                f = pos / ring
                x, y = 200 + x0 + (x1 - x0) * f, 200 + y0 + (y1 - y0) * f
            ctrl = (ring == 2 and k % 4 == 0) or (ring == 4 and k % 8 == 3)
            fill = "#2b93c4" if ctrl else "none"
            stroke = "#2b93c4" if ctrl else "#9fb3c7"
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{fill}" fill-opacity=".18" stroke="{stroke}" stroke-width="1.3"/>')
    parts.append('</svg>')
    return "".join(parts)

CORE_ART = core_art()

NAV = [("about.html", "About"), ("research.html", "Research"), ("education.html", "Education"),
       ("experience.html", "Experience"), ("skills.html", "Skills"), ("projects.html", "Projects"),
       ("awards.html", "Honours"), ("references.html", "References")]

JSONLD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Elie Mweze Biayi",
  "alternateName": ["Elie Biayi Mweze", "Mweze Biayi Elie"],
  "jobTitle": "MPhil Researcher in Nuclear Science and Technology",
  "email": "mailto:elie.mweze@unikin.ac.cd",
  "image": "assets/portrait-2026.jpg",
  "nationality": "Congolese",
  "sameAs": [
    "https://www.researchgate.net/profile/Elie-B",
    "https://orcid.org/0009-0008-4173-3661",
    "https://linkedin.com/in/elie-mweze825341236",
    "https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=11670813"
  ],
  "affiliation": [
    { "@type": "CollegeOrUniversity", "name": "University of Ghana" },
    { "@type": "CollegeOrUniversity", "name": "University of Kinshasa" }
  ],
  "knowsAbout": ["Nuclear science and technology", "Reactor physics", "Reactor kinetics", "Neutronic analysis", "Nuclear reactor design", "Nuclear materials", "Monte Carlo neutron transport", "OpenMC", "MCNP", "TRIGA Mark II reactor"]
}
</script>"""

def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<script>document.documentElement.className=document.documentElement.className.replace("no-js","js");</script>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta name="keywords" content="Elie Mweze Biayi, Elie Biayi Mweze, nuclear science and technology, reactor physics, reactor kinetics, neutronic analysis, reactor design, nuclear materials, TRICO II, TRIGA Mark II, OpenMC, MCNP, Monte Carlo, criticality, keff, void reactivity coefficient, 235U enrichment, U-ZrH, University of Ghana, University of Kinshasa, AFRA, IAEA, IEEE NPSS" />
<meta name="author" content="Elie Mweze Biayi" />
<meta name="theme-color" content="#0f2a47" />
<link rel="canonical" href="{page}" />
<meta property="og:type" content="{'profile' if page=='index.html' else 'website'}" />
<meta property="og:url" content="{page}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="{PORTRAIT}" />
<meta name="twitter:card" content="summary" />
<link rel="icon" href="{FAVICON}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400;1,8..60,600&amp;family=Inter:wght@400;500;600&amp;family=IBM+Plex+Mono:wght@400;500&amp;display=swap" rel="stylesheet" />
<link rel="stylesheet" href="assets/css/site.css" />
{JSONLD}
<script src="assets/js/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def header(active):
    cur = ' aria-current="page"'
    links = "\n".join(
        f'      <a href="{h}"{cur if h == active else ""}>{t}</a>' for h, t in NAV)
    cta_cur = ' aria-current="page"' if active == "contact.html" else ""
    return f"""<div class="topstrip"><div class="wrap">
  <span class="aff">MPhil Researcher, Nuclear Science &amp; Technology &middot; University of Ghana &middot; AFRA/IAEA Fellow</span>
  <span class="ids"><a href="{ORCID}" rel="noopener" target="_blank">ORCID</a><a href="{RG}" rel="noopener" target="_blank">ResearchGate</a><a href="{CV}">CV on request</a></span>
</div></div>
<header class="header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Home — Elie Mweze Biayi">{LOGO}
      <span><span class="brand__name">Elie Mweze Biayi</span><span class="brand__role">Nuclear Science &amp; Technology</span></span></a>
    <button class="nav-toggle" id="navToggle" aria-controls="nav" aria-expanded="false" aria-label="Open menu">{I['menu']}</button>
    <nav class="nav" id="nav" aria-label="Main">
{links}
      <a href="contact.html" class="nav__cta"{cta_cur}>Contact</a>
    </nav>
  </div>
</header>
<main id="main">
"""

FOOTER = f"""</main>
<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div>
        <h4>Elie Mweze Biayi</h4>
        <p>MPhil researcher in Nuclear Science &amp; Technology (University of Ghana) and AFRA/IAEA fellow. Reactor kinetics, neutronic analysis, reactor design and nuclear fuel materials &mdash; with OpenMC and MCNP on the TRICO&nbsp;II / TRIGA Mark&nbsp;II reactor.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul><li><a href="research.html">Publications</a></li><li><a href="education.html">Education</a></li><li><a href="experience.html">Experience</a></li><li><a href="awards.html">Honours &amp; training</a></li><li><a href="contact.html">Contact</a></li></ul>
      </div>
      <div>
        <h4>Scholarly profiles</h4>
        <ul><li><a href="{ORCID}" rel="noopener" target="_blank">ORCID 0009-0008-4173-3661</a></li><li><a href="{RG}" rel="noopener" target="_blank">ResearchGate</a></li><li><a href="{SSRN_AUTHOR}" rel="noopener" target="_blank">SSRN author page</a></li><li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li></ul>
      </div>
    </div>
    <div class="footer__bottom"><span>&copy; <span id="yr">2026</span> Elie Mweze Biayi. All rights reserved.</span><span>Last updated: December 2026</span></div>
  </div>
</footer>
</body>
</html>
"""

def pagehead(eyebrow, h1, lede, crumb):
    return f"""<section class="pagehead">
  {CORE_ART}
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</div>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>
"""

def page(fname, title, desc, body):
    html = head(title, desc, fname) + header(fname) + body + FOOTER
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)

# ---------------------------------------------------------------- publication data
TOPICS = {
    "kinetics": "Reactor kinetics",
    "neutronics": "Neutronic analysis",
    "design": "Reactor design &amp; safety",
    "materials": "Nuclear materials &amp; fuel",
    "collab": "Interdisciplinary collaboration",
}

ME = '<span class="me">E. Mweze Biayi</span>'

MEB = '<span class="me">E. Biayi Mweze</span>'

PUBS = [
  # ---------------- I. Core domain: Nuclear Science & Technology ----------------
  dict(id="jnm2027", sort="2027-01", group="core", kind="journal", year="2027", when="Vol. 635", new=True,
       title="Study of the Mechanical, Thermoelastic, and Thermodynamic Properties of B<sub>4</sub>C, B, Cd, and GaAs as Potential Neutron-Absorbing Materials for the Control Rods of the TRICO II Research Reactor",
       authors=f"{ME}, J. Muswema Lunguya, T. Koku Kukedi, D. Kom&rsquo;bele Gelembo, G. Ekoko Bakambo",
       venue="<em>Journal of Nuclear Materials</em> (Elsevier), vol. 635, art. 157281, 2027. doi: 10.1016/j.jnucmat.2026.157281",
       abs="A comparative study of four candidate neutron absorbers (boron carbide, elemental boron, cadmium and gallium arsenide) for the TRICO&nbsp;II control rods, assessing the mechanical, thermoelastic and thermodynamic properties that decide whether an absorber can withstand reactor service.",
       topics=["materials", "design"], peer=True,
       links=[("DOI", "https://doi.org/10.1016/j.jnucmat.2026.157281")],
       bib="""@article{MwezeBiayi2027Absorbers,
  author  = {Mweze Biayi, Elie and Muswema Lunguya, J{\\'e}r{\\'e}mie and Koku Kukedi, Thierry and Kom'bele Gelembo, Dieudonn{\\'e} and Ekoko Bakambo, Gracien},
  title   = {Study of the mechanical, thermoelastic, and thermodynamic properties of {B$_4$C}, {B}, {Cd}, and {GaAs} as potential neutron-absorbing materials for the control rods of the {TRICO II} research reactor},
  journal = {Journal of Nuclear Materials},
  volume  = {635},
  pages   = {157281},
  year    = {2027},
  doi     = {10.1016/j.jnucmat.2026.157281}
}"""),
  dict(id="anucene2027", sort="2027-03", group="core", kind="journal", year="2027", when="Vol. 243", new=True,
       title="Void Reactivity Coefficient of the TRICO II (TRIGA Mark II) Reactor: A Monte Carlo Study with OpenMC for Two Historical Core Configurations",
       authors=f"{ME}, J. Muswema Lunguya, M. Kapela Ndofunsu, T. Koku Kukedi, D. Kom&rsquo;bele Gelembo, G. Ekoko Bakambo",
       venue="<em>Annals of Nuclear Energy</em> (Elsevier), vol. 243, art. 112997, 2027. doi: 10.1016/j.anucene.2026.112997",
       abs="The void coefficient, a fundamental safety parameter of water-moderated reactors, is quantified with OpenMC (ENDF/B-VIII.0) for the two historical TRICO&nbsp;II cores, CA (1972&ndash;1974) and CB (1974&ndash;2008). Voids are introduced around the fuel rods, the control-rod followers, the axial water gaps and the graphite reflector. The coefficient is negative and self-stabilising throughout the core, with the expected reversal only inside the control-rod absorber region.",
       topics=["neutronics", "design"], peer=True,
       links=[("DOI", "https://doi.org/10.1016/j.anucene.2026.112997"), ("Preprint (SSRN)", "https://doi.org/10.2139/ssrn.6805002")],
       bib="""@article{MwezeBiayi2027Void,
  author  = {Mweze Biayi, Elie and Muswema Lunguya, J{\\'e}r{\\'e}mie and Kapela Ndofunsu, Mehmet and Koku Kukedi, Thierry and Kom'bele Gelembo, Dieudonn{\\'e} and Ekoko Bakambo, Gracien},
  title   = {Void reactivity coefficient of the {TRICO II} ({TRIGA Mark II}) reactor: a {Monte Carlo} study with {OpenMC} for two historical core configurations},
  journal = {Annals of Nuclear Energy},
  volume  = {243},
  pages   = {112997},
  year    = {2027},
  doi     = {10.1016/j.anucene.2026.112997}
}"""),
  dict(id="ssrn-enrich", sort="2026-06-12", group="core", kind="preprint", year="2026", when="12 Jun", new=True,
       title="Determination and Validation of an Empirical Formula for k<sub>eff</sub> Variation as a Function of <sup>235</sup>U Enrichment in the TRICO II Reactor",
       authors=f"{ME}, L. Muswema, D. Gelembo Kom&rsquo;ebele, H. Beya, G. Bakambo Ekoko",
       venue="<em>SSRN preprint</em> 6926603, 2026. doi: 10.2139/ssrn.6926603",
       abs="Building on a validated OpenMC model of TRICO&nbsp;II, k<sub>eff</sub> is computed at 21 enrichment levels from 5% to 98% <sup>235</sup>U. Nine functional forms are compared using training RMSE, leave-one-out cross-validation and the Akaike Information Criterion. A 7th-order polynomial fits best (R&sup2; = 0.9999), giving operators a quick, validated estimate when a full transport simulation is not at hand.",
       topics=["design", "materials", "neutronics"],
       links=[("DOI", "https://doi.org/10.2139/ssrn.6926603")],
       bib="""@misc{BiayiMweze2026Enrichment,
  author       = {Biayi Mweze, Elie and Muswema, Lunguya and Gelembo Kom'ebele, Dieudonn{\\'e} and Beya, H{\\'e}ritier and Bakambo Ekoko, Gracien},
  title        = {Determination and Validation of an Empirical Formula for $k_{eff}$ Variation as a Function of $^{235}$U Enrichment in the {TRICO II} Reactor},
  year         = {2026},
  howpublished = {SSRN preprint 6926603},
  doi          = {10.2139/ssrn.6926603}
}"""),
  dict(id="ners2025", sort="2025-03-18", group="core", kind="journal", year="2025", when="18 Mar",
       title="Study of TRICO II Reactor Startup and Shutdown Operations Using the OpenMC Calculation Code",
       authors=f"{ME}, J. Muswema Lunguya, G. Ekoko Bakambo, D. Kom&rsquo;bele Gelembo",
       venue="<em>Journal of Nuclear Engineering and Radiation Science</em> (ASME), vol. 11, no. 3, art. 031501, 2025. doi: 10.1115/1.4067996",
       abs="Startup must make and keep the reactor critical, and shutdown must make it subcritical. An OpenMC model of TRICO&nbsp;II moves the four control rods (transient, safety, regulating and shim) along the core axis to simulate both operations, and compares the resulting reactivity with standard procedures. This avoids wasting resources on trial-and-error testing.",
       topics=["kinetics", "neutronics"], peer=True,
       links=[("DOI", "https://doi.org/10.1115/1.4067996")],
       bib="""@article{MwezeBiayi2025TRICO,
  author  = {Mweze Biayi, Elie and Muswema Lunguya, J{\\'e}r{\\'e}mie and Ekoko Bakambo, Gracien and Kom'bele Gelembo, Dieudonn{\\'e}},
  title   = {Study of {TRICO II} Reactor Startup and Shutdown Operations Using the {OpenMC} Calculation Code},
  journal = {Journal of Nuclear Engineering and Radiation Science},
  volume  = {11},
  number  = {3},
  pages   = {031501},
  year    = {2025},
  doi     = {10.1115/1.4067996}
}"""),
  # ---------------- Academic theses ----------------
  dict(id="thesis-dea", sort="2025", group="thesis", kind="thesis", year="2025", when="DEA",
       title="Influence of U-ZrH<sub>1.6</sub> Fuel Density on the Criticality Parameters of the TRICO II Reactor, Using MCNP and OpenMC",
       authors=f"{ME} &middot; Supervisor: Prof. J. Muswema Lunguya",
       venue="Diploma of Advanced Studies (DEA) thesis, University of Kinshasa, 2025",
       abs="Quantifies how the density of the uranium&ndash;zirconium-hydride fuel shifts k<sub>eff</sub> and related criticality parameters, cross-checked with two independent Monte Carlo codes.",
       topics=["materials", "neutronics", "design"], links=[]),
  dict(id="thesis-bac5", sort="2020", group="thesis", kind="thesis", year="2020", when="Bac+5",
       title="Modelling and Calculation of the Critical Parameters of the TRICO II Reactor with MCNP, Validated Against an Empirical Formula",
       authors=f"{ME} &middot; Supervisor: Prof. J. Muswema Lunguya",
       venue="Bachelor&rsquo;s (Bac+5) thesis in Nuclear Chemistry, University of Kinshasa, 2020",
       abs="A first full MCNP model of the reactor, with its computed critical parameters compared against an empirical reference.",
       topics=["neutronics", "design"], links=[]),
  # ---------------- II. Other collaborations ----------------
  dict(id="moringa", sort="2026-07-03", group="collab", kind="collab", year="2026", when="03 Jul",
       title="Caract&eacute;risation de nanoparticules d&rsquo;argent biosynth&eacute;tis&eacute;es &agrave; partir des feuilles de <i>Moringa oleifera</i> Lam. et &eacute;valuation de leurs applications photocatalytiques et antibact&eacute;riennes",
       authors=f"G. Niasa Mata, D. Bilasi Musengele, T. Ndonganzadi, {MEB}, F. Mulangala Muderhwa, P. Bulola Iyambe, P. Kavuna Mahuku, O. Nkole Mukonkole, D. Makinga Kandongo, L. Komanda Kalabo Kikontwe, J. K&rsquo;Ekuboni Malongwe, P. Maziana Disa-Disa, J. Lunguya Muswema, O. Muamba Mvele, G. Bakambo Ekoko",
       venue="<em>Revue Congolaise des Sciences &amp; Technologies</em>, vol. 5, no. 3, pp. 1073&ndash;1084, 2026 (in French). doi: 10.59228/rcst.026.v5.i3.306",
       abs="<em>Silver nanoparticles biosynthesised from Moringa oleifera leaves: characterisation, photocatalytic and antibacterial applications.</em> Green synthesis of Ag nanoparticles from an aqueous leaf extract rich in polyphenols and flavonoids. UV-Vis, XRD, FTIR, SEM, EDX and DSC/TGA show mostly spherical face-centred-cubic particles of 15&ndash;32&nbsp;nm, which are then tested for photocatalytic and antibacterial activity.",
       topics=["collab"], extra_topics=["Nanomaterials", "Photocatalysis", "Antibacterial"],
       links=[("DOI", "https://doi.org/10.59228/rcst.026.v5.i3.306")],
       bib="""@article{NiasaMata2026Moringa,
  author  = {Niasa Mata, G{\\'e}rard and Bilasi Musengele, Denis and Ndonganzadi, Tr{\\'e}sor and Biayi Mweze, Elie and Mulangala Muderhwa, Fifi and Bulola Iyambe, Prince and Kavuna Mahuku, Paul and Nkole Mukonkole, Odon and Makinga Kandongo, Didier and Komanda Kalabo Kikontwe, Louis and K'Ekuboni Malongwe, Joseph and Maziana Disa-Disa, Pascal and Lunguya Muswema, J{\\'e}r{\\'e}mie and Muamba Mvele, Omer and Bakambo Ekoko, Gracien},
  title   = {Caract{\\'e}risation de nanoparticules d'argent biosynth{\\'e}tis{\\'e}es {\\`a} partir des feuilles de \\textit{Moringa oleifera} {Lam.} et {\\'e}valuation de leurs applications photocatalytiques et antibact{\\'e}riennes},
  journal = {Revue Congolaise des Sciences \\& Technologies},
  volume  = {5},
  number  = {3},
  pages   = {1073--1084},
  year    = {2026},
  doi     = {10.59228/rcst.026.v5.i3.306}
}"""),
  dict(id="soils", sort="2026-09-30", group="collab", kind="collab", year="2026", when="30 Sep", new=True,
       title="Caract&eacute;risation physico-chimique par &eacute;tudes granulom&eacute;triques, g&eacute;ochimiques et min&eacute;ralogiques (granulom&eacute;trie laser, XRF, XRD) de sols de la ville de Mbanza-Ngungu pour leur utilisation dans un &eacute;comat&eacute;riau composite",
       authors=f"B. D. Ngesevua Lukuama <i>et al.</i>, including {MEB}",
       venue="<em>Revue Congolaise des Sciences &amp; Technologies</em>, vol. 5, no. 3, pp. 946&ndash;966, 2026 (in French). doi: 10.59228/rcst.026.v5.i3.297",
       abs="<em>Physicochemical characterisation of soils from Mbanza-Ngungu by laser granulometry, X-ray fluorescence and X-ray diffraction, for use in a composite eco-material.</em> Grain-size, geochemical and mineralogical analysis of local soils to assess their suitability as the base of a sustainable composite building material.",
       topics=["collab"], extra_topics=["Geochemistry", "XRD / XRF", "Eco-materials"],
       links=[("DOI", "https://doi.org/10.59228/rcst.026.v5.i3.297")]),
  dict(id="nio", sort="2026-05-30", group="collab", kind="collab", year="2026", when="30 May",
       title="Caract&eacute;risation des nanocristaux de NiO synth&eacute;tis&eacute;s par voie sol-gel en pr&eacute;sence de g&eacute;latine et application &agrave; la photod&eacute;gradation du bleu de m&eacute;thyl&egrave;ne",
       authors=f"P. Kavuna Mahuku <i>et al.</i>, including {MEB}",
       venue="<em>Revue Congolaise des Sciences &amp; Technologies</em>, vol. 5, no. 2, pp. 679&ndash;690, 2026 (in French). doi: 10.59228/rcst.026.v5.i2.277",
       abs="<em>NiO nanocrystals synthesised by a gelatin-assisted sol&ndash;gel route, applied to the photodegradation of methylene blue.</em> XRD, FTIR, UV-Vis, TGA/DTA, SEM and EDS confirm pure face-centred-cubic (bunsenite) NiO with a mean crystallite size of 24.6&nbsp;nm and a 2.53&nbsp;eV band gap, enabling visible-light photocatalysis of a model recalcitrant dye.",
       topics=["collab"], extra_topics=["Nanomaterials", "Photocatalysis"],
       links=[("DOI", "https://doi.org/10.59228/rcst.026.v5.i2.277")]),
  dict(id="tio2", sort="2024-05-15", group="collab", kind="collab", year="2024", when="15 May",
       title="&Eacute;valuation de l&rsquo;effet bactéricide des nanostructures &laquo;&nbsp;sol-gel&nbsp;&raquo; de TiO<sub>2</sub> intrins&egrave;que et Ag-TiO<sub>2</sub> dop&eacute; sur <i>Escherichia coli</i>, <i>Pseudomonas aeruginosa</i> et <i>Staphylococcus aureus</i>",
       authors=f"D. Musengele, J. Muswema, P. Lohohola, O. Mvele, J. Malongwe, P. Disa-Disa, J. Kayembe, T. Ndonganzadi, {ME.replace('E. Mweze Biayi','E. Mweze')}, L. Mbinza, F. Muderhwa, C. Musengele, C. Mbundu, G. Mbusa, G. Ekoko",
       venue="<em>Journal Africain des Sciences</em>, vol. 1, no. 2, pp. 157&ndash;169, 2024 (in French). doi: 10.70237/jafrisci.2024.v1.i2.16",
       abs="<em>Bactericidal effect of sol&ndash;gel intrinsic TiO<sub>2</sub> and Ag-doped TiO<sub>2</sub> nanostructures.</em> Nanocrystals at several dopant concentrations are tested by microdilution against <i>S.&nbsp;aureus</i> (Gram+), <i>E.&nbsp;coli</i> and <i>P.&nbsp;aeruginosa</i> (Gram&minus;), with ciprofloxacin as reference. Undoped TiO<sub>2</sub> shows no bactericidal effect, while silver doping produces antibacterial activity.",
       topics=["collab"], extra_topics=["Nanomaterials", "Antibacterial"],
       links=[("DOI", "https://doi.org/10.70237/jafrisci.2024.v1.i2.16")],
       bib="""@article{Musengele2024TiO2,
  author  = {Musengele, Denis and Muswema, J{\\'e}r{\\'e}mie and Lohohola, Pierre and Mvele, Omer and Malongwe, Joseph and Disa-Disa, Pascal and Kayembe, Jean and Ndonganzadi, Tr{\\'e}sor and Mweze, Elie and Mbinza, Lydie and Muderhwa, Fifi and Musengele, Charles and Mbundu, Cyprien and Mbusa, Gr{\\'e}goire and Ekoko, Gracien},
  title   = {{\\'E}valuation de l'effet bact{\\'e}ricide des nanostructures ``sol-gel'' de {TiO$_2$} intrins{\\`e}que et {Ag-TiO$_2$} dop{\\'e} sur \\textit{Escherichia coli}, \\textit{Pseudomonas aeruginosa} et \\textit{Staphylococcus aureus}},
  journal = {Journal Africain des Sciences},
  volume  = {1},
  number  = {2},
  pages   = {157--169},
  year    = {2024},
  doi     = {10.70237/jafrisci.2024.v1.i2.16}
}"""),
]


CURRENT = dict(
    title="Assessing the Restart and Sustainability of the TRICO II Reactor Using High-Fidelity Monte Carlo Tools",
    inst="School of Nuclear and Allied Sciences, University of Ghana",
    funding="AFRA/IAEA Fellowship",
    sup=("Dr. Emmanuel Kwesi Boafo<span class=\"aff\">University of Ghana, School of Nuclear and Allied Sciences (UG-SNAS); Ghana Atomic Energy Commission (GAEC)</span>"
         "Prof. J&eacute;r&eacute;mie Muswema Lunguya<span class=\"aff\">University of Kinshasa (UNIKIN); Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique / Centre R&eacute;gional d&rsquo;&Eacute;tudes Nucl&eacute;aires de Kinshasa (CGEA/CREN-K)</span>"),
)

KIND_BADGE = {"journal": '<span class="badge badge--journal">Journal article</span>',
              "preprint": '<span class="badge badge--preprint">Preprint</span>',
              "thesis": '<span class="badge badge--thesis">Thesis</span>',
              "collab": '<span class="badge badge--collab">Co-authored article</span>'}


def current_block(full=True):
    c = CURRENT
    return f'''<article class="cur reveal">
  <div class="cur__top"><span class="badge badge--new">In progress &middot; 2025&ndash;2027</span><span class="badge">MPhil research proposal</span></div>
  <h3 class="cur__title">{c["title"]}</h3>
  <ul class="kv" style="margin-top:.4rem">
    <li><span>Institution</span><b>{c["inst"]}</b></li>
    <li><span>Funding</span><b>{c["funding"]}</b></li>
    <li><span>Supervisors</span><b>{c["sup"]}</b></li>
  </ul>
</article>'''

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def render_pub(p, compact=False):
    meta = KIND_BADGE[p["kind"]]
    if p.get("peer"): meta += ' <span class="badge badge--peer">Peer-reviewed</span>'
    if p.get("new"): meta += ' <span class="badge badge--new">New</span>'
    topics = "".join(f'<span class="topic" data-t="{t}">{TOPICS[t]}</span>' for t in p["topics"])
    topics += "".join(f'<span class="topic">{t}</span>' for t in p.get("extra_topics", []))
    title = p["title"]
    if p["links"]:
        title = f'<a href="{p["links"][0][1]}" rel="noopener" target="_blank">{title}</a>'
    acts = "".join(f'<a class="act" href="{u}" rel="noopener" target="_blank">{I["ext"]} {l}</a>' for l, u in p["links"])
    bib = ""
    if p.get("bib") and not compact:
        bid = "bib-" + p["id"]
        acts += f'<button class="act" type="button" data-bib="{bid}" aria-expanded="false" aria-controls="{bid}">{I["quote"]}<span> Cite (BibTeX)</span></button>'
        bib = f'<pre class="bib" id="{bid}" hidden>{esc(p["bib"])}</pre>'
    abs_ = "" if compact else f'<p class="pub__abs">{p["abs"]}</p>'
    topics_html = "" if compact else f'<div class="pub__topics">{topics}</div>'
    return f"""<li class="pub" data-topics="{' '.join(p['topics'])}">
  <div class="pub__year">{p['year']}<small>{p['when']}</small></div>
  <div>
    <div class="pub__meta">{meta}</div>
    <h3 class="pub__title">{title}</h3>
    <p class="pub__authors">{p['authors']}</p>
    <p class="pub__venue">{p['venue']}</p>
    {abs_}
    {topics_html}
    <div class="pub__actions">{acts}</div>
    {bib}
  </div>
</li>"""

def count(topic):
    return sum(1 for p in PUBS if topic in p["topics"])

N_JOURNAL = sum(1 for p in PUBS if p["kind"] == "journal")
N_PREPRINT = sum(1 for p in PUBS if p["kind"] == "preprint")
N_COLLAB = sum(1 for p in PUBS if p["kind"] == "collab")
N_PAPERS = N_JOURNAL + N_PREPRINT + N_COLLAB

SEMINARS = [
  ("13 Jan 2025", "Neutron imaging", "How neutrons can &ldquo;see&rdquo; inside materials that X-rays cannot &mdash; principles and applications.", "Scientific seminar, Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique (CGEA), Kinshasa"),
  ("08 Aug 2024", "Start-up &amp; shutdown operations of TRICO&nbsp;II with OpenMC", "The operational study of the reactor and the simulation workflow behind it.", "University of Kinshasa &mdash; Nuclear Chemistry Unit"),
  ("27 Feb 2024", "Verification &amp; validation of OpenMC and MCNP", "Cross-checking two independent codes on a full 3D model of the CGEA/CREN-K TRIGA Mark&nbsp;II.", "University of Kinshasa &mdash; Nuclear Chemistry Unit"),
  ("24 May 2023", "OpenMC: a panoramic overview &amp; first simulation", "An introduction to OpenMC for a general scientific audience, demonstrated on a TRIGA Mark&nbsp;II model.", "Scientific seminar, CGEA, Kinshasa"),
]

def talks_html():
    return '<ul class="talks">' + "".join(
        f'<li class="talk reveal"><time>{d}</time><div><h3>{t}</h3><p>{a}</p><p class="where">{w}</p></div></li>'
        for d, t, a, w in SEMINARS) + "</ul>"

# ================================================================= HOME
def build_index():
    selected = sorted([p for p in PUBS if p["group"] == "core"], key=lambda p: p["sort"], reverse=True)
    collab_sel = sorted([p for p in PUBS if p["group"] == "collab"], key=lambda p: p["sort"], reverse=True)
    body = f"""<section class="hero">
  <div class="wrap hero__grid">
    <aside class="profile">
      <div class="profile__img"><img src="{PORTRAIT}" alt="Portrait of Elie Mweze Biayi" width="600" height="600" /></div>
      <div>
        <div class="profile__name">Elie Mweze Biayi</div>
        <p class="profile__title">MPhil Researcher, Nuclear Science &amp; Technology<br />AFRA/IAEA Fellow</p>
        <ul class="profile__list">
          <li>{I['uni']}<span>University of Ghana, Accra</span></li>
          <li>{I['pin']}<span>From Kinshasa, DR Congo</span></li>
          <li>{I['mail']}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{I['orcid']}<a href="{ORCID}" rel="noopener" target="_blank">0009-0008-4173-3661</a></li>
          <li>{I['rg']}<a href="{RG}" rel="noopener" target="_blank">ResearchGate</a></li>
          <li>{I['ssrn']}<a href="{SSRN_AUTHOR}" rel="noopener" target="_blank">SSRN author page</a></li>
          <li>{I['li']}<a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li>
          <li>{I['cv']}<a href="{CV}">CV available on request</a></li>
        </ul>
      </div>
    </aside>

    <div class="intro">
      <span class="eyebrow">Reactor physics &middot; Monte Carlo neutronics</span>
      <h1>Modelling research reactors to make nuclear energy <em>safer</em> and better understood.</h1>
      <p class="lead">I am a nuclear scientist working on reactor kinetics, neutronic analysis, reactor design and nuclear materials, with work published in <i>Annals of Nuclear Energy</i>, the <i>Journal of Nuclear Materials</i> and the ASME <i>Journal of Nuclear Engineering and Radiation Science</i>.</p>
      <p>My work centres on the TRICO&nbsp;II (TRIGA Mark&nbsp;II) research reactor of the Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique in Kinshasa: start-up and shutdown behaviour, void reactivity feedback, neutron-absorbing materials for its control rods, and how fuel density and <sup>235</sup>U enrichment drive criticality. My main tools are the Monte Carlo codes OpenMC and MCNP (MCNP6.3). I am currently an MPhil candidate in Nuclear Sciences and Technology (Nuclear Engineering option) at the University of Ghana on an AFRA/IAEA fellowship, where my thesis research continues to focus on the TRICO&nbsp;II reactor.</p>
      <div class="btns">
        <a href="research.html" class="btn btn--primary">Publications {I['arrow']}</a>
        <a href="{CV}" class="btn btn--ghost">{I['mail']} Request my CV</a>
      </div>

      <div class="stats">
        <div><b>{N_PAPERS}</b><span>Publications</span></div>
        <div><b>{N_JOURNAL}</b><span>Nuclear journal articles</span></div>
        <div><b>{N_COLLAB}</b><span>Collaborative articles</span></div>
        <div><b>{len(SEMINARS)}</b><span>Seminars given</span></div>
      </div>

      <div class="block">
        <h2>Current research</h2>
        {current_block(full=False)}
      </div>

      <div class="block">
        <h2>Research interests</h2>
        <ul class="interests">
          <li><span class="dot" style="--c:var(--t-kin)"></span><div><b>Reactor kinetics</b>Start-up, shutdown and time-dependent reactivity of research reactors.</div></li>
          <li><span class="dot" style="--c:var(--t-neu)"></span><div><b>Neutronic analysis</b>Monte Carlo transport, k<sub>eff</sub>, reactivity coefficients, code V&amp;V.</div></li>
          <li><span class="dot" style="--c:var(--t-des)"></span><div><b>Reactor design &amp; safety</b>Core configurations, enrichment studies and inherent feedback.</div></li>
          <li><span class="dot" style="--c:var(--t-mat)"></span><div><b>Nuclear materials &amp; fuel</b>Neutron-absorber materials for control rods, U-ZrH fuel density and enrichment.</div></li>
        </ul>
      </div>

      <div class="block">
        <h2>News</h2>
        <ul class="news">
          <li><time>2026</time><div>Paper on <b>neutron-absorbing materials for the TRICO&nbsp;II control rods</b> (B<sub>4</sub>C, B, Cd, GaAs) accepted in the <i>Journal of Nuclear Materials</i>. <a href="research.html#publications">Read</a></div></li>
          <li><time>2026</time><div>The <b>void reactivity coefficient</b> study of TRICO&nbsp;II is now published in <i>Annals of Nuclear Energy</i>. <a href="research.html#publications">Read</a></div></li>
          <li><time>Sep 2026</time><div>Co-authored an article on <b>Mbanza-Ngungu soils for composite eco-materials</b> (XRD, XRF, laser granulometry) in the <i>Revue Congolaise des Sciences &amp; Technologies</i>. <a href="research.html#collaborations">See</a></div></li>
          <li><time>Jul 2026</time><div>Completed the <b>IEEE-NPSS Nuclear Engineering Summer School</b> (18 Professional Development Hours). <a href="awards.html#summer-school">Details</a></div></li>
          <li><time>Jul 2026</time><div>Co-authored an article on <b>biosynthesised silver nanoparticles</b> in the <i>Revue Congolaise des Sciences &amp; Technologies</i>. <a href="research.html#collaborations">See</a></div></li>
          <li><time>Jun 2026</time><div>New preprint on an <b>empirical k<sub>eff</sub>&ndash;enrichment formula</b> for TRICO&nbsp;II. <a href="research.html#publications">Read</a></div></li>
          <li><time>May 2026</time><div>Co-authored an article on <b>NiO nanocrystals for photocatalysis</b> in the <i>Revue Congolaise des Sciences &amp; Technologies</i>. <a href="research.html#collaborations">See</a></div></li>
          <li><time>Dec 2025</time><div>Started the <b>MPhil in Nuclear Science &amp; Technology</b> at the University of Ghana as an AFRA/IAEA fellow.</div></li>
          <li><time>Mar 2025</time><div>Paper on TRICO&nbsp;II start-up and shutdown published in the <i>Journal of Nuclear Engineering and Radiation Science</i>.</div></li>
        </ul>
      </div>

      <div class="block">
        <h2>Selected publications</h2>
        <ul class="pubs">
          {''.join(render_pub(p, compact=True) for p in selected)}
        </ul>
        <p style="margin-top:1rem"><a href="research.html">All publications, theses and talks &rarr;</a></p>
      </div>

      <div class="block">
        <h2>Interdisciplinary collaborations</h2>
        <p class="muted" style="margin-top:-.4rem">Co-authored articles with chemistry and materials-science colleagues at the University of Kinshasa: nanomaterials, photocatalysis, antibacterial applications and geomaterials.</p>
        <ul class="pubs">
          {''.join(render_pub(p, compact=True) for p in collab_sel)}
        </ul>
        <p style="margin-top:1rem"><a href="research.html#collaborations">All interdisciplinary collaborations &rarr;</a></p>
      </div>
    </div>
  </div>
</section>
"""
    page("index.html", "Elie Mweze Biayi — Nuclear Science & Technology",
         "Elie Mweze Biayi — nuclear scientist and MPhil researcher (University of Ghana, AFRA/IAEA fellow) working on reactor kinetics, neutronic analysis, reactor design and nuclear fuel materials with OpenMC and MCNP.",
         body)

# ================================================================= RESEARCH
def build_research():
    core = [p for p in PUBS if p["group"] == "core"]
    theses = [p for p in PUBS if p["group"] == "thesis"]
    collab = [p for p in PUBS if p["group"] == "collab"]
    area = lambda key, icon, title, text: f'''<button class="area" type="button" data-filter="{key}" aria-pressed="false">
      <span class="n">{count(key)}</span>{I[icon]}<h3>{title}</h3><p>{text}</p></button>'''
    body = pagehead("Research", "Research &amp; publications",
        "My work is in nuclear science and technology, in four connected areas: reactor kinetics, neutronic analysis, reactor design and nuclear fuel materials. Outside that field I also contribute to interdisciplinary collaborations. Every item below is classified so you can filter by area.",
        "Research")
    body += f"""<section class="section">
  <div class="wrap">
    <div id="current" class="section__head"><div><span class="eyebrow">Current research</span><h2>MPhil project, University of Ghana</h2></div></div>
    {current_block(full=True)}

    <div class="section__head" style="margin-top:3rem"><div><span class="eyebrow">Core domain</span><h2>Nuclear Science &amp; Technology &mdash; research areas</h2>
      <p>Choose an area to filter the publications and theses below.</p></div></div>
    <div class="areas">
      {area("kinetics", "a_kin", "Reactor kinetics", "Start-up, shutdown and time-dependent reactivity behaviour.")}
      {area("neutronics", "a_neu", "Neutronic analysis", "Monte Carlo transport with OpenMC &amp; MCNP: k<sub>eff</sub>, reactivity coefficients, V&amp;V.")}
      {area("design", "a_des", "Reactor design &amp; safety", "Core configurations, enrichment and inherent safety feedback.")}
      {area("materials", "a_mat", "Nuclear materials &amp; fuel", "Control-rod absorbers (B<sub>4</sub>C, B, Cd, GaAs), U-ZrH fuel density and <sup>235</sup>U enrichment.")}
    </div>

    <div class="filterbar" role="group" aria-label="Filter publications">
      <span class="lbl">Filter</span>
      <button class="chip" type="button" data-filter="all" aria-pressed="true">All</button>
      <button class="chip" type="button" data-filter="kinetics" aria-pressed="false">Reactor kinetics</button>
      <button class="chip" type="button" data-filter="neutronics" aria-pressed="false">Neutronic analysis</button>
      <button class="chip" type="button" data-filter="design" aria-pressed="false">Reactor design</button>
      <button class="chip" type="button" data-filter="materials" aria-pressed="false">Nuclear materials</button>
      <button class="chip" type="button" data-filter="collab" aria-pressed="false">Collaborations</button>
      <span class="muted" id="filterStatus" aria-live="polite" style="font-size:.85rem;margin-left:.4rem"></span>
    </div>

    <div class="domain" id="publications" data-pubgroup>
      <div class="domain__head">
        <div><span class="eyebrow">I &middot; Core domain</span>
          <h2>Nuclear Science &amp; Technology</h2>
          <p>Peer-reviewed articles (Elsevier, ASME) and an open preprint on the TRICO&nbsp;II / TRIGA Mark&nbsp;II research reactor: its kinetics, neutronics, safety and materials.</p></div>
        <div class="btns"><span class="badge badge--journal">{N_JOURNAL} journal articles</span><span class="badge badge--preprint">{N_PREPRINT} preprint</span></div>
      </div>
      <ul class="pubs">
        {''.join(render_pub(p) for p in sorted(core, key=lambda p: p['sort'], reverse=True))}
      </ul>
      <p class="empty-note">No journal article or preprint in this area yet. See the theses below.</p>
    </div>

    <div class="domain" id="theses" data-pubgroup>
      <div class="domain__head">
        <div><span class="eyebrow">I &middot; Core domain</span>
          <h2>Academic theses</h2>
          <p>Research theses at the University of Kinshasa that laid the groundwork for the papers above.</p></div>
      </div>
      <ul class="pubs">
        {''.join(render_pub(p) for p in theses)}
      </ul>
      <p class="empty-note">No thesis in this area.</p>
    </div>

    <div class="domain domain--collab" id="collaborations" data-pubgroup>
      <div class="domain__head">
        <div><span class="eyebrow">II &middot; Other collaborations</span>
          <h2>Interdisciplinary collaborations</h2>
          <p>Co-authored work outside reactor physics with colleagues in chemistry and materials science at the University of Kinshasa: nanomaterials, photocatalysis, antibacterial applications and geomaterials.</p></div>
        <div class="btns"><span class="badge badge--collab">{N_COLLAB} articles</span></div>
      </div>
      <ul class="pubs">
        {''.join(render_pub(p) for p in sorted(collab, key=lambda p: p['sort'], reverse=True))}
      </ul>
      <p class="empty-note">No collaboration in this area.</p>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head"><div><span class="eyebrow">Talks</span><h2>Seminars &amp; presentations</h2>
      <p>Talks given to scientific and student audiences in Kinshasa.</p></div></div>
    {talks_html()}
    <div class="callout">
      <div><h3>Full, citable record</h3><p>DOIs and the latest items are indexed on my scholarly profiles.</p></div>
      <div class="btns">
        <a class="btn btn--ghost" href="{RG_RESEARCH}" rel="noopener" target="_blank">ResearchGate {I['ext']}</a>
        <a class="btn btn--ghost" href="{ORCID}" rel="noopener" target="_blank">ORCID {I['ext']}</a>
        <a class="btn btn--ghost" href="{SSRN_AUTHOR}" rel="noopener" target="_blank">SSRN {I['ext']}</a>
      </div>
    </div>
  </div>
</section>
"""
    page("research.html", "Research & Publications — Elie Mweze Biayi",
         "Publications of Elie Mweze Biayi, classified by area: reactor kinetics, neutronic analysis, reactor design and nuclear materials (TRICO II / TRIGA Mark II, OpenMC, MCNP), plus interdisciplinary collaborations, theses and seminars.",
         body)

# ================================================================= ABOUT
def build_about():
    body = pagehead("About", "From a curiosity about the atom to the core of a reactor",
        "A short story of how chemistry became nuclear chemistry, and nuclear chemistry became reactor physics.", "About")
    body += f"""<section class="section">
  <div class="wrap two">
    <div class="prose reveal">
      <p>My fascination with nuclear physics began not in a classroom, but with a deep curiosity about the fundamental forces that power our universe. That curiosity carried me from the Complexe Scolaire de Bunia to nuclear-reactor research at the University of Kinshasa.</p>
      <p>My path started with a BSc in Chemistry-Biology, where I first learned to handle and measure radioactive isotopes such as I-131. That hands-on experience made me want to go deeper. I then earned a Bachelor&rsquo;s degree in Nuclear Chemistry, where I built my first computational model of a nuclear reactor with MCNP. That was the moment simulation became my craft.</p>
      <blockquote>&ldquo;I don&rsquo;t just want to read about reactors &mdash; I want to model them, validate them, and help make them safer.&rdquo;</blockquote>
      <p>That passion for modelling matured through a series of internships at the Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique (CGEA). I was not only learning theory: I wrote Python tools to analyse burnup data and optimised core configurations for the TRICO&nbsp;II reactor, while teaching the next generation as a Teaching Assistant.</p>
      <p>Today I am pursuing an MPhil in Nuclear Sciences and Technology (Nuclear Engineering option) at the University of Ghana as an AFRA/IAEA fellow. My thesis research continues to focus on the TRICO&nbsp;II reactor. In 2026 I also completed the IEEE-NPSS Nuclear Engineering Summer School. My next step is a PhD in nuclear engineering. I am driven by the challenge of making nuclear energy safer and more efficient, with one goal in view: to become a leading research engineer for the next generation of nuclear technology.</p>
    </div>
    <aside class="card reveal">
      <h3>At a glance</h3>
      <ul class="kv">
        <li><span>Based in</span><b>Accra, Ghana</b></li>
        <li><span>From</span><b>Kinshasa, DR Congo</b></li>
        <li><span>Position</span><b>MPhil candidate (Nuclear Eng.)</b></li>
        <li><span>Institution</span><b>University of Ghana</b></li>
        <li><span>Funding</span><b>AFRA/IAEA fellowship</b></li>
        <li><span>Reactor</span><b>TRICO&nbsp;II / TRIGA Mk&nbsp;II</b></li>
        <li><span>Codes</span><b>OpenMC &middot; MCNP</b></li>
        <li><span>Languages</span><b>FR &middot; Lingala &middot; Swahili &middot; EN</b></li>
      </ul>
      <div class="btns" style="margin-top:1.2rem"><a class="btn btn--primary" href="{CV}">Request my CV {I['arrow']}</a></div>
    </aside>
  </div>
</section>
"""
    page("about.html", "About — Elie Mweze Biayi",
         "The story of Elie Mweze Biayi: from chemistry and I-131 gamma spectroscopy to Monte Carlo modelling of the TRICO II research reactor, and an MPhil at the University of Ghana.",
         body)

# ================================================================= EDUCATION
def tl(when, sub, title, org, paras, current=False):
    th = ' class="thesis"'
    ps = "".join(f"<p{th if p.startswith('Thesis:') else ''}>{p}</p>" for p in paras)
    return f"""<li class="tl reveal{' is-current' if current else ''}"><div class="tl__when">{when}<span>{sub}</span></div>
  <div class="tl__body"><h3>{title}</h3><p class="tl__org">{org}</p>{ps}</div></li>"""

def build_education():
    body = pagehead("Education", "Education &amp; research training",
        "Each step narrowed the focus: from chemistry, to nuclear chemistry, to reactor physics and simulation.", "Education")
    body += f"""<section class="section">
  <div class="wrap">
    <h2 class="rule-title">Degrees</h2>
    <ul class="timeline">
      {tl("12/2025 &ndash; present", "Accra, Ghana", "MPhil, Nuclear Sciences and Technology (Nuclear Engineering option)", "School of Nuclear and Allied Sciences, University of Ghana &middot; AFRA/IAEA fellowship",
          ["Supervisors: Dr. Emmanuel Kwesi Boafo (University of Ghana, School of Nuclear and Allied Sciences, UG-SNAS; Ghana Atomic Energy Commission, GAEC) and Prof. J&eacute;r&eacute;mie Muswema Lunguya (University of Kinshasa, UNIKIN; Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique / Centre R&eacute;gional d&rsquo;&Eacute;tudes Nucl&eacute;aires de Kinshasa, CGEA/CREN-K).",
           "Thesis (in progress): Assessing the restart and sustainability of the TRICO&nbsp;II reactor using high-fidelity Monte Carlo tools."], True)}
      {tl("11/2022 &ndash; 11/2025", "Kinshasa, DRC", "Diploma of Advanced Studies (DEA)", "University of Kinshasa &middot; Supervisor: Prof. J. Muswema",
          ["Research on how fuel choices determine whether a reactor can sustain a chain reaction, which matters for both design and safety.",
           "Thesis: Influence of U-ZrH<sub>1.6</sub> density on the criticality parameters of the TRICO&nbsp;II reactor, using MCNP and OpenMC."])}
      {tl("2019 &ndash; 2020", "Kinshasa, DRC", "Bachelor&rsquo;s degree, Nuclear Chemistry (Bac+5)", "University of Kinshasa &middot; Supervisor: Prof. J. Muswema",
          ["A first full reactor model, and a first experience of checking a simulation against theory instead of trusting it blindly.",
           "Thesis: Modelling and calculation of the critical parameters of the TRICO&nbsp;II reactor with MCNP, validated against an empirical formula."])}
      {tl("2017 &ndash; 2018", "Kinshasa, DRC", "Graduate in Chemistry (Bac+3)", "University of Kinshasa &middot; Supervisors: Prof. J. Muswema &amp; Mr H. Kadima",
          ["A first experience of gamma spectroscopy, where measuring an isotope mattered for human health.",
           "Thesis: Assay of I-131 by gamma spectroscopy and its importance for diagnosing thyroid disorders."])}
      {tl("2014 &ndash; 2015", "Bunia, DRC", "Bachelor of Science, Chemistry-Biology", "Complexe Scolaire de Bunia",
          ["The scientific foundation the rest of the path was built on."])}
    </ul>

    <h2 class="rule-title">Professional training</h2>
    <ul class="timeline">
      {tl("17 Jul 2026", "IEEE &middot; NPSS", "IEEE-NPSS Nuclear Engineering Summer School", "IEEE Nuclear &amp; Plasma Sciences Society &middot; IEEE Continuing Education",
          ['Certificate of completion, 18 Professional Development Hours (PDH). <a href="awards.html#summer-school">View certificate &rarr;</a>'], True)}
      {tl("Nov 2024", "Vienna (online)", "AI for innovative reactor design", "International Atomic Energy Agency (IAEA)",
          ["Technical meeting on using artificial-intelligence analysis to accelerate evolutionary and innovative reactor designs."])}
      {tl("Jun 2024", "Algiers, Algeria", "Advanced applications of neutron imaging", "IAEA &middot; COMENA/CRND",
          ["Regional training course on advanced neutron-imaging techniques."])}
    </ul>
  </div>
</section>
"""
    page("education.html", "Education — Elie Mweze Biayi",
         "Education of Elie Mweze Biayi: MPhil Nuclear Science & Technology (University of Ghana), DEA and Bachelor in Nuclear Chemistry (University of Kinshasa), and professional training with IEEE-NPSS and the IAEA.",
         body)

# ================================================================= EXPERIENCE
def build_experience():
    body = pagehead("Experience", "Professional experience",
        "Internships, a research stay and teaching: where theory became working models and working code.", "Experience")
    body += f"""<section class="section">
  <div class="wrap">
    <ul class="timeline">
      {tl("04/2021 &ndash; 10/2025", "Kinshasa, DRC", "Teaching Assistant", "University of Kinshasa",
          ["Supervised student practical work in the Computational Nuclear Chemistry and Computational Chemistry-Physics laboratory, and learned to explain hard ideas simply."])}
      {tl("05/2025 &ndash; 08/2025", "Kinshasa, DRC", "Intern &mdash; Python for burnup analysis", "Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique (CGEA)",
          ["Built a Python descriptor that parses MCNP burnup output files, turning slow manual reading into fast, repeatable processing."])}
      {tl("10/2024 &ndash; 01/2025", "Kinshasa, DRC", "Intern &mdash; Core optimisation", "CGEA",
          ["Optimisation modelling and simulation of the TRIGA&nbsp;II core configuration using OpenMC and MCNP."])}
      {tl("04/2024 &ndash; 07/2024", "Kinshasa, DRC", "Intern &mdash; Reactor modelling", "CGEA",
          ["Modelled the CGEA TRIGA Mark&nbsp;II reactor in MCNP: geometry, materials and validation."])}
      {tl("09/2023 &ndash; 12/2023", "Kinshasa, DRC", "Intern &mdash; Reactor modelling", "CGEA",
          ["Developed the first MCNP representation of the CGEA TRIGA Mark&nbsp;II reactor."])}
      {tl("06/2023 &ndash; 08/2023", "Kinshasa, DRC", "Research stay", "CGEA",
          ["Documented the CGEA TRIGA Mark&nbsp;II reactor to set the direction of the DEA thesis."])}
    </ul>
  </div>
</section>
"""
    page("experience.html", "Experience — Elie Mweze Biayi",
         "Professional experience of Elie Mweze Biayi: teaching assistant at the University of Kinshasa and internships at CGEA on TRIGA Mark II modelling, core optimisation and Python burnup analysis.",
         body)

# ================================================================= SKILLS
def build_skills():
    def grp(title, rows):
        r = "".join(f'<div class="skill"><b>{n}</b><span class="lvl">{lv}<i style="--v:{v}"></i></span></div>' for n, lv, v in rows)
        return f'<div class="card skillgrp reveal"><h3>{title}</h3>{r}</div>'
    body = pagehead("Skills", "Skills &amp; languages", "The tools behind the simulations, and the languages I work and live in.", "Skills")
    body += f"""<section class="section">
  <div class="wrap">
    <div class="grid grid--3">
      {grp("Reactor simulation &amp; modelling", [("OpenMC", "Advanced", 90), ("MCNP (MCNP6.3)", "Advanced", 88), ("AutoCAD", "Intermediate", 62)])}
      {grp("Programming &amp; data", [("Python", "Advanced", 86), ("MATLAB", "Proficient", 72), ("Octave", "Proficient", 70), ("Linux (Ubuntu)", "Daily use", 82)])}
      {grp("Solid-state &amp; materials", [("Quantum ESPRESSO", "Proficient", 70), ("BoltzTraP2", "Proficient", 66)])}
      {grp("Scientific writing &amp; tools", [("LaTeX", "Advanced", 88), ("Microsoft Office", "Proficient", 78)])}
      {grp("Languages", [("French", "Native", 100), ("Lingala", "Native", 100), ("Swahili", "Fluent", 88), ("English", "Professional", 80)])}
      <div class="card reveal"><h3>Professional skills</h3>
        <p>Strengths built through research, teaching and team work at CGEA and the University of Kinshasa.</p>
        <div class="tags"><span class="tag">Problem-solving</span><span class="tag">Scientific communication</span><span class="tag">Teamwork</span><span class="tag">Teaching</span><span class="tag">Rigour</span></div>
      </div>
    </div>
  </div>
</section>
"""
    page("skills.html", "Skills — Elie Mweze Biayi",
         "Technical skills of Elie Mweze Biayi: OpenMC, MCNP, Python, MATLAB, Quantum ESPRESSO, BoltzTraP2, LaTeX; languages French, Lingala, Swahili and English.",
         body)

# ================================================================= PROJECTS
def build_projects():
    body = pagehead("Projects", "Featured projects", "Three pieces of work, with the problem, the tools and what I learned.", "Projects")
    body += """<section class="section">
  <div class="wrap">
    <div class="grid grid--3">
      <article class="card reveal"><span class="badge badge--journal" style="align-self:flex-start">Flagship</span>
        <h3>TRICO&nbsp;II reactor modelling</h3>
        <p>A full 3D neutronics model of the CGEA/CREN-K TRIGA Mark&nbsp;II, used to compute criticality (k<sub>eff</sub>), void feedback and the effect of fuel density and enrichment on reactor behaviour, cross-validated across two independent codes.</p>
        <div class="tags"><span class="tag">OpenMC</span><span class="tag">MCNP</span><span class="tag">k_eff</span><span class="tag">3D geometry</span></div>
      </article>
      <article class="card reveal"><span class="badge badge--preprint" style="align-self:flex-start">Tooling</span>
        <h3>Python burnup descriptor</h3>
        <p>A Python tool that reads and structures the output of MCNP burnup simulations, replacing slow manual inspection with fast, repeatable parsing of fuel-depletion data.</p>
        <div class="tags"><span class="tag">Python</span><span class="tag">Burnup</span><span class="tag">MCNP output</span></div>
      </article>
      <article class="card reveal"><span class="badge badge--thesis" style="align-self:flex-start">Training</span>
        <h3>Neutron imaging</h3>
        <p>Advanced neutron-imaging techniques from an IAEA regional course: using neutrons to reveal internal structure that other methods miss, with applications in materials and reactor science.</p>
        <div class="tags"><span class="tag">Neutron imaging</span><span class="tag">IAEA</span><span class="tag">Materials</span></div>
      </article>
    </div>
  </div>
</section>
"""
    page("projects.html", "Projects — Elie Mweze Biayi",
         "Projects by Elie Mweze Biayi: a 3D OpenMC/MCNP model of the TRICO II TRIGA Mark II reactor, a Python MCNP burnup descriptor, and neutron imaging.",
         body)

# ================================================================= AWARDS / TRAINING
def build_awards():
    body = pagehead("Honours", "Honours, fellowships &amp; training",
        "Fellowships that fund my research, and the training that keeps it current.", "Honours &amp; training")
    body += f"""<section class="section">
  <div class="wrap">
    <h2 class="rule-title" id="summer-school">Latest training</h2>
    <div class="feature reveal">
      <a class="feature__img" href="{CERT_PDF}" target="_blank" rel="noopener" aria-label="Open the IEEE certificate (PDF)">
        <img src="{CERT_IMG}" alt="IEEE certificate of completion: IEEE-NPSS Nuclear Engineering Summer School, awarded to Elie Mweze Biayi, 17 July 2026, 18 Professional Development Hours" width="660" height="510" loading="lazy" /></a>
      <div>
        <span class="badge badge--new">New &middot; July 2026</span>
        <h3>IEEE-NPSS Nuclear Engineering Summer School</h3>
        <p class="muted" style="margin:0">Certificate of Completion, IEEE Continuing Education</p>
        <dl class="facts">
          <dt>Organiser</dt><dd>IEEE Nuclear &amp; Plasma Sciences Society (NPSS)</dd>
          <dt>Completed</dt><dd>17 July 2026</dd>
          <dt>Credit</dt><dd>18 Professional Development Hours (PDH)</dd>
          <dt>Issued by</dt><dd>IEEE Educational Activities</dd>
        </dl>
        <div class="btns"><a class="btn btn--primary" href="{CERT_PDF}" target="_blank" rel="noopener">{I['ext']} View certificate (PDF)</a></div>
      </div>
    </div>

    <h2 class="rule-title">Fellowships &amp; scholarships</h2>
    <div class="grid grid--2">
      <article class="card reveal"><span class="eyebrow">Fellowship &middot; 01 Dec 2025</span>
        <h3>AFRA/IAEA Fellowship</h3>
        <p>A two-year fellowship funding my MPhil in Nuclear Science &amp; Technology at the University of Ghana.</p>
        <div class="foot">University of Ghana &middot; Accra</div></article>
      <article class="card reveal"><span class="eyebrow">Scholarship &middot; 13 Jun 2025</span>
        <h3>CGEA/CREN-K Scholarship</h3>
        <p>A two-year scholarship towards a Master&rsquo;s degree in Nuclear Engineering.</p>
        <div class="foot">CGEA/CREN-K &middot; Kinshasa</div></article>
    </div>

    <h2 class="rule-title">Continuing education</h2>
    <div class="grid grid--3">
      <article class="card reveal"><span class="eyebrow">Jul 2026 &middot; IEEE</span>
        <h3>Nuclear Engineering Summer School</h3>
        <p>IEEE-NPSS summer school in nuclear engineering, 18 PDH.</p>
        <div class="foot">IEEE &middot; NPSS</div></article>
      <article class="card reveal"><span class="eyebrow">Nov 2024 &middot; Vienna (online)</span>
        <h3>AI for innovative reactor design</h3>
        <p>Technical meeting on artificial-intelligence analysis to accelerate evolutionary and innovative reactor designs.</p>
        <div class="foot">International Atomic Energy Agency</div></article>
      <article class="card reveal"><span class="eyebrow">Jun 2024 &middot; Algiers</span>
        <h3>Advanced neutron imaging</h3>
        <p>Regional training course on advanced applications of neutron imaging.</p>
        <div class="foot">IAEA &middot; COMENA/CRND</div></article>
    </div>
  </div>
</section>
"""
    page("awards.html", "Honours & Training — Elie Mweze Biayi",
         "Honours and training of Elie Mweze Biayi: IEEE-NPSS Nuclear Engineering Summer School (2026, 18 PDH), AFRA/IAEA fellowship, CGEA/CREN-K scholarship and IAEA courses.",
         body)

# ================================================================= CONTACT
def build_contact():
    body = pagehead("Contact", "Get in touch",
        "Interested in a collaboration, or have a question about my research? Write to me. The form opens your own mail app, so nothing is stored on this site.", "Contact")
    body += f"""<section class="section">
  <div class="wrap two">
    <div>
    <div class="card" id="request" style="margin-bottom:1.2rem;border-left:3px solid var(--cherenkov)">
      <h3 style="margin-top:0">CV &amp; referees on request</h3>
      <p style="margin:0">My full CV and my referees&rsquo; contact details are shared on request. Send me a short message saying who you are and why you need them, and I will reply by email.</p>
    </div>
    <form class="form card" id="contactForm" data-to="{EMAIL}">
      <label>Your name<input name="name" autocomplete="name" required /></label>
      <label>Your email<input name="email" type="email" autocomplete="email" required /></label>
      <label>Message<textarea name="message" required></textarea></label>
      <div><button class="btn btn--primary" type="submit">Compose email {I['arrow']}</button></div>
    </form>
    </div>
    <ul class="links">
      <li><a href="mailto:{EMAIL}">{I['mail']}<span><small>Email</small>{EMAIL}</span></a></li>
      <li><a href="{ORCID}" rel="noopener" target="_blank">{I['orcid']}<span><small>ORCID</small>0009-0008-4173-3661</span></a></li>
      <li><a href="{RG}" rel="noopener" target="_blank">{I['rg']}<span><small>ResearchGate</small>Elie Mweze B.</span></a></li>
      <li><a href="{SSRN_AUTHOR}" rel="noopener" target="_blank">{I['ssrn']}<span><small>SSRN</small>Author page</span></a></li>
      <li><a href="{LINKEDIN}" rel="noopener" target="_blank">{I['li']}<span><small>LinkedIn</small>elie-mweze825341236</span></a></li>
      <li><a href="#" tabindex="-1" style="pointer-events:none">{I['pin']}<span><small>Currently</small>Accra, Ghana</span></a></li>
    </ul>
  </div>
</section>
"""
    page("contact.html", "Contact — Elie Mweze Biayi",
         "Contact Elie Mweze Biayi: email, ORCID, ResearchGate, SSRN and LinkedIn.", body)

# ================================================================= REFERENCES
def build_references():
    def ref(name, role):
        return (f'<article class="card reveal"><span class="eyebrow">Referee</span><h3>{name}</h3><p>{role}</p>'
                f'<div class="foot">Contact details available on request &middot; <a href="contact.html#request">Request</a></div></article>')
    body = pagehead("References", "References", "Senior researchers and supervisors who can speak to my research, teaching and reactor work. Their contact details are shared on request.", "References")
    body += f"""<section class="section">
  <div class="wrap">
    <div class="grid grid--3">
      {ref("Prof. Gracien Ekoko Bakambo", "Professor, University of Kinshasa")}
      {ref("Prof. J&eacute;r&eacute;mie Muswema Lunguya", "Scientific Director, Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique / Centre R&eacute;gional d&rsquo;&Eacute;tudes Nucl&eacute;aires de Kinshasa (CGEA/CREN-K); Professor, University of Kinshasa")}
      {ref("Dieudonn&eacute; Kom&rsquo;bele", "Head of Reactor Section, Commissariat G&eacute;n&eacute;ral &agrave; l&rsquo;&Eacute;nergie Atomique (CGEA)")}
    </div>
  </div>
</section>
"""
    page("references.html", "References — Elie Mweze Biayi",
         "Academic references for Elie Mweze Biayi from the University of Kinshasa and CGEA/CREN-K.", body)

def build_404():
    html = head("Page not found — Elie Mweze Biayi", "Page not found.", "404.html").replace(
        '<meta name="keywords"', '<meta name="robots" content="noindex" />\n<meta name="keywords"')
    html = html.replace('href="assets/', f'href="{SITE_BASE}assets/').replace('src="assets/', f'src="{SITE_BASE}assets/')
    html += header("")
    html = html.replace('href="index.html"', f'href="{SITE_BASE}"')
    for h in [x for x, _ in NAV] + ["contact.html"]:
        html = html.replace(f'href="{h}', f'href="{SITE_BASE}{h}')
    html += """<section class="section" style="min-height:50vh;display:grid;place-items:center;text-align:center">
  <div class="wrap"><span class="eyebrow">k<sub>eff</sub> &lt; 1 &middot; subcritical</span>
  <h1 style="font-size:4rem;margin:.6rem 0">404</h1>
  <p class="muted">This page did not reach criticality. The link may be broken or the page has moved.</p>
  <a class="btn btn--primary" href="BASE404">&larr; Back to the homepage</a></div>
</section>
""".replace("BASE404", SITE_BASE) + FOOTER.replace('href="', 'href="' + SITE_BASE).replace('href="' + SITE_BASE + 'http', 'href="http').replace('href="' + SITE_BASE + 'mailto', 'href="mailto')
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(html)

for fn in (build_index, build_research, build_about, build_education, build_experience,
           build_skills, build_projects, build_awards, build_contact, build_references, build_404):
    fn()
print("built", OUT)
