#!/usr/bin/env python3
"""Generate listing.md + images/ for listings.   python3 etsy/_build/gen.py [slug-prefix ...]"""
import shutil
import sys

import yaml

import images as I
import listings as LS
from renders import generator_shots, pdf_page, xlsx_sheet

L = LS.L
XLSX_STEPS = [("Download", "Buy, then download the files from your Etsy Purchases page. Instant, no waiting."),
              ("Open", "Excel: double-click. Google Sheets: upload to Google Drive and open with Sheets."),
              ("Fill in", "Type in the yellow cells. Totals, lists and charts update by themselves.")]
XLSX_COMPAT = [("Opens in", ["Microsoft Excel (Windows & Mac)", "Google Sheets (free)", "LibreOffice", "Excel / Sheets phone apps"]),
               ("You get", ["Blank planner (.xlsx)", "Filled-in EXAMPLE file", "No macros, nothing to install", "Instant digital download"])]
NOT_PHYSICAL = "Digital download · no physical item is shipped"


def f(slug, name):
    return L / slug / "files" / name


# ------------------------------------------------------------------ per-listing image specs
def spec_pack(x):
    pdf = f(x["slug"], "Hanukkah-Activity-Pack-2026-US-Letter.pdf")
    P = lambda n: pdf_page(pdf, n)  # noqa: E731
    t = "hanukkah"
    return [
        I.hero(t, "Hanukkah Activity Pack", "20 printable pages for kids: color, play, cut & fold, light the candles",
               ["20 pages", "Ages 4–10", "Letter + A4", "Instant download"], [P(3), P(13), P(1)], kicker="Printable · 2026"),
        I.grid(t, "What's inside: 20 pages", "Coloring, puzzles, games, crafts, candle chart & blessings",
               [(P(n), l) for n, l in [(1, "Cover"), (3, "Color the menorah"), (4, "Dreidels"), (5, "Treats"), (6, "Window"),
                                       (7, "Jug of oil"), (8, "Color by number"), (9, "Count candles"), (10, "Easy maze"),
                                       (11, "Tricky maze"), (12, "Word search"), (13, "Dreidel rules"), (14, "Score sheet"),
                                       (15, "Paper dreidel"), (16, "Candle chart"), (17, "Blessings"), (18, "Kindness"),
                                       (19, "Cards"), (20, "Answer key"), (2, "Contents")]], cols=7),
        I.shot(t, "Big, bold coloring pages", "Simple outlines that little hands can color", [P(3), P(5)]),
        I.shot(t, "Puzzles and the dreidel game", "Mazes, word search, rules and a score sheet", [P(11), P(12), P(13)]),
        I.shot(t, "Make your own dreidel", "Real-size cut-and-fold template — best on card stock", [P(15)],
               bullets=["Cut, fold, glue", "Push a pencil through the middle", "Spin and play with the rules page"]),
        I.shot(t, "Hanukkah 2026 candle chart", "Dates for all 8 nights + blessings in Hebrew, transliteration & English",
               [P(16), P(17)]),
        I.steps(t, "How it works", [("Buy", "Checkout on Etsy. The PDF is ready right away."),
                                    ("Download", "Get it from your Etsy Purchases page or the email link."),
                                    ("Print", "Print at 100% on Letter or A4. Print again any time.")], footer=NOT_PHYSICAL),
        I.checklist(t, "Good to know", "One PDF in two paper sizes",
                    [("Formats", ["US Letter 8.5 x 11 in", "A4 (Europe, Israel, UK)", "Crisp vector art", "Black & white friendly"]),
                     ("Great for", ["Family Hanukkah nights", "Parties & kids' tables", "Hebrew school & classrooms", "Grandparents' visits"])]),
    ]


def party_shots(slug, prefix="Hanukkah-Party-Planner-EXAMPLE.xlsx"):
    xl = f(slug, prefix)
    return dict(dash=xlsx_sheet(xl, "Hanukkah Party Planner 2026", nth=-1), qty=xlsx_sheet(xl, "Quantities", crop=(0, .55)),
                shop=xlsx_sheet(xl, "Shopping List", crop=(0, .6)), gifts=xlsx_sheet(xl, "8 Nights Gifts", crop=(0, .4), xcrop=(0, .64)),
                todo=xlsx_sheet(xl, "To-Do", crop=(0, .45)), guests=xlsx_sheet(xl, "Guests", crop=(0, .4), xcrop=(0, .7)))


def spec_party(x):
    t = "hanukkah"
    s = party_shots(x["slug"])
    return [
        I.hero(t, "Hanukkah Party Planner", "Latkes, doughnuts, shopping, guests and 8 nights of gifts — in one spreadsheet",
               ["Excel", "Google Sheets", "Blank + example", "Instant download"], [s["shop"], s["gifts"], s["dash"]],
               landscape=True, kicker="Spreadsheet · 2026"),
        I.shot(t, "Dashboard", "Everything at a glance: guests, quantities, costs, gifts by night", [s["dash"]]),
        I.shot(t, "How many latkes do we need?", "Type adults + kids. Quantities calculate themselves.", [s["qty"]],
               bullets=["Latkes, doughnuts, potatoes, oil", "Make or buy doughnuts", "20 editable assumptions"]),
        I.shot(t, "Shopping list with costs", "Auto rows from your head count + your own items", [s["shop"]]),
        I.shot(t, "8 Nights gift tracker", "Who gets what on which night, budget vs actual", [s["gifts"]]),
        I.shot(t, "Countdown to-do list", "16 tasks with due dates counted back from your party date", [s["todo"]],
               bullets=["Overdue tasks turn red", "Tick ✓ when done", "Guest list with RSVPs too"]),
        I.steps(t, "How it works", XLSX_STEPS, footer=NOT_PHYSICAL),
        I.checklist(t, "Works where you work", "No macros, no add-ins", XLSX_COMPAT),
    ]


def spec_hbundle(x):
    t = "hanukkah"
    pdf = f(x["slug"], "Hanukkah-Activity-Pack-2026-US-Letter.pdf")
    P = lambda n: pdf_page(pdf, n)  # noqa: E731
    s = party_shots(x["slug"])
    return [
        I.hero(t, "Hanukkah Bundle", "Kids' activity pack + party planner spreadsheet. Save vs buying separately.",
               ["20-page PDF", "Excel + Sheets", "4 files", "Instant download"], [P(13), P(3), P(1)], kicker="2 products · 1 price"),
        I.checklist(t, "What's in the bundle", "Two products, one download",
                    [("Activity Pack (PDF)", ["20 pages, Letter + A4", "Coloring & color-by-number", "Mazes & word search",
                                              "Dreidel game + paper dreidel", "2026 candle chart & blessings"]),
                     ("Party Planner (.xlsx)", ["Latke & doughnut calculator", "Shopping list with costs", "Guest list & RSVPs",
                                                "8 nights gift tracker", "To-do list + dashboard"])]),
        I.grid(t, "Activity pack pages", "Print at home or in class", [(P(n), l) for n, l in
               [(3, "Coloring"), (8, "Color by number"), (10, "Maze"), (12, "Word search"), (15, "Paper dreidel"),
                (16, "Candle chart"), (17, "Blessings"), (19, "Cards")]], cols=4),
        I.shot(t, "Party planner dashboard", "Guests, quantities, costs and gifts at a glance", [s["dash"]]),
        I.shot(t, "Quantities + shopping list", "From head count to shopping list in seconds", [s["qty"], s["shop"]]),
        I.shot(t, "8 Nights gift tracker", "Budget vs actual for every night", [s["gifts"]]),
        I.steps(t, "How it works", [("Download", "All 4 files from your Etsy Purchases page."), ("Print", "The activity pack at 100%, Letter or A4."),
                                    ("Plan", "Open the planner in Excel or Google Sheets.")], footer=NOT_PHYSICAL),
    ]


def ev(slug):
    return generator_shots(slug)


def spec_event(x, gslug, theme, name, honors, honors_txt, chips, kicker):
    s = ev(gslug)
    return [
        I.hero(theme, name, x["intro"].split(":")[0].split(". ")[0] + ".", chips,
               [s["Budget"], s["Guests"], s["Dashboard"]], landscape=True, kicker=kicker),
        I.shot(theme, "Dashboard", "Days to go, budget, payments, RSVPs, gifts and checklist at a glance", [s["Dashboard"]]),
        I.shot(theme, "Budget: planned vs committed vs paid", "14 categories; overspending turns red", [s["Budget"]]),
        I.shot(theme, "Guest list, RSVPs & gifts", "Households, meals, tables, gifts and thank-you notes", [s["Guests"]]),
        I.shot(theme, "Payments with due dates", "Deposits and installments; overdue in red", [s["Payments"]]),
        I.shot(theme, honors, honors_txt, [s[next(k for k in s if "Honors" in k)]]),
        I.shot(theme, "Checklist with automatic due dates", "Counted back from your date", [s["Checklist"]]),
        I.steps(theme, "How it works", XLSX_STEPS, footer=NOT_PHYSICAL),
        I.checklist(theme, "Works where you work", "No macros, no add-ins", XLSX_COMPAT),
    ]


def spec_bm(x):
    return spec_event(x, "bar-mitzvah-planner", "mitzvah", "Bar & Bat Mitzvah Planner", "Aliyot & candle-lighting honors",
                      "Track who you asked and who confirmed", ["Excel", "Google Sheets", "Blank + example", "Instant download"],
                      "Spreadsheet planner")


def spec_jw(x):
    return spec_event(x, "jewish-wedding-planner", "wedding", "Jewish Wedding Planner", "Ceremony honors",
                      "Witnesses, chuppah holders, sheva brachot, tisch", ["Excel", "Google Sheets", "Blank + example", "Instant download"],
                      "Spreadsheet planner")


def wb_shots(slug, fname="Wedding-Budget-Planner-EXAMPLE.xlsx"):
    xl = f(slug, fname)
    return dict(dash=xlsx_sheet(xl, "Wedding budget dashboard", crop=(0, .62)), bud=xlsx_sheet(xl, "Budget by category"),
                exp=xlsx_sheet(xl, "Expenses & payments", crop=(0, .5)), ven=xlsx_sheet(xl, "Vendor quotes", crop=(0, .4)))


def spec_wb(x):
    t = "wedding"
    s = wb_shots(x["slug"])
    return [
        I.hero(t, "Wedding Budget Planner", "Plan every category, track every payment, see what's left at a glance.",
               ["Excel", "Google Sheets", "Blank + example", "Instant download"], [s["exp"], s["bud"], s["dash"]],
               landscape=True, kicker="Spreadsheet template"),
        I.shot(t, "Budget dashboard", "Budget left, paid, still to pay, due in the next 30 days", [s["dash"]],
               bullets=["Updates by itself", "Over-budget alerts", "Cost per guest", "Days to the wedding"]),
        I.shot(t, "Budget by category", "Suggested split vs your estimate vs committed vs paid", [s["bud"]]),
        I.shot(t, "Payment schedule", "Every deposit and balance with due dates: overdue turns red", [s["exp"]]),
        I.shot(t, "Compare vendor quotes", "The cheapest quote per category is highlighted", [s["ven"]]),
        I.steps(t, "How it works", XLSX_STEPS, footer=NOT_PHYSICAL),
        I.checklist(t, "Works where you work", "No macros, no add-ins", XLSX_COMPAT),
    ]


def sc_shots(slug, prefix=""):
    xl = f(slug, "Wedding-Seating-Chart-EXAMPLE.xlsx")
    pdf = f(slug, "Wedding-Seating-Chart-Printables-US-Letter.pdf")
    P = lambda n: pdf_page(pdf, n)  # noqa: E731
    return dict(plan=xlsx_sheet(xl, "Seating plan", crop=(0, .55)), tables=xlsx_sheet(xl, "Tables", crop=(0, .5)),
                guests=xlsx_sheet(xl, "Guest list", crop=(0, 1)), P=P)


def spec_sc(x):
    t = "wedding"
    s = sc_shots(x["slug"])
    P = s["P"]
    return [
        I.hero(t, "Wedding Seating Chart", "Smart spreadsheet + printable kit: table planners, Find Your Seat board, table numbers 1–30",
               ["Excel + Sheets", "26-page PDF", "Letter + A4", "Instant download"], [P(11), P(10), P(2)], kicker="Template + printables"),
        I.shot(t, "Your seating plan builds itself", "Type guests, pick a table number. Done.", [s["plan"]],
               bullets=["Seat-by-seat plan", "Up to 400 guests", "40 tables", "Move a guest = change one number"]),
        I.shot(t, "Tables with warnings", "Seated, free seats and 'Over by 2' alerts", [s["tables"]],
               bullets=["Different seats per table", "Guests without a table counted", "Name your tables"]),
        I.grid(t, "Printable kit: 26 pages", "Print at home on Letter or A4", [(P(n), l) for n, l in
               [(1, "Cover"), (2, "8 seats"), (4, "10 seats"), (6, "12 seats"), (8, "Head table"), (9, "Floor plan"),
                (10, "Find your seat"), (11, "Table numbers")]], cols=4),
        I.shot(t, "Round table planners", "8, 10 and 12 seats, 4 tables per page", [P(2), P(4)]),
        I.shot(t, "Find Your Seat + table numbers", "A–Z guest board and number cards 1–30", [P(10), P(12)]),
        I.steps(t, "How it works", [("Download", "4 files from your Etsy Purchases page."), ("Plan", "Use the spreadsheet in Excel or Google Sheets."),
                                    ("Print", "Print the PDF kit at 100% on Letter or A4.")], footer=NOT_PHYSICAL),
    ]


def spec_ps(x):
    t = "passover"
    s = ev("passover-seder-planner")
    return [
        I.hero(t, "Passover Seder Planner", "Guests, a shopping list that scales to your head count, menu and Haggadah parts.",
               ["Excel", "Google Sheets", "Blank + example", "Instant download"], [s["Guests"], s["Shopping List"], s["Dashboard"]],
               landscape=True, kicker="Spreadsheet planner"),
        I.shot(t, "Seder dashboard", "Seats, shopping total and prep progress at a glance", [s["Dashboard"]]),
        I.shot(t, "Shopping list scales itself", "Matzah, wine, eggs, seder-plate items: packs to buy and cost", [s["Shopping List"]]),
        I.shot(t, "Guests for one or two seders", "Adults, kids and 'maybe' guests per night", [s["Guests"]]),
        I.shot(t, "Haggadah reading parts", "Who reads what at your seder", [s["Haggadah Parts"]]),
        I.shot(t, "Prep timeline", "What to do when, counted back from the seder", [s["Prep Timeline"]]),
        I.steps(t, "How it works", XLSX_STEPS, footer=NOT_PHYSICAL),
        I.checklist(t, "Works where you work", "No macros, no add-ins", XLSX_COMPAT),
    ]


def spec_hh(x):
    t = "holiday"
    s = ev("jewish-holiday-planner")
    return [
        I.hero(t, "Jewish Holiday Hosting Planner", "Rosh Hashanah to Shavuot plus Shabbat: guests, menus, shopping, traditions.",
               ["Excel", "Google Sheets", "Blank + example", "Reusable every year"], [s["Holidays"], s["Guests"], s["Dashboard"]],
               landscape=True, kicker="Spreadsheet planner"),
        I.shot(t, "Hosting dashboard", "Every holiday meal of the year at a glance", [s["Dashboard"]]),
        I.shot(t, "9 holiday meals", "Dates, guest counts and budget for each", [s["Holidays"]]),
        I.shot(t, "Who comes to which meal", "Guests × holidays grid", [s["Guests"]]),
        I.shot(t, "Shopping & budget", "Per holiday, with costs", [s["Shopping"]]),
        I.shot(t, "Traditions to remember", "32 customs and foods across the year", [s["Traditions"]]),
        I.steps(t, "How it works", XLSX_STEPS, footer=NOT_PHYSICAL),
        I.checklist(t, "Works where you work", "No macros, no add-ins", XLSX_COMPAT),
    ]


def spec_jl(x):
    t = "mitzvah"
    bm, jw, ps, hh = ev("bar-mitzvah-planner"), ev("jewish-wedding-planner"), ev("passover-seder-planner"), ev("jewish-holiday-planner")
    return [
        I.hero(t, "Jewish Life Planner Bundle", "4 spreadsheet planners: Bar/Bat Mitzvah, Jewish Wedding, Passover Seder, Holiday Hosting.",
               ["4 planners", "$29 instead of $42", "Excel + Sheets", "Instant download"], [bm["Dashboard"], ps["Shopping List"], hh["Holidays"]],
               landscape=True, kicker="Bundle · save 30%"),
        I.checklist(t, "What's in the bundle", "Each planner = blank file + filled-in example",
                    [("Simchas", ["Bar/Bat Mitzvah Planner", "Budget, guests, gifts", "Aliyot & candle-lighting", "Jewish Wedding Planner",
                                  "Chuppah honors, checklist"]),
                     ("Holidays", ["Passover Seder Planner", "Scaled shopping list", "Holiday Hosting Planner", "9 holiday meals a year",
                                   "Menus, traditions"])]),
        I.shot(t, "Bar/Bat Mitzvah Planner", "Budget, vendors, guests, honors, checklist, day-of", [bm["Dashboard"]]),
        I.shot(t, "Jewish Wedding Planner", "Budget, guests, ceremony honors, checklist, seating", [jw["Guests"]]),
        I.shot(t, "Passover Seder Planner", "Guests per night and a shopping list that scales", [ps["Shopping List"]]),
        I.shot(t, "Holiday Hosting Planner", "Every holiday meal of the year", [hh["Holidays"]]),
        I.steps(t, "How it works", [("Download", "4 ZIP files from your Etsy Purchases page."), ("Unzip", "Double-click (Mac) or Extract All (Windows)."),
                                    ("Open", "Excel or Google Sheets. Type in the yellow cells.")], footer=NOT_PHYSICAL),
    ]


def spec_wbundle(x):
    t = "wedding"
    jw = ev("jewish-wedding-planner")
    w = wb_shots("06-wedding-budget-planner")
    s = sc_shots("07-wedding-seating-chart")
    P = s["P"]
    return [
        I.hero(t, "Wedding Planning Bundle", "Wedding planner + budget tracker + seating chart kit. 45 ILS instead of 59.",
               ["3 products", "Excel + Sheets", "Printables", "Instant download"], [jw["Guests"], w["bud"], s["plan"]],
               landscape=True, kicker="Bundle · save 30%"),
        I.checklist(t, "What's in the bundle", "Three tools, one download",
                    [("Spreadsheets", ["Jewish Wedding Planner", "Wedding Budget Planner", "Seating Chart planner", "Blank + example of each"]),
                     ("Printables", ["Round & long table planners", "Floor-plan grid", "Find Your Seat board", "Table numbers 1–30"])]),
        I.shot(t, "Jewish Wedding Planner", "Budget, guests, ceremony honors, checklist, day-of", [jw["Dashboard"]]),
        I.shot(t, "Wedding Budget Planner", "Payments, due dates and what's left", [w["dash"]]),
        I.shot(t, "Seating chart spreadsheet", "The plan builds itself from your guest list", [s["plan"]]),
        I.shot(t, "Printable seating kit", "Letter + A4", [P(2), P(10), P(12)]),
        I.steps(t, "How it works", [("Download", "3 ZIP files from your Etsy Purchases page."), ("Unzip", "Double-click (Mac) or Extract All (Windows)."),
                                    ("Plan", "Excel or Google Sheets; print the PDFs at 100%.")], footer=NOT_PHYSICAL),
    ]


# ------------------------------------------------------------------ R9 new listings
PDF_STEPS = [("Download", "Get the PDFs from your Etsy Purchases page. Instant."), ("Print", "Letter or A4, at 100%. Home printer is fine."),
             ("Enjoy", "Print again any time you need more copies.")]


def spec_budget(x):
    t = "holiday"
    xl = f(x["slug"], "Budget-Spreadsheet-2027-EXAMPLE.xlsx")
    s = dict(dash=xlsx_sheet(xl, "2027 budget dashboard", crop=(0, .62)), mon=xlsx_sheet(xl, "Monthly budget vs actual", crop=(0, .5)),
             tx=xlsx_sheet(xl, "Transactions", crop=(0, .45)), bill=xlsx_sheet(xl, "Bill tracker", crop=(0, .45)),
             debt=xlsx_sheet(xl, "Debt payoff tracker", crop=(0, .5)), sav=xlsx_sheet(xl, "Savings goals", crop=(0, .5)))
    return [
        I.hero(t, "2027 Budget Spreadsheet", "Monthly budget, bills, debt payoff and savings goals. It all adds up by itself.",
               ["Excel", "Google Sheets", "Blank + example", "Instant download"], [s["tx"], s["mon"], s["dash"]], landscape=True,
               kicker="Spreadsheet · 2027"),
        I.shot(t, "Your year at a glance", "Income, spending, savings rate, balance and debt paid", [s["dash"]],
               bullets=["Updates by itself", "2 charts", "Savings rate %", "Debt paid so far"]),
        I.shot(t, "Budget vs actual, every month", "30 categories x 12 months. Over budget turns red.", [s["mon"]]),
        I.shot(t, "Log transactions in seconds", "Date, category from a list, amount. The month fills in.", [s["tx"]]),
        I.shot(t, "Never miss a bill", "Recurring bills x 12 months. Unpaid past bills turn red.", [s["bill"]]),
        I.shot(t, "Debt payoff tracker", "Balance left, % paid and months to go", [s["debt"]]),
        I.shot(t, "Savings goals & sinking funds", "Progress bars fill up as you save", [s["sav"]]),
        I.steps(t, "How it works", XLSX_STEPS, footer=NOT_PHYSICAL),
        I.checklist(t, "Works where you work", "No macros, no add-ins, no bank login", XLSX_COMPAT),
    ]


def spec_tax(x):
    t = "mitzvah"
    xl = f(x["slug"], "Self-Employed-Tax-Tracker-2027-EXAMPLE.xlsx")
    s = dict(dash=xlsx_sheet(xl, "Business dashboard", crop=(0, .62)), inc=xlsx_sheet(xl, "Income log", crop=(0, .4)),
             exp=xlsx_sheet(xl, "Expense log", crop=(0, .45)), mil=xlsx_sheet(xl, "Mileage log", crop=(0, .4)),
             pl=xlsx_sheet(xl, "Monthly profit & loss", crop=(0, .5)), cat=xlsx_sheet(xl, "Deductions by category", crop=(0, .6)),
             q=xlsx_sheet(xl, "Quarterly set-aside", crop=(0, .4)))
    return [
        I.hero(t, "Self-Employed Tax Tracker 2027", "Income, expenses, mileage and deductions: ready for tax time.",
               ["Excel", "Google Sheets", "Blank + example", "Instant download"], [s["exp"], s["cat"], s["dash"]], landscape=True,
               kicker="Bookkeeping spreadsheet"),
        I.shot(t, "Business dashboard", "Income, deductions, profit, tax set-aside, miles", [s["dash"]],
               bullets=["Updates by itself", "Missing receipts count", "Profit margin", "2 charts"]),
        I.shot(t, "Expense log", "Category list, business-use %, deductible amount calculated", [s["exp"]]),
        I.shot(t, "Deductions by category", "The page your accountant wants", [s["cat"]]),
        I.shot(t, "Income log with platform fees", "Etsy, Shopify, clients: gross, fees, net", [s["inc"]]),
        I.shot(t, "Mileage log", "Trips x your rate = deduction", [s["mil"]]),
        I.shot(t, "Monthly P&L + quarterly set-aside", "Know what to put aside every quarter", [s["pl"], s["q"]]),
        I.steps(t, "How it works", XLSX_STEPS, footer=NOT_PHYSICAL),
        I.checklist(t, "Works where you work", "No macros, no add-ins", XLSX_COMPAT),
    ]


def spec_val(x):
    t = "valentine"
    pdf = f(x["slug"], "Valentine-Cards-for-Kids-US-Letter.pdf")
    P = lambda n: pdf_page(pdf, n)  # noqa: E731
    return [
        I.hero(t, "Valentine Cards for Kids", "24 printable classroom Valentines: 12 in color + 12 to color yourself",
               ["24 cards", "Letter + A4", "To/From lines", "Instant download"], [P(6), P(4), P(3)], kicker="Printable · Classroom"),
        I.grid(t, "12 designs, 2 styles", "Full color or color-your-own", [(P(n), l) for n, l in
               [(3, "Color 1–4"), (4, "Color 5–8"), (5, "Color 9–12"), (6, "Coloring 1–4"), (7, "Coloring 5–8"), (8, "Coloring 9–12"),
                (9, "Draw your own"), (10, "Class list")]], cols=4),
        I.shot(t, "Cute messages kids love", "You're out of this world! · You're one smart cookie!", [P(3), P(4)]),
        I.shot(t, "Color-your-own cards", "A Valentine and an activity in one", [P(6), P(7)]),
        I.shot(t, "Draw your own + class list", "Nobody gets left out", [P(9), P(10)]),
        I.steps(t, "How it works", [("Print", "Letter or A4, plain paper or card stock."), ("Cut", "4 cards per page, cut on the dashed lines."),
                                    ("Share", "Write To and From, add a treat.")], footer=NOT_PHYSICAL),
        I.checklist(t, "Good to know", "One PDF in two paper sizes", [("You get", ["10-page PDF, Letter", "10-page PDF, A4", "24 cards + 4 blank", "Class list page"]),
                                                                      ("Great for", ["Class exchange", "Preschool & daycare", "Teachers to students", "Homeschool"])]),
    ]


def spec_shower(x):
    t = "shower"
    pdf = f(x["slug"], "Bridal-Shower-Games-US-Letter.pdf")
    P = lambda n: pdf_page(pdf, n)  # noqa: E731
    return [
        I.hero(t, "Bridal Shower Games", "11 printable games, 24 bingo cards, host answer sheets. Print and play.",
               ["11 games", "29 pages", "Letter + A4", "Instant download"], [P(17), P(15), P(2)], kicker="Printable bundle"),
        I.grid(t, "What's inside", "11 games + host sheets and answer keys", [(P(n), l) for n, l in
               [(2, "Bingo x24"), (15, "Know the bride"), (17, "He said, she said"), (19, "Would she rather"), (20, "Word scramble"),
                (21, "Word search"), (22, "Find the guest"), (23, "Advice cards"), (24, "Date night ideas"), (25, "Wishes"),
                (26, "Prize tags"), (1, "Host guide")]], cols=6),
        I.shot(t, "Bridal bingo: 24 different cards", "Mark the gifts as the bride opens them", [P(2), P(3)]),
        I.shot(t, "How well do you know the bride?", "20 questions + a host answer sheet", [P(15), P(27)]),
        I.shot(t, "He said, she said + would she rather", "Easy laughs, no prep", [P(17), P(19)]),
        I.shot(t, "Keepsake cards for the bride", "Advice, date night ideas, wishes", [P(23), P(24)]),
        I.steps(t, "How it works", PDF_STEPS, footer=NOT_PHYSICAL),
    ]


def spec_pesach(x):
    t = "passover"
    pdf = f(x["slug"], "Passover-Activity-Pack-2027-US-Letter.pdf")
    P = lambda n: pdf_page(pdf, n)  # noqa: E731
    return [
        I.hero(t, "Passover Activity Pack", "16 printable pages for kids: color, play, hunt the afikoman, ask the Four Questions",
               ["16 pages", "Ages 4–10", "Letter + A4", "Instant download"], [P(9), P(3), P(1)], kicker="Printable · Pesach 2027"),
        I.grid(t, "What's inside: 16 pages", "Coloring, puzzles, seder games, answer key", [(P(n), l) for n, l in
               [(1, "Cover"), (3, "Seder plate"), (4, "Frog"), (5, "Matzah & cup"), (6, "Pyramids"), (7, "Ten plagues"), (8, "Maze"),
                (9, "Word search"), (10, "Four Questions"), (11, "Afikoman clues"), (12, "Seder bingo"), (14, "Count & write")]], cols=6),
        I.shot(t, "Coloring pages", "Seder plate with labels, frogs, matzah, pyramids", [P(3), P(4)]),
        I.shot(t, "Puzzles", "Afikoman maze and word search (answer key included)", [P(8), P(9)]),
        I.shot(t, "At the seder table", "Four Questions in English + seder bingo", [P(10), P(12)]),
        I.shot(t, "Afikoman hunt", "8 clue cards to cut out and hide", [P(11)],
               bullets=["Hide each clue where the last one points", "Afikoman at the end", "Ages 4+ with help"]),
        I.steps(t, "How it works", PDF_STEPS, footer=NOT_PHYSICAL),
    ]


def spec_cal(x):
    t = "mitzvah"
    pdf = f(x["slug"], "2027-Calendar-Jewish-Holidays-US-Letter.pdf")
    P = lambda n: pdf_page(pdf, n)  # noqa: E731
    return [
        I.hero(t, "2027 Jewish Holiday Calendar", "12 monthly pages with every Jewish holiday marked + year at a glance",
               ["15 pages", "Letter + A4", "5787–5788", "Instant download"], [P(6), P(2), P(1)], kicker="Printable calendar"),
        I.shot(t, "Holidays in the day boxes", "Passover with both seders, Shavuot, fasts, Israeli days", [P(6)]),
        I.shot(t, "Fall holidays 5788", "Rosh Hashanah, Yom Kippur, Sukkot, Simchat Torah", [P(12)]),
        I.shot(t, "2027 at a glance", "Color-coded holidays on one page", [P(2)]),
        I.shot(t, "Full holiday list", "Every date with its weekday", [P(15)]),
        I.grid(t, "12 monthly pages", "Sunday start, notes, to-do and birthdays boxes", [(P(n), l) for n, l in
               [(3, "Jan"), (4, "Feb"), (5, "Mar"), (6, "Apr"), (7, "May"), (8, "Jun"), (9, "Jul"), (10, "Aug"), (11, "Sep"), (12, "Oct"),
                (13, "Nov"), (14, "Dec")]], cols=6),
        I.steps(t, "How it works", PDF_STEPS, footer=NOT_PHYSICAL),
    ]


SPECS = {"01": spec_pack, "02": spec_party, "03": spec_hbundle, "04": spec_bm, "05": spec_jw, "06": spec_wb, "07": spec_sc,
         "08": spec_ps, "09": spec_hh, "10": spec_jl, "11": spec_wbundle,
         "12": spec_budget, "13": spec_tax, "14": spec_val, "15": spec_shower, "16": spec_pesach, "17": spec_cal}


import r10_images  # noqa: E402  (R10: SVG bundles + Hebrew prints)
SPECS.update(r10_images.SPECS)


def listing_md(x):
    files = [p.name for p in LS.files_of(x["slug"])]
    imgs = sorted(p.name for p in (L / x["slug"] / "images").glob("*.jpg"))
    fm = {"slug": x["slug"], "title": x["title"], "tags": list(x["tags"]), "price_ils": x["price_ils"],
          "price_usd_approx": round(x["price_ils"] * LS.USD_PER_ILS, 2), "quantity": 999, "who_made": "i_did",
          "when_made": "made_to_order", "is_supply": False, "type": "download", "taxonomy_hint": LS.TAXONOMY[x["slug"][:2]],
          "wave": LS.WAVE[x["slug"][:2]], "files": [f"files/{n}" for n in files], "images": [f"images/{n}" for n in imgs],
          "description": LS.description(x)}
    lines = ["---", yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=10000).rstrip(), "---", "",
             f"# Listing {x['n']:02d}: {x['slug'][3:]}", ""]
    if x.get("onboarding"):
        lines += ["> **This is the FIRST listing** — paste it during Etsy's shop-setup (\"Stock your shop\") step.", ""]
    lines += ["## Title", "```", x["title"], "```", f"({len(x['title'])}/140 characters)", "",
              "## Price (ILS)", "```", f"{x['price_ils']:.2f}", "```",
              f"≈ ${x['price_ils'] * LS.USD_PER_ILS:.2f} USD (at {1 / LS.USD_PER_ILS:.1f} ILS per USD; the shop's currency is ILS and Etsy shows buyers their own currency).",
              "Quantity: 999 (digital — Etsy suggests this).", "",
              "## Tags (13 — paste one at a time, press Enter after each)", "```"] + x["tags"] + ["```", "",
              "## Description", "```", LS.description(x), "```", "",
              "## Category", x["category"], "", "## Attributes (fill what Etsy shows; skip the rest)"]
    lines += [f"- **{k}:** {v}" for k, v in x["attributes"].items()]
    lines += ["", "## About this listing (Etsy's questions)",
              "- **Who made it?** I did",
              "- **What is it?** A finished product",
              "- **When was it made?** Choose **2020–2026** / the newest range shown (2027 if offered)",
              "- **Type:** Digital files",
              "- **AI disclosure:** Etsy asks sellers to be transparent about AI use. If the form asks whether AI/generative tools were used, answer **Yes** — designed by us, AI-assisted. The description already says so (\"WHO MADE IT\").",
              "- **Renewal:** Automatic", "",
              "## Upload these files (Digital files section, in this order)"]
    lines += [f"{i + 1}. `files/{n}`" for i, n in enumerate(files)]
    lines += ["", "## Upload these photos (Photos section, in this order; #1 is the thumbnail)"]
    lines += [f"{i + 1}. `images/{n}`" for i, n in enumerate(imgs)]
    lines += ["", "Shipping: none (digital). Personalization: off. Variations: none."]
    (L / x["slug"] / "listing.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(prefixes):
    jobs_all = []
    todo = [x for x in LS.LISTINGS if not x.get("archived") and (not prefixes or any(x["slug"].startswith(p) for p in prefixes))]
    for x in todo:
        spec = SPECS[x["slug"][:2]]
        d = L / x["slug"] / "images"
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        htmls = spec(x)
        jobs_all += [(h, d / f"{i + 1:02d}-{x['slug'][3:]}.jpg") for i, h in enumerate(htmls)]
    I.render_all(jobs_all)
    for x in todo:
        listing_md(x)
        print("built", x["slug"], len(list((L / x["slug"] / "images").glob("*.jpg"))), "images")


if __name__ == "__main__":
    main(sys.argv[1:])
