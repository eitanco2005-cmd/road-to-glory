# Eshet Chayil: text sources and checks

## Text
Proverbs 31:10 and 31:29 (Eshet Chayil, "A Woman of Valor").

## Source
- Hebrew: Westminster Leningrad Codex 4.18 as published by the Open Scriptures Hebrew Bible project (wlc/Prov.xml,
  verses Prov.31.10 and Prov.31.29). Cantillation marks (U+0591–U+05AF) and meteg (U+05BD) removed for display; vowel
  points, dagesh, shin/sin dots and maqaf (־) kept exactly as in the codex (note the pausal "חָיִל" in v. 29).
- English: JPS Tanakh 1917 (public domain): "A woman of valour who can find? For her price is far above rubies." /
  "Many daughters have done valiantly, But thou excellest them all."
- Verse 30 is intentionally not included because it contains the Divine Name (prints may be discarded).
- Reference line in Hebrew: משלי לא, י · כט (Proverbs 31, 10 · 29).

## Automated check
Every PDF is read back with pdftotext; each Hebrew word below (letters only, niqqud stripped) must appear:

אשת חיל מי ימצא משלי לא י כט ורחק מפנינים מכרה רבות בנות עשו חיל ואת עלית על כלנה

## Fonts
Frank Ruhl Libre (Hebrew + niqqud), David Libre (English), Playfair Display SC (caption): all SIL Open Font License 1.1, embedded as subsets. Licence texts: etsy/_build/cut/fonts/OFL-*.txt
