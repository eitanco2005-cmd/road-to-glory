#!/usr/bin/env python3
"""R9 new spreadsheets (English, USD, general audience):
    12-budget-spreadsheet-2027   2027 Budget Spreadsheet (monthly budget, bills, debt payoff, savings goals, dashboard)
    13-self-employed-tax-tracker 2027 Self-Employed Income & Expense / Tax Deduction Tracker
python3 etsy/_build/new_sheets.py  -> etsy/listings/<slug>/files/ (blank + EXAMPLE)
Only Excel-2016-safe functions (SUMIFS, COUNTIFS, SUMPRODUCT, IFERROR, NPER). No macros."""
import datetime as dt
import pathlib
import random
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "products" / "en-jewish-life"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from openpyxl.formatting.rule import DataBarRule  # noqa: E402
from xl import *  # noqa: F401,F403,E402
import xl  # noqa: E402
from clean import clean_xlsx  # noqa: E402

xl.BRAND = "TheDigitalArtIL"
xl.SITE = "https://tichnun.netlify.app/en/"  # stripped by clean_xlsx
D = dt.date
SD = "mmm d, yyyy"
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MCOLS = [get_column_letter(3 + i) for i in range(12)]  # C..N


def fix_notes(wb, extra):
    st = wb["Start Here"]
    for row in st.iter_rows():
        for c in row:
            if isinstance(c.value, str) and "rabbi" in c.value:
                c.value = "• " + extra
            if isinstance(c.value, str) and "Made by" in c.value:
                c.value = c.value.replace(" · " + xl.SITE, "")


def page(wb, landscape=()):
    for w in wb.worksheets:
        w.page_setup.orientation = "landscape" if w.title in landscape else "portrait"
        w.page_setup.paperSize = w.PAPERSIZE_LETTER
        w.page_setup.fitToWidth = 1
        w.page_setup.fitToHeight = 0
        w.sheet_properties.pageSetUpPr.fitToPage = True


# ============================================================================ 2027 budget
B_SET, B_TX, B_MON, B_BILL, B_DEBT, B_SAV, B_DASH = ("Settings", "Transactions", "Monthly Budget", "Bills",
                                                    "Debt Payoff", "Savings Goals", "Dashboard")
INC = ["Paycheck 1", "Paycheck 2", "Side income", "Other income"]
EXP = ["Rent / mortgage", "Utilities", "Phone & internet", "Insurance", "Car payment", "Gas & transport",
       "Groceries", "Dining out", "Household", "Kids", "Health", "Subscriptions", "Personal care", "Clothing",
       "Gifts & giving", "Fun & hobbies", "Travel", "Pets", "Debt payments (extra)", "Savings transfer", "Other"]
N_INC, N_EXP, N_TX, N_BILL, N_DEBT, N_SAV = 8, 30, 800, 25, 10, 10
DEMO_INC_BUD = [3100, 2400, 300, 0]
DEMO_EXP_BUD = [1650, 210, 120, 180, 340, 220, 750, 220, 120, 250, 90, 60, 70, 100, 80, 120, 150, 60, 300, 400, 100]


def budget2027(demo=False):
    wb = new_book()
    ws = sheet(wb, B_SET, "Settings", "Your year, starting balance and category names. Rename or add categories here: they flow into every drop-down.",
               [30, 18, 4, 30, 16, 4, 30, 16], tab="C9A227")
    put(ws, "A4", "Budget year", bold=True)
    put(ws, "B4", 2027, "input")
    put(ws, "A5", "Starting balance (Jan 1)", bold=True)
    put(ws, "B5", 2400 if demo else None, "input", USD)
    put(ws, "A6", "Your name (optional)", bold=True)
    put(ws, "B6", "The Parker family" if demo else None, "input")
    define(wb, "yr", f"{q(B_SET)}!$B$4")
    define(wb, "start_bal", f"{q(B_SET)}!$B$5")
    put(ws, "D3", "Income categories", "head")
    put(ws, "E3", "Monthly budget", "head")
    for i in range(N_INC):
        put(ws, f"D{4 + i}", INC[i] if i < len(INC) else None, "input")
        put(ws, f"E{4 + i}", (DEMO_INC_BUD[i] if i < len(DEMO_INC_BUD) else None) if demo else None, "input", USD)
    put(ws, "G3", "Expense categories", "head")
    put(ws, "H3", "Monthly budget", "head")
    for i in range(N_EXP):
        put(ws, f"G{4 + i}", EXP[i] if i < len(EXP) else None, "input")
        put(ws, f"H{4 + i}", (DEMO_EXP_BUD[i] if i < len(DEMO_EXP_BUD) else None) if demo else None, "input", USD)
    define(wb, "inc_list", f"{q(B_SET)}!$D$4:$D${3 + N_INC}")
    define(wb, "exp_list", f"{q(B_SET)}!$G$4:$G${3 + N_EXP}")
    define(wb, "all_list", f"{q(B_SET)}!$J$4:$J${3 + N_INC + N_EXP}")
    put(ws, "J3", "All categories (auto)", "head")
    ws.column_dimensions["J"].width = 26
    for i in range(N_INC):
        put(ws, f"J{4 + i}", f"=IF(D{4 + i}=\"\",\"\",D{4 + i})", "calc")
    for i in range(N_EXP):
        put(ws, f"J{4 + N_INC + i}", f"=IF(G{4 + i}=\"\",\"\",G{4 + i})", "calc")

    # Transactions
    ws = sheet(wb, B_TX, "Transactions", "One row per income or expense. Pick the category from the list; the month fills in by itself.",
               [14, 26, 34, 13, 18, 8, 12], tab="1565C0")
    headers(ws, 4, ["Date", "Category", "Description", "Amount", "Paid with / account", "Month", "Type"])
    blank_rows(ws, FIRST, N_TX, ["input", "input", "input", "input", "input", "calc", "calc"], {1: SD, 4: USD})
    last = FIRST + N_TX - 1
    for r in range(FIRST, last + 1):
        ws[f"F{r}"] = f"=IF(A{r}=\"\",\"\",MONTH(A{r}))"
        ws[f"G{r}"] = f"=IF(B{r}=\"\",\"\",IF(COUNTIF(inc_list,B{r})>0,\"Income\",\"Expense\"))"
    dv_list(ws, "=all_list", f"B{FIRST}:B{last}")
    dv_number(ws, f"D{FIRST}:D{last}")
    cf(ws, f"G{FIRST}:G{last}", f'G{FIRST}="Income"', C_OK)
    if demo:
        rnd = random.Random(7)
        rows = []
        for m in range(1, 4):
            rows += [(D(2027, m, 1), "Paycheck 1", "Salary", 3100, "Checking"), (D(2027, m, 15), "Paycheck 2", "Salary", 2400, "Checking"),
                     (D(2027, m, 1), "Rent / mortgage", "Rent", 1650, "Checking"), (D(2027, m, 5), "Car payment", "Auto loan", 340, "Checking"),
                     (D(2027, m, 8), "Utilities", "Electric + water", rnd.randint(170, 240), "Credit card"),
                     (D(2027, m, 9), "Phone & internet", "Phone + wifi", 120, "Credit card"),
                     (D(2027, m, 10), "Insurance", "Car + renters", 180, "Checking"),
                     (D(2027, m, 12), "Subscriptions", "Streaming x3", 46, "Credit card"),
                     (D(2027, m, 20), "Savings transfer", "Emergency fund", 400, "Savings"),
                     (D(2027, m, 25), "Debt payments (extra)", "Extra to credit card", 300, "Checking")]
            for k in range(8):
                rows.append((D(2027, m, 2 + k * 3), "Groceries", rnd.choice(["Supermarket", "Costco", "Farmers market"]), rnd.randint(55, 140), "Debit card"))
            for k in range(3):
                rows.append((D(2027, m, 4 + k * 8), "Dining out", rnd.choice(["Pizza night", "Brunch", "Takeout"]), rnd.randint(28, 90), "Credit card"))
            rows += [(D(2027, m, 14), "Gas & transport", "Gas", rnd.randint(150, 230), "Credit card"),
                     (D(2027, m, 18), "Kids", rnd.choice(["Swim class", "School trip", "Shoes"]), rnd.randint(60, 220), "Debit card"),
                     (D(2027, m, 22), "Fun & hobbies", rnd.choice(["Movies", "Bowling", "Books"]), rnd.randint(20, 90), "Credit card")]
            if m == 2:
                rows += [(D(2027, 2, 14), "Gifts & giving", "Valentine's dinner", 140, "Credit card"), (D(2027, 2, 27), "Side income", "Etsy shop", 260, "Checking")]
        rows.sort(key=lambda x: x[0])
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                ws.cell(row=FIRST + i, column=j + 1, value=v)
    TX = lambda c: col(B_TX, c, N_TX)  # noqa: E731

    # Monthly Budget (budget vs actual per month)
    ws = sheet(wb, B_MON, "Monthly budget vs actual", "Actual = sum of Transactions for that category and month. Red = over the monthly budget.",
               [26, 12] + [10.5] * 12 + [12, 12, 12], tab="2E7D32")
    headers(ws, 4, ["Category", "Budget / month"] + MON + ["Year actual", "Year budget", "Left for year"])
    r = FIRST
    put(ws, f"A{r}", "INCOME", "total")
    r += 1
    inc_first = r
    for i in range(N_INC):
        put(ws, f"A{r}", f"=IF({q(B_SET)}!D{4 + i}=\"\",\"\",{q(B_SET)}!D{4 + i})", "calc", bold=True)
        put(ws, f"B{r}", f"=IF(A{r}=\"\",\"\",{q(B_SET)}!E{4 + i})", "calc", USD)
        for m, c in enumerate(MCOLS, start=1):
            put(ws, f"{c}{r}", f"=IF(A{r}=\"\",\"\",SUMIFS({TX('D')},{TX('B')},$A{r},{TX('F')},{m}))", "calc", USD)
        put(ws, f"O{r}", f"=IF(A{r}=\"\",\"\",SUM(C{r}:N{r}))", "calc", USD)
        put(ws, f"P{r}", f"=IF(OR(A{r}=\"\",B{r}=\"\"),\"\",B{r}*12)", "calc", USD)
        put(ws, f"Q{r}", f"=IF(OR(A{r}=\"\",B{r}=\"\"),\"\",O{r}-P{r})", "calc", USD)
        r += 1
    inc_last = r - 1
    put(ws, f"A{r}", "Total income", "total")
    for c in ["B"] + MCOLS + ["O", "P"]:
        put(ws, f"{c}{r}", f"=SUM({c}{inc_first}:{c}{inc_last})", "total", USD)
    inc_tot = r
    r += 2
    put(ws, f"A{r}", "EXPENSES", "total")
    r += 1
    exp_first = r
    for i in range(N_EXP):
        put(ws, f"A{r}", f"=IF({q(B_SET)}!G{4 + i}=\"\",\"\",{q(B_SET)}!G{4 + i})", "calc", bold=True)
        put(ws, f"B{r}", f"=IF(A{r}=\"\",\"\",{q(B_SET)}!H{4 + i})", "calc", USD)
        for m, c in enumerate(MCOLS, start=1):
            put(ws, f"{c}{r}", f"=IF(A{r}=\"\",\"\",SUMIFS({TX('D')},{TX('B')},$A{r},{TX('F')},{m}))", "calc", USD)
        put(ws, f"O{r}", f"=IF(A{r}=\"\",\"\",SUM(C{r}:N{r}))", "calc", USD)
        put(ws, f"P{r}", f"=IF(OR(A{r}=\"\",B{r}=\"\"),\"\",B{r}*12)", "calc", USD)
        put(ws, f"Q{r}", f"=IF(OR(A{r}=\"\",B{r}=\"\"),\"\",P{r}-O{r})", "calc", USD)
        r += 1
    exp_last = r - 1
    put(ws, f"A{r}", "Total expenses", "total")
    for c in ["B"] + MCOLS + ["O", "P"]:
        put(ws, f"{c}{r}", f"=SUM({c}{exp_first}:{c}{exp_last})", "total", USD)
    exp_tot = r
    r += 2
    put(ws, f"A{r}", "Net (income − expenses)", "total")
    for c in MCOLS + ["O"]:
        put(ws, f"{c}{r}", f"={c}{inc_tot}-{c}{exp_tot}", "total", USD)
    net = r
    r += 1
    put(ws, f"A{r}", "Running balance", "total")
    for k, c in enumerate(MCOLS):
        prev = "IF(start_bal=\"\",0,start_bal)" if k == 0 else f"{MCOLS[k - 1]}{r}"
        put(ws, f"{c}{r}", f"={prev}+{c}{net}", "total", USD)
    bal = r
    cf(ws, f"C{exp_first}:N{exp_last}", f"AND(ISNUMBER(C{exp_first}),ISNUMBER($B{exp_first}),$B{exp_first}>0,C{exp_first}>$B{exp_first})", C_BAD, bold=True)
    cf(ws, f"Q{exp_first}:Q{exp_last}", f"AND(ISNUMBER(Q{exp_first}),Q{exp_first}<0)", C_BAD, bold=True)
    cf(ws, f"C{net}:O{net}", f"C{net}<0", C_BAD, bold=True)
    define(wb, "m_inc", f"{q(B_MON)}!$C${inc_tot}:$N${inc_tot}")
    define(wb, "m_exp", f"{q(B_MON)}!$C${exp_tot}:$N${exp_tot}")
    ws.freeze_panes = "C5"

    # Bills
    ws = sheet(wb, B_BILL, "Bill tracker", "List every recurring bill once. Type Yes under a month when it's paid. Unpaid bills for months already past turn red.",
               [26, 9, 12, 11] + [6] * 12 + [10], tab="EF6C00")
    headers(ws, 4, ["Bill", "Due day", "Amount", "Autopay?"] + MON + ["Paid count"])
    blank_rows(ws, FIRST, N_BILL, ["input"] * 16 + ["calc"], {3: USD})
    lb = FIRST + N_BILL - 1
    for r in range(FIRST, lb + 1):
        ws[f"Q{r}"] = f"=IF(A{r}=\"\",\"\",COUNTIF(E{r}:P{r},\"Yes\"))"
    dv_list(ws, '"Yes,No"', f"D{FIRST}:D{lb}")
    dv_list(ws, '"Yes"', f"E{FIRST}:P{lb}")
    for k in range(12):
        c = get_column_letter(5 + k)
        cf(ws, f"{c}{FIRST}:{c}{lb}", f'AND($A{FIRST}<>"",{c}{FIRST}<>"Yes",DATE(yr,{k + 1},MIN(28,IF($B{FIRST}="",28,$B{FIRST})))<TODAY())', C_BAD)
        cf(ws, f"{c}{FIRST}:{c}{lb}", f'{c}{FIRST}="Yes"', C_OK)
    put(ws, f"A{lb + 2}", "Total monthly bills", "total")
    put(ws, f"C{lb + 2}", f"=SUM(C{FIRST}:C{lb})", "total", USD)
    if demo:
        bills = [("Rent", 1, 1650, "No"), ("Electric", 8, 140, "Yes"), ("Water", 8, 60, "Yes"), ("Phone + wifi", 9, 120, "Yes"),
                 ("Car + renters insurance", 10, 180, "Yes"), ("Auto loan", 5, 340, "No"), ("Streaming", 12, 46, "Yes"), ("Gym", 15, 35, "Yes")]
        for i, (a, b, c, d) in enumerate(bills):
            r = FIRST + i
            ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"], ws[f"D{r}"] = a, b, c, d
            for k in range(3):
                ws.cell(row=r, column=5 + k, value="Yes")

    # Debt payoff
    ws = sheet(wb, B_DEBT, "Debt payoff tracker", "Starting balance, interest rate and minimum payment. Log what you pay each month and watch the bars grow.",
               [24, 13, 9, 12] + [9.5] * 12 + [12, 12, 10, 14], tab="C62828")
    headers(ws, 4, ["Debt", "Balance Jan 1", "APR %", "Min. payment"] + MON + ["Paid in year", "Balance left*", "% paid", "Months left at min.*"])
    blank_rows(ws, FIRST, N_DEBT, ["input"] * 16 + ["calc"] * 4, {2: USD, 3: '0.0%', 4: USD} | {i: USD for i in range(5, 18)} | {18: USD, 19: PCT})
    ld = FIRST + N_DEBT - 1
    for r in range(FIRST, ld + 1):
        ws[f"Q{r}"] = f"=IF(A{r}=\"\",\"\",SUM(E{r}:P{r}))"
        ws[f"R{r}"] = f"=IF(OR(A{r}=\"\",B{r}=\"\"),\"\",MAX(0,B{r}-Q{r}))"
        ws[f"S{r}"] = f"=IF(OR(A{r}=\"\",B{r}=\"\",B{r}=0),\"\",MIN(1,Q{r}/B{r}))"
        ws[f"T{r}"] = (f"=IF(OR(A{r}=\"\",R{r}=\"\",D{r}=\"\",D{r}=0),\"\",IF(R{r}=0,0,"
                       f"IFERROR(ROUNDUP(NPER(IF(C{r}=\"\",0,C{r})/12,-D{r},R{r}),0),\"never\")))")
        ws[f"T{r}"].number_format = "0"
    ws.conditional_formatting.add(f"S{FIRST}:S{ld}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="2E7D32"))
    put(ws, f"A{ld + 2}", "Totals", "total")
    for c in ["B", "D"] + [get_column_letter(5 + k) for k in range(12)] + ["Q", "R"]:
        put(ws, f"{c}{ld + 2}", f"=SUM({c}{FIRST}:{c}{ld})", "total", USD)
    put(ws, f"A{ld + 4}", "*Simple estimate: balance minus payments (interest not added month by month). 'Months left' uses your APR and minimum payment; 'never' = the minimum doesn't cover the interest.", size=9, italic=True, color="6B7780")
    define(wb, "debt_start", f"{q(B_DEBT)}!$B${ld + 2}")
    define(wb, "debt_paid", f"{q(B_DEBT)}!$Q${ld + 2}")
    if demo:
        debts = [("Visa card", 4200, .229, 120, [420, 420, 380]), ("Store card", 900, .269, 35, [150, 150, 150]),
                 ("Car loan", 11800, .069, 340, [340, 340, 340]), ("Student loan", 16500, .048, 190, [190, 190, 190])]
        for i, (a, b, c, d, p) in enumerate(debts):
            r = FIRST + i
            ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"], ws[f"D{r}"] = a, b, c, d
            for k, v in enumerate(p):
                ws.cell(row=r, column=5 + k, value=v)

    # Savings goals
    ws = sheet(wb, B_SAV, "Savings goals & sinking funds", "One row per goal. Log what you put aside each month.",
               [26, 12, 13, 12] + [9] * 12 + [12, 12, 10], tab="00897B")
    headers(ws, 4, ["Goal / sinking fund", "Target", "Target date", "Saved before"] + MON + ["Saved total", "Still needed", "% done"])
    blank_rows(ws, FIRST, N_SAV, ["input"] * 16 + ["calc"] * 3, {2: USD, 3: SD, 4: USD} | {i: USD for i in range(5, 19)} | {19: PCT})
    ls_ = FIRST + N_SAV - 1
    for r in range(FIRST, ls_ + 1):
        ws[f"Q{r}"] = f"=IF(A{r}=\"\",\"\",IF(D{r}=\"\",0,D{r})+SUM(E{r}:P{r}))"
        ws[f"R{r}"] = f"=IF(OR(A{r}=\"\",B{r}=\"\"),\"\",MAX(0,B{r}-Q{r}))"
        ws[f"S{r}"] = f"=IF(OR(A{r}=\"\",B{r}=\"\",B{r}=0),\"\",MIN(1,Q{r}/B{r}))"
    ws.conditional_formatting.add(f"S{FIRST}:S{ls_}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="00897B"))
    put(ws, f"A{ls_ + 2}", "Totals", "total")
    for c in ["B", "D"] + [get_column_letter(5 + k) for k in range(12)] + ["Q", "R"]:
        put(ws, f"{c}{ls_ + 2}", f"=SUM({c}{FIRST}:{c}{ls_})", "total", USD)
    define(wb, "sav_total", f"{q(B_SAV)}!$Q${ls_ + 2}")
    if demo:
        goals = [("Emergency fund", 10000, D(2027, 12, 31), 3200, [300, 300, 300]), ("Christmas & holidays", 1200, D(2027, 11, 30), 0, [100, 100, 100]),
                 ("Car repairs", 800, None, 150, [50, 50, 50]), ("Summer vacation", 3000, D(2027, 7, 1), 400, [250, 250, 250])]
        for i, (a, b, c, d, p) in enumerate(goals):
            r = FIRST + i
            ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"], ws[f"D{r}"] = a, b, c, d
            for k, v in enumerate(p):
                ws.cell(row=r, column=5 + k, value=v)

    # Dashboard
    ws = sheet(wb, B_DASH, "2027 budget dashboard", "Everything updates by itself from your Transactions. Nothing to type here.",
               [30, 16, 30, 4, 4, 4, 4, 4], tab="6A1B9A")
    ws.freeze_panes = None
    kp = [("Income so far", "=SUM(m_inc)", USD), ("Expenses so far", "=SUM(m_exp)", USD),
          ("Net saved so far", "=SUM(m_inc)-SUM(m_exp)", USD),
          ("Savings rate", "=IF(SUM(m_inc)=0,\"\",(SUM(m_inc)-SUM(m_exp))/SUM(m_inc))", PCT),
          ("Balance now (start + net)", "=IF(start_bal=\"\",0,start_bal)+SUM(m_inc)-SUM(m_exp)", USD),
          ("Monthly expense budget", f"=SUM({q(B_SET)}!$H$4:$H${3 + N_EXP})", USD),
          ("Debt paid off this year", "=debt_paid", USD),
          ("Debt paid (% of Jan 1 balance)", "=IF(debt_start=0,\"\",debt_paid/debt_start)", PCT),
          ("Saved in goals & sinking funds", "=sav_total", USD),
          ("Transactions logged", f"=COUNT({TX('D')})", NUM)]
    for i, (lbl, fml, f) in enumerate(kp):
        kpi(ws, 4 + i, lbl, fml, f)
    cf(ws, "B6", "AND(ISNUMBER(B6),B6<0)", C_BAD, bold=True)
    put(ws, "A16", "Month", "head")
    put(ws, "B16", "Income", "head")
    put(ws, "C16", "Expenses", "head")
    for k in range(12):
        r = 17 + k
        put(ws, f"A{r}", MON[k], bold=True)
        put(ws, f"B{r}", f"={q(B_MON)}!{MCOLS[k]}{inc_tot}", "calc", USD)
        put(ws, f"C{r}", f"={q(B_MON)}!{MCOLS[k]}{exp_tot}", "calc", USD)
    bar_chart(ws, "E4", "Income vs expenses by month", Reference(ws, min_col=1, min_row=17, max_row=28),
              [Reference(ws, min_col=2, min_row=16, max_row=28), Reference(ws, min_col=3, min_row=16, max_row=28)],
              horizontal=False, width=20, height=9)
    bar_chart(ws, "E24", "Year-to-date spending by category", Reference(wb[B_MON], min_col=1, min_row=exp_first, max_row=exp_first + len(EXP) - 1),
              [Reference(wb[B_MON], min_col=15, min_row=exp_first, max_row=exp_first + len(EXP) - 1)], titles_from_data=False,
              width=20, height=12)
    page(wb, landscape=(B_MON, B_BILL, B_DEBT, B_SAV, B_TX))
    wb.move_sheet(B_DASH, offset=-(len(wb.sheetnames) - 1))
    instructions(wb, "2027 Budget Spreadsheet",
                 "Plan a monthly budget, log income and expenses, track bills, pay off debt and fill your savings goals. "
                 "Totals, red alerts and charts update by themselves.",
                 ["Settings: check the year, type your starting balance and a monthly budget for each category (rename categories freely).",
                  "Transactions: one row per paycheck or purchase. Pick a category; the month fills in by itself.",
                  "Monthly Budget: see budget vs actual for every month. Red = over budget.",
                  "Bills: list recurring bills once, type Yes under the month when paid. Late ones turn red.",
                  "Debt Payoff + Savings Goals: log monthly payments and savings; progress bars fill up.",
                  "Dashboard: your year at a glance: income, spending, savings rate, debt paid, 2 charts."],
                 ["Use it for 2028 too: change the year on Settings and clear the yellow cells."],
                 [("Dashboard", "Income, expenses, net, savings rate, balance, debt paid, 2 charts."),
                  ("Settings", "Year, starting balance, 8 income + 30 expense categories with monthly budgets."),
                  ("Transactions", "800 rows for income and spending, category drop-down, month auto."),
                  ("Monthly Budget", "Budget vs actual, every category, every month; running balance."),
                  ("Bills", "25 recurring bills × 12 months, late bills in red."),
                  ("Debt Payoff", "10 debts: payments by month, balance left, % paid, months to go."),
                  ("Savings Goals", "10 goals / sinking funds with progress bars.")])
    fix_notes(wb, "Example figures are made up. This is a budgeting tool, not financial advice.")
    wb.active = 0
    props(wb, "2027 Budget Spreadsheet", "Monthly budget spreadsheet")
    wb.properties.keywords = "budget 2027, monthly budget, spreadsheet, Excel, Google Sheets"
    return wb


# ============================================================================ self-employed tax tracker
T_SET, T_INC, T_EXP, T_MIL, T_MON, T_CAT, T_Q, T_DASH = ("Settings", "Income", "Expenses", "Mileage", "Monthly P&L",
                                                         "Deductions by Category", "Quarterly Set-Aside", "Dashboard")
TCATS = [("Advertising & marketing", 1), ("Bank, card & platform fees", 1), ("Car & truck (actual costs)", 1),
         ("Contract labor", 1), ("Education & training", 1), ("Equipment & tools", 1), ("Home office", 1), ("Insurance (business)", 1),
         ("Legal & professional fees", 1), ("Meals (business)", .5), ("Office supplies", 1), ("Phone & internet", 1),
         ("Postage & shipping", 1), ("Rent / coworking", 1), ("Repairs & maintenance", 1), ("Software & subscriptions", 1),
         ("Supplies & materials", 1), ("Taxes & licenses", 1), ("Travel", 1), ("Utilities", 1), ("Other", 1)]
N_TC, N_TI, N_TE, N_TM = 30, 400, 600, 300
SOURCES = ["Client work", "Product sales", "Etsy / marketplace", "Affiliate / ads", "Other income"]


def taxtracker(demo=False):
    wb = new_book()
    ws = sheet(wb, T_SET, "Settings", "Your business details, the % you set aside for taxes, the mileage rate, and your category lists.",
               [34, 18, 4, 32, 14, 4, 26], tab="C9A227")
    rows = [("Business name", "Maple & Ink Studio" if demo else None, None), ("Tax year", 2027, NUM),
            ("Set-aside % for taxes (your estimate)", .25 if demo else None, PCT),
            ("Mileage rate per mile (look up the official rate for 2027)", .70 if demo else None, '"$"0.000'),
            ("Home office: business-use % (optional)", .12 if demo else None, PCT)]
    for i, (lbl, v, f) in enumerate(rows):
        put(ws, f"A{4 + i}", lbl, bold=True)
        put(ws, f"B{4 + i}", v, "input", f)
    put(ws, "A10", "The example uses a 25% set-aside and $0.70/mile. These are placeholders: ask your accountant or check your tax authority for your real rate.",
        size=9, italic=True, color="6B7780")
    ws.merge_cells("A10:B12")
    define(wb, "tax_year", f"{q(T_SET)}!$B$5")
    define(wb, "set_pct", f"{q(T_SET)}!$B$6")
    define(wb, "mile_rate", f"{q(T_SET)}!$B$7")
    put(ws, "D3", "Expense category", "head")
    put(ws, "E3", "Deductible %", "head")
    for i in range(N_TC):
        put(ws, f"D{4 + i}", TCATS[i][0] if i < len(TCATS) else None, "input")
        put(ws, f"E{4 + i}", TCATS[i][1] if i < len(TCATS) else None, "input", PCT)
    put(ws, "G3", "Income source", "head")
    for i in range(10):
        put(ws, f"G{4 + i}", SOURCES[i] if i < len(SOURCES) else None, "input")
    put(ws, "D35", "Meals are set to 50% as a common rule; change any % to match the rules that apply to you.", size=9, italic=True, color="6B7780")
    define(wb, "tcat_list", f"{q(T_SET)}!$D$4:$D${3 + N_TC}")
    define(wb, "tded_list", f"{q(T_SET)}!$E$4:$E${3 + N_TC}")
    define(wb, "src_list", f"{q(T_SET)}!$G$4:$G$13")

    # Income
    ws = sheet(wb, T_INC, "Income log", "Every payment you receive. Fees = platform/processing fees taken out (they also count as an expense automatically).",
               [14, 22, 26, 30, 12, 12, 12, 9], tab="2E7D32")
    headers(ws, 4, ["Date", "Source", "Client / platform", "Description / invoice #", "Gross amount", "Fees", "Net received", "Month"])
    blank_rows(ws, FIRST, N_TI, ["input"] * 6 + ["calc"] * 2, {1: SD, 5: USD, 6: USD, 7: USD})
    li = FIRST + N_TI - 1
    for r in range(FIRST, li + 1):
        ws[f"G{r}"] = f"=IF(E{r}=\"\",\"\",E{r}-IF(F{r}=\"\",0,F{r}))"
        ws[f"H{r}"] = f"=IF(A{r}=\"\",\"\",MONTH(A{r}))"
    dv_list(ws, "=src_list", f"B{FIRST}:B{li}")
    dv_number(ws, f"E{FIRST}:F{li}")
    I_ = lambda c: col(T_INC, c, N_TI)  # noqa: E731
    # Expenses
    ws = sheet(wb, T_EXP, "Expense log", "Every business purchase. Business % = share used for the business (100% if only business). Deductible fills in by itself.",
               [14, 24, 28, 30, 12, 11, 13, 11, 9], tab="C62828")
    headers(ws, 4, ["Date", "Vendor", "Category", "What for", "Amount", "Business %", "Deductible", "Receipt?", "Month"])
    blank_rows(ws, FIRST, N_TE, ["input"] * 6 + ["calc", "input", "calc"], {1: SD, 5: USD, 6: PCT, 7: USD})
    le = FIRST + N_TE - 1
    for r in range(FIRST, le + 1):
        ws[f"G{r}"] = (f"=IF(OR(E{r}=\"\",C{r}=\"\"),\"\",E{r}*IF(F{r}=\"\",1,F{r})*IFERROR(INDEX(tded_list,MATCH(C{r},tcat_list,0)),1))")
        ws[f"I{r}"] = f"=IF(A{r}=\"\",\"\",MONTH(A{r}))"
    dv_list(ws, "=tcat_list", f"C{FIRST}:C{le}")
    dv_list(ws, '"Yes,No"', f"H{FIRST}:H{le}")
    dv_number(ws, f"E{FIRST}:E{le}")
    cf(ws, f"H{FIRST}:H{le}", f'AND(E{FIRST}<>"",H{FIRST}<>"Yes")', C_WARN)
    E_ = lambda c: col(T_EXP, c, N_TE)  # noqa: E731
    # Mileage
    ws = sheet(wb, T_MIL, "Mileage log", "Business trips only. Deduction = miles × the rate on Settings.",
               [14, 26, 26, 30, 10, 13, 9], tab="1565C0")
    headers(ws, 4, ["Date", "From", "To", "Business purpose", "Miles", "Deduction", "Month"])
    blank_rows(ws, FIRST, N_TM, ["input"] * 5 + ["calc"] * 2, {1: SD, 5: "#,##0.0", 6: USD})
    lm = FIRST + N_TM - 1
    for r in range(FIRST, lm + 1):
        ws[f"F{r}"] = f"=IF(OR(E{r}=\"\",mile_rate=\"\"),\"\",E{r}*mile_rate)"
        ws[f"G{r}"] = f"=IF(A{r}=\"\",\"\",MONTH(A{r}))"
    M_ = lambda c: col(T_MIL, c, N_TM)  # noqa: E731
    if demo:
        rnd = random.Random(11)
        inc, exp, mil = [], [], []
        for m in range(1, 4):
            for k in range(rnd.randint(3, 5)):
                src = rnd.choice(SOURCES[:3])
                g = rnd.choice([450, 600, 850, 1200, 320, 275])
                inc.append((D(2027, m, 3 + k * 6), src, rnd.choice(["Brightside Bakery", "Etsy", "Northwind Co.", "Lotus Yoga", "Shopify store"]),
                            f"Invoice #{100 + len(inc)}", g, round(g * .065, 2) if src != "Client work" else None))
            exp += [(D(2027, m, 2), "Adobe", "Software & subscriptions", "Creative Cloud", 59.99, 1, "Yes"),
                    (D(2027, m, 6), "Verizon", "Phone & internet", "Phone plan", 85, .6, "Yes"),
                    (D(2027, m, 9), "USPS", "Postage & shipping", "Shipping orders", rnd.randint(25, 70), 1, "Yes"),
                    (D(2027, m, 14), "Uline", "Supplies & materials", "Packaging", rnd.randint(40, 120), 1, rnd.choice(["Yes", "No"])),
                    (D(2027, m, 19), "Cafe Rio", "Meals (business)", "Client lunch", rnd.randint(30, 60), 1, "Yes"),
                    (D(2027, m, 23), "Meta Ads", "Advertising & marketing", "Ads", rnd.randint(50, 150), 1, "Yes")]
            if m == 1:
                exp.append((D(2027, 1, 12), "Best Buy", "Equipment & tools", "Printer", 289, 1, "Yes"))
            for k in range(3):
                mil.append((D(2027, m, 5 + k * 9), "Home office", rnd.choice(["Post office", "Client: Lotus Yoga", "Craft supply store"]),
                            rnd.choice(["Ship orders", "Client meeting", "Buy supplies"]), rnd.choice([6.4, 12.0, 18.5, 22.3])))
        exp = [r[:6] + (None,) + r[6:] for r in exp]  # column G = Deductible (formula)
        for sheetname, rows in [(T_INC, inc), (T_EXP, exp), (T_MIL, mil)]:
            w = wb[sheetname]
            for i, row in enumerate(sorted(rows, key=lambda x: x[0])):
                for j, v in enumerate(row):
                    if v is not None:
                        w.cell(row=FIRST + i, column=j + 1, value=v)

    # Monthly P&L
    ws = sheet(wb, T_MON, "Monthly profit & loss", "Income, deductible expenses (incl. platform fees and mileage) and profit for each month.",
               [12, 14, 14, 14, 14, 14, 14], tab="6A1B9A")
    headers(ws, 4, ["Month", "Gross income", "Platform fees", "Deductible expenses", "Mileage deduction", "Profit", "Set aside for tax"])
    for k in range(12):
        r = FIRST + k
        m = k + 1
        put(ws, f"A{r}", MON[k], bold=True)
        put(ws, f"B{r}", f"=SUMIFS({I_('E')},{I_('H')},{m})", "calc", USD)
        put(ws, f"C{r}", f"=SUMIFS({I_('F')},{I_('H')},{m})", "calc", USD)
        put(ws, f"D{r}", f"=SUMIFS({E_('G')},{E_('I')},{m})", "calc", USD)
        put(ws, f"E{r}", f"=SUMIFS({M_('F')},{M_('G')},{m})", "calc", USD)
        put(ws, f"F{r}", f"=B{r}-C{r}-D{r}-E{r}", "calc", USD)
        put(ws, f"G{r}", f"=IF(OR(set_pct=\"\",F{r}<=0),0,F{r}*set_pct)", "calc", USD)
    tr = FIRST + 12
    put(ws, f"A{tr}", "Year", "total")
    for c in "BCDEFG":
        put(ws, f"{c}{tr}", f"=SUM({c}{FIRST}:{c}{tr - 1})", "total", USD)
    cf(ws, f"F{FIRST}:F{tr}", f"F{FIRST}<0", C_BAD, bold=True)
    for nm, c in [("y_gross", "B"), ("y_fees", "C"), ("y_exp", "D"), ("y_mile", "E"), ("y_profit", "F"), ("y_set", "G")]:
        define(wb, nm, f"{q(T_MON)}!${c}${tr}")

    # Deductions by category
    ws = sheet(wb, T_CAT, "Deductions by category", "Year totals per category: hand this page to your accountant or use it to fill in your tax forms.",
               [32, 14, 14, 14, 16], tab="00897B")
    headers(ws, 4, ["Category", "Spent", "Deductible", "# of expenses", "Missing receipts"])
    for i in range(N_TC):
        r = FIRST + i
        put(ws, f"A{r}", f"=IF({q(T_SET)}!D{4 + i}=\"\",\"\",{q(T_SET)}!D{4 + i})", "calc", bold=True)
        put(ws, f"B{r}", f"=IF(A{r}=\"\",\"\",SUMIFS({E_('E')},{E_('C')},A{r}))", "calc", USD)
        put(ws, f"C{r}", f"=IF(A{r}=\"\",\"\",SUMIFS({E_('G')},{E_('C')},A{r}))", "calc", USD)
        put(ws, f"D{r}", f"=IF(A{r}=\"\",\"\",COUNTIFS({E_('C')},A{r}))", "calc", NUM)
        put(ws, f"E{r}", f"=IF(A{r}=\"\",\"\",COUNTIFS({E_('C')},A{r},{E_('H')},\"<>Yes\"))", "calc", NUM)
    t = FIRST + N_TC
    extra = [("Platform & processing fees (from Income)", "=y_fees"), ("Mileage deduction (from Mileage)", "=y_mile")]
    for j, (lbl, fml) in enumerate(extra):
        put(ws, f"A{t + j}", lbl, "calc", bold=True)
        put(ws, f"C{t + j}", fml, "calc", USD)
    put(ws, f"A{t + 2}", "Total deductions", "total")
    put(ws, f"B{t + 2}", f"=SUM(B{FIRST}:B{t - 1})", "total", USD)
    put(ws, f"C{t + 2}", f"=SUM(C{FIRST}:C{t + 1})", "total", USD)
    put(ws, f"D{t + 2}", f"=SUM(D{FIRST}:D{t - 1})", "total", NUM)
    put(ws, f"E{t + 2}", f"=SUM(E{FIRST}:E{t - 1})", "total", NUM)
    cf(ws, f"E{FIRST}:E{t - 1}", f"AND(ISNUMBER(E{FIRST}),E{FIRST}>0)", C_WARN, bold=True)
    define(wb, "miss_rc", f"{q(T_CAT)}!$E${t + 2}")
    define(wb, "y_ded", f"{q(T_CAT)}!$C${t + 2}")

    # Quarterly set-aside
    ws = sheet(wb, T_Q, "Quarterly set-aside & payments", "Profit per quarter × your set-aside %. Log what you actually paid. Due dates are editable: check your tax authority's calendar.",
               [12, 16, 14, 16, 16, 14, 16], tab="EF6C00")
    headers(ws, 4, ["Quarter", "Months", "Profit", "Set aside", "Due date (edit)", "Paid", "Difference"])
    qd = [D(2027, 4, 15), D(2027, 6, 15), D(2027, 9, 15), D(2028, 1, 18)]
    for k in range(4):
        r = FIRST + k
        a, b = FIRST + 3 * k, FIRST + 3 * k + 2
        put(ws, f"A{r}", f"Q{k + 1}", bold=True)
        put(ws, f"B{r}", f"{MON[3 * k]}–{MON[3 * k + 2]}", "calc")
        put(ws, f"C{r}", f"=SUM({q(T_MON)}!F{a}:F{b})", "calc", USD)
        put(ws, f"D{r}", f"=IF(OR(set_pct=\"\",C{r}<=0),0,C{r}*set_pct)", "calc", USD)
        put(ws, f"E{r}", qd[k], "input", SD)
        put(ws, f"F{r}", ([1500, None, None, None][k]) if demo else None, "input", USD)
        put(ws, f"G{r}", f"=IF(F{r}=\"\",\"\",F{r}-D{r})", "calc", USD)
    put(ws, f"A{FIRST + 4}", "Year", "total")
    for c in "CDF":
        put(ws, f"{c}{FIRST + 4}", f"=SUM({c}{FIRST}:{c}{FIRST + 3})", "total", USD)
    put(ws, f"A{FIRST + 6}", "Due dates shown are typical US estimated-tax dates for the 2027 tax year. Edit them for your country or if your tax authority changes them. This sheet is a savings guide, not a tax calculation.",
        size=9, italic=True, color="6B7780")
    ws.merge_cells(f"A{FIRST + 6}:G{FIRST + 8}")
    define(wb, "q_paid", f"{q(T_Q)}!$F${FIRST + 4}")

    # Dashboard
    ws = sheet(wb, T_DASH, "Business dashboard", "Updates by itself. Nothing to type here.", [34, 16, 30, 4, 4, 4, 4], tab="1F3A5F")
    ws.freeze_panes = None
    kp = [("Gross income", "=y_gross", USD), ("Total deductions", "=y_ded", USD), ("Profit (income − deductions)", "=y_profit", USD),
          ("Profit margin", "=IF(y_gross=0,\"\",y_profit/y_gross)", PCT), ("Set aside for taxes (your %)", "=y_set", USD),
          ("Estimated tax paid so far", "=q_paid", USD), ("Business miles", f"=SUM({M_('E')})", "#,##0.0"),
          ("Expenses missing a receipt", "=miss_rc", NUM), ("Income entries", f"=COUNT({I_('E')})", NUM), ("Expense entries", f"=COUNT({E_('E')})", NUM)]
    for i, (lbl, fml, f) in enumerate(kp):
        kpi(ws, 4 + i, lbl, fml, f)
    cf(ws, "B11", "AND(ISNUMBER(B11),B11>0)", C_WARN, bold=True)
    bar_chart(ws, "D4", "Income vs profit by month", Reference(wb[T_MON], min_col=1, min_row=FIRST, max_row=FIRST + 11),
              [Reference(wb[T_MON], min_col=2, min_row=4, max_row=FIRST + 11), Reference(wb[T_MON], min_col=6, min_row=4, max_row=FIRST + 11)],
              horizontal=False, width=20, height=9)
    bar_chart(ws, "D24", "Deductions by category", Reference(wb[T_CAT], min_col=1, min_row=FIRST, max_row=FIRST + len(TCATS) - 1),
              [Reference(wb[T_CAT], min_col=3, min_row=FIRST, max_row=FIRST + len(TCATS) - 1)], titles_from_data=False, width=20, height=12)
    page(wb, landscape=(T_INC, T_EXP, T_MIL))
    wb.move_sheet(T_DASH, offset=-(len(wb.sheetnames) - 1))
    instructions(wb, "Self-Employed Income & Expense Tracker 2027",
                 "Log income, expenses and business miles in one place. See profit by month, deductions by category, "
                 "missing receipts and how much to set aside for taxes each quarter.",
                 ["Settings: business name, your set-aside % for taxes and the mileage rate (look up the official 2027 rate).",
                  "Income: one row per payment. Add platform fees (Etsy, Stripe, card processors...) in the Fees column.",
                  "Expenses: one row per purchase. Pick a category, set the business-use % if it's also personal. Mark Receipt? = Yes.",
                  "Mileage: log business trips. The deduction is calculated for you.",
                  "Monthly P&L, Deductions by Category and Quarterly Set-Aside fill in by themselves.",
                  "At tax time: send the Deductions by Category page to your accountant (or use it for your forms)."],
                 ["Rename categories or change deductible % on Settings. Meals start at 50%.",
                  "For freelancers, creators, Etsy sellers, consultants and side hustles. US-friendly categories; works anywhere (rename to suit)."],
                 [("Dashboard", "Income, deductions, profit, margin, tax set-aside, miles, missing receipts, 2 charts."),
                  ("Settings", "Set-aside %, mileage rate, 30 expense categories with deductible %, 10 income sources."),
                  ("Income", "400 rows: gross, fees, net, month auto."),
                  ("Expenses", "600 rows: category drop-down, business %, deductible auto, receipt check."),
                  ("Mileage", "300 trips with deduction."),
                  ("Monthly P&L", "Income, fees, expenses, mileage, profit and set-aside per month."),
                  ("Deductions by Category", "Year totals per category + missing receipts."),
                  ("Quarterly Set-Aside", "Profit per quarter, what to put aside, what you paid.")])
    fix_notes(wb, "Not tax or legal advice. It organizes your records; tax rules differ by country and year, so check with a tax professional.")
    wb.active = 0
    props(wb, "Self-Employed Income & Expense Tracker 2027", "Small business bookkeeping spreadsheet")
    wb.properties.keywords = "self employed, tax deduction tracker, bookkeeping, small business, Excel, Google Sheets"
    return wb


def save(slug, builder, stem):
    out = REPO / "etsy" / "listings" / slug / "files"
    out.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(__file__).resolve().parent / "_cache"
    tmp.mkdir(exist_ok=True)
    for demo, name in [(False, f"{stem}.xlsx"), (True, f"{stem}-EXAMPLE.xlsx")]:
        builder(demo).save(tmp / name)
        clean_xlsx(tmp / name, out / name)
        (tmp / (pathlib.Path(name).stem + ".pdf")).unlink(missing_ok=True)  # force fresh renders
        print(out / name)


if __name__ == "__main__":
    save("12-budget-spreadsheet-2027", budget2027, "Budget-Spreadsheet-2027")
    save("13-self-employed-tax-tracker", taxtracker, "Self-Employed-Tax-Tracker-2027")
