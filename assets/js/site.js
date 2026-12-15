(function () {
  "use strict";

  var cfg = window.CHOW_CONFIG || {};

  function emailReady(value) {
    var email = (value || "").trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return "";
    if (/to confirm|email_not_set|example\.com|placeholder/i.test(email)) return "";
    return email;
  }

  function keyReady(value) {
    var key = (value || "").trim();
    if (key.length < 8) return "";
    if (/paste|your_access|todo|xxxx|placeholder|to confirm/i.test(key)) return "";
    return key;
  }

  function formatNumber(amount) {
    return Number(amount).toLocaleString("en-US");
  }

  function offerPricesHtml(prices) {
    var sale = prices && prices.sale != null && prices.sale !== "";
    var rent = prices && prices.rentMonthly != null && prices.rentMonthly !== "";
    var html = '<div class="offer-prices">';
    if (sale) {
      html += '<p class="offer"><span class="offer-label">For sale</span> <strong>PHP ' + formatNumber(prices.sale) + "</strong></p>";
    }
    if (sale && rent) {
      html += '<p class="offer-or">or</p>';
    }
    if (rent) {
      html += '<p class="offer"><span class="offer-label">For rent</span> <strong>PHP ' + formatNumber(prices.rentMonthly) + " per month</strong></p>";
    }
    if (!sale && !rent) {
      html += '<p class="offer">Price on request</p>';
    }
    html += "</div>";
    return html;
  }

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function whatsappHref() {
    var number = cfg.whatsappNumber || "639171671089";
    var message = cfg.whatsappMessage || "Hello Chow Realty, I have a question about Cebu property.";
    return "https://wa.me/" + number + "?text=" + encodeURIComponent(message);
  }

  function init() {
    var email = emailReady(cfg.contactEmail);
    var licenceNo = (cfg.prcLicenceNo || "").trim();
    var licenceKnown = licenceNo && !/confirm/i.test(licenceNo);
    var licenceLine = licenceKnown
      ? "PRC Real Estate Broker Reg. No. " + licenceNo
      : "PRC Real Estate Broker Reg. No. [TO CONFIRM]";
    var validUntil = (cfg.prcLicenceValidUntil || "").trim();
    var accessKey = keyReady(cfg.web3formsAccessKey);

    document.querySelectorAll("[data-contact-email]").forEach(function (el) {
      if (email) {
        el.textContent = email;
        if (el.tagName === "A") el.setAttribute("href", "mailto:" + email);
      } else {
        el.textContent = "[TO CONFIRM]";
        if (el.tagName === "A") el.setAttribute("href", "/contact.html");
      }
    });

    document.querySelectorAll("[data-prc-line]").forEach(function (el) {
      if (el.querySelector("strong")) {
        el.innerHTML = "<strong>" + esc(licenceLine) + "</strong>";
      } else {
        el.textContent = licenceLine;
      }
    });

    document.querySelectorAll("[data-prc-valid]").forEach(function (el) {
      if (!validUntil) {
        el.hidden = true;
        el.textContent = "";
        return;
      }
      el.hidden = false;
      el.textContent = "Valid until " + validUntil;
    });

    document.querySelectorAll("[data-whatsapp]").forEach(function (el) {
      el.setAttribute("href", whatsappHref());
    });

    document.querySelectorAll("[data-phone]").forEach(function (el) {
      var display = cfg.phoneDisplay || "+63 917 167 1089";
      var tel = cfg.phoneTel || "+639171671089";
      el.textContent = display;
      if (el.tagName === "A") el.setAttribute("href", "tel:" + tel);
    });

    var listings = window.CHOW_LISTINGS || [];
    var byId = {};
    listings.forEach(function (item) {
      byId[item.id] = item;
    });

    document.querySelectorAll("[data-listing-grid]").forEach(function (grid) {
      if (!listings.length) return;
      grid.innerHTML = listings.map(function (item) {
        var image = item.image || {};
        return (
          '<div class="col-lg-4 col-md-6">' +
            '<article class="listing-card" data-listing-id="' + esc(item.id) + '">' +
              '<a class="listing-card-link" href="' + esc(item.href) + '">' +
                '<div class="listing-card-media">' +
                  "<picture>" +
                    '<source type="image/webp" srcset="' + esc(image.webp) + '">' +
                    '<img src="' + esc(image.jpg) + '" alt="' + esc(image.alt) + '" width="' + esc(image.width) + '" height="' + esc(image.height) + '" loading="lazy" decoding="async">' +
                  "</picture>" +
                "</div>" +
                '<div class="listing-card-body">' +
                  '<div data-price-slot>' + offerPricesHtml(item.prices) + "</div>" +
                  "<h3>" + esc(item.title) + "</h3>" +
                  '<p class="listing-meta">' + esc(item.meta) + "</p>" +
                  '<p class="listing-where">' + esc(item.location) + "</p>" +
                "</div>" +
              "</a>" +
            "</article>" +
          "</div>"
        );
      }).join("");
    });

    document.querySelectorAll("[data-price-slot]").forEach(function (slot) {
      var holder = slot.closest("[data-listing-id]");
      if (!holder) return;
      var item = byId[holder.getAttribute("data-listing-id")];
      if (!item) return;
      slot.innerHTML = offerPricesHtml(item.prices);
    });

    document.querySelectorAll("form.enquiry-form").forEach(function (form) {
      var keyInput = form.querySelector('input[name="access_key"]');
      var button = form.querySelector('button[type="submit"]');
      var status = form.querySelector(".form-status");
      if (accessKey && keyInput) {
        form.setAttribute("action", "https://api.web3forms.com/submit");
        form.setAttribute("method", "post");
        keyInput.value = accessKey;
        if (button) button.textContent = "Send enquiry";
      } else if (button) {
        button.textContent = email ? "Email this enquiry" : "Send enquiry";
      }

      form.addEventListener("submit", function (event) {
        if (accessKey) return;
        event.preventDefault();
        var data = new FormData(form);
        if (String(data.get("botcheck") || "").trim()) return;
        var lines = [
          "Name: " + (data.get("name") || ""),
          "Email: " + (data.get("email") || ""),
          "Phone / WhatsApp: " + (data.get("phone") || ""),
          "Country: " + (data.get("country") || ""),
          "Budget: " + (data.get("budget") || ""),
          "Interest: " + (data.get("interest") || ""),
          "Listing: " + (data.get("listing") || ""),
          "",
          String(data.get("message") || "")
        ];
        var body = lines.join("\n");
        if (!email) {
          if (status) {
            status.hidden = false;
            status.textContent = "Email is not connected on this site yet. Message us on WhatsApp, or copy the note below and send it once an address is published.";
          }
          var box = form.querySelector(".mailto-copy");
          if (box) {
            box.hidden = false;
            box.value = body;
          }
          return;
        }
        window.location.href = "mailto:" + email + "?subject=" + encodeURIComponent("Enquiry from chowrealty.com") + "&body=" + encodeURIComponent(body);
        if (status) {
          status.hidden = false;
          status.textContent = "Your email app should open with this enquiry. If it does not, use the address in the footer.";
        }
      });
    });

    var params = new URLSearchParams(window.location.search);
    var interest = params.get("interest");
    var listing = params.get("listing");
    document.querySelectorAll("form.enquiry-form").forEach(function (form) {
      if (interest) {
        var select = form.querySelector('select[name="interest"]');
        if (select && select.querySelector('option[value="' + interest.replace(/"/g, "") + '"]')) {
          select.value = interest;
        }
      }
      if (listing) {
        var hidden = form.querySelector('input[name="listing"]');
        if (hidden) hidden.value = listing;
        var message = form.querySelector('textarea[name="message"]');
        if (message && !message.value.trim()) {
          message.value = "I would like to know more about " + listing + ".";
        }
      }
    });

    var schemaEl = document.getElementById("broker-schema");
    if (schemaEl) {
      try {
        var data = JSON.parse(schemaEl.textContent);
        if (email) data.email = email;
        if (licenceKnown) {
          data.identifier = {
            "@type": "PropertyValue",
            "name": "PRC Real Estate Broker Registration",
            "value": licenceNo
          };
          if (data.founder && typeof data.founder === "object") {
            var credential = {
              "@type": "EducationalOccupationalCredential",
              "credentialCategory": "Real Estate Broker",
              "identifier": licenceNo,
              "recognizedBy": {
                "@type": "GovernmentOrganization",
                "name": "Professional Regulation Commission"
              }
            };
            if (validUntil) credential.expires = validUntil;
            data.founder.name = "Jensen Rex G. Chow";
            delete data.founder.alternateName;
            data.founder.hasCredential = credential;
          }
        }
        schemaEl.textContent = JSON.stringify(data);
      } catch (err) {
        /* Leave the static schema in place. */
      }
    }

    var privacy = document.querySelector("[data-privacy]");
    var ga = (cfg.ga4MeasurementId || "").trim();
    if (privacy && /^G-[A-Z0-9]+$/.test(ga)) {
      privacy.textContent += " This site uses analytics cookies if you allow them in your browser.";
    }
    if (/^G-[A-Z0-9]+$/.test(ga)) {
      var script = document.createElement("script");
      script.async = true;
      script.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(ga);
      document.head.appendChild(script);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", ga);
    }

    document.querySelectorAll("[data-photo-grid]").forEach(function (grid) {
      var dialog = document.querySelector("[data-photo-lightbox]");
      if (!dialog || !dialog.showModal) return;
      var img = dialog.querySelector("img");
      var caption = dialog.querySelector(".photo-caption");
      var buttons = Array.prototype.slice.call(grid.querySelectorAll("[data-full]"));
      var index = 0;

      function show(next) {
        if (!buttons.length) return;
        index = (next + buttons.length) % buttons.length;
        var button = buttons[index];
        img.src = button.getAttribute("data-full");
        img.alt = button.getAttribute("data-alt") || "";
        if (caption) caption.textContent = (index + 1) + " of " + buttons.length + ". " + img.alt;
        if (!dialog.open) dialog.showModal();
      }

      buttons.forEach(function (button, buttonIndex) {
        button.addEventListener("click", function () { show(buttonIndex); });
      });
      dialog.querySelector("[data-photo-prev]").addEventListener("click", function () { show(index - 1); });
      dialog.querySelector("[data-photo-next]").addEventListener("click", function () { show(index + 1); });
      dialog.querySelector("[data-photo-close]").addEventListener("click", function () { dialog.close(); });
      dialog.addEventListener("click", function (event) {
        if (event.target === dialog) dialog.close();
      });
      dialog.addEventListener("keydown", function (event) {
        if (event.key === "ArrowRight") { event.preventDefault(); show(index + 1); }
        if (event.key === "ArrowLeft") { event.preventDefault(); show(index - 1); }
      });
      dialog.addEventListener("close", function () {
        img.removeAttribute("src");
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
