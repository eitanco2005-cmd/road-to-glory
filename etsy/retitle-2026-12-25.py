import json, sys
sys.path.insert(0, "/home/user/road-to-glory/tools/etsy")
from etsy_api import api
NEW = {
4632978372: ("2027 Budget Spreadsheet for Google Sheets and Excel, Monthly Budget Planner with Bill Tracker, Debt Payoff and Savings Goals",
  ["budget spreadsheet","2027 budget planner","monthly budget","google sheets budget","excel budget","bill tracker","debt payoff tracker","savings tracker","budget template","paycheck budget","personal finance","sinking funds","new year budget"]),
4632979092: ("Self Employed Tax Tracker 2027 Spreadsheet, Small Business Income and Expense Tracker with Mileage Log for Google Sheets and Excel",
  ["tax tracker 2027","self employed tax","income expense","expense tracker","small business","bookkeeping sheet","mileage log","tax deductions","freelancer taxes","etsy seller tracker","google sheets tax","1099 tracker","business budget"]),
4632974051: ("Printable Valentine Cards for Kids, 24 Classroom Valentines plus Coloring Cards, School Valentine Exchange, Instant Download",
  ["kids valentines","classroom valentines","valentine cards kids","printable valentine","coloring valentines","school valentines","valentine exchange","valentines day card","kids valentine card","class valentines","valentine printable","preschool valentine","boys valentines"]),
4632973403: ("Bridal Shower Games Bundle, 11 Printable Games with Bridal Bingo, How Well Do You Know the Bride and He Said She Said",
  ["bridal shower games","bridal bingo","bridal shower bingo","he said she said","bride trivia","shower game bundle","printable games","wedding shower game","bachelorette games","bridal party games","know the bride","bridal shower ideas","minimalist shower"]),
4632973021: ("Jewish Calendar 2027 Printable with Jewish Holidays, Hebrew Calendar 5787 5788, Monthly and Year at a Glance PDF",
  ["jewish calendar 2027","hebrew calendar","jewish holidays","2027 calendar","5787 calendar","5788 calendar","printable calendar","judaica calendar","jewish gift","shabbat calendar","year at a glance","monthly calendar","jewish planner"]),
4632972867: ("Wedding Budget Spreadsheet for Google Sheets and Excel, Wedding Budget Tracker with Vendor Quotes and Payment Schedule",
  ["wedding budget","wedding spreadsheet","budget tracker","wedding planner","google sheets","wedding template","vendor tracker","payment schedule","engagement gift","bride to be","wedding checklist","wedding organizer","wedding expenses"]),
4632974173: ("Wedding Seating Chart Template, Seating Plan Spreadsheet for Google Sheets plus Printable Table Numbers 1 to 30",
  ["seating chart","wedding seating","seating plan","table plan","seating template","table numbers","find your seat","guest seating","reception seating","wedding signs","seating spreadsheet","wedding planner","printable wedding"]),
4632979468: ("Jewish Wedding Planner Spreadsheet with Budget, Guest List RSVP, Chuppah Honors and Checklist, Google Sheets and Excel",
  ["jewish wedding","wedding planner","chuppah","ketubah","jewish bride","wedding budget","guest list rsvp","wedding checklist","judaica gift","engagement gift","kallah gift","wedding spreadsheet","jewish planner"]),
4632979682: ("Wedding Planner Bundle with Jewish Wedding Planner, Wedding Budget Spreadsheet and Seating Chart Template",
  ["wedding planner","wedding bundle","jewish wedding","wedding budget","seating chart","wedding spreadsheet","google sheets","engagement gift","bride to be","wedding checklist","wedding template","judaica gift","wedding organizer"]),
4633000921: ("Shalom Aleichem Print with Nikud, Hebrew Shabbat Wall Art Printable, Jewish Home Decor in 5 Sizes",
  ["shalom aleichem","hebrew wall art","shabbat decor","jewish wall art","judaica print","hebrew print","jewish home decor","shabbat gift","dining room art","hebrew printable","jewish gift","housewarming gift","nikud print"]),
4633007378: ("Birkat HaBayit Home Blessing Print in Hebrew, Jewish Housewarming Gift Printable Wall Art in 5 Sizes",
  ["birkat habayit","home blessing","hebrew blessing","jewish housewarming","judaica wall art","hebrew wall art","jewish gift","entryway sign","new home gift","hebrew printable","jewish home decor","blessing print","judaica print"]),
4633001275: ("Eshet Chayil Print, Woman of Valor Proverbs 31 Hebrew Wall Art with Nikud, Jewish Gift for Mom or Bride",
  ["eshet chayil","woman of valor","proverbs 31","hebrew wall art","jewish gift mom","judaica print","jewish bride gift","hebrew print","mothers day gift","jewish wall art","kallah gift","hebrew printable","jewish home decor"]),
4633009970: ("Hebrew SVG Bundle with Shalom, Mazel Tov, Chai and Shabbat Shalom Cut Files for Cricut and Silhouette",
  ["hebrew svg","jewish svg","shalom svg","mazel tov svg","chai svg","shabbat svg","judaica svg","cricut svg","silhouette files","hebrew letters","jewish cut files","bar mitzvah svg","hebrew lettering"]),
4633003979: ("Wedding Sign SVG Bundle with Welcome Sign, Cards and Gifts, Unplugged Ceremony and Table Numbers, Cricut Cut Files",
  ["wedding svg","wedding sign svg","welcome sign svg","cards and gifts","unplugged ceremony","table numbers svg","cricut wedding","wedding cut files","silhouette svg","diy wedding signs","wedding decor","reception signs","svg bundle"]),
4633004187: ("Kids Valentine SVG Bundle, Valentines Day Shirt Cut Files for Cricut with Love Bug and Heart Designs",
  ["kids valentine svg","valentine svg","valentines shirt","love bug svg","heart svg","cricut valentine","valentine cut file","kids shirt svg","svg bundle","silhouette svg","school valentine","valentines day","toddler valentine"]),
}
before = {x["id"]: x for x in json.load(open("/tmp/claude-0/s/991294786517/scratchpad/listings_before.json"))}
for lid, (t, tags) in NEW.items():
    if before[lid]["views"] > 0: continue
    assert len(t) <= 140 and len(tags) == 13 and all(len(g) <= 20 for g in tags), lid
    caps = sum(1 for w in t.split() if len(w) > 1 and w[0].isupper() and w[1].isupper())
    assert caps <= 3, (lid, caps)
    api("PATCH", f"/application/shops/48775334/listings/{lid}", form={"title": t, "tags": ",".join(tags)})
    print("updated", lid, t[:60])
