# Shalom Aleichem: text sources and checks

## Text
Shalom Aleichem (Friday-night hymn, 17th-century kabbalistic origin; public domain). Four stanzas, Ashkenazi wording
("בָּרְכוּנִי לְשָׁלוֹם"; Sefard siddurim have "בָּרְכוּנוּ").

## Source
- Hebrew with niqqud: *The Koren Shalem Siddur; Ashkenaz*, Hebrew Edition, Koren Publishers Jerusalem 2017, as published
  in the Sefaria public data export (Liturgy/Siddur, lines "שלום עליכם"). Cross-checked word for word against the
  *Siddur Sefard, Torat Emet* text in the same export (identical except the Sefard "בָּרְכוּנוּ" and a missing dagesh
  in "מִמֶלֶךְ" there; we follow Koren "מִמֶּלֶךְ").
- Only change for display: the meteg (U+05BD) Koren prints in "מִמֶּֽלֶךְ" and "בָּרְכֽוּנִי" is removed (it is a
  reading aid, not part of the vowel pointing). Commas follow Koren.
- English line on the Cream design is our own translation.

## Automated check
Every PDF is read back with pdftotext; each Hebrew word below (letters only, niqqud stripped) must appear:

שלום עליכם שלום עליכם מלאכי השרת מלאכי עליון ממלך מלכי המלכים הקדוש ברוך הוא בואכם לשלום מלאכי השלום מלאכי עליון ממלך מלכי המלכים הקדוש ברוך הוא ברכוני לשלום מלאכי השלום מלאכי עליון ממלך מלכי המלכים הקדוש ברוך הוא צאתכם לשלום מלאכי השלום מלאכי עליון ממלך מלכי המלכים הקדוש ברוך הוא

## Fonts
Frank Ruhl Libre (Hebrew + niqqud), David Libre (English), Playfair Display SC (caption): all SIL Open Font License 1.1, embedded as subsets. Licence texts: etsy/_build/cut/fonts/OFL-*.txt
