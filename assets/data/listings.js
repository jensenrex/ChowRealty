/* =============================================================================
 * CHOW REALTY — LISTINGS
 *
 * Cards on the homepage and on listings.html are drawn from this array.
 * Each property also has its own page under /listings/ (copy TEMPLATE.html).
 *
 * prices.sale         — asking sale price in Philippine pesos, or null
 * prices.rentMonthly  — monthly rent in Philippine pesos, or null
 * A listing may be for sale, for rent, or both. Set either number, or both.
 * Do not put a rent figure in the sale field.
 *
 * To add a listing:
 * 1. Copy an object below and fill it in. Keep prices as whole numbers.
 * 2. Copy listings/TEMPLATE.html to listings/your-slug.html, remove the
 *    noindex tag, and write the page. Set data-listing-id to the same id.
 * 3. Add the new URL to sitemap.xml.
 * ============================================================================= */
window.CHOW_LISTINGS = [
  {
    id: "saekyung-village-marigondon",
    href: "/listings/saekyung-village-marigondon.html",
    title: "2-bedroom condo, Saekyung Village 1",
    location: "Marigondon, Lapu-Lapu City",
    meta: "68 sqm · 15th floor · 2 bedrooms",
    prices: {
      sale: 3899999,
      rentMonthly: 28999
    },
    image: {
      webp: "/assets/img/listings/saekyung-village-800.webp",
      jpg: "/assets/img/listings/saekyung-village-1200.jpg",
      alt: "Living area of the 2-bedroom condo at Saekyung Village 1, Marigondon, looking toward the kitchen",
      width: 800,
      height: 578
    },
    interest: "buy-condo"
  },
  {
    id: "residencia-edades-lahug",
    href: "/listings/residencia-edades-lahug.html",
    title: "1-bedroom condo, Residencia Edades",
    location: "Lahug, Cebu City",
    meta: "22 sqm · 6th floor · 1 bedroom",
    prices: {
      sale: 2099999,
      rentMonthly: null
    },
    image: {
      webp: "/assets/img/listings/edades/01-card.webp",
      jpg: "/assets/img/listings/edades/01_bedroom_loft_storage_wardrobe.jpg",
      alt: "Bedroom with a loft, storage, and a wardrobe at Residencia Edades, Lahug",
      width: 800,
      height: 600
    },
    interest: "buy-condo"
  },
  {
    id: "the-heritage-jagobiao",
    href: "/listings/the-heritage-jagobiao.html",
    title: "5-bedroom house, The Heritage",
    location: "Jagobiao, Mandaue City",
    meta: "320.79 sqm floor · 401 sqm lot · 5 bedrooms",
    prices: {
      sale: 24000000,
      rentMonthly: 90000
    },
    image: {
      webp: "/assets/img/listings/heritage/01-card.webp",
      jpg: "/assets/img/listings/heritage/01_exterior_corner_facade_COVER.jpg",
      alt: "Exterior corner facade of the 5-bedroom house at The Heritage, Jagobiao",
      width: 800,
      height: 395
    },
    rentNote: "Minimum lease 1 year",
    interest: "buy-house"
  }
];
