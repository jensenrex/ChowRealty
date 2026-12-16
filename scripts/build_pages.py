#!/usr/bin/env python3
"""Write the static Chow Realty pages. Re-run after editing the strings below."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OG = "https://www.chowrealty.com/assets/img/hero/og.jpg"

NAV = [
    ("home", "/", "Home"),
    ("listings", "/listings.html", "Listings"),
    ("guides", "/guides/", "Guides"),
    ("about", "/about.html", "About"),
    ("contact", "/contact.html", "Contact"),
]

FORM = r"""
          <form class="enquiry-form row g-3" method="post" action="/contact.html#enquiry" id="enquiry">
            <!-- access_key is filled from assets/js/site-config.js. Do not paste it here. -->
            <input type="hidden" name="access_key" value="">
            <input type="hidden" name="subject" value="Website enquiry — Chow Realty">
            <input type="hidden" name="from_name" value="Chow Realty website">
            <input type="hidden" name="redirect" value="https://www.chowrealty.com/thanks.html">
            <input type="hidden" name="listing" value="">
            <input class="botcheck" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
            <div class="col-md-6">
              <label for="enquiry-name">Name</label>
              <input class="form-control" id="enquiry-name" name="name" type="text" autocomplete="name" required maxlength="120">
            </div>
            <div class="col-md-6">
              <label for="enquiry-email">Email</label>
              <input class="form-control" id="enquiry-email" name="email" type="email" autocomplete="email" required maxlength="160">
            </div>
            <div class="col-md-6">
              <label for="enquiry-phone">Phone or WhatsApp</label>
              <input class="form-control" id="enquiry-phone" name="phone" type="tel" autocomplete="tel" required maxlength="40">
            </div>
            <div class="col-md-6">
              <label for="enquiry-country">Country you live in</label>
              <input class="form-control" id="enquiry-country" name="country" type="text" autocomplete="country-name" required maxlength="80">
            </div>
            <div class="col-md-6">
              <label for="enquiry-budget">Budget <span class="fw-normal text-secondary">(optional)</span></label>
              <input class="form-control" id="enquiry-budget" name="budget" type="text" maxlength="80" placeholder="For example PHP 4 million, or EUR 60,000">
            </div>
            <div class="col-md-6">
              <label for="enquiry-interest">What are you looking for?</label>
              <select class="form-select" id="enquiry-interest" name="interest" required>
                <option value="">Choose one</option>
                <option value="buy-condo">Buy a condo</option>
                <option value="buy-house">Buy a house</option>
                <option value="retirement">Retirement / SRRV</option>
                <option value="rent">Rent</option>
              </select>
            </div>
            <div class="col-12">
              <label for="enquiry-message">Message</label>
              <textarea class="form-control" id="enquiry-message" name="message" rows="5" required maxlength="4000"></textarea>
            </div>
            <div class="col-12">
              <button class="btn-enquiry" type="submit">Send enquiry</button>
              <p class="form-status mt-3" hidden></p>
              <textarea class="mailto-copy mt-2" hidden readonly aria-label="Enquiry text to copy"></textarea>
              <p class="mt-3 mb-1">Or <a data-whatsapp href="https://wa.me/639171671089">WhatsApp +63 917 167 1089</a>, or email <a data-contact-email href="mailto:jensen@chowrealty.com">jensen@chowrealty.com</a>.</p>
              <p class="mb-0" data-privacy>We use what you send only to reply to your enquiry.</p>
            </div>
            <noscript>
              <p>This form needs JavaScript to send. Message us on WhatsApp at +63 917 167 1089 instead.</p>
            </noscript>
          </form>
"""

SCHEMA = """<script type="application/ld+json" id="broker-schema">
  {
    "@context": "https://schema.org",
    "@type": "RealEstateAgent",
    "name": "Chow Realty",
    "description": "PRC-licensed brokerage in Metro Cebu. Jensen Rex G. Chow has run roadshows in Papua New Guinea for SMDC, Robinsons Land and Megaworld.",
    "url": "https://www.chowrealty.com/",
    "image": "https://www.chowrealty.com/assets/img/logo.png",
    "telephone": "+639171671089",
    "email": "jensen@chowrealty.com",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "17th Floor, SkyRise 4B, West Geonzon Street, Cebu IT Park",
      "addressLocality": "Cebu City",
      "addressCountry": "PH"
    },
    "areaServed": {
      "@type": "AdministrativeArea",
      "name": "Metro Cebu, Philippines"
    },
    "identifier": {
      "@type": "PropertyValue",
      "name": "PRC Real Estate Broker Registration",
      "value": "0018663"
    },
    "founder": {
      "@type": "Person",
      "name": "Jensen Rex G. Chow",
      "hasCredential": {
        "@type": "EducationalOccupationalCredential",
        "credentialCategory": "Real Estate Broker",
        "identifier": "0018663",
        "recognizedBy": {
          "@type": "GovernmentOrganization",
          "name": "Professional Regulation Commission"
        }
      },
      "homeLocation": { "@type": "Place", "name": "Valencia, Spain" }
    },
    "currenciesAccepted": "PHP",
    "sameAs": ["https://www.linkedin.com/company/chowrealty"]
  }
  </script>"""


def chrome(title, description, canonical, active, body, extra_head="", og_image=OG, og_type="website", robots=""):
    nav = []
    for key, href, label in NAV:
        cls = ' class="active" aria-current="page"' if key == active else ""
        nav.append(f'<li><a href="{href}"{cls}>{label}</a></li>')
    robots_tag = f'\n  <meta name="robots" content="{robots}">' if robots else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:locale" content="en_PH">
  <meta property="og:site_name" content="Chow Realty">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{og_image}">{robots_tag}
  <meta name="theme-color" content="#004aad">
  <link rel="icon" href="/assets/img/favicon.png">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <!-- =======================================================
  * Template Name: EstateAgency
  * Template URL: https://bootstrapmade.com/real-estate-agency-bootstrap-template/
  * Updated: Aug 09 2024 with Bootstrap v5.3.3
  * Author: BootstrapMade.com
  * License: https://bootstrapmade.com/license/
  ======================================================== -->
  <link href="/assets/vendor/bootstrap/css/bootstrap.min.css" rel="stylesheet">
  <link href="/assets/vendor/bootstrap-icons/bootstrap-icons.min.css" rel="stylesheet">
  <link href="/assets/css/main.css" rel="stylesheet">
  <link href="/assets/css/chow.css" rel="stylesheet">
  {extra_head}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header id="header" class="header d-flex align-items-center fixed-top">
    <div class="container-fluid container-xl position-relative d-flex align-items-center justify-content-between">
      <a href="/" class="logo d-flex align-items-center">
        <img src="/assets/img/logo.png" alt="" width="52" height="32">
        <span class="sitename">Chow<span>Realty</span></span>
      </a>
      <nav id="navmenu" class="navmenu" aria-label="Primary">
        <ul>
          {''.join(nav)}
        </ul>
        <i class="mobile-nav-toggle d-xl-none bi bi-list" role="button" aria-label="Open menu" tabindex="0"></i>
      </nav>
    </div>
  </header>
  <main id="main" class="main">
{body}
  </main>
  <footer id="footer" class="footer light-background">
    <div class="container">
      <div class="row gy-4">
        <div class="col-lg-3 col-md-6">
          <h2 class="h4">Chow Realty</h2>
          <p>A PRC-licensed brokerage for condos and houses in Metro Cebu. Jensen Rex Chow is based in Valencia, Spain.</p>
          <p data-prc-line><strong>PRC Real Estate Broker Reg. No. 0018663</strong></p>
          <p data-prc-valid hidden></p>
        </div>
        <div class="col-lg-3 col-md-6">
          <h2 class="h4">Contact</h2>
          <p>
            <strong>Phone:</strong> <a data-phone href="tel:+639171671089">+63 917 167 1089</a><br>
            <strong>WhatsApp:</strong> <a data-whatsapp href="https://wa.me/639171671089">+63 917 167 1089</a><br>
            <strong>Email:</strong> <a data-contact-email href="mailto:jensen@chowrealty.com">jensen@chowrealty.com</a>
          </p>
        </div>
        <div class="col-lg-3 col-md-6">
          <h2 class="h4">Cebu office</h2>
          <p>17th Floor, SkyRise 4B<br>West Geonzon Street<br>Cebu IT Park, Cebu City<br>Philippines</p>
          <p>Please arrange a time before visiting.</p>
        </div>
        <div class="col-lg-3 col-md-6">
          <h2 class="h4">On this site</h2>
          <p>
            <a href="/listings/saekyung-village-marigondon.html">Saekyung Village 1</a><br>
            <a href="/listings/residencia-edades-lahug.html">Residencia Edades</a><br>
            <a href="/listings/the-heritage-jagobiao.html">The Heritage, Jagobiao</a><br>
            <a href="/guides/">Guides</a>
          </p>
          <div class="social-links d-flex">
            <a href="https://www.linkedin.com/company/chowrealty" class="linkedin" aria-label="Chow Realty on LinkedIn"><i class="bi bi-linkedin"></i></a>
          </div>
        </div>
      </div>
      <p class="disclaimer">General information, not legal, tax, or immigration advice. Property rules and visa rules change. Confirm them with a Philippine lawyer, the BIR, the local treasurer, and the Philippine Retirement Authority before you pay anyone.</p>
    </div>
    <div class="container copyright text-center mt-4">
      <p>© <span>Copyright</span> <strong class="px-1 sitename">Chow Realty</strong> <span>All Rights Reserved</span></p>
      <div class="credits">
        <!-- All the links in the footer should remain intact. -->
        <!-- You can delete the links only if you've purchased the pro version. -->
        <!-- Licensing information: https://bootstrapmade.com/license/ -->
        <!-- Purchase the pro version with working PHP/AJAX contact form: [buy-url] -->
        Designed by <a href="https://bootstrapmade.com/">BootstrapMade</a>
      </div>
    </div>
  </footer>
  <a href="#" id="scroll-top" class="scroll-top d-flex align-items-center justify-content-center" aria-label="Back to top"><i class="bi bi-arrow-up-short"></i></a>
  <a class="whatsapp-float" data-whatsapp href="https://wa.me/639171671089" aria-label="Chat with Chow Realty on WhatsApp"><i class="bi bi-whatsapp" aria-hidden="true"></i></a>
  <script src="/assets/js/site-config.js"></script>
  <script src="/assets/data/listings.js"></script>
  <script src="/assets/js/main.js"></script>
  <script src="/assets/js/site.js"></script>
</body>
</html>
"""


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print(rel)


def page_title_block(h1, crumbs, intro=""):
    items = []
    for i, (href, label) in enumerate(crumbs):
        if i == len(crumbs) - 1 or not href:
            items.append(f"<li>{label}</li>")
        else:
            items.append(f'<li><a href="{href}">{label}</a></li>')
    lead = f"<p>{intro}</p>" if intro else ""
    return f"""
    <div class="page-title">
      <div class="heading">
        <div class="container">
          <div class="row justify-content-center text-center">
            <div class="col-lg-9">
              <p class="licence-flag" data-prc-line>PRC Real Estate Broker Reg. No. 0018663</p>
              <p class="licence-flag" data-prc-valid hidden></p>
              <h1>{h1}</h1>
              {lead}
            </div>
          </div>
        </div>
      </div>
      <nav aria-label="Breadcrumb">
        <div class="container">
          <ol>
            {''.join(items)}
          </ol>
        </div>
      </nav>
    </div>
"""

# ---------- pages ----------

index_body = f"""
    <section class="hero hero-simple section dark-background">
      <picture>
        <source type="image/webp" srcset="/assets/img/hero/hero-800.webp 800w, /assets/img/hero/hero-1280.webp 1280w" sizes="100vw">
        <img src="/assets/img/hero/hero-800.jpg" width="1280" height="640" alt="Night view over Cebu Business Park and the surrounding city" fetchpriority="high">
      </picture>
      <div class="hero-shade"></div>
      <div class="container hero-content">
        <p class="hero-kicker">Metro Cebu</p>
        <h1>Cebu condos and houses, explained plainly</h1>
        <p class="hero-lead">Chow Realty helps retirees, balikbayans, and buyers who live in Spain or elsewhere in Europe look at homes in Cebu. You can start with a video tour, and you can meet Jensen in Valencia.</p>
        <div class="hero-actions">
          <a class="btn-get-started" href="/listings.html">View current listings</a>
          <a class="btn-get-started btn-ghost" href="/contact.html">Send an enquiry</a>
        </div>
      </div>
    </section>

    <section class="services section" id="who">
      <div class="container section-title">
        <h2>Who this is for</h2>
        <p>The same three questions come up: what can I own, what does it cost to live there, and how do I buy without being in Cebu the whole time.</p>
      </div>
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-4">
            <div class="service-item">
              <div class="icon"><i class="bi bi-sun"></i></div>
              <h3>Retirees</h3>
              <p>Including foreigners looking at the Philippine retirement visa (SRRV). We will tell you when a unit is too small, or when a house and lot cannot be titled in a foreigner's name.</p>
            </div>
          </div>
          <div class="col-lg-4">
            <div class="service-item">
              <div class="icon"><i class="bi bi-airplane"></i></div>
              <h3>Balikbayans and OFWs</h3>
              <p>A place to come home to, or a rental while you are abroad. Viewings in Cebu can be arranged around a short visit, or done by video if this trip is not the one.</p>
            </div>
          </div>
          <div class="col-lg-4">
            <div class="service-item">
              <div class="icon"><i class="bi bi-geo-alt"></i></div>
              <h3>Buyers in Spain and Europe</h3>
              <p>Filipino and European buyers who live in Spain or elsewhere in Europe. Jensen lives in Valencia and can meet you there before you book a flight.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section light-background" id="listings">
      <div class="container section-title">
        <h2>Current listings</h2>
        <p>Asking prices are in Philippine pesos and can change. A home can also come off the market. Where a home is offered both ways, the sale price and the monthly rent are alternatives.</p>
      </div>
      <div class="container">
        <div class="row gy-4" data-listing-grid></div>
        <noscript>
          <ul>
            <li><a href="/listings/saekyung-village-marigondon.html">Saekyung Village 1 — for sale PHP 3,899,999 or for rent PHP 28,999 per month</a></li>
            <li><a href="/listings/residencia-edades-lahug.html">Residencia Edades — for sale PHP 2,099,999</a></li>
            <li><a href="/listings/the-heritage-jagobiao.html">The Heritage, Jagobiao — for sale PHP 24,000,000 or for rent PHP 90,000 per month</a></li>
          </ul>
        </noscript>
        <p class="mt-4 mb-0"><a href="/listings.html">All listings</a></p>
      </div>
    </section>

    <section class="section" id="cebu">
      <div class="container">
        <div class="row gy-4 align-items-center">
          <div class="col-lg-6">
            <div class="section-title"><h2>Why buyers look at Cebu</h2></div>
            <p>Cebu is the main city in the central Philippines. Mactan-Cebu International Airport is on the island next to the city, so a beach and the airport are a short drive from many condos in Lapu-Lapu, not a day of traffic away.</p>
            <p>Cebu IT Park and Cebu Business Park are the large employment districts. That supports demand for smaller rentals, but a rental income is not promised and should not be the reason you buy.</p>
            <p>English is widely used in business, hospitals, and schools. Day-to-day costs are often lower than in Western Europe. They are not uniform, and a condo's dues can matter as much as the purchase price.</p>
            <p class="mb-0">None of that makes a particular building a good buy. The building, the dues, the title, and what you are allowed to own still have to be checked one property at a time.</p>
          </div>
          <div class="col-lg-6">
            <picture>
              <source type="image/webp" srcset="/assets/img/photos/cebu.webp">
              <img class="img-fluid portrait" src="/assets/img/photos/cebu.jpg" width="770" height="1100" alt="Aerial view of a Cebu beach with outrigger boats" loading="lazy" decoding="async">
            </picture>
          </div>
        </div>
      </div>
    </section>

    <section class="section light-background" id="ownership">
      <div class="container section-title">
        <h2>Buying if you are not a Philippine citizen</h2>
        <p>This is the short version. The <a href="/guides/buying-a-cebu-condo-as-a-foreigner.html">condo guide</a> goes further, and a Philippine lawyer should look at the actual title before you pay a reservation fee.</p>
      </div>
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-4">
            <h3>Condos</h3>
            <p>A foreign individual can own a condominium unit. The condominium corporation must stay at least 60% Filipino-owned, so foreign owners together cannot hold more than 40%. If that cap is already full, the sale should not go through. Ask for the current percentage in writing.</p>
          </div>
          <div class="col-lg-4">
            <h3>Houses and land</h3>
            <p>A foreign individual generally cannot own land. A house sold with its lot is a land sale. People sometimes use a Filipino spouse's name, a Philippine corporation that is at least 60% Filipino-owned, or a long-term lease. Each of those has limits, and a nominee arrangement can be illegal.</p>
          </div>
          <div class="col-lg-4">
            <h3>If you are Filipino</h3>
            <p>A Filipino citizen can own a house and lot, including many former citizens who have reacquired citizenship. Former natural-born Filipinos who have not reacquired it can still buy land, but only within size limits. A foreign spouse who is not a citizen is still in the foreigner category.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="srrv">
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-8">
            <h2>SRRV, in brief</h2>
            <p>The Special Resident Retiree's Visa is issued through the Philippine Retirement Authority, not by a broker. The usual path for a new applicant is SRRV Classic. PRA's August 2025 program sheet lists visa deposits from USD 15,000 to USD 50,000 depending on age and whether you have a qualifying pension. Those figures change. Read them on <a href="https://www.pra.gov.ph/">pra.gov.ph</a> and in our <a href="/guides/srrv-retirement-visa.html">SRRV overview</a> before you move money.</p>
            <p class="mb-0">Owning a condo does not give you the visa, and the visa does not let a foreigner own land. We can help with the home. We do not file the visa.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section light-background" id="remote">
      <div class="container">
        <h2>Buying from somewhere else</h2>
        <p>Jensen Rex Chow lives in Valencia, Spain. If you are in Spain or elsewhere in Europe, you can sit down with him there. If you cannot fly yet, he can arrange a video tour with someone at the property.</p>
        <p>A video is a first look. It does not show the title, unpaid dues, or a tower that may still be built in front of the view. Before you send a reservation fee, ask where the money goes, whether it is refundable, and have a Philippine lawyer read the title papers.</p>
        <p>He has run roadshows in Papua New Guinea for Philippine developers, and from 2027 he plans to go back three or four times a year. <a href="/about.html#roadshows">See the roadshow record</a>.</p>
        <p class="mb-0"><a href="/about.html">More about working with Chow Realty</a></p>
      </div>
    </section>

    <section class="contact section" id="enquiry-home">
      <div class="container section-title">
        <h2>Ask about a home</h2>
        <p>Tell us what you want and where you live. If the form cannot send yet, WhatsApp still works.</p>
      </div>
      <div class="container">
        <div class="row justify-content-center">
          <div class="col-lg-8">
            {FORM}
          </div>
        </div>
      </div>
    </section>
"""

write("index.html", chrome(
    "Chow Realty | Cebu condos and houses",
    "Cebu condos and houses for retirees, balikbayans, and buyers in Spain and Europe. Remote video tours and meetings in Valencia.",
    "https://www.chowrealty.com/",
    "home",
    index_body,
    extra_head='<link rel="preload" as="image" href="/assets/img/hero/hero-800.webp" type="image/webp" imagesrcset="/assets/img/hero/hero-800.webp 800w, /assets/img/hero/hero-1280.webp 1280w" imagesizes="100vw">\n  ' + SCHEMA,
))

about_body = page_title_block(
    "About Chow Realty",
    [("/", "Home"), ("", "About")],
    "A one-broker practice for people buying or renting in Metro Cebu from overseas.",
) + """
    <section class="section" id="roadshows">
      <div class="container section-title">
        <h2>Roadshow track record</h2>
        <p>Before focusing on retirees and balikbayans, Jensen built Chow Realty's name running profitable roadshows in Papua New Guinea for some of the Philippines' biggest developers.</p>
      </div>
      <div class="container">
        <div class="row gy-4">
          <div class="col-md-6 col-lg-3">
            <article class="stat-card">
              <p class="stat-num">8</p>
              <p>Successful roadshows for SMDC and Robinsons Land in Papua New Guinea.</p>
            </article>
          </div>
          <div class="col-md-6 col-lg-3">
            <article class="stat-card">
              <p class="stat-num">8th</p>
              <p>Highest sales of Robinsons Land international marketing, at the 2014 RPMMC Awards Night, after 2 roadshows (6 weeks of selling).</p>
            </article>
          </div>
          <div class="col-md-6 col-lg-3">
            <article class="stat-card">
              <p class="stat-num">2019</p>
              <p>Megaworld roadshow in Port Moresby.</p>
            </article>
          </div>
          <div class="col-md-6 col-lg-3">
            <article class="stat-card">
              <p class="stat-num">580+</p>
              <p>Papua New Guinean families helped to own condominiums, migrate, retire and educate their families in the Philippines.</p>
            </article>
          </div>
        </div>
        <div class="row">
          <div class="col-lg-8 prose mt-4">
            <p>Chow Realty develops sales and marketing strategies personalised to the developments and developers it works with. Jensen has done business in 14 cities around Papua New Guinea. The Chow family has called Papua New Guinea home for six generations, since the 1890s in Rabaul.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section light-background" id="png-2027">
      <div class="container">
        <div class="row">
          <div class="col-lg-8">
            <h2>Back in Papua New Guinea from 2027</h2>
            <p>From 2027, Jensen plans to return to Papua New Guinea three to four times a year to run roadshows again. Developers who want to reach buyers there, including overseas Filipino workers and their families, can contact him.</p>
            <p class="mb-0"><a class="btn-enquiry d-inline-block" href="/contact.html">Talk to Jensen about a roadshow</a></p>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-4">
            <picture>
              <source type="image/webp" srcset="/assets/img/photos/jensen.webp">
              <img class="portrait" src="/assets/img/photos/jensen.jpg" width="600" height="747" alt="Jensen Rex G. Chow, real estate broker at Chow Realty" loading="lazy" decoding="async">
            </picture>
          </div>
          <div class="col-lg-8 prose">
            <h2>Jensen Rex G. Chow</h2>
            <p>Jensen Rex G. Chow is the broker. He is a PRC-licensed real estate broker (PRC Real Estate Broker Reg. No. 0018663).</p>
            <p>He grew up in Papua New Guinea, lived in the Philippines for 13 years, and now lives in Valencia, Spain. His degrees are a Bachelor of Laws and a Bachelor of Business from the University of Technology Sydney, and an Ateneo-Regis MBA from Ateneo de Manila University. He attended Murray International Primary School in Port Moresby and St Ignatius' College in Sydney. The MBA was developed by Ateneo de Manila University with Regis University in Denver.</p>
            <p>Clients appreciate his casual yet professional style. He has taught capoeira at orphanages in Cebu City. Clients deal with him directly. There is one phone number and one email for the firm, so you are not passed between inboxes.</p>
            <h2>What he actually does</h2>
            <ul>
              <li>Shows the current Cebu listings, in person or by video.</li>
              <li>Says plainly when a foreign buyer cannot take title to a house and lot.</li>
              <li>Points retirees to the Philippine Retirement Authority for the SRRV. He does not issue visas.</li>
              <li>Coordinates with the seller on papers. A lawyer should still read the title.</li>
            </ul>
            <p>Brokerage commissions are agreed in writing. Do not assume a listing price already includes every tax.</p>
            <h2>A remote purchase, step by step</h2>
            <ol>
              <li>You send an enquiry or a WhatsApp message. A short call follows, on Philippine time or European time.</li>
              <li>If a specific home is in play, you get a video tour and the facts we have: price, dues, floor area, and what the listing says about furniture and parking.</li>
              <li>If you want to go further, a Philippine lawyer checks the title, the tax declaration, and, for a condo, whether foreign ownership is still inside the 40% cap.</li>
              <li>You pay only against a written schedule, to an account you can tie to the seller or developer. A reservation fee should say whether it is refundable.</li>
            </ol>
            <p>Jensen can meet buyers in Valencia, and elsewhere in Spain by arrangement. The Cebu office address is 17th Floor, SkyRise 4B, West Geonzon Street, Cebu IT Park.</p>
            <p><a class="btn-enquiry d-inline-block" href="/contact.html">Contact Chow Realty</a></p>
          </div>
        </div>
      </div>
    </section>
"""

write("about.html", chrome(
    "About Jensen Rex Chow | Chow Realty",
    "Jensen Rex G. Chow, a PRC-licensed broker. Roadshows in Papua New Guinea for SMDC, Robinsons Land and Megaworld, and help buying in Cebu from overseas.",
    "https://www.chowrealty.com/about.html",
    "about",
    about_body,
    extra_head=SCHEMA,
))

contact_body = page_title_block(
    "Contact",
    [("/", "Home"), ("", "Contact")],
    "WhatsApp is the fastest way to reach Jensen. You can also email jensen@chowrealty.com or use the form.",
) + f"""
    <section class="contact section">
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-4">
            <div class="info-item d-flex mb-4">
              <i class="bi bi-telephone flex-shrink-0"></i>
              <div>
                <h2 class="h3">Phone and WhatsApp</h2>
                <p class="mb-1"><a data-phone href="tel:+639171671089">+63 917 167 1089</a></p>
                <p class="mb-0"><a data-whatsapp href="https://wa.me/639171671089">Open WhatsApp</a></p>
              </div>
            </div>
            <div class="info-item d-flex mb-4">
              <i class="bi bi-envelope flex-shrink-0"></i>
              <div>
                <h2 class="h3">Email</h2>
                <p class="mb-0"><a data-contact-email href="mailto:jensen@chowrealty.com">jensen@chowrealty.com</a></p>
              </div>
            </div>
            <div class="info-item d-flex mb-4">
              <i class="bi bi-geo-alt flex-shrink-0"></i>
              <div>
                <h2 class="h3">Cebu office</h2>
                <p>17th Floor, SkyRise 4B<br>West Geonzon Street<br>Cebu IT Park, Cebu City<br>Philippines</p>
                <p class="mb-0"><a href="https://www.google.com/maps/search/?api=1&amp;query=SkyRise+4B+Cebu+IT+Park" rel="noopener noreferrer">Map</a>. Arrange a visit. Jensen is based in Valencia, Spain.</p>
              </div>
            </div>
            <p data-prc-line><strong>PRC Real Estate Broker Reg. No. 0018663</strong></p>
            <p data-prc-valid hidden></p>
          </div>
          <div class="col-lg-8">
            {FORM}
          </div>
        </div>
      </div>
    </section>
"""

write("contact.html", chrome(
    "Contact Chow Realty",
    "WhatsApp +63 917 167 1089, or send an enquiry about a Cebu condo or house. Jensen Rex Chow is based in Valencia, Spain.",
    "https://www.chowrealty.com/contact.html",
    "contact",
    contact_body,
    extra_head=SCHEMA,
))

listings_body = page_title_block(
    "Current listings",
    [("/", "Home"), ("", "Listings")],
    "Three homes in Metro Cebu. Prices are asking prices in pesos. Sale and rent, where both are shown, are alternatives.",
) + """
    <section class="section">
      <div class="container">
        <div class="row gy-4" data-listing-grid></div>
        <noscript>
          <ul>
            <li><a href="/listings/saekyung-village-marigondon.html">2-bedroom condo, Saekyung Village 1 — for sale PHP 3,899,999 or for rent PHP 28,999 per month</a></li>
            <li><a href="/listings/residencia-edades-lahug.html">1-bedroom condo, Residencia Edades — for sale PHP 2,099,999</a></li>
            <li><a href="/listings/the-heritage-jagobiao.html">5-bedroom house, The Heritage — for sale PHP 24,000,000 or for rent PHP 90,000 per month</a></li>
          </ul>
        </noscript>
        <p class="mt-4 mb-0">Facts are taken from the seller's instructions and, for the two condos, from their public Lamudi pages. Confirm them on a viewing. Photographs of the Jagobiao house are not on this site yet.</p>
      </div>
    </section>
"""

write("listings.html", chrome(
    "Cebu listings | Chow Realty",
    "Current Chow Realty listings: a 2-bedroom condo in Marigondon, a 1-bedroom condo in Lahug, and a 5-bedroom house in Jagobiao.",
    "https://www.chowrealty.com/listings.html",
    "listings",
    listings_body,
))

thanks_body = page_title_block(
    "Enquiry sent",
    [("/", "Home"), ("", "Thank you")],
    "If the form reached us, Jensen will reply by email or WhatsApp.",
) + """
    <section class="section">
      <div class="container">
        <p>If you do not hear back within a few days, send a WhatsApp message to <a data-whatsapp href="https://wa.me/639171671089">+63 917 167 1089</a>. The form only delivers after an access key is added in the site config.</p>
        <p><a href="/listings.html">Back to listings</a></p>
      </div>
    </section>
"""

write("thanks.html", chrome(
    "Enquiry sent | Chow Realty",
    "Your Chow Realty enquiry has been submitted.",
    "https://www.chowrealty.com/thanks.html",
    "contact",
    thanks_body,
    robots="noindex",
))

saekyung = page_title_block(
    "2-bedroom condo, Saekyung Village 1",
    [("/", "Home"), ("/listings.html", "Listings"), ("", "Saekyung Village 1")],
    "Marigondon, Lapu-Lapu City. Offered for sale or for rent — those are alternatives.",
) + """
    <section class="section">
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-7 order-2 order-lg-1">
            <picture>
              <source type="image/webp" srcset="/assets/img/listings/saekyung-village-800.webp 800w, /assets/img/listings/saekyung-village-1200.webp 1200w" sizes="(min-width: 992px) 58vw, 100vw">
              <img src="/assets/img/listings/saekyung-village-1200.jpg" width="900" height="650" alt="Living area of the 2-bedroom condo at Saekyung Village 1, Marigondon, looking toward the kitchen" fetchpriority="high" decoding="async">
            </picture>
            <p class="mt-2 mb-0">One photograph is shown here. <a href="https://www.lamudi.com.ph/property/019873f6-e6e8-70bc-be36-e885eec252d4" rel="noopener noreferrer">The Lamudi listing</a> has the rest of the set.</p>
          </div>
          <div class="col-lg-5 order-1 order-lg-2" data-listing-id="saekyung-village-marigondon">
            <div class="page-price-box" data-price-slot>
              <div class="offer-prices">
                <p class="offer"><span class="offer-label">For sale</span> <strong>PHP 3,899,999</strong></p>
                <p class="offer-or">or</p>
                <p class="offer"><span class="offer-label">For rent</span> <strong>PHP 28,999 per month</strong></p>
              </div>
            </div>
            <p>You can buy this unit or rent it. The rent is not added on top of the sale price.</p>
            <p>
              <a class="btn-enquiry d-inline-block me-2 mb-2" href="/contact.html?interest=buy-condo&amp;listing=Saekyung%20Village%201%2C%20Marigondon">Ask about buying</a>
              <a class="btn-enquiry d-inline-block mb-2" href="/contact.html?interest=rent&amp;listing=Saekyung%20Village%201%2C%20Marigondon">Ask about renting</a>
            </p>
          </div>
        </div>

        <div class="row mt-4">
          <div class="col-lg-8 prose">
            <h2>The unit</h2>
            <p>This is a 68 square metre, 2-bedroom condominium on the 15th floor of Saekyung Village 1 in Marigondon, Lapu-Lapu City, on Mactan Island. The seller's listing calls the 15th floor the top floor. Treat the described ocean and city views as the seller's description until you look out from the balcony, in person or on a video.</p>
            <table class="facts">
              <tbody>
                <tr><th scope="row">Asking sale price</th><td>PHP 3,899,999</td></tr>
                <tr><th scope="row">Asking rent</th><td>PHP 28,999 per month</td></tr>
                <tr><th scope="row">Floor area</th><td>68 sqm</td></tr>
                <tr><th scope="row">Floor</th><td>15th</td></tr>
                <tr><th scope="row">Bedrooms</th><td>2</td></tr>
                <tr><th scope="row">Bathrooms</th><td>1, plus a guest toilet</td></tr>
                <tr><th scope="row">Parking</th><td>1 space, as listed</td></tr>
                <tr><th scope="row">Association dues</th><td>Listed at PHP 3,000 a month. Confirm with the building admin.</td></tr>
                <tr><th scope="row">Building</th><td>Lamudi lists it as built in 2020, with a project handover of May 2021.</td></tr>
                <tr><th scope="row">Furnishing</th><td>Shown furnished, with air conditioning. Ask which items stay.</td></tr>
              </tbody>
            </table>
            <h2>The area</h2>
            <p>The Lamudi listing describes the building as roughly 600 metres from the Mar Beach jetty and about 700 metres from Gaisano Grand Mall, with the airport and the resort strip on Mactan nearby. Measure those distances on a map before you rely on them. The listing also mentions a swimming pool, 24-hour security, elevators, a backup generator, and a pet-friendly rule. Confirm the house rules with the admin office. Pet policies change.</p>
            <p>At the asking sale price, 68 square metres works out at about PHP 57,400 per square metre. That is arithmetic, not a claim that the unit is cheap or expensive for the street.</p>
            <h2>If you are buying from overseas</h2>
            <p>A foreign individual can own a condo unit if the building is still inside the 40% foreign-ownership cap. Ask for that percentage in writing. See the <a href="/guides/buying-a-cebu-condo-as-a-foreigner.html">guide to buying a Cebu condo as a foreigner</a>. The rent listing shows a one-year term. Confirm the deposit, who pays the dues, and whether the furniture stays.</p>
            <aside class="check-note">
              <h2>Check before you rely on this</h2>
              <p>Prices, dues, furniture, and the pet rule come from the seller's Lamudi listing and should be confirmed. More photos are on <a href="https://www.lamudi.com.ph/property/019873f6-e6e8-70bc-be36-e885eec252d4" rel="noopener noreferrer">Lamudi</a>.</p>
            </aside>
          </div>
        </div>
      </div>
    </section>
"""

write("listings/saekyung-village-marigondon.html", chrome(
    "2-bedroom condo in Marigondon | Chow Realty",
    "Saekyung Village 1, Marigondon: 15th floor, 68 sqm, 2 bedrooms. For sale at PHP 3,899,999 or for rent at PHP 28,999 a month.",
    "https://www.chowrealty.com/listings/saekyung-village-marigondon.html",
    "listings",
    saekyung,
    og_image="https://www.chowrealty.com/assets/img/listings/saekyung-village-1200.jpg",
    extra_head="""<script type="application/ld+json">
    {"@context":"https://schema.org","@type":"RealEstateListing","name":"2-bedroom condo, Saekyung Village 1, Marigondon","url":"https://www.chowrealty.com/listings/saekyung-village-marigondon.html","image":"https://www.chowrealty.com/assets/img/listings/saekyung-village-1200.jpg","description":"68 sqm condominium on the 15th floor of Saekyung Village 1, Marigondon, Lapu-Lapu City. Offered for sale or for monthly rent.","address":{"@type":"PostalAddress","addressLocality":"Lapu-Lapu City","addressRegion":"Cebu","addressCountry":"PH"},"floorSize":{"@type":"QuantitativeValue","value":68,"unitCode":"MTK"},"numberOfRooms":2,"offers":[{"@type":"Offer","price":"3899999","priceCurrency":"PHP","availability":"https://schema.org/InStock","businessFunction":"http://purl.org/goodrelations/v1#Sell"},{"@type":"Offer","price":"28999","priceCurrency":"PHP","availability":"https://schema.org/InStock","unitText":"MONTH","businessFunction":"http://purl.org/goodrelations/v1#LeaseOut"}]}
    </script>
    <link rel="preload" as="image" href="/assets/img/listings/saekyung-village-800.webp" type="image/webp">""",
))

edades = page_title_block(
    "1-bedroom condo, Residencia Edades",
    [("/", "Home"), ("/listings.html", "Listings"), ("", "Residencia Edades")],
    "Lahug, Cebu City. A compact furnished unit, for sale only.",
) + """
    <section class="section">
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-7 order-2 order-lg-1">
            <picture>
              <source type="image/webp" srcset="/assets/img/listings/edades/01_bedroom_loft_storage_wardrobe-1200.webp">
              <img src="/assets/img/listings/edades/01_bedroom_loft_storage_wardrobe.jpg" width="1600" height="1200" alt="Bedroom with a loft, storage, and a wardrobe at Residencia Edades, Lahug" fetchpriority="high">
            </picture>
          </div>
          <div class="col-lg-5 order-1 order-lg-2" data-listing-id="residencia-edades-lahug">
            <div class="page-price-box" data-price-slot>
              <div class="offer-prices">
                <p class="offer"><span class="offer-label">For sale</span> <strong>PHP 2,099,999</strong></p>
              </div>
            </div>
            <p>This one is for sale only. It is not offered for rent on this site.</p>
            <p><a class="btn-enquiry d-inline-block" href="/contact.html?interest=buy-condo&amp;listing=Residencia%20Edades%2C%20Lahug">Ask about this condo</a></p>
          </div>
        </div>
        <h2 class="h3 mt-5">Photographs</h2>
        <p>Select a photo to see it larger. <a href="https://www.lamudi.com.ph/property/0198744b-6e48-755c-bd35-9a6e25720008" rel="noopener noreferrer">The Lamudi listing</a> has further photographs.</p>
        <div class="photo-grid" data-photo-grid>
            <button type="button" data-full="/assets/img/listings/edades/01_bedroom_loft_storage_wardrobe.jpg" data-alt="Bedroom with a loft, storage, and a wardrobe at Residencia Edades, Lahug" aria-label="Bedroom with a loft, storage, and a wardrobe at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/01_bedroom_loft_storage_wardrobe.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/02_loft_bed_desk_shelves.jpg" data-alt="Loft bed, desk, and shelves at Residencia Edades, Lahug" aria-label="Loft bed, desk, and shelves at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/02_loft_bed_desk_shelves.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/03_living_dining_area_daylight.jpg" data-alt="Living and dining area in daylight at Residencia Edades, Lahug" aria-label="Living and dining area in daylight at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/03_living_dining_area_daylight.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/04_dining_table_for_two.jpg" data-alt="Dining table for two at Residencia Edades, Lahug" aria-label="Dining table for two at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/04_dining_table_for_two.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/05_living_room_window_city_view.jpg" data-alt="Living room window and city view at Residencia Edades, Lahug" aria-label="Living room window and city view at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/05_living_room_window_city_view.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/06_bedroom_window_city_view.jpg" data-alt="Bedroom window and city view at Residencia Edades, Lahug" aria-label="Bedroom window and city view at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/06_bedroom_window_city_view.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/07_bedroom_open_wardrobe_storage.jpg" data-alt="Bedroom with an open wardrobe and storage at Residencia Edades, Lahug" aria-label="Bedroom with an open wardrobe and storage at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/07_bedroom_open_wardrobe_storage.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/08_loft_bed_from_above.jpg" data-alt="Loft bed seen from above at Residencia Edades, Lahug" aria-label="Loft bed seen from above at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/08_loft_bed_from_above.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/09_bedroom_under_loft_shelving.jpg" data-alt="Bedroom under the loft, with shelving, at Residencia Edades, Lahug" aria-label="Bedroom under the loft, with shelving, at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/09_bedroom_under_loft_shelving.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/10_bedroom_window_aircon_shelves.jpg" data-alt="Bedroom window, air conditioner, and shelves at Residencia Edades, Lahug" aria-label="Bedroom window, air conditioner, and shelves at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/10_bedroom_window_aircon_shelves.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/11_bathroom.jpg" data-alt="Bathroom at Residencia Edades, Lahug" aria-label="Bathroom at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/11_bathroom.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/12_kitchen_and_dining_evening.jpg" data-alt="Kitchen and dining area in the evening at Residencia Edades, Lahug" aria-label="Kitchen and dining area in the evening at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/12_kitchen_and_dining_evening.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/edades/13_kitchen_sink_and_cabinets_evening.jpg" data-alt="Kitchen sink and cabinets in the evening at Residencia Edades, Lahug" aria-label="Kitchen sink and cabinets in the evening at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/13_kitchen_sink_and_cabinets_evening.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/residencia-edades-1200.jpg" data-alt="Loft bed in the furnished 1-bedroom condo at Residencia Edades, Lahug" aria-label="Loft bed in the furnished 1-bedroom condo at Residencia Edades, Lahug">
              <img src="/assets/img/listings/edades/thumbs/existing-loft-bed.webp" alt="" width="640" height="462" loading="lazy" decoding="async">
            </button>
        </div>
        <dialog class="photo-lightbox" data-photo-lightbox aria-label="Photograph">
          <button type="button" class="photo-close" data-photo-close aria-label="Close">×</button>
          <button type="button" class="photo-nav photo-prev" data-photo-prev aria-label="Previous photo">‹</button>
          <button type="button" class="photo-nav photo-next" data-photo-next aria-label="Next photo">›</button>
          <img alt="">
          <p class="photo-caption"></p>
        </dialog>

        <div class="row mt-4">
          <div class="col-lg-8 prose">
            <h2>The unit</h2>
            <p>Residencia Edades is on 1st Street, Lahug, Cebu City. This unit is 22 square metres on the 6th floor, with one bedroom and a loft double bed in the photographs. Lamudi lists one bathroom plus a guest toilet. Twenty-two square metres is a compact one-bedroom. It can suit one person, or a couple who want a base near IT Park. It is not a family apartment, and many retirees will want more room.</p>
            <table class="facts">
              <tbody>
                <tr><th scope="row">Asking sale price</th><td>PHP 2,099,999</td></tr>
                <tr><th scope="row">Rent</th><td>Not offered</td></tr>
                <tr><th scope="row">Floor area</th><td>22 sqm</td></tr>
                <tr><th scope="row">Floor</th><td>6th</td></tr>
                <tr><th scope="row">Bedrooms</th><td>1, shown with a loft double bed</td></tr>
                <tr><th scope="row">Bathrooms</th><td>1, plus a guest toilet, as listed</td></tr>
                <tr><th scope="row">Parking</th><td>Not included. The listing says car or motorcycle parking can be rented. Ask the building.</td></tr>
                <tr><th scope="row">Association dues</th><td>Listed at PHP 1,500 a month. Confirm with the admin.</td></tr>
                <tr><th scope="row">Building</th><td>Lamudi lists the year built as 2010, and the ownership as freehold. For a condo that should mean a Condominium Certificate of Title. Ask to see it.</td></tr>
                <tr><th scope="row">Furnishing</th><td>Shown furnished, with air conditioning. Ask which items stay.</td></tr>
              </tbody>
            </table>
            <h2>The area</h2>
            <p>Lahug sits beside Cebu IT Park. The listing describes the walk to IT Park as about 600 metres. Ayala Center Cebu and Ayala Central Bloc are in the same part of the city. Check the actual walk at the time of day you would do it.</p>
            <p>At the asking price, 22 square metres works out at about PHP 95,500 per square metre. Small units often cost more per square metre than larger ones. The figure is only the asking price divided by the area.</p>
            <aside class="check-note">
              <h2>Check before you rely on this</h2>
              <p>Confirm the title, the dues, what furniture is included, and whether a parking slot is available at all. More photos are on <a href="https://www.lamudi.com.ph/property/0198744b-6e48-755c-bd35-9a6e25720008" rel="noopener noreferrer">Lamudi</a>.</p>
            </aside>
          </div>
        </div>
      </div>
    </section>
"""

write("listings/residencia-edades-lahug.html", chrome(
    "1-bedroom condo in Lahug | Chow Realty",
    "Residencia Edades, Lahug: 22 sqm on the 6th floor, furnished, asking PHP 2,099,999. About 600 metres from Cebu IT Park.",
    "https://www.chowrealty.com/listings/residencia-edades-lahug.html",
    "listings",
    edades,
    og_image="https://www.chowrealty.com/assets/img/listings/edades/01_bedroom_loft_storage_wardrobe.jpg",
    extra_head="""<script type="application/ld+json">
    {"@context":"https://schema.org","@type":"RealEstateListing","name":"1-bedroom condo, Residencia Edades, Lahug","url":"https://www.chowrealty.com/listings/residencia-edades-lahug.html","image":"https://www.chowrealty.com/assets/img/listings/edades/01_bedroom_loft_storage_wardrobe.jpg","description":"22 sqm furnished condominium on the 6th floor of Residencia Edades, Lahug, Cebu City. For sale.","address":{"@type":"PostalAddress","streetAddress":"1st Street, Lahug","addressLocality":"Cebu City","addressRegion":"Cebu","addressCountry":"PH"},"floorSize":{"@type":"QuantitativeValue","value":22,"unitCode":"MTK"},"numberOfRooms":1,"offers":{"@type":"Offer","price":"2099999","priceCurrency":"PHP","availability":"https://schema.org/InStock","businessFunction":"http://purl.org/goodrelations/v1#Sell"}}
    </script>
    <link rel="preload" as="image" href="/assets/img/listings/edades/01_bedroom_loft_storage_wardrobe-1200.webp" type="image/webp">""",
))

heritage = page_title_block(
    "5-bedroom house, The Heritage",
    [("/", "Home"), ("/listings.html", "Listings"), ("", "The Heritage")],
    "Maria Luisa North, Jagobiao, Mandaue City. For sale or for rent.",
) + """
    <section class="section">
      <div class="container">
        <div class="row gy-4">
          <div class="col-lg-7 order-2 order-lg-1">
            <picture>
              <source type="image/webp" srcset="/assets/img/listings/heritage/01_exterior_corner_facade_COVER-1200.webp">
              <img src="/assets/img/listings/heritage/01_exterior_corner_facade_COVER.jpg" width="1600" height="790" alt="Exterior corner facade of the 5-bedroom house at The Heritage, Jagobiao" fetchpriority="high">
            </picture>
          </div>
          <div class="col-lg-5 order-1 order-lg-2" data-listing-id="the-heritage-jagobiao">
            <div class="page-price-box" data-price-slot>
              <div class="offer-prices">
                <p class="offer"><span class="offer-label">For sale</span> <strong>PHP 24,000,000</strong></p>
                <p class="offer-or">or</p>
                <p class="offer"><span class="offer-label">For rent</span> <strong>PHP 90,000 per month</strong></p>
              </div>
            </div>
            <p>The house is offered for sale at PHP 24,000,000, or for rent at PHP 90,000 a month. The minimum lease is one year. The two prices are alternatives. Rent is not added to the sale price.</p>
            <p>
              <a class="btn-enquiry d-inline-block me-2 mb-2" href="/contact.html?interest=buy-house&amp;listing=The%20Heritage%2C%20Jagobiao">Ask about buying</a>
              <a class="btn-enquiry d-inline-block mb-2" href="/contact.html?interest=rent&amp;listing=The%20Heritage%2C%20Jagobiao">Ask about renting</a>
            </p>
          </div>
        </div>

        <h2 class="h3 mt-5">Photographs</h2>
        <p>Thirty photographs of the house, the garden, and the subdivision gate. Select a photo to see it larger.</p>
        <div class="photo-grid" data-photo-grid>
            <button type="button" data-full="/assets/img/listings/heritage/01_exterior_corner_facade_COVER.jpg" data-alt="Exterior corner facade of the 5-bedroom house at The Heritage, Jagobiao" aria-label="Exterior corner facade of the 5-bedroom house at The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/01_exterior_corner_facade_COVER.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/02_exterior_front_gate_peacock.jpg" data-alt="Front gate of the house, with a peacock at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Front gate of the house, with a peacock at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/02_exterior_front_gate_peacock.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/03_view_subdivision_entrance_guardhouse.jpg" data-alt="View toward the subdivision entrance and guardhouse at the 5-bedroom house, The Heritage, Jagobiao" aria-label="View toward the subdivision entrance and guardhouse at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/03_view_subdivision_entrance_guardhouse.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/04_living_room.jpg" data-alt="Living room at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Living room at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/04_living_room.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/05_dining_kitchen.jpg" data-alt="Dining area and kitchen at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Dining area and kitchen at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/05_dining_kitchen.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/06_sitting_room_office.jpg" data-alt="Sitting room used as an office at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Sitting room used as an office at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/06_sitting_room_office.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/07_bedroom_with_kitchenette.jpg" data-alt="Bedroom with a kitchenette at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Bedroom with a kitchenette at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/07_bedroom_with_kitchenette.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/08_bedroom_2.jpg" data-alt="Second bedroom at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Second bedroom at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/08_bedroom_2.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/09_bedroom_3_with_ensuite.jpg" data-alt="Third bedroom, with an ensuite at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Third bedroom, with an ensuite at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/09_bedroom_3_with_ensuite.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/10_bedroom_4.jpg" data-alt="Fourth bedroom at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Fourth bedroom at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/10_bedroom_4.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/11_bathroom_jacuzzi_tub.jpg" data-alt="Bathroom with a jacuzzi tub at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Bathroom with a jacuzzi tub at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/11_bathroom_jacuzzi_tub.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/12_bathroom_2.jpg" data-alt="Second bathroom at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Second bathroom at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/12_bathroom_2.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/13_bathroom_3.jpg" data-alt="Third bathroom at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Third bathroom at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/13_bathroom_3.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/14_hallway.jpg" data-alt="Hallway at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Hallway at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/14_hallway.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/15_hallway_2.jpg" data-alt="Hallway, second view at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Hallway, second view at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/15_hallway_2.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/16_hallway_3.jpg" data-alt="Hallway, third view at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Hallway, third view at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/16_hallway_3.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/17_covered_balcony_stairs.jpg" data-alt="Covered balcony and stairs at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Covered balcony and stairs at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/17_covered_balcony_stairs.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/18_covered_terrace_plants.jpg" data-alt="Covered terrace with plants at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Covered terrace with plants at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/18_covered_terrace_plants.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/19_covered_carport.jpg" data-alt="Covered carport at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Covered carport at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/19_covered_carport.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/20_covered_service_area.jpg" data-alt="Covered service area at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Covered service area at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/20_covered_service_area.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/21_garden_from_above.jpg" data-alt="Garden seen from above at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Garden seen from above at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/21_garden_from_above.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/22_garden_lawn.jpg" data-alt="Garden lawn at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Garden lawn at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/22_garden_lawn.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/23_garden_flowers.jpg" data-alt="Garden flowers at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Garden flowers at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/23_garden_flowers.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/24_garden_side_lawn.jpg" data-alt="Lawn along the side of the house at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Lawn along the side of the house at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/24_garden_side_lawn.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/25_garden_side_path.jpg" data-alt="Path along the side of the garden at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Path along the side of the garden at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/25_garden_side_path.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/26_garden_path_pots.jpg" data-alt="Garden path with pots at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Garden path with pots at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/26_garden_path_pots.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/27_garden_path_2.jpg" data-alt="Garden path, second view at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Garden path, second view at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/27_garden_path_2.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/28_garden_tree.jpg" data-alt="Tree in the garden at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Tree in the garden at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/28_garden_tree.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/29_subdivision_heritage_gate_2023.jpg" data-alt="The Heritage subdivision gate at the 5-bedroom house, The Heritage, Jagobiao" aria-label="The Heritage subdivision gate at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/29_subdivision_heritage_gate_2023.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
            <button type="button" data-full="/assets/img/listings/heritage/30_street_view_from_balcony.jpg" data-alt="Street view from a balcony at the 5-bedroom house, The Heritage, Jagobiao" aria-label="Street view from a balcony at the 5-bedroom house, The Heritage, Jagobiao">
              <img src="/assets/img/listings/heritage/thumbs/30_street_view_from_balcony.webp" alt="" width="640" height="480" loading="lazy" decoding="async">
            </button>
        </div>
        <dialog class="photo-lightbox" data-photo-lightbox aria-label="Photograph">
          <button type="button" class="photo-close" data-photo-close aria-label="Close">×</button>
          <button type="button" class="photo-nav photo-prev" data-photo-prev aria-label="Previous photo">‹</button>
          <button type="button" class="photo-nav photo-next" data-photo-next aria-label="Next photo">›</button>
          <img alt="">
          <p class="photo-caption"></p>
        </dialog>

        <div class="row mt-4">
          <div class="col-lg-8 prose">
            <h2>The house</h2>
            <p>A 5-bedroom house and lot in The Heritage, Maria Luisa North, Barangay Jagobiao, Mandaue City. The lot is 401 square metres. The floor area is 320.79 square metres. We do not have a year built, a bathroom count, or a furnishing list yet, so those are not stated here.</p>
            <table class="facts">
              <tbody>
                <tr><th scope="row">Asking sale price</th><td>PHP 24,000,000</td></tr>
                <tr><th scope="row">Asking rent</th><td>PHP 90,000 per month. Minimum lease 1 year.</td></tr>
                <tr><th scope="row">Lot area</th><td>401 sqm</td></tr>
                <tr><th scope="row">Floor area</th><td>320.79 sqm</td></tr>
                <tr><th scope="row">Bedrooms</th><td>5</td></tr>
                <tr><th scope="row">Photographs</th><td>30 photographs on this page</td></tr>
              </tbody>
            </table>
            <h2>Who can buy the land</h2>
            <p>This sale includes the land. A foreign individual generally cannot hold title to land in the Philippines, so a foreign buyer cannot simply take the Transfer Certificate of Title in their own name. A Filipino citizen can. Some buyers look at a Filipino spouse holding title, a Philippine corporation that is genuinely at least 60% Filipino-owned, or a long-term lease instead of a sale. Those are lawyer's documents, not a form we fill in on a call. Nominee arrangements, where a Filipino holds title while a foreigner keeps the real control, can break the Anti-Dummy Law.</p>
            <p>Read the <a href="/guides/buying-a-cebu-condo-as-a-foreigner.html">note on foreign ownership</a> before you treat the sale price as something you can complete in your own name. Renting does not transfer the land, and is often the simpler path for a foreign national who wants to live in the house.</p>
            <aside class="check-note">
              <h2>Check before you rely on this</h2>
              <p>There is no public listing page to cross-check yet. Ask to see the title, the tax declaration, and the latest real property tax receipt. Association or village dues, if any, are not known to us yet.</p>
            </aside>
          </div>
        </div>
      </div>
    </section>
"""

write("listings/the-heritage-jagobiao.html", chrome(
    "5-bedroom house in Jagobiao | Chow Realty",
    "The Heritage, Maria Luisa North, Jagobiao, Mandaue: 5 bedrooms, 401 sqm lot, 320.79 sqm floor. For sale at PHP 24,000,000 or for rent at PHP 90,000 a month.",
    "https://www.chowrealty.com/listings/the-heritage-jagobiao.html",
    "listings",
    heritage,
    extra_head="""<script type="application/ld+json">
    {"@context":"https://schema.org","@type":"RealEstateListing","name":"5-bedroom house, The Heritage, Jagobiao","url":"https://www.chowrealty.com/listings/the-heritage-jagobiao.html","description":"House and lot in The Heritage, Maria Luisa North, Jagobiao, Mandaue City. 5 bedrooms, 401 sqm lot, 320.79 sqm floor area. Offered for sale or for monthly rent.","address":{"@type":"PostalAddress","addressLocality":"Mandaue City","addressRegion":"Cebu","addressCountry":"PH"},"floorSize":{"@type":"QuantitativeValue","value":320.79,"unitCode":"MTK"},"numberOfRooms":5,"offers":[{"@type":"Offer","price":"24000000","priceCurrency":"PHP","availability":"https://schema.org/InStock","businessFunction":"http://purl.org/goodrelations/v1#Sell"},{"@type":"Offer","price":"90000","priceCurrency":"PHP","availability":"https://schema.org/InStock","unitText":"MONTH","businessFunction":"http://purl.org/goodrelations/v1#LeaseOut"}]}
    </script>""",
))

template = page_title_block(
    "[Listing title]",
    [("/", "Home"), ("/listings.html", "Listings"), ("", "Template")],
    "This file is a template for a new listing. It is not a property for sale.",
) + """
    <section class="section">
      <div class="container prose">
        <aside class="check-note">
          <h2>How to publish a listing</h2>
          <ol>
            <li>Copy this file to <code>listings/your-slug.html</code>.</li>
            <li>Add an object to <code>assets/data/listings.js</code>. Set <code>prices.sale</code> and <code>prices.rentMonthly</code> to whole peso amounts, or to <code>null</code> if that offer does not exist. A listing can have both.</li>
            <li>Set <code>data-listing-id</code> on the price column to the same <code>id</code>. The price box is rewritten from that file when JavaScript runs.</li>
            <li>Remove the noindex tag, write the facts you actually have, and add the URL to <code>sitemap.xml</code>.</li>
          </ol>
        </aside>
        <div data-listing-id="REPLACE_WITH_ID">
          <div class="page-price-box" data-price-slot>
            <div class="offer-prices">
              <p class="offer"><span class="offer-label">For sale</span> <strong>PHP 0</strong></p>
              <p class="offer-or">or</p>
              <p class="offer"><span class="offer-label">For rent</span> <strong>PHP 0 per month</strong></p>
            </div>
          </div>
        </div>
        <p>Delete whichever price does not apply. Do not invent photographs, dues, or distances.</p>
      </div>
    </section>
"""

write("listings/TEMPLATE.html", chrome(
    "Listing template | Chow Realty",
    "Internal template for adding a Chow Realty listing. Not a property for sale.",
    "https://www.chowrealty.com/listings/TEMPLATE.html",
    "listings",
    template,
    robots="noindex, nofollow",
))

guides_index = page_title_block(
    "Guides",
    [("/", "Home"), ("", "Guides")],
    "Short notes for people buying in Cebu from overseas. They are general. Check the points marked in each article.",
) + """
    <section class="section">
      <div class="container">
        <div class="row gy-4">
          <div class="col-md-4">
            <article class="guide-card">
              <h2 class="h3"><a class="stretched-link" href="/guides/buying-a-cebu-condo-as-a-foreigner.html">Buying a Cebu condo as a foreigner</a></h2>
              <p>The 40% cap, why a house and lot is different, and what to have a lawyer read.</p>
            </article>
          </div>
          <div class="col-md-4">
            <article class="guide-card">
              <h2 class="h3"><a class="stretched-link" href="/guides/srrv-retirement-visa.html">SRRV retirement visa overview</a></h2>
              <p>What the Philippine Retirement Authority currently publishes about deposits, and what a broker does not do.</p>
            </article>
          </div>
          <div class="col-md-4">
            <article class="guide-card">
              <h2 class="h3"><a class="stretched-link" href="/guides/costs-and-taxes-buying-philippines.html">Costs and taxes when buying</a></h2>
              <p>The taxes people meet at closing, and why the asking price is not the full cheque.</p>
            </article>
          </div>
        </div>
      </div>
    </section>
"""

write("guides/index.html", chrome(
    "Guides for Cebu buyers | Chow Realty",
    "Plain guides on buying a Cebu condo as a foreigner, the SRRV retirement visa, and taxes when you buy property in the Philippines.",
    "https://www.chowrealty.com/guides/",
    "guides",
    guides_index,
))

foreign_guide = page_title_block(
    "Buying a Cebu condo as a foreigner",
    [("/", "Home"), ("/guides/", "Guides"), ("", "Foreign buyers")],
    "General information for people who are not Philippine citizens. Not legal advice. Written in December 2026.",
) + """
    <section class="section">
      <div class="container">
        <div class="col-lg-8 prose">
          <p>Most overseas clients ask the same thing first: can the title go in my name? For a condominium unit, often yes. For a house and the land under it, usually no, if you are not a Philippine citizen. The rest of this note is that distinction, and the checks that should happen before any money moves.</p>
          <h2>A condo unit</h2>
          <p>The Condominium Act (Republic Act No. 4726) allows foreigners to own condominium units. What they own is the unit, plus a share in the land held by the condominium corporation. The corporation itself must stay at least 60% Filipino-owned. Foreign owners, counted together, cannot go above 40% of the corporation.</p>
          <p>That cap is on the project, not a personal quota. A building can already be full. The developer or the corporate secretary should confirm, in writing, that your purchase still fits. If they cannot, do not pay a reservation fee to "hold" a unit that cannot be titled to you.</p>
          <p>The document you want to see is the Condominium Certificate of Title, plus the tax declaration and the latest real property tax receipt. Ask whether association dues are in arrears. Unpaid dues can follow the unit.</p>
          <h2>A house and lot</h2>
          <p>The 1987 Constitution restricts ownership of land to Filipino citizens and to corporations that are at least 60% Filipino-owned. Selling a house together with its lot is a sale of land. A foreign individual should not expect the Transfer Certificate of Title to be issued in their name.</p>
          <p>Three paths come up in practice. Each one needs a Philippine lawyer. None of them is a workaround to improvise.</p>
          <ul>
            <li><strong>A Filipino spouse holds the title.</strong> The foreign spouse does not become the owner of the land. Ask the lawyer what happens to the property if the marriage ends, and do not sign a deed you have not read.</li>
            <li><strong>A Philippine corporation holds the title.</strong> Foreigners may own up to 40% of that corporation. The Filipino majority has to be real. Putting land in a Filipino's name while a foreigner keeps the control can violate the Anti-Dummy Law. Do not ask a broker to set that up.</li>
            <li><strong>A long-term lease, instead of buying the land.</strong> Some leases of private land run for many years. Whether a 50-year lease (renewable once, under the Investors' Lease Act) even applies to a particular house is a legal question. A lease is not ownership. Have it reviewed before you pay.</li>
          </ul>
          <h2>Filipino citizens and former citizens</h2>
          <p>A Filipino citizen can own a house and lot. That includes many former natural-born Filipinos who have reacquired Philippine citizenship under Republic Act No. 9225. They are citizens again for this purpose.</p>
          <p>A former natural-born Filipino who has not reacquired citizenship can still acquire land, but only within statutory size limits. The limits often quoted are 1,000 square metres of urban residential land or one hectare of rural residential land (Batas Pambansa Blg. 185), and separate, larger limits for land used in business. Those ceilings, and the paperwork, should be read in the current law. Do not assume a 401 square metre lot is automatically allowed. A foreign spouse who never held Philippine citizenship is still a foreign national.</p>
          <h2>Buying without being in Cebu</h2>
          <p>A video tour is enough to decide whether you want a lawyer to look. It is not a title search. Practical points we walk through with clients:</p>
          <ul>
            <li>Get a tax identification number from the BIR. A transfer into your name needs one.</li>
            <li>Know whether a reservation fee is refundable, and get a receipt in the name of the seller or developer.</li>
            <li>Do not send the purchase price to a personal account you cannot tie to the property.</li>
            <li>Agree the price in pesos. A budget in euros or dollars moves with the exchange rate.</li>
            <li>Read the separate note on <a href="/guides/costs-and-taxes-buying-philippines.html">costs and taxes</a>. The asking price is not the full cost.</li>
          </ul>
          <aside class="check-note">
            <h3>Check before you rely on this</h3>
            <p>Constitution Article XII, the Condominium Act, the Anti-Dummy Law, RA 9225, and the land limits for former Filipinos are the areas this note is drawn from. Wording and practice change. A Philippine lawyer, not this page, should say whether a specific deed can be registered in your name.</p>
          </aside>
          <p><a href="/contact.html?interest=buy-condo">Ask Chow Realty about a condo</a> or <a href="/listings.html">see the current listings</a>.</p>
        </div>
      </div>
    </section>
"""

write("guides/buying-a-cebu-condo-as-a-foreigner.html", chrome(
    "Buying a Cebu condo as a foreigner | Chow Realty",
    "Foreigners can own a Philippine condo unit within the 40% cap. A house and lot is different, because the land cannot be titled to a foreign individual.",
    "https://www.chowrealty.com/guides/buying-a-cebu-condo-as-a-foreigner.html",
    "guides",
    foreign_guide,
))

srrv = page_title_block(
    "SRRV retirement visa: a plain overview",
    [("/", "Home"), ("/guides/", "Guides"), ("", "SRRV")],
    "Figures below are from PRA documents we read in December 2026. Confirm them on pra.gov.ph before you transfer money.",
) + """
    <section class="section">
      <div class="container">
        <div class="col-lg-8 prose">
          <p>The Special Resident Retiree's Visa (SRRV) lets a qualifying foreign national live in the Philippines as a special resident retiree. It is handled by the Philippine Retirement Authority (PRA), and the visa itself is issued through the Bureau of Immigration. Chow Realty does not file it, and buying a condo does not grant it.</p>
          <p>The notes below follow PRA's Expanded SRRV Program sheet (issue date August 2025) and the processing checklist revised in September 2025, as also reflected in the PRA Citizen's Charter, 2026, 2nd edition. PRA replaces these files. If a number here disagrees with the current page on <a href="https://www.pra.gov.ph/">pra.gov.ph</a>, the PRA page wins.</p>
          <h2>Who the current sheet is written for</h2>
          <p>The principal applicant is at least 40. A legal spouse can be included, and an unmarried dependent child under 21. Former Filipinos can apply, with some nationalities restricted by the Department of Foreign Affairs. The applicant needs a passport and, in the checklist we read, a tourist visa with time still on it. There is also a medical exam and a police clearance. Get the current checklist from PRA rather than from a blog.</p>
          <h2>SRRV Classic deposits</h2>
          <p>Classic is the standard option on the current sheet. The visa deposit is placed with a PRA-accredited bank. It is not the purchase price of a home. The deposit described below covers the principal applicant and two dependents. Each further dependent adds USD 15,000.</p>
          <div class="table-responsive">
            <table class="facts">
              <thead>
                <tr><th scope="col">Age</th><th scope="col">With a qualifying pension</th><th scope="col">Without that pension</th></tr>
              </thead>
              <tbody>
                <tr><th scope="row">40 to 49</th><td>USD 25,000</td><td>USD 50,000</td></tr>
                <tr><th scope="row">50 and over</th><td>USD 15,000</td><td>USD 30,000</td></tr>
              </tbody>
            </table>
          </div>
          <p>For the pensioner column, PRA asks for proof of a lifetime pension of at least USD 800 a month for a single applicant, or USD 1,000 a month when dependents are included. The documents are to be apostilled or authenticated. "Pension" here means what PRA accepts, not any regular transfer from a savings account. Ask PRA if yours qualifies.</p>
          <p>The same checklist lists a PRA processing fee of USD 1,500 for the principal applicant and USD 300 for each dependent, and a Classic annual fee of USD 360, plus USD 100 for each dependent beyond two. Fees move. Read the current table.</p>
          <h2>SRRV Courtesy</h2>
          <p>Courtesy is a narrower option, for former Filipinos and for some foreign nationals who meet PRA's courtesy rules (the sheet refers to categories such as retired diplomats and certain others — read the definition, do not assume you are in it). Deposits on the August 2025 sheet are lower: for foreign nationals, USD 6,000 (age 40–49, no pension), USD 3,000 (age 40–49 with pension), and USD 1,500 at 50 and over. For former Filipinos, USD 3,000 at age 40–49 and USD 1,500 at 50 and over. Eligibility is the part people get wrong. Ask PRA before you count on these figures.</p>
          <h2>Older names you may still see</h2>
          <p>Guides from a few years ago describe SRRV Smile, often at a USD 20,000 deposit, and sometimes SRRV Human Touch. The August 2025 expanded-program sheet and the September 2025 checklist we read list Classic and Courtesy as the deposit options for that process. If a website still offers Smile as a new application, check the current PRA form before you pay anyone an "assistance" fee.</p>
          <h2>What this has to do with a home</h2>
          <p>The visa deposit is not a down payment on a condo, and it does not let a foreign national own land. Some retirees rent for a year before they buy. Others buy a condo within the 40% foreign cap and live in it. A house and lot is a land problem, described in the <a href="/guides/buying-a-cebu-condo-as-a-foreigner.html">foreign buyer guide</a>, whether or not you hold an SRRV.</p>
          <p>We can help you look at homes in Cebu, including by video if you are still in Europe, and Jensen can meet you in Valencia to talk it through. The visa application goes to PRA.</p>
          <aside class="check-note">
            <h3>Check before you rely on this</h3>
            <p>Deposits, ages, fees, and which SRRV options are open have all changed before. Open the current Expanded SRRV Program sheet and the Citizen's Charter on pra.gov.ph, or email PRA, and treat those as the source. This page is a reading note, not an application form.</p>
          </aside>
          <p><a href="/contact.html?interest=retirement">Tell us you are looking at retirement</a></p>
        </div>
      </div>
    </section>
"""

write("guides/srrv-retirement-visa.html", chrome(
    "SRRV retirement visa overview | Chow Realty",
    "A cautious overview of the Philippine SRRV: Classic visa deposits from PRA's 2025–2026 materials, and what a Cebu broker does not file for you.",
    "https://www.chowrealty.com/guides/srrv-retirement-visa.html",
    "guides",
    srrv,
))

taxes = page_title_block(
    "Costs and taxes when buying in the Philippines",
    [("/", "Home"), ("/guides/", "Guides"), ("", "Costs and taxes")],
    "The asking price is in pesos. Closing costs depend on who the seller is and what the deed says. Written in December 2026.",
) + """
    <section class="section">
      <div class="container">
        <div class="col-lg-8 prose">
          <p>A listing price is the seller's asking price. It is not a quote for everything you will pay to have the title transferred, and it is not a quote for the first year of owning the home. Who pays each tax is a line in the contract. In many sales the seller is expected to bear capital gains tax and the buyer the transfer costs, but that is a custom, not a rule you can rely on if the deed says otherwise.</p>
          <p>Get a written computation before you pay a reservation fee. The items below are the ones buyers usually meet. Rates are the commonly applied ones under the National Internal Revenue Code as amended by the TRAIN law, and under the Local Government Code. Confirm them with the BIR and the city treasurer on the day you buy.</p>
          <h2>Taxes and fees at transfer</h2>
          <ul>
            <li><strong>Capital gains tax, often 6%.</strong> When an individual sells real property that is a capital asset (a home not used in business), the tax is 6% of the higher of the gross selling price, the BIR zonal value, or the fair market value on the tax declaration. It is usually treated as the seller's tax. If the seller is in the business of selling property, a creditable withholding tax can apply instead, at rates that depend on the price. Which one applies is easy to get wrong. Ask a BIR-accredited practitioner or a lawyer.</li>
            <li><strong>Documentary stamp tax, 1.5%.</strong> Computed on the higher of the consideration or the fair market value / zonal value. The deed should say who hands this over.</li>
            <li><strong>Local transfer tax.</strong> Provinces may charge up to 0.5% of the higher of the consideration or the fair market value. Cities may charge up to 50% more than the provincial ceiling, which is why you will hear 0.75%. Cebu City, Lapu-Lapu, and Mandaue are cities. The ordinance sets the actual rate. Ask that city's treasurer.</li>
            <li><strong>Registration fees.</strong> The Registry of Deeds charges on a sliding schedule. It is not a flat percentage we can honestly print here. There is also a notarial fee for the deed of absolute sale.</li>
            <li><strong>Value-added tax, 12%, sometimes.</strong> A VAT-registered developer selling a new residential unit can have to charge VAT once the price is above a threshold the BIR adjusts. Secondary sales by private individuals are often outside VAT, but do not assume that, and ask whether any price you were quoted already includes it. The threshold number is one to look up, not memorise from a webpage.</li>
          </ul>
          <h2>After you own it</h2>
          <p>You will pay a yearly real property tax. In cities the basic tax can be up to 2% of the assessed value, plus a 1% special education fund. The assessed value is a fraction of the fair market value, set locally, so you cannot multiply the purchase price by 2% and call that the bill. Condos and subdivisions also charge monthly dues. On our current listings, Saekyung Village 1 is listed with dues of PHP 3,000 a month and Residencia Edades with PHP 1,500. Both figures need to be confirmed with the admin. We do not yet have a dues figure for the Jagobiao house.</p>
          <h2>If you are paying from overseas</h2>
          <p>You will need a tax identification number from the BIR before the property can be transferred into your name. Bank charges and the peso exchange rate sit outside the deed. Agree the price in pesos, and be wary of anyone who wants the balance sent to a personal account.</p>
          <p>A rough market saying is that buyer-side cash on top of the price is "several percent." That saying hides whether capital gains tax has been pushed onto the buyer. Use a written computation for the specific property instead.</p>
          <aside class="check-note">
            <h3>Check before you rely on this</h3>
            <p>The 6% and 1.5% rates have been stable for several years and can still be amended. Local transfer tax depends on the city ordinance. VAT thresholds have been raised more than once. A lawyer or an accredited tax agent should sign off on the computation for your deed. This page is not that computation.</p>
          </aside>
          <p><a href="/contact.html">Ask us for a viewing first</a>. We will not guess your closing costs on a chat message.</p>
        </div>
      </div>
    </section>
"""

write("guides/costs-and-taxes-buying-philippines.html", chrome(
    "Costs and taxes when buying in the Philippines | Chow Realty",
    "What sits on top of a Philippine property price: capital gains tax, documentary stamp tax, local transfer tax, registration, VAT, and yearly dues.",
    "https://www.chowrealty.com/guides/costs-and-taxes-buying-philippines.html",
    "guides",
    taxes,
))

print("all pages written")
