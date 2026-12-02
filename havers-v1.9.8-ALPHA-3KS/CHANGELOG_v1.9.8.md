# Changelog Havers v1.9.8 ALPHA

## v1.9.8 ALPHA – 3-KS Paket + OpenVINO Andockung

Neu gegenüber v1.9.7 ALPHA:
- 3-KS Architektur festgeschrieben: KS1 Mensch zu KE, KS2 KE zu KE, KS3 KE zu Mensch.
- Analyzer als optionaler Zuschauer spezifiziert, Standard AUS, nicht im Hot Path.
- Ziffern-Tool als optional spezifiziert, Standard AUS, nur zwischen KS / Sub-Agenten.
- OpenVINO Entscheidung eingebaut: ANDOCKEN, nicht neu erfinden. Vollbericht in openvino/.
- SammelFix-Entwurf aus 4 vollen Fremdtests (ca. 37 eindeutige Fehler) + Perplexity nicht ausführbar, weil nur Dateiname / erster Teil gesehen.
- Messplan mit Netto-Formel und Goldstandard-Vorgabe.
- Rechtshinweis: Havers allein macht nichts gesetzeskonform.
- Nächste Sprachen Skelett: Portugiesisch Brasilien + Arabisch Ägypten.
- Geschäftsmodell-Hinweis: Forschung, kein Verkauf jetzt.

Nicht geändert:
- v1.8 FEST bleibt unangetastet.
- KE-Grundregeln: DOM Pflicht, AMBIG nicht raten, UNSICHER Freigabe fehlt, KANDIDAT zu BESTÄTIGT.
- Fehler bleiben sichtbar, werden nicht gelöscht.

Bekannt offen:
- SammelFix ist ENTWURF, braucht Retest mit eigenem Sub-Agenten + kritische Phase 6.
- Messlauf FEHLT, Goldstandard FEHLT, Tokenizer FEHLT.
- Perplexity Test war nicht ausführbar.
- v2.0 mit 100 Einträgen ist nicht in diesem Paket, nicht testen.

## Ältere Versionen – Kurz

- v1.8 FEST: Split Wörterbuch / Lernfile, Lernmodus, Replay-Test.
- v1.9 ENTWURF: Retest-Basis.
- v1.9.1 Rule-3-Fix.
- v1.9.5 SammelFix aus 6 Fremdtests.
- v1.9.6 Korrigiert nach eigenem Retest.
- v1.9.7 ALPHA: 110-Nachrichten Testpaket, A2A-Test, ALPHA-Kennzeichnung.
