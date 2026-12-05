"""The four SVG bundles of R10. Each design: (file_stem, label, Item in inches, min_width_in for checks).
Hebrew spelling is checked against WORDS below by the build (letters only, RTL handled by ttf.text_polys)."""
from layout import (Item, apple, arrow_heart, circle, crown, cup, divider, hamantasch, hcat, heart, heart_outline, matzah,
                    menorah, star_of_david, text, vcat)


def D(stem, label, item, min_w, width=None):
    item = item.fit_width(width) if width else item.to_origin()
    return dict(stem=stem, label=label, item=item, min_w=min_w)


# ============================================================================ 20 Hebrew lettering
WORDS = [  # Hebrew, transliteration, English meaning — standard spelling, checked letter by letter
    ("שלום", "Shalom", "peace, hello"),
    ("אהבה", "Ahava", "love"),
    ("מזל טוב", "Mazel Tov", "congratulations"),
    ("חי", "Chai", "life"),
    ("לחיים", "L'Chaim", "to life (a toast)"),
    ("שבת שלום", "Shabbat Shalom", "peaceful Sabbath"),
    ("תודה", "Toda", "thank you"),
    ("ברוכים הבאים", "Bruchim HaBaim", "welcome"),
    ("בית", "Bayit", "home"),
    ("שמחה", "Simcha", "joy"),
    ("עם ישראל חי", "Am Yisrael Chai", "the people of Israel live"),
    ("שנה טובה", "Shana Tova", "happy new year"),
]


def hebrew_bundle():
    out = []
    for i, (he, tr, en) in enumerate(WORDS, 1):
        n = f"{i:02d}"
        slug = tr.replace("'", "").replace(" ", "-")
        out.append(D(f"{n}a-{slug}-Hebrew", f"{he} — Hebrew only", text(he, "suez", 2.0), 3.0, width=10))
        it = vcat([text(he, "suez", 2.0), divider(5.0, 0.07, 0.24), text(tr.upper(), "playfair", 0.9, tracking=60)], gap=0.22)
        out.append(D(f"{n}b-{slug}-Hebrew-English", f"{he} + {tr}", it, 3.5, width=10))
    return out


# ============================================================================ 21 Wedding signs
def wedding_bundle():
    V, P = "vibes", "playfair"
    out = [
        D("01-Welcome-to-our-Wedding", "Welcome to our Wedding",
          vcat([text("Welcome", V, 3.2), text("TO OUR WEDDING", P, 0.8, tracking=120)], gap=0.15), 10, width=16),
        D("02-Cards-and-Gifts", "Cards & Gifts",
          vcat([text("Cards", V, 3.0), text("&", V, 1.6), text("Gifts", V, 3.0)], gap=0.0), 6, width=12),
        D("03-Unplugged-Ceremony", "Unplugged Ceremony",
          vcat([text("WELCOME TO OUR", P, 0.6, tracking=100), text("Unplugged", V, 3.0), text("CEREMONY", P, 0.8, tracking=160),
                divider(6.0, 0.06, 0.2), text("We invite you to be fully present with us.", P, 0.45, 20),
                text("Please turn off all phones and cameras.", P, 0.45, 20)], gap=0.28), 12, width=16),
        D("04-Find-Your-Seat", "Find your Seat",
          vcat([text("Find your", V, 2.6), text("Seat", V, 3.4)], gap=-0.1), 8, width=14),
        D("05-Choose-a-Seat-Not-a-Side", "Choose a seat, not a side",
          vcat([text("Choose a Seat", V, 2.2), text("NOT A SIDE", P, 0.75, tracking=140), divider(5.5, 0.06, 0.2),
                text("WE'RE ALL FAMILY ONCE", P, 0.55, tracking=80), text("THE KNOT IS TIED", P, 0.55, tracking=80)], gap=0.25), 10, width=16),
        D("06-Please-Sign-Our-Guestbook", "Please sign our guestbook",
          vcat([text("PLEASE SIGN OUR", P, 0.7, tracking=120), text("Guestbook", V, 3.2)], gap=0.15), 8, width=14),
        D("07-Mr-and-Mrs", "Mr & Mrs", hcat([text("Mr", V, 3.0), text("&", V, 2.0), text("Mrs", V, 3.0)], gap=0.25), 6, width=12),
        D("08-Better-Together", "Better Together", vcat([text("Better", V, 3.0), text("Together", V, 3.0)], gap=-0.2), 6, width=12),
        D("09-Love-is-Sweet", "Love is sweet, take a treat",
          vcat([text("Love is Sweet", V, 2.6), text("TAKE A TREAT", P, 0.75, tracking=140)], gap=0.2), 8, width=14),
        D("10-In-Loving-Memory", "In loving memory",
          vcat([text("In Loving Memory", V, 2.4), divider(5.0, 0.06, 0.2), text("WE KNOW YOU WOULD BE HERE TODAY", P, 0.5, tracking=60),
                text("IF HEAVEN WASN'T SO FAR AWAY", P, 0.5, tracking=60)], gap=0.25), 10, width=14),
        D("11-Cheers", "Cheers", text("Cheers", V, 3.4), 5, width=10),
        D("12-Reserved", "Reserved", text("Reserved", V, 3.0), 5, width=10),
        D("13-Just-Married", "Just Married", vcat([text("Just", V, 3.0), text("Married", V, 3.0)], gap=-0.3), 6, width=12),
        D("14-Head-Table", "Head Table", vcat([text("HEAD", P, 1.0, tracking=200), text("Table", V, 3.0)], gap=0.1), 5, width=10),
    ]
    for n in range(1, 31):
        it = vcat([text("TABLE", P, 0.9, tracking=220), text(str(n), "playfair_r", 3.6)], gap=0.2)
        out.append(D(f"T{n:02d}-Table-Number-{n}", f"Table {n}", it, 3.5, width=5))
    return out


# ============================================================================ 22 Jewish holidays
def holiday_bundle():
    V, P, S, PA = "vibes", "playfair", "suez", "pacifico"
    out = [
        D("01-Shabbat-Shalom", "Shabbat Shalom",
          vcat([star_of_david(1.6, 0.13), text("Shabbat Shalom", PA, 2.0)], gap=0.3), 6, width=10),
        D("02-Shabbat-Shalom-Hebrew", "שבת שלום", vcat([star_of_david(1.6, 0.13), text("שבת שלום", S, 2.2)], gap=0.3), 4, width=10),
        D("03-Chag-Sameach", "Chag Sameach", vcat([text("Chag", PA, 2.2), text("Sameach", PA, 2.2)], gap=-0.15), 5, width=9),
        D("04-Chag-Sameach-Hebrew", "חג שמח", text("חג שמח", S, 2.4), 3, width=9),
        D("05-Happy-Passover", "Happy Passover",
          vcat([text("Happy", PA, 1.8), text("Passover", PA, 2.4), matzah(2.0)], gap=0.25), 6, width=9),
        D("06-Pesach-Sameach-Hebrew", "פסח שמח", text("פסח שמח", S, 2.4), 3, width=9),
        D("07-Happy-Purim", "Happy Purim", vcat([crown(2.0), text("Happy Purim", PA, 2.0)], gap=0.25), 6, width=10),
        D("08-Purim-Sameach-Hebrew", "פורים שמח", text("פורים שמח", S, 2.4), 3.5, width=10),
        D("09-Happy-Hanukkah", "Happy Hanukkah", vcat([menorah(3.2), text("Happy Hanukkah", PA, 2.0)], gap=0.25), 6, width=10),
        D("10-Chanukah-Sameach-Hebrew", "חנוכה שמח", text("חנוכה שמח", S, 2.4), 3.5, width=10),
        D("11-Shana-Tova", "Shana Tova", vcat([apple(1.7), text("Shana Tova", PA, 2.4)], gap=0.25), 5, width=10),
        D("12-Shana-Tova-Hebrew", "שנה טובה", text("שנה טובה", S, 2.4), 3.5, width=10),
        D("13-Let-My-People-Go", "Let My People Go", vcat([text("Let My People", PA, 1.9), text("Go", PA, 2.6)], gap=-0.1), 6, width=10),
        D("14-Elijahs-Cup", "Elijah's Cup + כוס אליהו",
          vcat([cup(1.5), text("Elijah's Cup", PA, 1.4), text("כוס אליהו", S, 1.2)], gap=0.18), 4, width=6),
        D("15-Afikoman", "Afikoman + אפיקומן", vcat([text("Afikoman", PA, 1.5), text("אפיקומן", S, 1.3)], gap=0.18), 4, width=6),
        D("16-Matzah", "Matzah + מצה", vcat([matzah(1.6), text("MATZAH", P, 0.9, tracking=120), text("מצה", S, 1.3)], gap=0.18), 3.5, width=5),
        D("17-Hamantaschen", "Hamantaschen", vcat([hamantasch(1.6), text("Hamantaschen", PA, 1.4)], gap=0.2), 5, width=8),
        D("18-Star-of-David", "Star of David", star_of_david(6, 0.45), 1.5, width=6),
    ]
    seder = [("Zeroa", "זרוע"), ("Beitzah", "ביצה"), ("Maror", "מרור"), ("Charoset", "חרוסת"), ("Karpas", "כרפס"), ("Chazeret", "חזרת")]
    for i, (en, he) in enumerate(seder, 19):
        it = vcat([text(he, S, 1.5), text(en.upper(), P, 0.7, tracking=140)], gap=0.18)
        out.append(D(f"{i}-Seder-Label-{en}", f"Seder plate label: {en} {he}", it, 2.0, width=4))
    return out


# ============================================================================ 23 Valentine kids
def valentine_bundle():
    FR, PA = "fredoka", "pacifico"
    hs = lambda w: heart(w)  # noqa: E731
    out = [
        D("01-Little-Love-Bug", "Little Love Bug", vcat([text("Little", PA, 1.6), text("LOVE BUG", FR, 1.9), hs(1.2)], gap=0.3), 5, width=10),
        D("02-Mamas-Valentine", "Mama's Valentine", vcat([text("Mama's", PA, 2.0), text("VALENTINE", FR, 1.5)], gap=0.3), 5, width=10),
        D("03-Daddys-Valentine", "Daddy's Valentine", vcat([text("Daddy's", PA, 2.0), text("VALENTINE", FR, 1.5)], gap=0.3), 5, width=10),
        D("04-Little-Heartbreaker", "Little Heartbreaker",
          vcat([heart_outline(1.6, 0.18), text("Little", PA, 1.7), text("HEARTBREAKER", FR, 1.2)], gap=0.3), 5, width=10),
        D("05-XOXO", "XOXO", text("XOXO", FR, 3.0), 3, width=8),
        D("06-Be-Mine", "Be Mine", hcat([text("Be Mine", PA, 2.4), hs(1.1)], gap=0.25), 4, width=9),
        D("07-Happy-Valentines-Day", "Happy Valentine's Day",
          vcat([text("Happy", PA, 1.8), text("VALENTINE'S", FR, 1.7), text("DAY", FR, 1.7)], gap=0.3), 6, width=10),
        D("08-Sweeter-Than-Candy", "Sweeter than Candy", vcat([text("Sweeter", PA, 2.0), text("THAN CANDY", FR, 1.4)], gap=0.3), 5, width=10),
        D("09-Lots-of-Love", "Lots of Love", vcat([text("Lots of", PA, 2.0), hcat([hs(0.9), text("LOVE", FR, 1.9), hs(0.9)], gap=0.2)], gap=0.3), 5, width=9),
        D("10-Classroom-Cutie", "Classroom Cutie", vcat([text("CLASSROOM", FR, 1.4), text("Cutie", PA, 2.4)], gap=0.3), 5, width=10),
        D("11-Love-You-More", "Love You More", vcat([text("Love you", PA, 2.0), text("MORE", FR, 2.2)], gap=0.3), 5, width=9),
        D("12-One-Loved-Kid", "One Loved Kid", vcat([text("ONE", FR, 1.4), text("Loved", PA, 2.4), text("KID", FR, 1.4)], gap=0.3), 5, width=8),
        D("13-Cupids-Helper", "Cupid's Helper", vcat([arrow_heart(4.2), text("Cupid's Helper", PA, 1.9)], gap=0.3), 6, width=10),
        D("14-Two-Hearts", "Two hearts", hcat([hs(1.6), hs(1.6)], gap=0.5), 3, width=6),
        D("15-Heart-Solid", "Solid heart", hs(4), 1, width=5),
        D("16-Heart-Outline", "Heart outline", heart_outline(4, 0.4), 1.5, width=5),
        D("17-Arrow-Heart", "Heart with arrow", arrow_heart(5), 2.5, width=6),
        D("18-Heart-Trio", "Three hearts", hcat([hs(1.0), hs(1.4), hs(1.0)], gap=0.2, valign="bottom"), 3, width=6),
    ]
    return out


BUNDLES = {
    "20": ("Hebrew-Lettering-SVG-Bundle", hebrew_bundle),
    "21": ("Wedding-Signs-SVG-Bundle", wedding_bundle),
    "22": ("Jewish-Holidays-SVG-Bundle", holiday_bundle),
    "23": ("Kids-Valentine-SVG-Bundle", valentine_bundle),
}
_ = (Item, circle)
