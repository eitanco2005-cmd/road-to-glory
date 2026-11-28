/* תכנון פלוס – guest money helpers (R8). Nothing leaves the browser.
 *  1. Copy buttons: <button data-copy="#el"> copies the text (or value) of #el.
 *  2. Gift calculator "send now" helper (#send-helper on tools/wedding-gift/): reads the recommended amount,
 *     offers common round amounts, builds a greeting with the guest's names, and shows the amount in Hebrew
 *     words for a check. Exposed as window.TPMoney for tests.
 */
(function () {
  "use strict";

  /* ---------- copy ---------- */
  function copyText(text, btn) {
    function done() {
      if (!btn) return;
      var old = btn.getAttribute("data-label") || btn.textContent;
      btn.setAttribute("data-label", old);
      btn.textContent = "✓ הועתק";
      setTimeout(function () { btn.textContent = old; }, 1600);
    }
    // Confirm immediately; some browsers never settle the clipboard promise without a permission prompt.
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).catch(function () { fallback(text); });
    } else { fallback(text); }
    done();
  }
  function fallback(text) {
    var ta = document.createElement("textarea");
    ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); } catch (e) { /* ignore */ }
    document.body.removeChild(ta);
  }
  document.addEventListener("click", function (e) {
    var btn = e.target.closest && e.target.closest("[data-copy]");
    if (!btn) return;
    e.preventDefault();
    var el = document.querySelector(btn.getAttribute("data-copy"));
    if (!el) return;
    var text = ("value" in el && el.tagName !== "BUTTON") ? el.value : el.textContent;
    window.TPMoney.lastCopied = text.trim();
    copyText(text.trim(), btn);
  });

  /* ---------- Hebrew amount in words (masculine: שקלים) ---------- */
  var UNITS = ["", "אחד", "שניים", "שלושה", "ארבעה", "חמישה", "שישה", "שבעה", "שמונה", "תשעה"];
  var TEENS = ["עשרה", "אחד עשר", "שנים עשר", "שלושה עשר", "ארבעה עשר", "חמישה עשר", "שישה עשר", "שבעה עשר", "שמונה עשר", "תשעה עשר"];
  var TENS = ["", "", "עשרים", "שלושים", "ארבעים", "חמישים", "שישים", "שבעים", "שמונים", "תשעים"];
  var HUND = ["", "מאה", "מאתיים", "שלוש מאות", "ארבע מאות", "חמש מאות", "שש מאות", "שבע מאות", "שמונה מאות", "תשע מאות"];
  var THOUS = ["", "אלף", "אלפיים", "שלושת אלפים", "ארבעת אלפים", "חמשת אלפים", "ששת אלפים", "שבעת אלפים", "שמונת אלפים", "תשעת אלפים"];

  // parts of 1..999 as a list of words-groups, e.g. 350 -> ["שלוש מאות", "חמישים"]
  function under1000(n) {
    var out = [], h = Math.floor(n / 100), r = n % 100;
    if (h) out.push(HUND[h]);
    if (r >= 10 && r < 20) out.push(TEENS[r - 10]);
    else {
      if (r >= 20) out.push(TENS[Math.floor(r / 10)]);
      if (r % 10) out.push(UNITS[r % 10]);
    }
    return out;
  }
  function join(parts) {
    if (parts.length < 2) return parts.join("");
    return parts.slice(0, -1).join(" ") + " ו" + parts[parts.length - 1];
  }
  function words(n) {
    n = Math.round(Number(n) || 0);
    if (n <= 0 || n > 999999) return "";
    var parts = [], t = Math.floor(n / 1000), r = n % 1000;
    if (t) {
      if (t < 10) parts.push(THOUS[t]);
      else if (t === 10) parts.push("עשרת אלפים");
      else parts.push(under1000(t).length ? join(under1000(t)) + " אלף" : "");
    }
    parts = parts.concat(under1000(r));
    var s = join(parts);
    if (n === 1) return "שקל חדש אחד";
    return s + " שקלים חדשים";
  }

  /* ---------- common round amounts ---------- */
  var COMMON = [100, 150, 180, 200, 250, 300, 360, 400, 450, 500, 540, 600, 700, 720, 750, 800, 900, 1000, 1080, 1200,
    1250, 1500, 1800, 2000, 2500, 3000, 3600, 4000, 5000, 6000, 7000, 8000, 10000];
  function options(amount, chai) {
    var list = chai ? COMMON.filter(function (v) { return v % 18 === 0; }) : COMMON.filter(function (v) { return v % 50 === 0; });
    var i = 0, best = 0;
    list.forEach(function (v, k) { if (Math.abs(v - amount) < Math.abs(list[best] - amount)) best = k; });
    i = best;
    var out = [];
    if (i > 0) out.push(list[i - 1]);
    out.push(list[i]);
    if (i < list.length - 1) out.push(list[i + 1]);
    return { values: out, pick: list[i] };
  }

  var TONES = {
    warm: "מזל טוב! מאחלים לכם אהבה גדולה, בית מלא שמחה והמון רגעים טובים ביחד.",
    short: "מזל טוב! שתזכו לבנות בית של אהבה ושמחה.",
    family: "מזל טוב, יקרים שלנו! מתרגשים איתכם ומאחלים לכם חיים משותפים מאושרים, בריאות ואהבה.",
    absent: "מצטערים שלא נוכל להגיע. שולחים מזל טוב ענק ומאחלים לכם אהבה ושמחה תמיד."
  };
  function greeting(tone, names) {
    var t = TONES[tone] || TONES.warm;
    names = (names || "").trim();
    return names ? t + " " + names : t;
  }
  function ils(n) { return "₪" + Math.round(n).toLocaleString("he-IL"); }
  function parseIls(s) { return parseInt(String(s || "").replace(/[^\d]/g, ""), 10) || 0; }

  window.TPMoney = { words: words, options: options, greeting: greeting, lastCopied: "" };

  /* ---------- gift calculator helper ---------- */
  var box = document.getElementById("send-helper");
  var src = document.getElementById("r-amount");
  if (!box || !src) return;
  var chips = box.querySelector("#sh-chips"), namesEl = box.querySelector("#sh-names"), toneEl = box.querySelector("#sh-tone");
  var noteEl = box.querySelector("#sh-note"), digitsEl = box.querySelector("#sh-digits"), wordsEl = box.querySelector("#sh-words");
  var amtEl = box.querySelector("#sh-amount"), dateEl = box.querySelector("#sh-date");
  var chosen = 0, userPicked = false, lastRec = -1;

  function form() { return document.getElementById("gift-form"); }
  function isChai() { var f = form(); return !!(f && f.elements.chai && f.elements.chai.checked); }
  function absent() { var f = form(); var el = f && f.querySelector('[name="attend"]:checked'); return el && el.value === "no"; }

  function paintAmount() {
    amtEl.textContent = ils(chosen);
    digitsEl.textContent = chosen.toLocaleString("he-IL");
    wordsEl.textContent = words(chosen);
    Array.prototype.forEach.call(chips.querySelectorAll("button"), function (b) {
      b.setAttribute("aria-pressed", String(Number(b.getAttribute("data-v")) === chosen));
    });
  }
  function paintNote() { noteEl.value = greeting(toneEl.value, namesEl.value); }
  function refresh() {
    var rec = parseIls(src.textContent);
    if (!rec) return;
    if (rec !== lastRec) { userPicked = false; lastRec = rec; }
    var o = options(rec, isChai());
    if (!userPicked) chosen = o.pick;
    chips.innerHTML = o.values.map(function (v) {
      return '<button type="button" class="btn secondary small" data-v="' + v + '">' + ils(v) + "</button>";
    }).join("");
    if (absent() && toneEl.value !== "absent" && !toneEl.getAttribute("data-touched")) { toneEl.value = "absent"; paintNote(); }
    if (!absent() && toneEl.value === "absent" && !toneEl.getAttribute("data-touched")) { toneEl.value = "warm"; paintNote(); }
    paintAmount();
  }
  chips.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-v]");
    if (!b) return;
    chosen = Number(b.getAttribute("data-v")); userPicked = true; paintAmount();
  });
  namesEl.addEventListener("input", paintNote);
  toneEl.addEventListener("change", function () { toneEl.setAttribute("data-touched", "1"); paintNote(); });
  if (dateEl) dateEl.textContent = new Date().toLocaleDateString("he-IL");
  new MutationObserver(refresh).observe(src, { childList: true, characterData: true, subtree: true });
  var f = form();
  if (f) f.addEventListener("change", function () { setTimeout(refresh, 0); });
  paintNote();
  refresh();
})();
