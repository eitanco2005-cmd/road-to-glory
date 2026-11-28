#!/usr/bin/env python3
"""R8: guest-money wiring (called by tools/site/build_site.py; idempotent).

- tools/wedding-gift/: "send now" helper right after the calculator form (outside <form>, so the embed copy stays
  clean): common round amounts, greeting to copy, Bit/PayBox steps, check amount in Hebrew words. Logic in
  docs/assets/money.js. Region <!-- money:send -->…<!-- /money:send -->.
- docs/chatuna/ hub guest path: the money pages list. Region <!-- money:hub -->…<!-- /money:hub -->.
    python3 tools/wedding/build_money.py
"""
import pathlib
import re

DOCS = pathlib.Path(__file__).resolve().parents[2] / "docs"


def region(src, name, block, anchor, after=True):
    pat = re.compile(rf"<!-- money:{name} -->.*?<!-- /money:{name} -->\n?", re.S)
    block = f"<!-- money:{name} -->{block}<!-- /money:{name} -->\n"
    if pat.search(src):
        return pat.sub(lambda m: block, src)
    i = src.find(anchor)
    if i < 0:
        raise SystemExit(f"build_money: anchor for {name} not found")
    if after:
        i += len(anchor) + 1
    return src[:i] + block + src[i:]


SEND = """<section class="send-helper" id="send-helper" aria-labelledby="sh-h">
<h2 id="sh-h">שולחים עכשיו? הסכום והברכה מוכנים</h2>
<p class="small mb-1">סכום מעוגל לערך מקובל (אפשר לבחור אחר): <strong class="num" id="sh-amount">₪0</strong></p>
<div class="chips" id="sh-chips" role="group" aria-label="סכומים מקובלים"></div>
<div class="fields cols-2">
 <div class="field"><label for="sh-names">השמות שלכם (לברכה)</label><input type="text" id="sh-names" data-share-skip placeholder="למשל שירה ואבי כהן" autocomplete="name"></div>
 <div class="field"><label for="sh-tone">סגנון הברכה</label><select id="sh-tone" data-share-skip>
  <option value="warm">חם</option><option value="short">קצר</option><option value="family">משפחתי</option><option value="absent">לא מגיעים</option></select></div>
</div>
<label for="sh-note" class="small">הברכה (אפשר לערוך)</label>
<textarea id="sh-note" data-share-skip rows="2"></textarea>
<div class="cols mt-1">
 <div><h3 class="h3" style="font-size:1.05rem">📱 בביט או בפייבוקס</h3>
  <ol class="small mb-1"><li>העברה למספר שקיבלתם מהזוג או מהמשפחה</li><li>הסכום שלמעלה</li><li>מדביקים את הברכה בשדה ההודעה</li><li>בודקים שהשם שמוצג הוא של בן/בת הזוג</li></ol>
  <button type="button" class="btn small" data-copy="#sh-note">העתקת הברכה</button>
  <p class="small mt-1 mb-0"><a href="../../chatuna/bit-lachatuna/">תקרות, עמלות וברקוד באולם ←</a></p></div>
 <div><h3 class="h3" style="font-size:1.05rem">✍️ בצ'ק</h3>
  <p class="small mb-1">לפקודת: <strong>שם אחד מבני הזוג</strong> · סכום: <strong class="num" id="sh-digits">0</strong><br>במילים: <span class="check-words" id="sh-words"></span><br>תאריך: <span id="sh-date"></span></p>
  <button type="button" class="btn secondary small" data-copy="#sh-words">העתקת הסכום במילים</button>
  <p class="small mt-1 mb-0"><a href="../../chatuna/tzek-lachatuna/">איך כותבים צ'ק לחתונה, עם דוגמה ←</a></p></div>
</div>
<p class="small muted mt-1 mb-0">עוד: <a href="../../chatuna/haavarat-kesef/">כל הדרכים לתת כסף בטבלה</a> · <a href="../../chatuna/bracha-lachatuna/">נוסחי ברכה</a> · <a href="../../chatuna/mezuman-o-haavara/">מזומן או העברה</a>. השמות והברכה לא נשלחים לשום מקום.</p>
</section>
<script src="../../assets/money.js" defer></script>"""

HUB = """<h3 style="font-size:1.25rem" class="mt-2">נותנים כסף? איך, כמה ומה לכתוב</h3>
    <ul>
     <li><a href="haavarat-kesef/"><strong>איך לתת כסף בחתונה:</strong> צ'ק, ביט, פייבוקס או העברה – טבלת עמלות ותקרות</a></li>
     <li><a href="bit-lachatuna/"><strong>ביט לחתונה:</strong> כמה אפשר להעביר, מה לכתוב, ברקוד באולם</a></li>
     <li><a href="tzek-lachatuna/"><strong>צ'ק לחתונה:</strong> איך כותבים, על שם מי, עם דוגמה</a></li>
     <li><a href="bracha-lachatuna/"><strong>מה כותבים בברכה:</strong> נוסחים קצרים לכרטיס ולביט</a></li>
     <li><a href="mezuman-o-haavara/"><strong>מזומן או העברה:</strong> מה עדיף</a></li>
     <li><a href="kama-lasim/lo-magiim/"><strong>לא מגיעים?</strong> כמה לשים ואיך שולחים</a></li>
    </ul>"""


def main():
    n = 0
    gift = DOCS / "tools/wedding-gift/index.html"
    s = gift.read_text(encoding="utf-8")
    new = region(s, "send", SEND, "  </form>")
    if new != s:
        gift.write_text(new, encoding="utf-8"); n += 1
    hub = DOCS / "chatuna/index.html"
    s = hub.read_text(encoding="utf-8")
    # the old single "how to give money" line moves into the money block
    s2 = s.replace("""     <li><a href="haavarat-kesef/"><strong>איך לתת כסף בחתונה:</strong> צ'ק, ביט, פייבוקס או העברה</a></li>\n""", "")
    new = region(s2, "hub", HUB, '<h3 style="font-size:1.25rem" class="mt-2">לפני שיוצאים לחתונה</h3>', after=False)
    if new != s:
        hub.write_text(new, encoding="utf-8"); n += 1
    print(f"build_money: {n} page(s) updated")


if __name__ == "__main__":
    main()
