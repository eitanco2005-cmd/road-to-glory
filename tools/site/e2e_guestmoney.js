// End-to-end test of the R8 guest-money pages.
//   node tools/site/e2e_guestmoney.js [--shots DIR]
// 5 money pages (answer first, comparison table, JSON-LD FAQ = visible FAQ, dated sources, calculator + main-page
// links, WhatsApp share, trust box, 375px layout) -> annotated check image -> copyable wordings -> gift calculator
// "send now" helper (round amounts, greeting, check amount in Hebrew words, chai, not attending) -> hub / kama-lasim
// links -> embed stays clean.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");
const http = require("http");

const REPO = path.resolve(__dirname, "../..");
const DOCS = path.join(REPO, "docs");
const args = process.argv.slice(2);
const SHOTS = args.includes("--shots") ? path.resolve(args[args.indexOf("--shots") + 1]) : null;
const PORT = 8781;
const BASE = `http://localhost:${PORT}/`;
let failures = 0;
const ok = (c, msg) => { console.log((c ? "PASS " : "FAIL ") + msg); if (!c) failures++; };

const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp", ".xml": "application/xml" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, BASE).pathname);
  if (p.endsWith("/")) p += "index.html";
  const f = path.join(DOCS, p);
  if (!f.startsWith(DOCS) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end("nf"); }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

async function newCtx(browser, vp) {
  const ctx = await browser.newContext({ viewport: vp || { width: 1280, height: 900 }, locale: "he-IL" });
  await ctx.route(/fonts\.(googleapis|gstatic)\.com|paypal\.com|\/api\/hit/, r => r.abort());
  return ctx;
}
async function newPage(ctx) {
  const page = await ctx.newPage();
  page.errors = [];
  page.on("pageerror", e => page.errors.push(String(e)));
  return page;
}
const shot = async (page, name) => { if (SHOTS) await page.screenshot({ path: path.join(SHOTS, name + ".png"), fullPage: true }); };

const MONEY = ["haavarat-kesef", "bit-lachatuna", "tzek-lachatuna", "bracha-lachatuna", "mezuman-o-haavara"];

(async () => {
  if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });
  await new Promise(r => server.listen(PORT, r));
  const browser = await chromium.launch();
  try {
    /* ---------- the 5 money pages ---------- */
    {
      const ctx = await newCtx(browser); const page = await newPage(ctx);
      const titles = new Set(), descs = new Set();
      for (const slug of MONEY) {
        const u = "chatuna/" + slug + "/";
        const resp = await page.goto(BASE + u);
        ok(resp.status() === 200, u + ": 200");
        titles.add(await page.title());
        descs.add(await page.locator('meta[name="description"]').getAttribute("content"));
        const graph = JSON.parse(await page.locator('script[type="application/ld+json"]').first().innerText())["@graph"] || [];
        const faq = graph.find(x => x["@type"] === "FAQPage");
        const art = graph.find(x => x["@type"] === "Article");
        const visible = await page.locator(".faq summary").allInnerTexts();
        ok(faq && faq.mainEntity.length === visible.length && visible.length >= 4 && faq.mainEntity.every((q, i) => q.name === visible[i].trim()), u + ": FAQ JSON-LD matches the visible FAQ (" + visible.length + ")");
        ok(art && art.dateModified === "2026-11-28", u + ": Article dateModified 2026-11-28");
        ok(/28 בנובמבר 2026/.test(await page.locator(".updated").innerText()), u + ": visible updated date");
        const lead = await page.locator("main .prose > p:not(.updated)").first().innerText();
        ok(/^בקצרה:/.test(lead.trim()), u + ": answers in the first paragraph");
        ok(await page.locator("main table").count() > 0, u + ": has a table");
        ok(await page.locator('main a[href="../../tools/wedding-gift/"]').count() > 0, u + ": links the gift calculator");
        if (slug !== "haavarat-kesef") ok(await page.locator('main a[href="../haavarat-kesef/"]').count() > 0, u + ": links the main money page");
        ok(await page.locator('main a[href="../"]').filter({ hasText: "הכל לחתונה" }).count() > 0, u + ": links the hub");
        const wa = page.locator('[data-share] a[href*="wa.me"], [data-share] a[href*="whatsapp"]');
        ok(await wa.count() === 1, u + ": WhatsApp share button");
        if (await wa.count()) ok(decodeURIComponent(await wa.getAttribute("href")).includes("chatuna/" + slug + "/"), u + ": WhatsApp message carries the page link");
        ok(await page.locator(".trust-box").count() === 1, u + ": trust box");
        ok(/28 בנובמבר 2026/.test(await page.locator(".trust-box").innerText()), u + ": trust box reviewed 28 Nov");
        if (slug !== "bracha-lachatuna") {
          const src = await page.locator("ul.source li").allInnerTexts();
          ok(src.length >= 3 && src.every(t => /נבדק|20\d\d|לא אימתנו/.test(t)), u + ": " + src.length + " dated sources");
          const hrefs = await page.locator("ul.source a").evaluateAll(as => as.map(a => a.href));
          ok(hrefs.length > 0 && hrefs.every(h => h.startsWith("https://")), u + ": source links are https");
        }
        ok(!(await page.locator('meta[name="robots"][content*="noindex"]').count()), u + ": indexable");
        ok(!page.errors.length, u + ": no page errors " + page.errors.join("; "));
        await shot(page, "money-" + slug);
      }
      ok(titles.size === MONEY.length && descs.size === MONEY.length, "money pages: unique titles and descriptions");
      const sm = fs.readFileSync(path.join(DOCS, "sitemap.xml"), "utf8");
      ok(MONEY.every(s => sm.includes("/chatuna/" + s + "/")), "sitemap lists all money pages");

      // main page specifics
      await page.goto(BASE + "chatuna/haavarat-kesef/");
      const first = (await page.locator("main .prose ul").first().innerText());
      ok(/צ'ק/.test(first) && /ביט/.test(first) && /פייבוקס/.test(first) && /מזומן/.test(first), "haavarat-kesef: first list covers check, Bit, PayBox, cash");
      const head = await page.locator("main table").first().locator("thead th").allInnerTexts();
      ok(["עמלה", "תקרה", "מתי", "נימוס"].every(k => head.some(h => h.includes(k))), "haavarat-kesef: table compares fees, limits, speed, etiquette");
      ok(await page.locator("main table").first().locator("tbody tr").count() === 6, "haavarat-kesef: 6 methods in the table");
      const h2 = await page.locator("main h2").allInnerTexts();
      ok(["צ'ק", "ביט", "פייבוקס", "העברה בנקאית"].every(k => h2.some(h => h.includes("שלב אחר שלב") && h.includes(k))), "haavarat-kesef: step-by-step for check, Bit, PayBox, bank transfer");
      ok(h2.some(h => h.includes("טעויות")) && h2.some(h => h.includes("ברכה")), "haavarat-kesef: mistakes + greeting sections");
      for (const s of MONEY.slice(1)) ok(await page.locator(`main a[href="../${s}/"]`).count() > 0, "haavarat-kesef: links " + s);

      // check image
      await page.goto(BASE + "chatuna/tzek-lachatuna/");
      const img = page.locator(".check-figure img");
      ok(await img.count() === 1 && /לפקודת/.test(await img.getAttribute("alt")), "tzek: annotated example image with alt text");
      ok(await img.evaluate(i => i.complete && i.naturalWidth > 0), "tzek: example image loads");
      ok(await page.locator("main ol").first().locator("li").count() === 6, "tzek: 6 numbered fields match the image");

      // copyable wordings
      await page.goto(BASE + "chatuna/bracha-lachatuna/");
      const n = await page.locator(".wording").count();
      ok(n >= 12, "bracha: " + n + " ready wordings");
      await page.locator(".wording button").nth(3).click();
      const want = (await page.locator(".wording p").nth(3).innerText()).trim();
      ok(await page.evaluate(() => window.TPMoney && TPMoney.lastCopied) === want, "bracha: copy button copies its wording");
      ok(/הועתק/.test(await page.locator(".wording button").nth(3).innerText()), "bracha: copy button confirms");
      ok(!page.errors.length, "money pages: no page errors " + page.errors.join("; "));
      await ctx.close();
    }

    /* ---------- gift calculator helper ---------- */
    {
      const ctx = await newCtx(browser); const page = await newPage(ctx);
      await page.goto(BASE + "tools/wedding-gift/");
      await page.waitForSelector("#sh-chips button");
      const w = await page.evaluate(() => [360, 750, 1080, 2500, 12000, 18, 1000, 1250].map(TPMoney.words));
      ok(w[0] === "שלוש מאות ושישים שקלים חדשים", "words: 360 → " + w[0]);
      ok(w[1] === "שבע מאות וחמישים שקלים חדשים", "words: 750 → " + w[1]);
      ok(w[2] === "אלף ושמונים שקלים חדשים", "words: 1080 → " + w[2]);
      ok(w[3] === "אלפיים וחמש מאות שקלים חדשים", "words: 2500 → " + w[3]);
      ok(w[4] === "שנים עשר אלף שקלים חדשים", "words: 12000 → " + w[4]);
      ok(w[5] === "שמונה עשר שקלים חדשים", "words: 18 → " + w[5]);
      ok(w[6] === "אלף שקלים חדשים" && w[7] === "אלף מאתיים וחמישים שקלים חדשים", "words: 1000 / 1250");
      const rec = (await page.locator("#r-amount").innerText()).replace(/[^\d]/g, "");
      ok((await page.locator("#sh-amount").innerText()).replace(/[^\d]/g, "") === rec, "helper: default amount = calculator result (₪" + rec + ")");
      ok(await page.locator("#sh-chips button").count() === 3, "helper: 3 common amounts offered");
      ok(await page.locator("#sh-words").innerText() === (await page.evaluate(r => TPMoney.words(r), Number(rec))), "helper: check amount in words");
      await page.locator("#sh-chips button").first().click();
      const picked = (await page.locator("#sh-chips button").first().innerText()).replace(/[^\d]/g, "");
      ok((await page.locator("#sh-digits").innerText()).replace(/[^\d]/g, "") === picked, "helper: clicking a chip changes the check amount");
      await page.fill("#sh-names", "שירה ואבי כהן");
      ok(/מזל טוב/.test(await page.inputValue("#sh-note")) && (await page.inputValue("#sh-note")).endsWith("שירה ואבי כהן"), "helper: greeting includes the names");
      await page.locator('[data-copy="#sh-note"]').click();
      ok(await page.evaluate(() => TPMoney.lastCopied) === await page.inputValue("#sh-note"), "helper: copy greeting");
      await page.locator('[data-copy="#sh-words"]').click();
      ok(/שקלים חדשים$/.test(await page.evaluate(() => TPMoney.lastCopied)), "helper: copy amount in words");
      await page.check('input[name="attend"][value="no"]');
      await page.waitForTimeout(50);
      ok(await page.inputValue("#sh-tone") === "absent" && /לא נוכל להגיע/.test(await page.inputValue("#sh-note")), "helper: not attending switches the greeting");
      const rec2 = (await page.locator("#r-amount").innerText()).replace(/[^\d]/g, "");
      ok((await page.locator("#sh-amount").innerText()).replace(/[^\d]/g, "") === rec2, "helper: follows a new result (₪" + rec2 + ")");
      await page.check('input[name="chai"]');
      await page.waitForTimeout(50);
      const chai = await page.locator("#sh-chips button").evaluateAll(bs => bs.map(b => Number(b.dataset.v)));
      ok(chai.length && chai.every(v => v % 18 === 0), "helper: chai offers multiples of 18 (" + chai.join(",") + ")");
      for (const s of ["bit-lachatuna", "tzek-lachatuna", "haavarat-kesef", "bracha-lachatuna"]) ok(await page.locator(`#send-helper a[href="../../chatuna/${s}/"]`).count() === 1, "helper: links " + s);
      ok(await page.locator("#gift-form #send-helper").count() === 0, "helper: outside the form (embed and share link unaffected)");
      // share link must not carry the names
      const wa = await page.locator('[data-share] a[href*="wa.me"], [data-share] a[href*="whatsapp"]').first().getAttribute("href");
      ok(!decodeURIComponent(wa).includes("שירה"), "helper: names never go into the share link");
      ok(!page.errors.length, "gift calculator: no page errors " + page.errors.join("; "));
      await page.uncheck('input[name="chai"]'); await page.check('input[name="attend"][value="yes"]');
      await page.locator("#send-helper").scrollIntoViewIfNeeded();
      if (SHOTS) await page.locator("#send-helper").screenshot({ path: path.join(SHOTS, "gift-send-helper.png") });
      await page.goto(BASE + "embed/wedding-gift/");
      ok(await page.locator("#send-helper").count() === 0, "embed: no send helper in the third-party embed");
      await ctx.close();
    }

    /* ---------- internal links ---------- */
    {
      const ctx = await newCtx(browser); const page = await newPage(ctx);
      await page.goto(BASE + "chatuna/");
      for (const s of MONEY) ok(await page.locator(`#orchim a[href="${s}/"]`).count() === 1, "hub guest path: links " + s);
      ok(await page.locator('#orchim a[href="kama-lasim/lo-magiim/"]').count() >= 1, "hub guest path: links lo-magiim");
      await page.goto(BASE + "chatuna/kama-lasim/lo-magiim/");
      for (const s of ["bit-lachatuna", "tzek-lachatuna", "bracha-lachatuna", "haavarat-kesef"]) ok(await page.locator(`main a[href="../../${s}/"]`).count() > 0, "lo-magiim: links " + s);
      const pre = await page.locator('main a[href$="tools/wedding-gift/#c&attend=no"]').first().getAttribute("href");
      await page.goto(new URL(pre, BASE + "chatuna/kama-lasim/lo-magiim/").href);
      ok(await page.locator('input[name="attend"][value="no"]').isChecked(), "lo-magiim: step link opens the calculator on 'not attending'");
      await page.goto(BASE + "chatuna/kama-lasim/zug/");
      ok(await page.locator('main a[href="../../tzek-lachatuna/"]').count() > 0 && await page.locator('main a[href="../../bit-lachatuna/"]').count() > 0, "kama-lasim pages link the check + Bit pages");
      ok(!page.errors.length, "links: no page errors " + page.errors.join("; "));
      await ctx.close();
    }

    /* ---------- phone layout ---------- */
    {
      const ctx = await newCtx(browser, { width: 375, height: 800 }); const page = await newPage(ctx);
      for (const u of MONEY.map(s => "chatuna/" + s + "/").concat(["tools/wedding-gift/"])) {
        await page.goto(BASE + u);
        const over = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
        ok(over <= 1, u + ": no horizontal scroll at 375px (" + over + ")");
      }
      await shot(page, "money-375-gift");
      await page.goto(BASE + "chatuna/haavarat-kesef/");
      await shot(page, "money-375-haavarat-kesef");
      await ctx.close();
    }
  } catch (e) {
    console.error(e); failures++;
  } finally {
    await browser.close();
    server.close();
  }
  console.log(failures ? `\n${failures} FAILURE(S)` : "\nALL PASSED");
  process.exit(failures ? 1 : 0);
})();
