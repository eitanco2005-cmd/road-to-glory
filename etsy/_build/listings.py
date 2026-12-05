"""Single source for every Etsy listing: text (-> listing.md) and image specs (-> images/)."""
import pathlib

L = pathlib.Path(__file__).resolve().parents[1] / "listings"

AI_NOTE = ("Designed by our shop. The illustrations, layouts and spreadsheet formulas were created with the help of AI "
           "tools, then checked and tested by us (every formula recalculated, every page test-printed to PDF).")
DIGITAL = ("This is a DIGITAL DOWNLOAD. No physical item will be shipped. After payment, Etsy gives you the files "
           "right away (Purchases page + email link).")
XLSX_HOW = [
    "Buy, then download the .xlsx files from Etsy (You > Purchases and reviews > Download files).",
    "Excel: double-click the file. Google Sheets: go to drive.google.com > New > File upload, then open the file with Google Sheets (or in Sheets: File > Import > Upload).",
    "Start with the Instructions / Start Here sheet. Type only in the yellow cells; grey cells calculate by themselves.",
    "Look at the EXAMPLE file to see a finished version, then fill in the blank file with your own details.",
]
XLSX_COMPAT = ("Works in Microsoft Excel (2016 or newer, Excel 365, Excel for Mac), Google Sheets (free), Apple Numbers "
               "(basic use; charts may look different) and LibreOffice. No macros, no add-ins, nothing to install.")
LICENSE = ("Personal use only. Please do not resell, share or post the files publicly. You may print as many copies "
           "as you need for your own family, event or classroom.")

LISTINGS = []


def add(**kw):
    LISTINGS.append(kw)
    return kw


def by_slug(slug):
    return next(x for x in LISTINGS if x["slug"] == slug)


def files_of(slug):
    return sorted((L / slug / "files").iterdir())


# =============================================================================== 01 Hanukkah Activity Pack
PACK = "01-hanukkah-activity-pack"
add(
    slug=PACK, n=1, theme="hanukkah", onboarding=True,
    title="Hanukkah Activity Pack for Kids, Printable Hanukkah Coloring Pages, Mazes, Word Search, Dreidel Game, Candle Chart 2026, PDF",
    price=6.00,
    tags=["hanukkah printable", "hanukkah coloring", "hanukkah for kids", "chanukah activities", "dreidel game",
          "hanukkah worksheets", "jewish kids crafts", "menorah coloring", "hanukkah 2026", "chanukah printable",
          "hebrew school", "hanukkah party game", "hanukkah gift kids"],
    category="Type \"coloring\" in the Category box and pick: Books, Movies & Music > Books > Coloring Books (or Paper & Party Supplies > Paper > Stationery if it is not offered).",
    attributes={"Type": "Digital download", "Occasion": "Hanukkah", "Holiday": "Hanukkah", "Subject / theme": "Holidays",
                "Recipient": "Children / Unisex kids", "Craft type (if asked)": "Coloring, Paper crafts"},
    intro="20 printable Hanukkah pages to keep kids busy and happy for all eight nights. Print at home or in class: "
          "coloring pages, mazes, a word search, the dreidel game with a score sheet, a cut-and-fold paper dreidel, a 2026 "
          "candle-lighting chart, blessings, kindness challenge and greeting cards. Ages about 4–10.",
    inside=["Cover + contents + the Hanukkah story in a nutshell + printing tips",
            "5 coloring pages: menorah, dreidels, latkes & jelly doughnuts, menorah in the window, the jug of oil",
            "Color-by-number menorah",
            "Count the candles (8 nights)",
            "2 mazes: easy and tricky",
            "Hanukkah word search (14 words) + answer key",
            "How to play dreidel (נ ג ה ש, with rules) + dreidel score sheet",
            "Make your own dreidel: real-size cut-and-fold template",
            "Candle-lighting chart for Hanukkah 2026 (Dec 4–11, Friday-night notes)",
            "Candle blessings in Hebrew, transliteration and English",
            "8 Nights of Kindness tracker",
            "2 Hanukkah cards to color, cut out and give"],
    formats=["2 PDF files: US Letter (8.5 x 11 in) and A4 — the same 20 pages, choose your paper size",
             "Vector art: crisp at any print size; black & white friendly coloring pages"],
    how=["Buy and download the PDF from Etsy (You > Purchases and reviews > Download files).",
         "Open it with any PDF reader (Adobe Acrobat Reader, Preview on Mac, your phone or browser).",
         "Print at 100% / \"Actual size\". Plain paper is fine; card stock is best for the paper dreidel and the cards.",
         "Print again as often as you like for your own family or class."],
    compat="Any PDF reader on computer, tablet or phone. Prints on home printers (Letter or A4).",
    faq=[("Is this a physical product?", "No. It is a printable PDF you download and print yourself."),
         ("Which dates are on the chart?", "Hanukkah 2026: first candle Friday evening Dec 4, eighth candle Friday evening Dec 11."),
         ("Can I use it with my class?", "Yes, print as many copies as you need for your own class or Hebrew school group. Please don't share the file itself.")],
)

# =============================================================================== 02 Hanukkah Party Planner
PARTY = "02-hanukkah-party-planner"
add(
    slug=PARTY, n=2, theme="hanukkah",
    title="Hanukkah Party Planner Spreadsheet, Latke & Jelly Doughnut Calculator, Guest List, Shopping List, 8 Nights Gift Tracker, Excel Google Sheets",
    price=7.00,
    tags=["hanukkah planner", "hanukkah party", "chanukah party", "latke party", "hanukkah gifts list",
          "gift tracker", "party planner excel", "google sheets party", "holiday spreadsheet", "jewish holiday",
          "hanukkah 2026", "party shopping list", "8 nights of gifts"],
    category="Type \"planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Hanukkah", "Holiday": "Hanukkah", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Hosting latkes night? Type the number of adults and kids and this spreadsheet tells you how many latkes, "
          "jelly doughnuts and pounds of potatoes you need, builds the shopping list with costs, and keeps the 8-nights "
          "gift list, RSVPs and to-dos in one place.",
    inside=["Instructions sheet (start here)",
            "Guests: adults, kids, RSVP drop-downs, which night, food notes, automatic totals",
            "Quantities: latkes, jelly doughnuts, potatoes, oil, eggs, flour, drinks, gelt, candles — from your head count (20 editable assumptions, make or buy doughnuts)",
            "Shopping List: automatic rows + 25 of your own, estimated cost, bought ✓",
            "8 Nights Gifts: who gets what on which night, budget vs actual, status (idea / bought / wrapped / given)",
            "To-Do: 16 tasks with due dates counted back from your party date, overdue turns red",
            "Dashboard: guest totals, quantities, costs + 2 charts"],
    formats=["2 .xlsx files: a BLANK planner and a filled-in EXAMPLE party",
             "US units (lb, cups) and US dollars; currency format is easy to change"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Do I need Excel?", "No. It also works in free Google Sheets (upload the file to Google Drive and open it with Google Sheets)."),
         ("Are the prices real?", "The prices in the example are only sample numbers. Type the prices from your own store.")],
)

# =============================================================================== 03 Hanukkah Bundle
add(
    slug="03-hanukkah-bundle", n=3, theme="hanukkah", bundle_of=[PACK, PARTY],
    title="Hanukkah Bundle: Kids Activity Pack Printable + Hanukkah Party Planner Spreadsheet, Coloring Pages, Dreidel Game, Latke Calculator",
    price=10.00,
    tags=["hanukkah bundle", "hanukkah printable", "hanukkah planner", "hanukkah for kids", "hanukkah coloring",
          "chanukah party", "dreidel game", "latke party", "hanukkah 2026", "jewish holiday", "hanukkah worksheets",
          "gift tracker", "chanukah printable"],
    category="Same as the Activity Pack: type \"coloring\" or \"planner\" and pick Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Hanukkah", "Holiday": "Hanukkah"},
    intro="Everything for Hanukkah at home in one download: the 20-page kids' activity pack (print-and-play) plus the "
          "Hanukkah party planner spreadsheet (latkes, doughnuts, shopping list, 8 nights of gifts). Save vs buying "
          "them separately ($6 + $7).",
    inside=["Hanukkah Activity Pack (20 pages, PDF in US Letter and A4): coloring pages, mazes, word search, dreidel game + score sheet, cut-and-fold dreidel, 2026 candle chart, blessings, kindness tracker, cards",
            "Hanukkah Party Planner (.xlsx blank + example): guests, latke & doughnut quantities, shopping list with costs, 8-nights gift tracker, to-do list, dashboard"],
    formats=["2 PDF files (Letter + A4) and 2 .xlsx files (blank + example)"],
    how=["Download the 4 files from Etsy (You > Purchases and reviews > Download files).",
         "Print the PDF at 100% (Letter or A4).",
         "Open the .xlsx in Excel, or upload it to Google Drive and open with Google Sheets. Type in the yellow cells."],
    compat="PDF: any PDF reader. Spreadsheet: " + XLSX_COMPAT,
    faq=[("What's the difference from buying separately?", "Same files, lower price ($10 instead of $13).")],
)


def description(x):
    out = [x["intro"], "", "★ WHAT YOU GET"]
    out += [f"• {i}" for i in x["inside"]]
    out += ["", "★ FILE FORMAT"] + [f"• {f}" for f in x["formats"]]
    out += ["", "★ HOW IT WORKS"] + [f"{i + 1}. {s}" for i, s in enumerate(x["how"])]
    out += ["", "★ COMPATIBILITY", x["compat"]]
    out += ["", "★ INSTANT DOWNLOAD", DIGITAL]
    if x.get("faq"):
        out += ["", "★ QUESTIONS"]
        for q, a in x["faq"]:
            out += [f"Q: {q}", f"A: {a}"]
    out += ["", "★ LICENSE", x.get("license", LICENSE), "", "★ WHO MADE IT", x.get("ai_note", AI_NOTE), "",
            "Questions or a file that won't open? Send us a message on Etsy and we'll help."]
    return "\n".join(out)

# =============================================================================== 04 Bar/Bat Mitzvah
BM = "04-bar-bat-mitzvah-planner"
add(
    slug=BM, n=4, theme="mitzvah",
    title="Bar Mitzvah Planner Spreadsheet, Bat Mitzvah Budget, Guest List & RSVP Tracker, Aliyot, Candle Lighting, Checklist, Excel Google Sheets",
    price=12.00,
    tags=["bar mitzvah", "bat mitzvah", "bar mitzvah planner", "bat mitzvah planner", "mitzvah budget",
          "rsvp tracker", "guest list template", "candle lighting", "jewish celebration", "event planner excel",
          "party budget sheet", "sheets planner", "mitzvah checklist"],
    category="Type \"planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Bar & Bat Mitzvah (or Religious celebration)", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Plan the whole bar or bat mitzvah in one spreadsheet: budget, vendors and payments, guest list with RSVPs, "
          "gifts and thank-you notes, aliyot and candle-lighting honors, seating, a full checklist and a day-of schedule. "
          "Everything adds up by itself.",
    inside=["Start Here + Settings (event name, date, budget, price per guest, your drop-down lists)",
            "Dashboard: days to go, budget vs committed vs paid, RSVPs, gifts, honors and checklist progress, charts",
            "Budget: 14 categories (kiddush, party, DJ, photo, invitations, tallit, tutor…) planned vs committed vs paid",
            "Vendors + Payments: contracts, deposits and installments with due dates; overdue turns red",
            "Guest list: households, RSVP, adults/kids, meal, table, gift received, thank-you sent",
            "Seating helper: tables, seats, who's still unseated",
            "Checklist: 34 tasks with due dates counted back from the date",
            "Honors & Candle-lighting: aliyot, ark opening, 13+1 candle-lighting honors",
            "Day-of schedule: service, kiddush and party run-of-show"],
    formats=["2 .xlsx files: BLANK planner + filled-in EXAMPLE", "US dollars; easy to change the currency format"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Does it work for a bat mitzvah / b'nai mitzvah?", "Yes. Every label is editable and the lists live on the Settings sheet."),
         ("Do I need Excel?", "No, free Google Sheets works too.")],
)

# =============================================================================== 05 Jewish Wedding Planner
JW = "05-jewish-wedding-planner"
add(
    slug=JW, n=5, theme="wedding",
    title="Jewish Wedding Planner Spreadsheet, Wedding Budget, Guest List RSVP, Ketubah & Chuppah Honors, Checklist, Seating, Excel Google Sheets",
    price=14.00,
    tags=["jewish wedding", "wedding planner", "wedding spreadsheet", "chuppah", "ketubah", "wedding budget",
          "wedding checklist", "guest list tracker", "rsvp tracker", "wedding google sheet", "interfaith wedding",
          "jewish bride", "engagement gift"],
    category="Type \"wedding planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners (or Weddings > … > Wedding Planners if offered).",
    attributes={"Type": "Digital download", "Occasion": "Wedding", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="A complete wedding planner built for Jewish weddings: budget and payments, vendors, guest list with RSVPs and "
          "gifts, ceremony honors (witnesses, chuppah holders, sheva brachot), seating, a 36-task checklist and a day-of "
          "timeline from tisch to hora. Type in the yellow cells; everything else updates itself.",
    inside=["Start Here + Settings (names, date, budget, price per guest, drop-down lists)",
            "Dashboard: days to go, budget, payments, RSVPs, gifts, honors, checklist progress + charts",
            "Budget: 14 categories incl. ketubah, chuppah & officiant; planned vs committed vs paid",
            "Vendors + Payments: contracts, deposits and installments with due dates; overdue in red",
            "Guest list: households, side, RSVP, meal, table, gift, thank-you sent",
            "Seating: tables and seats filled from the guest list",
            "Checklist: 36 Jewish-wedding tasks with automatic due dates",
            "Ceremony Honors: witnesses, ketubah reader, chuppah holders, sheva brachot, escorts, tisch",
            "Day-of schedule: tisch, ketubah signing, bedeken, chuppah, yichud, hora, sheva brachot"],
    formats=["2 .xlsx files: BLANK planner + filled-in EXAMPLE wedding", "US dollars; easy to change the currency format"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Can we use it for an interfaith or non-religious wedding?", "Yes. Rename or delete any task, honor or category."),
         ("Is the checklist religious advice?", "No. It is a practical planning list. Customs vary, so follow your rabbi or officiant.")],
)

# =============================================================================== 06 Wedding Budget Planner
WB = "06-wedding-budget-planner"
add(
    slug=WB, n=6, theme="wedding",
    title="Wedding Budget Planner Spreadsheet, Wedding Budget Tracker, Vendor Quote Comparison, Payment Schedule, Excel & Google Sheets Template",
    price=7.00,
    tags=["wedding budget", "budget tracker", "wedding spreadsheet", "wedding planner", "budget template",
          "wedding expenses", "vendor comparison", "payment tracker", "wedding google sheet", "engaged gift",
          "bride to be", "wedding planning", "excel template"],
    category="Type \"wedding planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Wedding", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Know exactly where your wedding money goes. Set the total budget, plan each category, log every deposit and "
          "payment, compare vendor quotes and see what's paid, what's due next and how much is left — automatically.",
    inside=["Start Here sheet with quick-start steps",
            "Settings: names, date, total budget, guest count, 20 editable categories with suggested % split",
            "Budget: suggested vs your estimate vs committed vs paid per category; overspending turns red",
            "Expenses & Payments: 120 rows for deposits, installments and balances with due dates; overdue / due-soon alerts",
            "Vendor Quotes: compare up to 60 quotes; the cheapest per category is highlighted",
            "Dashboard: budget left, paid, still to pay, due in the next 30 days, cost per guest, days to go + 2 charts"],
    formats=["2 .xlsx files: BLANK planner + filled-in EXAMPLE", "US dollars; works with any currency (change the cell format)"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Is this the full wedding planner?", "This one is budget-focused. For guests, honors, checklist and seating see our Jewish Wedding Planner or the Wedding Planning Bundle."),
         ("Can I change the categories?", "Yes, rename or add them on the Settings sheet and they flow everywhere.")],
)

# =============================================================================== 07 Seating chart
SC = "07-wedding-seating-chart"
add(
    slug=SC, n=7, theme="wedding",
    title="Wedding Seating Chart Template, Printable Table Plan + Excel Google Sheets Guest Seating Planner, Table Numbers 1-30, Find Your Seat",
    price=6.00,
    tags=["seating chart", "wedding seating", "seating plan", "table plan", "table numbers", "find your seat",
          "seating template", "guest seating", "reception seating", "printable wedding", "wedding table plan",
          "seating spreadsheet", "event seating"],
    category="Type \"seating chart\" in the Category box and pick: Weddings > Decorations > Seating Charts (or Paper & Party Supplies > Paper > Calendars & Planners).",
    attributes={"Type": "Digital download", "Occasion": "Wedding", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Two ways to plan who sits where: a smart spreadsheet that turns your guest list into a table-by-table seating "
          "plan (with over-capacity warnings), and a printable kit with round and long table planners, a floor-plan grid, "
          "a Find Your Seat board and table numbers 1–30.",
    inside=["Spreadsheet (.xlsx): Guests (400 rows: side, group, meal, table #, notes) → Seating Plan fills itself, seat by seat",
            "Tables sheet: 40 tables, names, seats per table, seated / free, 'Over by 2' warnings, guests without a table",
            "Printable PDF kit (26 pages): round table planners for 8, 10 and 12 seats",
            "Long / head table planner (up to 20 seats) + notes",
            "Floor-plan dot grid to sketch the room",
            "Find Your Seat A–Z guest board (2 pages)",
            "Table number cards 1–30 (2 per page)"],
    formats=["2 .xlsx files (BLANK + EXAMPLE) and 2 PDF files (US Letter + A4)", "PDF printables are not editable; write by hand or use the spreadsheet"],
    how=["Download the 4 files from Etsy (You > Purchases and reviews > Download files).",
         "Spreadsheet: open in Excel, or upload to Google Drive and open with Google Sheets. Type guests, pick table numbers.",
         "Seating Plan updates by itself. Print it or share it with your venue.",
         "Printables: print the PDF at 100% on Letter or A4 (card stock for table numbers)."],
    compat="Spreadsheet: " + XLSX_COMPAT + " PDF: any PDF reader.",
    faq=[("Is this a large printed seating board?", "No. It's a planning kit (letter/A4 pages) and a spreadsheet. Nothing is shipped."),
         ("Works for bar mitzvahs, galas, parties?", "Yes, any seated event.")],
)

# =============================================================================== 08 Passover
PS = "08-passover-seder-planner"
add(
    slug=PS, n=8, theme="passover",
    title="Passover Seder Planner Spreadsheet, Pesach Shopping List Calculator, Seder Guest List, Menu, Haggadah Reading Parts, Excel Google Sheets",
    price=8.00,
    tags=["passover", "passover seder", "seder planner", "pesach", "passover printable", "seder plate",
          "haggadah", "passover menu", "jewish holiday", "pesach planner", "shopping list", "holiday hosting",
          "passover 2027"],
    category="Type \"planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Passover", "Holiday": "Passover", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Hosting the seder? Enter your guests for one or two nights and the planner scales the shopping list (matzah, "
          "wine, eggs, seder plate items…) to your head count, keeps the menu, assigns Haggadah reading parts and gives "
          "you a prep timeline.",
    inside=["Start Here + Settings",
            "Guests per night: 1st and 2nd seder, adults / kids, 'maybe' toggle",
            "Shopping List: 26 items scaled by adults, kids and seder plates, with packs to buy and cost",
            "Menu planner",
            "Haggadah Parts: who reads what",
            "Prep Timeline: what to do when, counted back from the seder",
            "Seder Plate guide",
            "Dashboard with totals and charts"],
    formats=["2 .xlsx files: BLANK planner + filled-in EXAMPLE seder", "US units and dollars; example prices are samples"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Which year?", "Any year: type your own seder date. Passover 2027 begins the evening of April 21, 2027."),
         ("Is the quantity guide religious advice?", "No. It's a practical estimate. Follow your family's and rabbi's customs.")],
)

# =============================================================================== 09 Holiday hosting
HH = "09-jewish-holiday-hosting-planner"
add(
    slug=HH, n=9, theme="holiday",
    title="Jewish Holiday Hosting Planner Spreadsheet, Rosh Hashanah, Sukkot, Hanukkah, Purim, Passover & Shabbat Menus, Guests, Shopping",
    price=8.00,
    tags=["jewish holiday", "rosh hashanah", "shabbat dinner", "holiday planner", "sukkot", "purim",
          "mishloach manot", "jewish hostess gift", "holiday menu", "hosting planner", "jewish calendar",
          "yom tov", "shavuot"],
    category="Type \"planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Religious holiday", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="One planner for every holiday meal of the year: Rosh Hashanah, Yom Kippur break-fast, Sukkot, Hanukkah, "
          "Purim, Passover, Shavuot and Shabbat. Guests per holiday, menus, shopping and budget, traditions, and a "
          "mishloach manot list.",
    inside=["Start Here + Settings",
            "Holidays: 9 meals with dates, guest counts and budget",
            "Guests × holidays grid: who comes to which meal",
            "Menus per holiday",
            "Shopping & budget",
            "Traditions: 32 customs and foods to remember",
            "Mishloach Manot list for Purim",
            "Dashboard with totals and charts"],
    formats=["2 .xlsx files: BLANK planner + filled-in EXAMPLE year", "US dollars"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Is it dated?", "No: type your own dates each year, and reuse it."),
         ("Is it a gift?", "A digital download makes an easy last-minute gift: use Etsy's 'This order is a gift' option and send the files to them.")],
)

# =============================================================================== 10 Jewish Life Bundle
add(
    slug="10-jewish-life-bundle", n=10, theme="mitzvah", bundle_of=[BM, JW, PS, HH],
    title="Jewish Life Planner Bundle: Bar Bat Mitzvah, Jewish Wedding, Passover Seder & Holiday Hosting Spreadsheets, Excel Google Sheets",
    price=29.00,
    tags=["jewish planner", "bar mitzvah", "bat mitzvah", "jewish wedding", "passover seder", "jewish holiday",
          "planner bundle", "rosh hashanah", "chuppah", "jewish gift", "family planner", "google sheets bundle",
          "hosting planner"],
    category="Type \"planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Religious celebration", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="All four of our Jewish-life planners in one download: Bar/Bat Mitzvah, Jewish Wedding, Passover Seder and "
          "Holiday Hosting. $29 instead of $42 if bought separately. Each comes as a blank planner + a filled-in example.",
    inside=["Bar/Bat Mitzvah Planner: budget, vendors & payments, guests & gifts, aliyot & candle-lighting, seating, checklist, day-of",
            "Jewish Wedding Planner: budget, vendors & payments, guests, ketubah & chuppah honors, seating, 36-task checklist, day-of",
            "Passover Seder Planner: guests per night, scaled shopping list, menu, Haggadah parts, prep timeline",
            "Jewish Holiday Hosting Planner: 9 holiday meals, guests, menus, shopping, traditions, mishloach manot"],
    formats=["4 ZIP files (one per planner), each with a BLANK and an EXAMPLE .xlsx",
             "Unzip: double-click on Mac / right-click > Extract All on Windows"],
    how=["Download the 4 ZIP files from Etsy (You > Purchases and reviews > Download files).",
         "Unzip each one (double-click on Mac; right-click > Extract All on Windows).",
         "Open the .xlsx in Excel, or upload it to Google Drive and open with Google Sheets.",
         "Start with the Start Here sheet; type in the yellow cells."],
    compat=XLSX_COMPAT,
    faq=[("Can I buy the planners separately?", "Yes, each one has its own listing in the shop.")],
)

# =============================================================================== 11 Wedding bundle
add(
    slug="11-wedding-planning-bundle", n=11, theme="wedding", bundle_of=[JW, WB, SC],
    title="Wedding Planning Bundle: Jewish Wedding Planner, Wedding Budget Tracker & Seating Chart Template, Excel Google Sheets + Printables",
    price=19.00,
    tags=["wedding bundle", "wedding planner", "wedding budget", "seating chart", "jewish wedding",
          "wedding spreadsheet", "table numbers", "guest list tracker", "wedding checklist", "engagement gift",
          "bride to be", "chuppah", "wedding printable"],
    category="Type \"wedding planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "Wedding", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Three wedding tools in one download: the full Jewish Wedding Planner, the Wedding Budget Planner and the "
          "Wedding Seating Chart (spreadsheet + printable kit). $19 instead of $27 if bought separately.",
    inside=["Jewish Wedding Planner (.xlsx blank + example): budget, vendors & payments, guests & RSVPs, ceremony honors, 36-task checklist, seating, day-of timeline",
            "Wedding Budget Planner (.xlsx blank + example): category budget, payments with due dates, vendor quote comparison, dashboard",
            "Wedding Seating Chart (.xlsx blank + example + 26-page printable PDF in Letter and A4): seating plan, round/long table planners, Find Your Seat board, table numbers 1–30"],
    formats=["3 ZIP files (one per product), each with the blank + example files (and the seating PDFs)",
             "Unzip: double-click on Mac / right-click > Extract All on Windows"],
    how=["Download the files from Etsy (You > Purchases and reviews > Download files).",
         "Unzip each ZIP.",
         "Open the .xlsx in Excel, or upload to Google Drive and open with Google Sheets. Print the PDFs at 100%."],
    compat="Spreadsheets: " + XLSX_COMPAT + " PDFs: any PDF reader.",
    faq=[("Is the budget planner also inside the wedding planner?", "The wedding planner has a budget sheet; the Budget Planner adds a deeper payment schedule and vendor quote comparison. Use whichever you like.")],
)


# =============================================================================== R9 (Dec 2026): new demand-led listings
PDF_HOW = ["Buy, then download the PDFs from Etsy (You > Purchases and reviews > Download files).",
           "Open the PDF for your paper size: US Letter (USA/Canada) or A4 (everywhere else).",
           "Print at 100% / \"Actual size\". Print as many copies as you need for your own use."]
PDF_COMPAT = "Any PDF reader on computer, tablet or phone. Prints on any home printer (Letter or A4). Nothing to install, no editing software needed."

add(
    slug="12-budget-spreadsheet-2027", n=12, theme="holiday",
    title="2027 Budget Spreadsheet, Monthly Budget Planner, Bill Tracker, Debt Payoff & Savings Goals Tracker, Paycheck Budget, Excel Google Sheets",
    tags=["budget spreadsheet", "2027 budget", "monthly budget", "budget planner", "google sheets budget", "excel budget",
          "bill tracker", "debt payoff tracker", "savings tracker", "sinking funds", "paycheck budget", "finance planner",
          "budget template"],
    category="Type \"budget\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners (Etsy suggests this for budget templates).",
    attributes={"Type": "Digital download", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Start 2027 knowing where every dollar goes. Set a monthly budget, log income and spending, track bills, pay "
          "down debt and fill your savings goals. Budget vs actual, red alerts and charts update by themselves.",
    inside=["Start Here sheet with quick-start steps",
            "Settings: year, starting balance, 8 income + 30 expense categories with monthly budgets (rename freely)",
            "Transactions: 800 rows, category drop-down, month fills in automatically",
            "Monthly Budget: budget vs actual for every category and every month, running balance; over budget turns red",
            "Bill Tracker: 25 recurring bills x 12 months, late bills turn red",
            "Debt Payoff: 10 debts, payments by month, balance left, % paid, months to go at the minimum payment",
            "Savings Goals & Sinking Funds: 10 goals with progress bars",
            "Dashboard: income, spending, savings rate, balance, debt paid + 2 charts"],
    formats=["2 .xlsx files: BLANK budget + filled-in EXAMPLE (see how it looks with 3 months of data)",
             "US dollars; works with any currency (change the cell format)"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Can I use it in 2028?", "Yes. Change the year on the Settings sheet and clear the yellow cells."),
         ("Does it connect to my bank?", "No. You type or paste your transactions, so your data stays private in your own file."),
         ("Is it financial advice?", "No, it is a budgeting tool. The example numbers are made up.")],
)

add(
    slug="13-self-employed-tax-tracker", n=13, theme="mitzvah",
    title="Self Employed Tax Deduction Tracker 2027, Small Business Bookkeeping Spreadsheet, Income Expense Mileage Log, Excel Google Sheets",
    tags=["tax deduction", "self employed", "small business", "bookkeeping", "expense tracker", "income tracker",
          "mileage log", "business expenses", "freelancer", "tax spreadsheet", "1099 tracker", "etsy seller",
          "profit and loss"],
    category="Type \"bookkeeping\" or \"business planner\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Software (if asked)": "Microsoft Excel, Google Sheets"},
    intro="Tax time without the shoebox. Log income, platform fees, expenses and business miles in one spreadsheet "
          "and see your profit by month, deductions by category, missing receipts and how much to set aside each quarter. "
          "Made for freelancers, creators, Etsy sellers, consultants and side hustles.",
    inside=["Start Here sheet with quick-start steps",
            "Settings: tax set-aside %, mileage rate, 30 editable expense categories with deductible % (meals start at 50%), 10 income sources",
            "Income log: 400 rows with gross, platform fees and net",
            "Expense log: 600 rows with category drop-down, business-use %, automatic deductible amount, receipt check",
            "Mileage log: 300 trips, deduction calculated from your rate",
            "Monthly profit & loss",
            "Deductions by category with missing-receipt count: hand it to your accountant",
            "Quarterly set-aside: profit per quarter, what to put aside, what you paid",
            "Dashboard: income, deductions, profit, margin, tax set-aside, miles + 2 charts"],
    formats=["2 .xlsx files: BLANK tracker + filled-in EXAMPLE (a small creative business)",
             "US dollars and US-style categories; works in any country (rename categories, change the currency format)"],
    how=XLSX_HOW, compat=XLSX_COMPAT,
    faq=[("Does it calculate my tax?", "No. It organizes your records and sets aside the % you choose. Tax rules differ by country and year, so check with a tax professional."),
         ("Which mileage rate?", "Type the official rate for your year and country on the Settings sheet."),
         ("Can I use it for 2028?", "Yes: change the year and clear the yellow cells.")],
)

add(
    slug="14-valentine-classroom-cards", n=14, theme="valentine",
    title="Printable Valentine Cards for Kids, Classroom Valentines, 24 Cards + Color Your Own, School Valentine Exchange, Instant Download PDF",
    tags=["kids valentines", "classroom valentine", "valentine cards", "printable valentine", "school valentines",
          "valentine for kids", "coloring valentine", "valentines day", "class valentines", "kids valentine card",
          "teacher valentine", "preschool valentine", "valentine exchange"],
    category="Type \"valentine card\" in the Category box and pick: Paper & Party Supplies > Paper > Greeting Cards > Holiday & Seasonal Cards > Valentines Cards.",
    attributes={"Type": "Digital download", "Occasion": "Valentine's Day", "Holiday": "Valentine's Day", "Recipient": "Children / Unisex kids"},
    intro="Print, cut, write the names, done. 12 cute Valentine designs with fun messages, in full color and as "
          "color-your-own coloring cards, for the whole class exchange. Original hand-drawn style art: heart, rocket, "
          "robot, cookie, donut, rainbow, star, bee, cupcake, sun, ladybug and a smiling rock.",
    inside=["12 color cards (3 pages, 4 cards per page) with To/From lines",
            "12 color-your-own cards: the same designs as coloring pages",
            "4 blank \"draw your own\" cards",
            "Class list page so nobody is left out",
            "How-to page with printing tips",
            "Messages: You're out of this world! · You make my heart go beep! · You're one smart cookie! · Donut forget you're awesome! · You rock! and more"],
    formats=["2 PDF files: US Letter (8.5 x 11 in) and A4, 10 pages each",
             "Each card is about 4.25 x 5.5 in (A4: about 10.5 x 14.8 cm)"],
    how=PDF_HOW + ["Cut on the dashed lines, write To and From, add a treat or sticker if you like."],
    compat=PDF_COMPAT,
    faq=[("Can I print them for the whole class?", "Yes. Print as many as you need for your own child's class or your own classroom."),
         ("Are the names editable?", "Kids write the names by hand on the To/From lines, which is part of the fun."),
         ("Card stock or paper?", "Both work. Card stock (65-110 lb / 176-300 gsm) gives sturdier cards.")],
)

add(
    slug="15-bridal-shower-games", n=15, theme="shower",
    title="Bridal Shower Games Bundle, 11 Printable Games, Bridal Bingo 24 Cards, How Well Do You Know the Bride, He Said She Said, Instant Download",
    tags=["bridal shower games", "bridal shower bingo", "shower games", "bride to be", "wedding shower game",
          "he said she said", "would she rather", "bridal shower", "bachelorette games", "know the bride",
          "wedding games", "shower printable", "bridal party"],
    category="Type \"bridal shower games\" in the Category box and pick: Paper & Party Supplies > Party Supplies > Party Favors & Games > Party Games.",
    attributes={"Type": "Digital download", "Occasion": "Bridal shower", "Style (if asked)": "Botanical / Minimalist"},
    intro="Everything to keep a bridal shower fun, in one print-ready download: 11 games, 24 different bingo cards, host "
          "answer sheets and answer keys. Simple sage-green botanical style that fits most shower themes. "
          "No editing, no apps: print and play.",
    inside=["Bridal Shower Bingo: 24 unique pre-filled gift bingo cards + 1 blank card",
            "How Well Do You Know the Bride? (20 questions) + host answer sheet",
            "He Said, She Said (20 questions) + host answer sheet",
            "Would She Rather? (15 choices)",
            "Wedding Word Scramble (15 words) + answer key",
            "Wedding Word Search (15 words) + answer key",
            "Find the Guest mingling game (16 squares)",
            "Advice for the Bride cards, Date Night Ideas cards, Wishes for the Couple cards",
            "Prize tags (\"You're a winner!\") and a 1-page host guide"],
    formats=["2 PDF files: US Letter (8.5 x 11 in) and A4, 29 pages each",
             "Questions are general (they fit any bride); you fill in the bride's answers on the host sheets"],
    how=PDF_HOW + ["Ask the bride/couple the host-sheet questions before the shower."],
    compat=PDF_COMPAT,
    faq=[("Is it editable?", "No, it's print-ready so there is nothing to set up. The questions are written for any bride, and the host sheet holds her answers."),
         ("How many guests?", "Bingo has 24 different cards; every other game can be printed as many times as you need."),
         ("Does it work for a couples shower?", "Yes, He Said She Said and the advice/date-night cards work great for couples showers.")],
)

add(
    slug="16-passover-kids-activity-pack", n=16, theme="passover",
    title="Passover Activity Pack for Kids, Printable Passover Coloring Pages, Seder Plate, Afikoman Hunt, Four Questions, Seder Bingo, Pesach 2027 PDF",
    tags=["passover printable", "passover for kids", "passover coloring", "seder activities", "afikoman hunt",
          "pesach printable", "passover games", "seder bingo", "jewish kids", "hebrew school", "passover 2027",
          "four questions", "seder plate"],
    category="Type \"coloring\" in the Category box and pick: Books, Movies & Music > Books > Coloring Books (or Paper & Party Supplies > Paper > Stationery).",
    attributes={"Type": "Digital download", "Occasion": "Passover", "Holiday": "Passover", "Recipient": "Children / Unisex kids"},
    intro="Keep kids busy and part of the seder. 16 printable Passover pages: coloring, puzzles, the Four Questions in "
          "English, an afikoman hunt with clue cards and seder bingo. Original hand-drawn art. Ages about 4-10. "
          "Passover 2027 begins the evening of Wednesday, April 21.",
    inside=["Cover + contents + the Passover story in a nutshell + printing tips",
            "4 coloring pages: seder plate (labeled), frog, matzah & Elijah's cup, pyramids",
            "Ten plagues matching game",
            "Maze: find the afikoman",
            "Passover word search (14 words)",
            "The Four Questions (Ma Nishtana) in English",
            "Afikoman hunt: 8 clue cards to cut out and hide",
            "Seder bingo: 4 different cards",
            "Count & write, Draw your seder table",
            "Answer key for grown-ups"],
    formats=["2 PDF files: US Letter (8.5 x 11 in) and A4, 16 pages each", "Black & white friendly"],
    how=PDF_HOW, compat=PDF_COMPAT,
    faq=[("Is it dated?", "Only the cover mentions Passover 2027; every activity works any year."),
         ("Can I use it in Hebrew school?", "Yes, print copies for your own class. Please don't share the file itself."),
         ("Is the text in Hebrew?", "No, English only (with transliterated words like Karpas, Maror and Afikoman).")],
)

add(
    slug="17-jewish-holiday-calendar-2027", n=17, theme="mitzvah",
    title="2027 Calendar with Jewish Holidays, Printable Jewish Calendar 5787 5788, Monthly Wall Calendar, Year at a Glance, Holiday Dates, PDF",
    tags=["jewish calendar", "2027 calendar", "jewish holidays", "hebrew calendar", "5787 calendar", "5788 calendar",
          "printable calendar", "monthly calendar", "jewish planner", "judaica printable", "year at a glance",
          "holiday calendar", "calendar 2027 pdf"],
    category="Type \"calendar\" in the Category box and pick: Paper & Party Supplies > Paper > Calendars & Planners.",
    attributes={"Type": "Digital download", "Occasion": "New Year", "Holiday": "Rosh Hashanah / Passover / Hanukkah (pick what is offered)"},
    intro="A clean, printable 2027 calendar with every Jewish holiday marked: Tu BiShvat, Purim, all 8 days of Passover "
          "with both seders, Shavuot, Rosh Hashanah 5788, Yom Kippur, Sukkot, Simchat Torah, Hanukkah, fast days and "
          "Israeli national days. Dates for outside Israel (USA, Canada, UK, Europe, Australia).",
    inside=["Cover + 2027 year at a glance (holidays color-coded)",
            "12 monthly pages (Sunday start) with holidays written in the day boxes + notes, to-do and birthdays boxes",
            "Full 2027 Jewish holiday list with weekdays",
            "Erev (evening-before) days marked for seders, Kol Nidre, Rosh Hashanah and the first Hanukkah candle"],
    formats=["2 PDF files: US Letter (8.5 x 11 in) and A4, 15 pages each"],
    how=PDF_HOW + ["Hang it on the fridge, put it in a binder, or use it on a tablet with any PDF app."],
    compat=PDF_COMPAT,
    faq=[("Which dates, Israel or diaspora?", "Diaspora (outside Israel): 2 days of Passover, Shavuot and Sukkot. A note explains the Israeli schedule."),
         ("Are candle-lighting times included?", "No, times depend on your city. Holidays begin at sundown the evening before."),
         ("How were the dates checked?", "Every holiday date is computed with the standard arithmetic Hebrew calendar and checked by our build script.")],
)

# ------------------------------------------------------------------------------- R9 prices (ILS) and archive
USD_PER_ILS = 1 / 3.0   # mid-2026 rate was ~2.95-3.1 ILS per USD; the shop's currency is ILS
PRICE_ILS = {"04": 29, "05": 29, "06": 15, "07": 15, "08": 19, "11": 45, "12": 12, "13": 15, "14": 9, "15": 12, "16": 15, "17": 9}
ARCHIVED = {"01", "02", "03", "09", "10"}  # R9: moved to etsy/archive/ (see research/etsy-demand.md)
for _x in LISTINGS:
    _k = _x["slug"][:2]
    _x["archived"] = _k in ARCHIVED
    if _k in PRICE_ILS:
        _x["price_ils"] = PRICE_ILS[_k]
by_slug("11-wedding-planning-bundle")["intro"] = (
    "Three wedding tools in one download: the full Jewish Wedding Planner, the Wedding Budget Planner and the "
    "Wedding Seating Chart (spreadsheet + printable kit). 45 ILS (about $15) instead of 59 ILS if bought separately.")

CAL = "Paper & Party Supplies > Paper > Calendars & Planners"
TAXONOMY = {"04": CAL, "05": CAL, "06": CAL, "07": CAL, "08": CAL, "11": CAL, "12": CAL, "13": CAL, "17": CAL,
            "14": "Paper & Party Supplies > Paper > Greeting Cards > Holiday & Seasonal Cards > Valentines Cards",
            "15": "Paper & Party Supplies > Party Supplies > Party Favors & Games > Party Games",
            "16": "Books, Movies & Music > Books > Coloring Books"}
WAVE = {"12": 1, "14": 1, "06": 1, "17": 1, "13": 1, "15": 1, "07": 1, "05": 1, "11": 1, "16": 2, "08": 2, "04": 3}


# =============================================================================== R10 (Dec 2026): SVG cut files + Hebrew prints
CUT_LICENSE = ("Personal use AND small-business use: you may make and sell up to 250 finished physical items per design "
               "(shirts, mugs, signs, decals, cards). Please do not resell, share or upload the files themselves or edited "
               "versions, and do not use them for print-on-demand or digital products. The lettering uses fonts under the "
               "SIL Open Font License, which allows this.")
CUT_AI = ("Designed by our shop. Lettering is set in open-licensed fonts (SIL OFL); the layouts, shapes and the conversion "
          "to cut paths were made with the help of AI tools and our own code, then checked by us: every file test-rendered, "
          "letters welded into one layer, and every design checked for overlaps, loose tiny pieces and hairlines.")
PRINT_AI = ("Designed by our shop with the help of AI tools and our own code. The Hebrew text comes from cited sources "
            "(see the description), and every page was checked by us: the text read back from each PDF letter by letter "
            "and every vowel mark checked by eye.")
CUT_HOW = ["Buy, then download the 5 files from Etsy (You > Purchases and reviews > Download files).",
           "Unzip the file for your software (Windows: right-click > Extract All; Mac: double-click).",
           "Cricut Design Space: Upload > Upload Image > choose an SVG > Add to Canvas. Silhouette Studio Basic: File > Open > DXF.",
           "Resize, cut, weed. Every design is one welded layer. Mirror the design for iron-on (HTV)."]
CUT_COMPAT = ("Cricut Design Space (Maker, Explore, Joy), Silhouette Studio (DXF in the free Basic Edition, SVG in Designer "
              "Edition), Brother ScanNCut, Inkscape, Adobe Illustrator, Affinity, CorelDRAW, LightBurn and other laser "
              "software. You need a computer, tablet or phone app that can unzip files.")
CUT_FORMATS = ["SVG (single layer, all text converted to paths) · DXF · PNG 300 dpi with transparent background · EPS · PDF",
               "5 downloads: SVG.zip, DXF.zip, PNG.zip, EPS-PDF.zip and a START HERE PDF (catalog, how to upload, license)"]
CUT_CAT = ("Type \"svg\" in the Category box and pick: Craft Supplies & Tools > Patterns & How To > Craft Machine Files > "
           "Cutting Machine Files.")
CUT_ATTR = {"Type": "Digital download", "Craft type (if asked)": "Vinyl / Cutting machine", "Software (if asked)": "Cricut Design Space, Silhouette Studio"}

add(
    slug="20-hebrew-lettering-svg", n=20, theme="judaica",
    title="Hebrew SVG Bundle, Shalom SVG, Mazel Tov SVG, Chai SVG, Ahava SVG, Shabbat Shalom, Jewish Cut Files for Cricut Silhouette, DXF PNG",
    tags=["hebrew svg", "jewish svg", "shalom svg", "mazel tov svg", "chai svg", "hebrew cut file", "judaica svg",
          "cricut svg", "shabbat shalom svg", "hebrew letters", "silhouette svg", "jewish gift diy", "hebrew word svg"],
    category=CUT_CAT, attributes=dict(CUT_ATTR, **{"Holiday (if asked)": "Hanukkah / Rosh Hashanah / Passover"}),
    intro="12 favorite Hebrew words as clean cut files, spelled right and already in the correct right-to-left order: "
          "Shalom, Ahava, Mazel Tov, Chai, L'Chaim, Shabbat Shalom, Toda, Bruchim HaBaim, Bayit, Simcha, Am Yisrael Chai "
          "and Shana Tova. Each word comes twice: Hebrew only, and Hebrew with the English transliteration underneath.",
    inside=["24 designs: 12 words x 2 styles (Hebrew only / Hebrew + English)",
            "Words: שלום Shalom · אהבה Ahava · מזל טוב Mazel Tov · חי Chai · לחיים L'Chaim · שבת שלום Shabbat Shalom · "
            "תודה Toda · ברוכים הבאים Bruchim HaBaim · בית Bayit · שמחה Simcha · עם ישראל חי Am Yisrael Chai · שנה טובה Shana Tova",
            "Bold, classic Hebrew letters that weed easily, cut down to about 3 in (7.5 cm) wide",
            "START HERE guide: catalog of all designs with the smallest size we recommend for each"],
    formats=CUT_FORMATS, how=CUT_HOW, compat=CUT_COMPAT, license=CUT_LICENSE, ai_note=CUT_AI,
    faq=[("Is the Hebrew correct?", "Yes. Every word was checked letter by letter against standard spelling, and the letters are already in right-to-left order. Just upload and cut."),
         ("Do I need a Hebrew font?", "No. Every letter is already a cut path, so the files work on any computer."),
         ("Is it one layer?", "Yes. Each design is one welded layer with true holes inside the letters, nothing to fix before cutting.")],
)

add(
    slug="21-wedding-signs-svg", n=21, theme="wedding",
    title="Wedding Sign SVG Bundle, Welcome to our Wedding SVG, Cards and Gifts SVG, Unplugged Ceremony, Table Numbers 1-30 SVG, Cricut Cut Files",
    tags=["wedding svg", "wedding sign svg", "welcome sign svg", "table numbers svg", "cards and gifts svg", "unplugged ceremony",
          "wedding cut files", "cricut wedding", "wedding decor diy", "wedding signage", "mr and mrs svg", "reserved sign svg",
          "just married svg"],
    category=CUT_CAT, attributes=dict(CUT_ATTR, **{"Occasion (if asked)": "Wedding"}),
    intro="Make your own wedding signs: 14 classic signs in an elegant script, plus table numbers 1 to 30. Every sign is "
          "already welded into one clean layer, so the script letters cut as one piece with no overlapping lines. "
          "White vinyl on acrylic, black on wood or a mirror, gold on a chalkboard.",
    inside=["Welcome to our Wedding · Cards & Gifts · Unplugged Ceremony · Find your Seat · Choose a Seat, Not a Side",
            "Please Sign our Guestbook · Mr & Mrs · Better Together · Love is Sweet, Take a Treat · In Loving Memory",
            "Cheers · Reserved · Just Married · Head Table",
            "Table numbers 1 to 30 (each number its own file)",
            "START HERE guide: catalog of all 44 designs with the smallest size we recommend for each"],
    formats=CUT_FORMATS, how=CUT_HOW, compat=CUT_COMPAT, license=CUT_LICENSE, ai_note=CUT_AI,
    faq=[("Can I add our names or date?", "The files are not personalized. Add names in Design Space with any font, or message us and we will tell you how."),
         ("How big can I cut them?", "Any size: they are vectors. The guide lists the smallest size we recommend for each sign (for example 10 in for the long unplugged text)."),
         ("Is the script welded?", "Yes, every sign is one welded layer, so the letters will not cut through each other.")],
)

add(
    slug="22-jewish-holidays-svg", n=22, theme="mitzvah",
    title="Jewish Holiday SVG Bundle, Shabbat Shalom SVG, Passover SVG, Purim SVG, Hanukkah SVG, Seder Plate Labels, Hebrew Cut Files for Cricut",
    tags=["jewish svg", "passover svg", "purim svg", "hanukkah svg", "shabbat shalom svg", "seder plate svg", "jewish holiday svg",
          "hebrew svg", "rosh hashanah svg", "star of david svg", "judaica cut file", "pesach svg", "chag sameach"],
    category=CUT_CAT, attributes=dict(CUT_ATTR, **{"Holiday (if asked)": "Passover / Hanukkah / Rosh Hashanah"}),
    intro="One bundle for the whole Jewish year, in English and in Hebrew: Shabbat Shalom, Chag Sameach, Happy Passover, "
          "Happy Purim, Happy Hanukkah and Shana Tova, plus six seder plate labels, Elijah's Cup, Afikoman, Matzah and a "
          "Star of David. Hebrew spelled correctly and already in right-to-left order.",
    inside=["Shabbat Shalom (English with Star of David + Hebrew שבת שלום)",
            "Chag Sameach + חג שמח · Happy Passover + פסח שמח · Happy Purim (crown) + פורים שמח · Happy Hanukkah (menorah) + חנוכה שמח",
            "Shana Tova (apple) + שנה טובה · Let My People Go · Hamantaschen · Star of David",
            "Seder plate labels in Hebrew + English: Zeroa זרוע · Beitzah ביצה · Karpas כרפס · Maror מרור · Charoset חרוסת · Chazeret חזרת",
            "Elijah's Cup + כוס אליהו · Afikoman + אפיקומן · Matzah + מצה",
            "24 designs + START HERE guide with the smallest size we recommend for each"],
    formats=CUT_FORMATS, how=CUT_HOW, compat=CUT_COMPAT, license=CUT_LICENSE, ai_note=CUT_AI,
    faq=[("Is the Hebrew correct?", "Yes, every word was checked letter by letter against standard spelling and is already in right-to-left order."),
         ("What can I make?", "Shabbat challah covers and mugs, afikoman bags, seder plate labels, Purim shirts, Hanukkah gift bags, Rosh Hashanah cards."),
         ("Passover 2027?", "Passover begins the evening of Wednesday, April 21, 2027; Purim is March 23, 2027.")],
)

add(
    slug="23-valentine-kids-svg", n=23, theme="valentine",
    title="Kids Valentine SVG Bundle, Valentines Day SVG for Kids Shirts, Little Love Bug SVG, Heart SVG, Classroom Valentine Cut Files, PNG DXF",
    tags=["valentine svg", "kids valentine svg", "valentines day svg", "heart svg", "love bug svg", "valentine shirt svg",
          "cricut valentine", "classroom valentine", "valentine cut file", "xoxo svg", "be mine svg", "heart png",
          "toddler valentine"],
    category=CUT_CAT, attributes=dict(CUT_ATTR, **{"Holiday (if asked)": "Valentine's Day"}),
    intro="Sweet, simple Valentine designs for kids' shirts, class gifts and treat bags. 14 phrases in round, easy-to-weed "
          "letters plus 4 heart shapes. Every design is one welded layer, ready to cut in iron-on or adhesive vinyl.",
    inside=["Little Love Bug · Mama's Valentine · Daddy's Valentine · Little Heartbreaker · XOXO · Be Mine",
            "Happy Valentine's Day · Sweeter than Candy · Lots of Love · Classroom Cutie · Love You More · One Loved Kid · Cupid's Helper",
            "Hearts: solid heart, heart outline, heart with arrow, two hearts, three hearts",
            "18 designs + START HERE guide with the smallest size we recommend for each"],
    formats=CUT_FORMATS, how=CUT_HOW, compat=CUT_COMPAT, license=CUT_LICENSE, ai_note=CUT_AI,
    faq=[("What size for a kid's shirt?", "About 7 to 9 in wide for kids, 5 to 6 in for toddlers. The guide lists the smallest size for each design."),
         ("Can I sell shirts I make?", "Yes, up to 250 finished items per design. Please don't sell or share the files."),
         ("Will I get it in time?", "Yes, it is an instant download. Valentine's Day is Sunday, February 14, 2027.")],
)

PRINT_FORMATS = ["4 PDFs: 5x7 in, 8x10 in, 11x14 in, and A4 + A3 (each size in all 3 designs)",
                 "JPG zip: every size and design as a 300 dpi JPG (15 images) for print shops and online printers"]
PRINT_HOW = ["Buy, then download the 5 files from Etsy (You > Purchases and reviews > Download files).",
             "Open the PDF for your frame size, or send the JPG to a print shop or online photo printer.",
             "Print at 100% / \"Actual size\" on card stock or matte photo paper, then frame."]
PRINT_COMPAT = ("Any PDF reader; any home printer for 5x7, 8x10 and A4. For 11x14 and A3 use a large-format printer or a print shop. "
                "No editing software needed.")
PRINT_CAT = "Type \"digital print\" in the Category box and pick: Art & Collectibles > Prints > Digital Prints."
PRINT_ATTR = {"Type": "Digital download", "Orientation": "Portrait", "Subject (if asked)": "Religious / Typography",
              "Room (if asked)": "Entryway / Living room / Dining room", "Framing": "Unframed"}
PRINT_LICENSE = "Personal use only. Print as many copies as you like for your own home and as gifts. Please do not resell, share or post the files."

add(
    slug="24-shalom-aleichem-print", n=24, theme="print",
    title="Shalom Aleichem Print, Hebrew Wall Art Printable, Shabbat Song with Nikud, Jewish Home Decor, Judaica Printable 8x10 11x14 A4 A3",
    tags=["shalom aleichem", "hebrew wall art", "jewish wall art", "judaica print", "shabbat decor", "hebrew print",
          "jewish home decor", "shabbat printable", "hebrew nikud", "jewish gift", "dining room art", "printable wall art",
          "hebrew typography"],
    category=PRINT_CAT, attributes=PRINT_ATTR,
    intro="Shalom Aleichem, the song that welcomes Shabbat every Friday night, as an elegant Hebrew print for your dining "
          "room. All four verses with full niqqud (vowels), carefully checked against the Koren Siddur. 3 designs, 5 sizes, "
          "print at home tonight.",
    inside=["3 designs: Cream & Gold (with an English line), Modern Black & White, Sage Botanical",
            "5 sizes: 5x7, 8x10, 11x14 in, A4 and A3",
            "Full text with niqqud: שָׁלוֹם עֲלֵיכֶם · בּוֹאֲכֶם לְשָׁלוֹם · בָּרְכוּנִי לְשָׁלוֹם · צֵאתְכֶם לְשָׁלוֹם",
            "Text source: Koren Shalem Siddur (Ashkenaz wording)"],
    formats=PRINT_FORMATS, how=PRINT_HOW, compat=PRINT_COMPAT, license=PRINT_LICENSE, ai_note=PRINT_AI,
    faq=[("Is the Hebrew checked?", "Yes. The text follows the Koren Siddur letter for letter, and every page was read back and checked, vowels included."),
         ("Is a frame included?", "No, this is a printable file. All sizes fit standard frames."),
         ("Sefard wording?", "The print uses the Ashkenazi wording (בָּרְכוּנִי). Message us if you need the Sefard version (בָּרְכוּנוּ).")],
)

add(
    slug="25-birkat-habayit-print", n=25, theme="print",
    title="Birkat HaBayit Printable, Hebrew Home Blessing Print, Jewish Housewarming Gift, Judaica Wall Art, Hebrew Entryway Sign, 8x10 A4 PDF",
    tags=["birkat habayit", "home blessing", "hebrew blessing", "jewish home decor", "housewarming gift", "judaica print",
          "hebrew wall art", "entryway sign", "jewish blessing", "hebrew printable", "jewish gift", "new home blessing",
          "hebrew typography"],
    category=PRINT_CAT, attributes=PRINT_ATTR,
    intro="Birkat HaBayit, the traditional Jewish blessing for the home, for your entryway: 'In this place let there be "
          "blessing and peace.' The common five-line text, as it is traditionally written, in 3 designs and 5 sizes. "
          "A thoughtful housewarming gift you can print today.",
    inside=["3 designs: Cream & Gold (with English translation), Modern Black & White, Sage Botanical",
            "5 sizes: 5x7, 8x10, 11x14 in, A4 and A3",
            "Text: בזה השער לא יבוא צער · בזאת הדירה לא תבוא צרה · בזאת הדלת לא תבוא בהלה · בזאת המחלקה לא תבוא מחלוקת · בזה המקום תהיה ברכה ושלום"],
    formats=PRINT_FORMATS, how=PRINT_HOW, compat=PRINT_COMPAT, license=PRINT_LICENSE, ai_note=PRINT_AI,
    faq=[("Why no vowels (niqqud)?", "Birkat HaBayit is traditionally written without vowels, as on most plaques."),
         ("Which version is it?", "The common five-line version. Some plaques have slightly different wording; this one was checked against several published versions."),
         ("Is a frame included?", "No, this is a printable file. All sizes fit standard frames.")],
)

add(
    slug="26-eshet-chayil-print", n=26, theme="print",
    title="Eshet Chayil Print, Woman of Valor Hebrew Wall Art, Proverbs 31 Printable with Nikud, Jewish Gift for Mom or Bride, Judaica 8x10 A4",
    tags=["eshet chayil", "woman of valor", "proverbs 31 print", "hebrew wall art", "jewish gift for mom", "judaica print",
          "jewish mothers day", "hebrew printable", "jewish bride gift", "bible verse print", "hebrew nikud", "jewish wall art",
          "shabbat decor"],
    category=PRINT_CAT, attributes=PRINT_ATTR,
    intro="Eshet Chayil, A Woman of Valor (Proverbs 31:10, 29), as a beautiful Hebrew print with full niqqud: a meaningful "
          "gift for a mother, wife, bride or grandmother. The Hebrew follows the Leningrad Codex letter for letter. "
          "3 designs, 5 sizes.",
    inside=["3 designs: Cream & Gold (with the English verses), Modern Black & White, Sage Botanical",
            "5 sizes: 5x7, 8x10, 11x14 in, A4 and A3",
            "Text: אֵשֶׁת־חַיִל מִי יִמְצָא וְרָחֹק מִפְּנִינִים מִכְרָהּ · רַבּוֹת בָּנוֹת עָשׂוּ חָיִל וְאַתְּ עָלִית עַל־כֻּלָּנָה",
            "English (Cream design): A woman of valour who can find? For her price is far above rubies. Many daughters have done valiantly, but thou excellest them all."],
    formats=PRINT_FORMATS, how=PRINT_HOW, compat=PRINT_COMPAT, license=PRINT_LICENSE, ai_note=PRINT_AI,
    faq=[("Where is the text from?", "Hebrew: Proverbs 31:10 and 31:29 from the Leningrad Codex. English: the 1917 JPS translation."),
         ("Can I add a name?", "The files are not personalized. Message us if you would like a version with a name."),
         ("Is a frame included?", "No, this is a printable file. All sizes fit standard frames.")],
)

PRICE_ILS.update({"20": 12, "21": 15, "22": 12, "23": 9, "24": 15, "25": 15, "26": 15})
CUT_TAX = "Craft Supplies & Tools > Patterns & How To > Craft Machine Files > Cutting Machine Files"
PRINT_TAX = "Art & Collectibles > Prints > Digital Prints"
TAXONOMY.update({"20": CUT_TAX, "21": CUT_TAX, "22": CUT_TAX, "23": CUT_TAX, "24": PRINT_TAX, "25": PRINT_TAX, "26": PRINT_TAX})
WAVE.update({"20": 1, "21": 1, "22": 2, "23": 1, "24": 1, "25": 1, "26": 1})
for _x in LISTINGS:
    if _x["slug"][:2] in {"20", "21", "22", "23", "24", "25", "26"}:
        _x["archived"] = False
        _x["price_ils"] = PRICE_ILS[_x["slug"][:2]]
