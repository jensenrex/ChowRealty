Chow Realty — static site for GitHub Pages (www.chowrealty.com).

Template Name: EstateAgency
Template URL: https://bootstrapmade.com/real-estate-agency-bootstrap-template/
Author: BootstrapMade.com
License: https://bootstrapmade.com/license/
The BootstrapMade credit in the footer must stay.

Edit these before the site is finished:

1. assets/js/site-config.js
   - contactEmail is jensen@chowrealty.com.
   - web3formsAccessKey (https://web3forms.com). Leave blank to keep mailto / WhatsApp only.
   - ga4MeasurementId. Leave blank and Google Analytics stays off.
   - prcLicenceNo is 0018663 (Jensen Rex G. Chow, Real Estate Broker).
   - prcLicenceValidUntil. Leave blank until the validity date is known. The site hides that line while it is empty.
2. Confirm the Cebu IT Park office address is still current.
3. Confirm https://www.linkedin.com/company/chowrealty
4. Add photographs for the Jagobiao house when you have them.

Listings live in assets/data/listings.js.
prices.sale and prices.rentMonthly are separate. Set either, or both, in pesos.
Use null when that offer does not exist.
Cards are drawn from that file. Each property also has a page under listings/.
Copy listings/TEMPLATE.html when you add one, then add the URL to sitemap.xml.

Page copy is assembled by scripts/build_pages.py. Re-run it after editing the copy
in that script. Price figures on the live cards and on each listing's price box
are filled from listings.js in the browser, so a price change there shows up
without rebuilding. Keep the written sentences on the listing page in step with it.

The bare domain chowrealty.com still needs DNS at the registrar. This repo only
serves www.chowrealty.com.
