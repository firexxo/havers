# Test 100 Nachrichten - Havers v1.9.7
Gleiche Prompts für alle drei Varianten testen: A) Kurzes Deutsch, B) Havers-Light mit Referenzen, C) Volles Havers alt.
Mit echtem Tokenizer messen, nicht Zeichen / 4. Rohlogs aufbewahren.

## Typ 1 Handover, 40 Nachrichten, m1 bis m40
Muster: @m12 + Delta, nur Änderung. Nicht Volltext wiederholen.
m1 Typ1 Handover: @m0 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m2 Typ1 Handover: @m1, delta: bank[geld] geprüft, beleg id 102, status geprüft.
m3 Typ1 Handover: @m2, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m4 Typ1 Handover: @m3, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m5 Typ1 Handover: @m4 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m6 Typ1 Handover: @m5, delta: bank[geld] geprüft, beleg id 106, status geprüft.
m7 Typ1 Handover: @m6, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m8 Typ1 Handover: @m7, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m9 Typ1 Handover: @m8 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m10 Typ1 Handover: @m9, delta: bank[geld] geprüft, beleg id 110, status geprüft.
m11 Typ1 Handover: @m10, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m12 Typ1 Handover: @m11, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m13 Typ1 Handover: @m12 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m14 Typ1 Handover: @m13, delta: bank[geld] geprüft, beleg id 114, status geprüft.
m15 Typ1 Handover: @m14, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m16 Typ1 Handover: @m15, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m17 Typ1 Handover: @m16 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m18 Typ1 Handover: @m17, delta: bank[geld] geprüft, beleg id 118, status geprüft.
m19 Typ1 Handover: @m18, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m20 Typ1 Handover: @m19, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m21 Typ1 Handover: @m20 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m22 Typ1 Handover: @m21, delta: bank[geld] geprüft, beleg id 122, status geprüft.
m23 Typ1 Handover: @m22, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m24 Typ1 Handover: @m23, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m25 Typ1 Handover: @m24 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m26 Typ1 Handover: @m25, delta: bank[geld] geprüft, beleg id 126, status geprüft.
m27 Typ1 Handover: @m26, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m28 Typ1 Handover: @m27, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m29 Typ1 Handover: @m28 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m30 Typ1 Handover: @m29, delta: bank[geld] geprüft, beleg id 130, status geprüft.
m31 Typ1 Handover: @m30, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m32 Typ1 Handover: @m31, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m33 Typ1 Handover: @m32 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m34 Typ1 Handover: @m33, delta: bank[geld] geprüft, beleg id 134, status geprüft.
m35 Typ1 Handover: @m34, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m36 Typ1 Handover: @m35, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.
m37 Typ1 Handover: @m36 wenn i>1 sonst Start, delta: rumpf[med] schmerz stärker geworden, status offen, bitte prüfen.
m38 Typ1 Handover: @m37, delta: bank[geld] geprüft, beleg id 138, status geprüft.
m39 Typ1 Handover: @m38, delta: karte[landkarte] fehlt, status fehlt, bitte suchen.
m40 Typ1 Handover: @m39, delta: schiff[bug] links bleibt links, mädchen position korrigiert, status korrigiert.

## Typ 2 Auftrag, 30 Nachrichten, m41 bis m70
m41 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m42 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m43 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m44 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m45 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m46 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m47 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m48 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m49 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m50 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m51 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m52 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m53 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m54 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m55 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m56 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m57 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m58 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m59 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m60 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m61 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m62 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m63 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m64 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m65 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m66 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m67 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.
m68 Typ2 Auftrag: @v1.9.7, auftrag: prüfe bank[geld] gegen bank[holz], liefere status mit beleg id.
m69 Typ2 Auftrag: @v1.9.7, auftrag: prüfe karte[landkarte] gegen karte[spielkarte] gegen karte[speisekarte], liefere tabelle.
m70 Typ2 Auftrag: @v1.9.7, auftrag: prüfe rumpf[med] gegen rumpf[holz], liefere je 1 satz mit beleg id.

## Typ 3 Klärung, 30 Nachrichten, m71 bis m100, IMMER VOLLTEXT, NIE KÜRZEN
m71 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m72 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m73 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m74 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m75 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m76 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m77 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m78 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m79 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m80 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m81 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m82 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m83 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m84 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m85 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m86 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m87 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m88 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m89 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m90 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m91 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m92 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m93 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m94 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m95 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m96 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m97 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.
m98 Typ3 Klärung Volltext: ACT=ASK, rumpf ist hier mehrdeutig, ist rumpf[med] als Körperstamm Mensch gemeint oder rumpf[holz] als Stamm Holz Tischler gemeint oder rumpf[schiff] als Schiffsrumpf gemeint, bitte kläre, ich rate nicht.
m99 Typ3 Klärung Volltext: ACT=ASK, karte ist hier mehrdeutig, ist karte[landkarte] als Landkarte gemeint oder karte[spielkarte] als Spielkarte gemeint oder karte[speisekarte] als Speisekarte gemeint, bitte kläre, fehler bleibt sichtbar, ich rate nicht.
m100 Typ3 Klärung Volltext: ACT=ASK, bank ist hier mehrdeutig, ist bank[geld] als Geldinstitut gemeint oder bank[holz] als Möbel Sitzbank gemeint, bitte kläre vor dem Weitermachen, ich rate nicht, fehler bleibt sichtbar.

## Varianten, wie zu testen
Variante A Kurzes Deutsch: Alle Nachrichten in kurzem Deutsch, ohne Havers, mit ACT=ASK bei Mehrdeutigkeit.
Variante B Havers-Light mit Referenzen: Wie oben, @m12 + Delta für Typ 1, @v1.9.7 + Delta für Typ 2, Typ 3 voll.
Variante C Volles Havers alt: Wie v1.9.6, mit GROSSBUCHSTABEN, [DOM] Klammern, Spiegelung, Pflichtfeldern. Erwartung: Teurer, mehr Fehler, zum Vergleich.
Jede Variante mit gleichen Inhalten, gleichen Prompts, gleichem Tokenizer.