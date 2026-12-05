/* FieldBridge Analytics  |  site behaviour */
(function () {
  "use strict";

  // Mobile navigation
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.textContent = "Menu";
        toggle.focus();
      }
    });
  }

  // Work page filters (service, industry, country, tool). Also reads ?tool= etc. from the URL.
  var filterForm = document.getElementById("work-filters");
  if (filterForm) {
    var items = Array.prototype.slice.call(document.querySelectorAll("[data-project]"));
    var countEl = document.getElementById("work-count");
    var emptyEl = document.getElementById("work-empty");
    var keys = ["service", "industry", "country", "tool"];
    var params = new URLSearchParams(window.location.search);
    keys.forEach(function (k) {
      var v = params.get(k);
      var sel = filterForm.elements[k];
      if (v && sel && sel.querySelector('option[value="' + CSS.escape(v) + '"]')) sel.value = v;
    });

    var apply = function (push) {
      var shown = 0;
      var active = {};
      keys.forEach(function (k) { active[k] = filterForm.elements[k].value; });
      items.forEach(function (el) {
        var ok = keys.every(function (k) {
          if (!active[k]) return true;
          return (" " + el.getAttribute("data-" + k) + " ").indexOf(" " + active[k] + " ") > -1;
        });
        el.hidden = !ok;
        if (ok) shown++;
      });
      countEl.textContent = shown === 1 ? "Showing 1 project" : "Showing " + shown + " projects";
      emptyEl.style.display = shown ? "none" : "block";
      if (push) {
        var q = new URLSearchParams();
        keys.forEach(function (k) { if (active[k]) q.set(k, active[k]); });
        var url = window.location.pathname + (q.toString() ? "?" + q.toString() : "");
        window.history.replaceState(null, "", url);
      }
    };
    filterForm.addEventListener("change", function () { apply(true); });
    filterForm.addEventListener("reset", function () { setTimeout(function () { apply(true); }, 0); });
    filterForm.addEventListener("submit", function (e) { e.preventDefault(); });
    apply(false);
  }

  // Contact form: sends to contact.php and shows the result on the page
  var form = document.getElementById("contact-form");
  if (form && window.fetch) {
    var status = document.getElementById("form-status");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var btn = form.querySelector("button[type=submit]");
      status.className = "form-status";
      if (!form.checkValidity()) { form.reportValidity(); return; }
      btn.disabled = true;
      btn.textContent = "Sending";
      var endpoint = form.getAttribute("data-ajax") || form.action;
      fetch(endpoint, { method: "POST", body: new FormData(form), headers: { "Accept": "application/json" } })
        .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
        .then(function (data) {
          if (data && (data.ok || data.success === true || data.success === "true")) {
            form.reset();
            status.textContent = "Message sent. We reply within one working day.";
            status.className = "form-status ok";
          } else {
            status.textContent = (data && (data.error || data.message)) ? (data.error || data.message) : "Your message was not sent. Email us directly instead.";
            status.className = "form-status err";
          }
        })
        .catch(function () {
          status.textContent = "Your message was not sent because the connection failed. Check your internet and try again, or email us directly.";
          status.className = "form-status err";
        })
        .then(function () {
          btn.disabled = false;
          btn.textContent = "Send message";
          status.focus();
        });
    });
  }

  // Show a message when the no-JavaScript form fallback returns an error
  var st = document.getElementById("form-status");
  if (st && /[?&]error=1/.test(window.location.search)) {
    st.textContent = "Your message was not sent. Check the form and try again, or email us directly.";
    st.className = "form-status err";
  }
  var svcSel = document.getElementById("c-service");
  var want = new URLSearchParams(window.location.search).get("service");
  if (svcSel && want) {
    Array.prototype.forEach.call(svcSel.options, function (o) {
      if (o.value.toLowerCase().replace(/[^a-z]+/g, "-").indexOf(want.replace("fieldbridge-", "")) > -1) svcSel.value = o.value;
    });
  }

  // Load stamp used by the spam check in contact.php
  var ts = document.getElementById("form-ts");
  if (ts) ts.value = Math.floor(Date.now() / 1000);
})();
