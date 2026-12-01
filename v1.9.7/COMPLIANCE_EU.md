# Compliance EU - Havers v1.9.7
Stand: Forschung, nicht fertig, nicht bereit für Firmen, nicht vermarkten.
Dies ist allgemeine Information, keine Rechtsberatung. Vor Verträgen, Verkauf oder Einsatz bei Firmen einen Anwalt fragen.

## 1. Grundsatz: Sprache allein macht nichts gesetzeskonform
Es gibt in Europa kein Gesetz, das eine bestimmte KI Sprache vorschreibt.
Was gilt, unabhängig von Sprache:
- EU KI Verordnung, EU 2024/1689, EU AI Act
- Datenschutz Grundverordnung, DSGVO, GDPR
- Produkthaftung, Vertragsrecht, Wettbewerbsrecht, irreführende Werbung

Havers kann Compliance unterstützen, aber nicht garantieren.
Richtig ist: Havers hilft bei Rückverfolgbarkeit und Audit.
Falsch ist: Gesetzeskonform durch Wörterbuch. Das ist gestrichen und darf nicht behauptet werden.

## 2. Was Havers für EU Compliance leisten kann
- Rückverfolgbarkeit: Jede Entscheidung hat Beleg ID, Version, Hash, Log Zeile.
- Menschliche Aufsicht: Mensch liest Markdown Expansion im Log, kann prüfen, kann stoppen. ACT=ASK statt Raten.
- Transparenz: Klar, dass KI im Spiel ist, was KI entschieden hat, was FEHLT ist.
- Fehler sichtbar: Fehler werden nicht gelöscht, bleiben im Log mit FEHLER_NR.
- Dokumentation: Version, Hash, Wörterbuch Version, Registry, Messprotokoll, Rohlogs.
- Datenminimierung: Keine echten Personendaten in Wörterbuch oder Test Nachrichten.

## 3. Was Havers nicht leisten kann
- Keine Garantie für EU AI Act Konformität. Konformität hängt vom gesamten System ab, vom Einsatz, von Daten, von Risikoeinstufung, nicht nur von Sprache.
- Keine Garantie für DSGVO Konformität. Wenn Personendaten verarbeitet werden, braucht es Rechtsgrundlage, Betroffenenrechte, Auftragsverarbeitung, usw.
- Keine Garantie für Richtigkeit in Hochrisiko Bereichen wie Medizin, Recht, Finanzen, Sicherheit. In diesen Bereichen gelten strengere Regeln. Havers darf dort nicht raten, muss ACT=ASK setzen und Mensch entscheiden lassen.

## 4. EU AI Act, Einordnung für Havers
Havers selbst ist kein Hochrisiko System, solange es nur als Compiler Prototyp in Forschung läuft, ohne echten Einsatz.
Wenn Havers später in einem Produkt bei Firmen eingesetzt wird, muss das Produkt eingeordnet werden:
- Ist es ein KI System im Sinne der Verordnung, ist es General Purpose AI, ist es Hochrisiko, ist es verboten, ist es Transparenz pflichtig.
- Hochrisiko Beispiele: Medizin, Personalauswahl, Kredit, Sicherheit, kritische Infrastruktur. Dort gelten: Risikomanagement, Daten Governance, technische Dokumentation, Genauigkeit, Robustheit, menschliche Aufsicht, Protokollierung.
- Havers kann dabei helfen, weil es Logs, Versionen und ACT=ASK liefert. Havers ersetzt aber kein Risikomanagement und keine Dokumentation des gesamten Produkts.

## 5. DSGVO, Daten in Havers
- Keine echten Personendaten in Wörterbuch, Test Nachrichten oder Logs. Nur fiktive Beispiele: Rumpf, Bank, Karte, Schiff, mit fiktiven IDs.
- Keine echten Patientendaten, keine echten Kundendaten, keine echten Namen, Adressen, Gesundheitsdaten.
- Wenn später echte Daten kommen, dann nur mit Rechtsgrundlage, Zweckbindung, Datenminimierung, Löschfristen, Betroffenenrechten.
- Test Nachrichten in diesem Paket sind fiktiv. Niemals echte Daten einfügen.

## 6. Schutz von Privat und Familie, Trennung
Grundsatz, der bisher galt und weiter gilt:
- Jetzt: Forschung, offen, 0 Euro, kein Verkauf, kein Vertrag, keine Unterschrift, keine persönliche Haftung für ein Produkt.
- Später, wenn fertig und bereit für Firmen: Kein Verkauf als Privatperson, keine privaten Sicherheiten, keine Vermischung von Privat und Geschäft.
- Vor Verträgen: Eigene rechtliche Struktur, z.B. UG, nach Beratung durch Anwalt, mit getrennten Konten, getrennten Verträgen, Haftungsbegrenzung nach Gesetz. Kein privates Haus oder privates Vermögen als Sicherheit.
- Keine falschen Prozent Behauptungen in Werbung, sonst irreführende Werbung und Haftung. 62 Prozent Kurve bleibt gestrichen, weil FEHLT.
- Keine Versprechen wie gesetzeskonform, sicher, fehlerfrei. Nur sagen, was gemessen ist, mit Protokoll.

## 7. Checkliste Compliance bei jedem Test
- [ ] Keine echten Personendaten in Test Nachrichten, nur fiktive Beispiele
- [ ] Keine Behauptung gesetzeskonform, nur Rückverfolgbarkeit und Audit
- [ ] Keine Prozent Behauptung ohne Protokoll, Tokenizer, Rohlog
- [ ] Jede Entscheidung hat Beleg, Version, Hash, Log Zeile
- [ ] ACT=ASK bei Mehrdeutigkeit, niemals raten, besonders bei Medizin, Recht, Finanzen
- [ ] Fehler sichtbar, nicht gelöscht
- [ ] Mensch kann Log lesen und stoppen
- [ ] Kein Verkauf, kein Vertrag, keine Unterschrift in Forschungsphase
- [ ] Vor Firmen Einsatz: Anwalt fragen, EU AI Act Einordnung, DSGVO Prüfung

## 8. Was wir in v1.9.7 deshalb geändert haben
- Havers ist optionale Compiler Stage, keine Pflicht. Weniger Zwang, weniger Risiko.
- Markdown als primärer Output für Mensch. Mensch kann prüfen, ohne Havers zu lernen.
- ACT=ASK als Default. Kein Raten bei Unbekanntem.
- Wörterbuch eingefroren, versioniert, Hash. Nachvollziehbar, welche Version was entschieden hat.
- Typ 3 Klärung immer voll. Keine Kompression bei Mehrdeutigkeit.
- Messprotokoll mit Rohlogs. Nachweispflicht statt Behauptung.
