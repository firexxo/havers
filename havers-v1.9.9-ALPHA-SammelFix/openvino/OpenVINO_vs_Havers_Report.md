# OpenVINO und Havers: Was bereits existiert, was Havers nicht neu erfinden darf

## Executive Summary

OpenVINO ist ein ausgereiftes, unter Apache License 2.0 verfügbares Toolkit von Intel zur Optimierung und zum Deployment von KI-Inferenz auf Intel-Hardware. Havers ist kein zweites OpenVINO. Havers ist ein deterministisches Wörterbuch als Übersetzer zwischen Menschensprache und einer kontrollierten KE-Sprache, mit KE-zu-KE-Kommunikation zwischen KI-Systemen und einem optionalen Analyzer als Zuschauer. Die Prüfung ergibt eine eindeutige Empfehlung aus allen 13 beteiligten KI-Perspektiven: Andocken, nicht neu erfinden. OpenVINO wird als austauschbarer, optionaler Analyzer-Adapter hinter Havers verwendet. Der Havers-Kern, das Wörterbuch, die DOM-Regel, die AMBIG-Regel und die Freigabe-Regel, werden neu gebaut, weil OpenVINO Bedeutung weder abbildet noch deterministisch garantiert. Belegte Ersparnis von Havers beträgt 0 Prozent. Das Ziel von 30 Prozent Netto-Ersparnis bleibt eine Hypothese, bis ein Messlauf mit festem Goldstandard vorliegt.

## 1. OpenVINO: Bestand und Architektur

> OpenVINO ist ein Open-Source-Toolkit zur Optimierung und zum Deployment von KI-Inferenz. Die offizielle Beschreibung lautet: OpenVINO ist ein Open-Source-Toolkit zur Optimierung und zum Deployment von KI-Inferenz.

### 1.1 Repositorien und Distributionen

Das Haupt-Repositorium liegt unter openvinotoolkit/openvino auf GitHub. Es enthält Runtime und Kern-Tools. Daneben existieren openvino.genai für generative KI, model_server für OpenVINO Model Server, nncf für Kompression, openvino_tokenizers für Tokenisierung sowie open_model_zoo für vortrainierte Modelle. Die Open-Source-Distribution steht unter Apache License 2.0. Die Intel-Distribution unterliegt einer separaten EULA. Diese Unterscheidung ist für Havers rechtlich wesentlich: Nur der Open-Source-Zweig darf ohne EULA-Bindung als Referenz verwendet werden. Eine Markenlizenz für den Namen OpenVINO folgt aus Apache 2.0 nicht. [[10]](https://en.wikipedia.org/wiki/OpenVINO) [[13]](https://github.com/openvinotoolkit/openvino)

### 1.2 Runtime und Plugin-Architektur

OpenVINO Runtime ist eine Menge von C++-Bibliotheken mit C- und Python-Bindungen, die eine gemeinsame API für das Deployment von Inferenz auf der Plattform der Wahl bereitstellt. Die Runtime verwendet eine Plugin-Architektur. Jedes Plugin implementiert Inferenz für ein bestimmtes Intel-Gerät: CPU, GPU, NPU und weitere. Die typische Pipeline lautet: Core-Objekt erzeugen, Modell lesen, Modell auf Gerät laden, Inferenz-Anfrage erzeugen, Eingabe-Tensoren füllen, Inferenz starten, Ergebnisse verarbeiten. [[3]](https://docs.openvino.ai/2024/openvino-workflow/running-inference.html)

### 1.3 IR-Format

OpenVINO IR ist das proprietäre Modellformat von OpenVINO. Es besteht aus zwei Dateien: einer XML-Datei, die die Modelltopologie beschreibt, und einer BIN-Datei, die Gewichte und binäre Daten enthält. Die XML-Datei beschreibt eine Modelltopologie mit Layer-Tags für Operationsknoten und Edge-Tags für Datenfluss-Verbindungen. Große Konstanten wie Faltung-Gewichte stehen nicht in der XML-Datei, sondern werden aus der BIN-Datei referenziert. [[4]](https://docs.openvino.ai/2026/documentation/openvino-ir-format.html)

Diese Feststellung ist für Havers entscheidend. IR ist ein Graph neuronaler Operationen. IR ist kein Bedeutungsformat. Ein Havers-Eintrag wie DOM:SCHIFF | ACT:FIX | OBJ:RUMPF ist kein neuronaler Graph. Er ist eine deterministische, menschlich lesbare Bedeutungsaussage. Wer Havers in IR abbilden wollte, würde Bedeutung in Gewichte übersetzen und damit die Prüfbarkeit verlieren.

### 1.4 GenAI, Tokenizer und Kompression

OpenVINO GenAI stellt LLMPipeline, Tokenizer und Detokenizer bereit. Der Tokenizer ist eine Abstraktion über die OpenVINO-Tokenizers-Bibliothek. Er kann aus einem Pfad, aus einer In-Memory-IR-Repräsentation oder aus einem LLMPipeline-Objekt initialisiert werden. Die Methoden encode und decode unterstützen Argumente wie add_special_tokens, skip_special_tokens, pad_to_max_length und max_length. [[7]](https://github.com/openvinotoolkit/openvino.genai/blob/HEAD/site/docs/guides/tokenization.mdx)

OpenVINO Tokenizers fügen Textverarbeitungsoperationen zu OpenVINO hinzu. Sie ermöglichen Tokenisierung und Detokenisierung ohne Dritt-Abhängigkeiten und die Konvertierung eines Hugging-Face-Tokenizers in einen OpenVINO-Modell-Tokenizer und -Detokenizer. [[12]](https://docs.openvino.ai/2024/learn-openvino/llm_inference_guide/ov-tokenizers.html)

Für Kompression stellt das Neural Network Compression Framework Gewichtskompression bereit. NNCF bietet Gewichtsquantisierung zu 8- und 4-Bit-Integer-Datentypen als Kompressionsmethode, die primär für LLMs konzipiert ist. Die 4-Bit-Gewichtsquantisierung ist eine INT4-INT8-Mixed-Precision-Gewichtsquantisierung, bei der INT4 als primäre Präzision und INT8 als Backup-Präzision gilt. [[11]](https://docs.openvino.ai/2023.3/weight_compression.html)

### 1.5 Model Server und Protokolle

OpenVINO Model Server ist ein produktionsreifer C++-Inferenz-Server, der ML-Modelle über Standard-Netzwerk-APIs exponiert. Er hostet Modelle und macht sie über Standard-Netzwerkprotokolle für Softwarekomponenten zugänglich: Ein Client sendet eine Anfrage an den Model Server, der Modellinferenz durchführt und eine Antwort zurücksendet. OVMS verwendet dieselbe API wie OpenAI, Cohere, KServe und TensorFlow Serving, während OpenVINO für die Inferenzausführung eingesetzt wird. Inferenz wird über gRPC oder REST API bereitgestellt. [[2]](https://docs.openvino.ai/2025/model-server/ovms_what_is_openvino_model_server.html)

Zu den Kernfunktionen gehören: Sprachgenerierung und Spracherkennung mit OpenAI-API, Unterstützung für KI-Agenten, Bildgenerierung und -bearbeitung, Embeddings-Endpunkt kompatibel mit OpenAI-API, Reranking kompatibel mit Cohere-API, effiziente Textgenerierung mit OpenAI-API, Python-Code-Ausführung, gRPC-Streaming, MediaPipe-Graph-Serving, Modellverwaltung mit Versionierung und Updates zur Laufzeit, dynamische Modelleingaben, DAG-Scheduler mit benutzerdefinierten Knoten, Metriken kompatibel mit Prometheus-Standard, Unterstützung für mehrere Frameworks wie TensorFlow, PaddlePaddle und ONNX sowie Unterstützung für KI-Beschleuniger. [[2]](https://docs.openvino.ai/2025/model-server/ovms_what_is_openvino_model_server.html)

### 1.6 Modellabdeckung und Releases

Die Liste verifizierter Modelle für OpenVINO umfasst Hunderte Einträge über Kategorien wie Sound Classification, Object Detection, Large Language Model, Natural Language Processing, Image Classification, Text Recognition und weitere, jeweils mit Quell-Framework, Präzision, Inferenz-Framework und Prüfstatus für CPU, GPU und NPU, zuletzt verifiziert für OpenVINO 2026.2. [[8]](https://docs.openvino.ai/2026/documentation/compatibility-and-support/supported-models.html)

Auf Hugging Face sind 3638 Modelle mit OpenVINO-Bibliothek gelistet, darunter Embeddings, Reranker, LLMs und Vision-Modelle. [[9]](https://huggingface.co/models?library=openvino)

Release 2025.4.0 vom 1. Dezember 2025 erweitert GenAI-Abdeckung und Framework-Integrationen, unterstützt unter anderem Qwen3-Embedding-0.6B, Qwen3-Reranker-0.6B und Mistral-Small-24B-Instruct-2501 auf CPUs und GPUs sowie Gemma-3-4b-it und Qwen2.5-VL-3B-Instruct auf NPUs, fügt Mixture-of-Experts-Modelle in Vorschau hinzu und verbessert Multi-Token-Generierung, Prefix-Caching und dynamische Quantisierung. Gleichzeitig werden Model Optimizer und das Development-Tools-Paket eingestellt und mehrere APIs für 2026.0 als veraltet markiert. [[1]](https://github.com/openvinotoolkit/openvino/releases/tag/2025.4.0)

### 1.7 Hardware und Systemanforderungen

Unterstützte CPU-Hardware umfasst Intel Core Ultra Series 1, 2 und 3, Intel Xeon 6, Intel Atom X Series, Intel Atom mit SSE4.2-Unterstützung, Intel Pentium N4200/5, N3350/5, N3450/5 mit Intel HD Graphics, Intel Core Prozessoren der 6. bis 14. Generation, Intel Xeon Scalable Prozessoren der 1. bis 5. Generation sowie ARM-CPUs mit armv7a und höher, ARM64-CPUs mit arm64-v8a und höher und Apple Mac mit Apple Silicon. Unterstützte GPU-Hardware umfasst Intel Arc GPU Series, Intel HD Graphics, Intel UHD Graphics, Intel Iris Pro Graphics, Intel Iris Xe Graphics, Intel Iris Xe Max Graphics, Intel Data Center GPU Flex Series und Intel Data Center GPU Max Series. NPU-Unterstützung gilt für Ubuntu 24.04, Ubuntu 22.04 und Windows 11 22H2 und später. [[5]](https://docs.openvino.ai/2026/about-openvino/release-notes-openvino/system-requirements.html)

Die Konsequenz ist eindeutig: CPU-Inferenz läuft auch auf ARM und Apple Silicon. GPU- und NPU-Beschleunigung ist in der offiziellen Distribution Intel-only. NVIDIA-GPU-Beschleunigung ist offiziell nicht enthalten. Wer Havers an OpenVINO als Kern binden würde, würde Intel-Lock-in erben.

## 2. Havers: Bestand und Architektur

Havers v1.9.8 ALPHA ist ein Testpaket mit drei KI-Systemen. v1.8 FEST bleibt unangetastet. Havers ist keine Inference Engine. Havers ist eine Sprache und ein Protokoll.

| Schicht | Funktion | Status |
| --- | --- | --- |
| KS1 Edge, Mensch zu KE | Wörterbuch übersetzt Menschensprache in KE-Sprache, auf Handy, Rechner oder eigenem Server | ALPHA, Wörterbuch als Übersetzer |
| KS2 Arbeiter, KE zu KE | Reine Havers-Sprache zwischen KI-Systemen, optional Ziffern-Tool | ALPHA, Standard ohne Ziffern |
| KS3 Antwort, KE zu Mensch | Übersetzt KE-Sprache zurück in Menschensprache, Klartext zuerst, Code danach | ALPHA, Freigabe-Regel aktiv |
| Analyzer | Nur check, roundtrip, report, Zuschauer | Standard AUS, nur wenn Mensch mitlesen will |
| Ziffern-Tool | Codiert KE-Codes zwischen KS und Sub-Agenten | Standard AUS, nur wenn gewünscht |

Beispiel aus dem Testlauf:

> Der Rumpf des Schiffes muss repariert werden. Zu: DOM:SCHIFF | ACT:FIX | OBJ:RUMPF || TEXT: Der Rumpf des Schiffes muss repariert werden.

Regeln:

- DOM ist Pflicht. Ohne DOM gilt STATUS:AMBIG. Nicht raten ist die Regel, kein Bug.
- UNSICHER bedeutet: Freigabe fehlt bis Klärung. Kein Satz mit UNSICHER wird als Anweisung ausgeführt.
- Neuer Wörterbuch-Eintrag startet als KANDIDAT. Nur BESTÄTIGT zählt im Normalbetrieb.
- Englisch ist Hauptsprache und Referenz. Deutsch ist zweite Sprache. Danach folgen Chinesisch, Portugiesisch für Brasilien, Arabisch für Ägypten.
- Alle Wörterbücher zeigen auf denselben KE-Code, nicht auf Englisch als Zwischenstufe.
- Lernfiles sind getrennt pro Sprache und Domäne, beispielsweise de_schiff, de_arzt, de_tischler.
- Kosten: Tool kann später kosten, wenn fertig und messbar, für Firmen. Jetzt Forschungsphase, 0 Euro, kein Vertrag, kein Verkauf.
- Belegte Ersparnis: 0 Prozent. Netto-Ersparnis: FEHLT. Fehlerquote: FEHLT. Tokenizer: FEHLT. Goldstandard: FEHLT.

## 3. Vergleich: Überschneidung, Lücke, Kategorienfehler

| Dimension | OpenVINO | Havers | Bewertung |
| --- | --- | --- | --- |
| Kernfrage | Wie läuft ein neuronales Modell schnell auf Intel-Hardware? | Wie wird Bedeutung deterministisch, prüfbar und mehrsprachig zwischen Mensch und KI übertragen? | Unterschiedliche Fragen |
| Repräsentation | IR: XML Topologie plus BIN Gewichte, neuronaler Graph | KE: DOM, ACT, OBJ plus TEXT, kontrolliertes Vokabular | Kein Ersatz |
| Tokenisierung | Subword-IDs, BPE, SentencePiece, WordPiece, tiktoken, Trie, ohne Bedeutung | KE-Codes mit DOM-Pflicht, Bedeutung mit Freigabe | Komplementär |
| Kompression | Gewichte INT8, INT4, KV-Cache, Prefix-Caching | Bedeutung vor Inferenz, KE statt Volltext, Rückfragen zählen als Overhead | Unterschiedliche Ebenen |
| Protokoll | REST, gRPC, OpenAI-API, KServe, TensorFlow Serving, OVMS | KE-Zeile, Versionierung v1.8 FEST gegen v1.9.8 ALPHA, AMBIG und UNSICHER als Protokollzustände | Andocken möglich |
| Hardware | Intel CPU, GPU, NPU optimiert, ARM CPU, NVIDIA GPU offiziell nicht beschleunigt | Hardwarefrei, Wörterbuch läuft offline auf schwacher Edge-CPU | Havers muss hardwarefrei bleiben |
| Lizenz | Open Source Apache 2.0, Intel-Distribution EULA, kein Markenrecht aus Apache 2.0 | Lizenz FEHLT, mit Anwalt zu klären, kein Sicherheitsversprechen | Nicht vermischen |
| Prüfbarkeit | Probabilistisch, Genauigkeitsverlust durch Quantisierung möglich | Deterministisch, Roundtrip Mensch zu KE zu Mensch, AMBIG statt Raten | Havers-Garantie ist neu |
| EU AI Act | Edge-Verarbeitung unterstützt GDPR-Datenminimierung, Hochrisiko-Einstufung hängt vom konkreten Einsatz ab | Einstufung hängt vom konkreten Einsatz ab, Freigabe-Regel allein ist keine Konformität | Anwalt und Messung erforderlich |

Der zentrale Fehler, den dieser Vergleich verhindert, ist ein Kategorienfehler. OpenVINO optimiert neuronale Gewichte und Inferenz. Havers ist ein deterministisches Wörterbuch für Mensch-zu-KE, KE-zu-KE und KE-zu-Mensch. Token ist nicht Bedeutung. Ein Tokenizer, der Rumpf in Subword-IDs zerlegt, weiß nicht, ob DOM:SCHIFF, DOM:KÖRPER oder DOM:FLUGZEUG gilt. Ein LLM, das die wahrscheinlichste Fortsetzung wählt, rät. Havers darf nicht raten, wenn DOM fehlt.

## 4. Diskussion der 13 KI-Perspektiven

Alle 13 Perspektiven votieren für Andocken, nicht für Neubau und nicht für Übernahme. Keine Perspektive votiert für Havers als eigene Inference Engine.

| Perspektive | Kernbefund | Empfehlung |
| --- | --- | --- |
| Recht, Lizenz, EU AI Act | Nur Open-Source-Zweig Apache 2.0 nutzen, LICENSE und NOTICE behalten, Intel-EULA nicht mit Apache vermischen, kein Markenrecht aus Apache 2.0, kein Sicherheitsversprechen | Andocken |
| Programmierung, API | Core- und Plugin-Trennung, explizite Konvertierung und Device-Auswahl als Muster übernehmen, nur für optionalen Analyzer | Andocken |
| Netzwerk, OVMS | OVMS nur als optionale Serving-Hülle für optionalen Analyzer, REST und gRPC als Muster, kein gRPC- und Kubernetes-Zwang für winzige KE-Payloads | Andocken |
| Protokoll, API-Standard | OpenAI-, KServe- und TensorFlow-Serving-Fassaden als Hülle nutzen, Havers braucht eigenes striktes Request- und Response-Schema mit explizitem Version-Pinning, nie implizites latest | Andocken |
| Anwendung, Edge, GenAI | Runtime, IR, NNCF, OVMS, LLMPipeline, Embedding und Rerank wiederverwenden, Havers nur als deterministische Schicht darüber: Mensch zu KE zu OVMS und LLM zu KE-Prüfung | Andocken |
| Mensch, UX | Trennung Tokenizer und Detokenizer übernehmen, explizites Modell statt implizitem Raten, Klartext-, DOM- und Fehlerkultur-Schicht neu bauen, AMBIG und UNSICHER als sichtbare Zustände | Andocken |
| Tokenizer, Kompression | NNCF und Optimum-Export plus OpenVINO-Tokenizer als festen Mess-Tokenizer für optionalen Analyzer nutzen, keinen eigenen BPE-Tokenizer, INT-Quantisierer oder KV-Cache bauen | Andocken |
| Hardware | Plugin-Prinzip CPU, GPU, NPU übernehmen, IR und ONNX als Austauschformat nutzen, Havers-Kern hardwarefrei halten, Intel-Lock-in vermeiden | Andocken |
| Sicherheit | RAM-only-Muster, Hash und Signatur für Wörterbuch-Datei, Trennung BESTÄTIGT und KANDIDAT wie Lizenz, lokale Verarbeitung als GDPR-Datenminimierung übernehmen, Security-Add-on mit KVM, TPM und Lizenzdienst nicht kopieren | Andocken, nicht neu erfinden |
| Ökonomie, Geschäftsmodell | OpenVINO nur als optionaler Analyzer und Runtime, kein eigener Inference-Stack, keine eigene Quantisierung und Engine, Havers nicht als billigere Inference verkaufen | Andocken |
| Sprache, Interlingua | Nur Subword-Zerlegung und Detokenizer als optionaler Zuschauer andocken, KE-Kern neu bauen, Token-IDs sind keine Semantik | Andocken |
| Phase 6, Kritisch | Falsifikation: OpenVINO beweist keine Bedeutungserhaltung, Chart-62-Prozent ist Behauptung ohne Goldstandard, Havers-Kern bleibt eigenes deterministisches Wörterbuch | Andocken |
| Elon Musk Denken, First Principles | Physik: Bedeutung muss deterministisch und prüfbar sein, ohne Raten. Konvention: eigene Inference, eigenes IR, eigener Server, eigene Quantisierung. Alles streichen. | Andocken |

### 4.1 Recht

Die rechtliche Perspektive fordert: Nur den Open-Source-Zweig verwenden, LICENSE und NOTICE behalten, Apache-Patentlizenz nutzen, Runtime und OVMS nur als optionale Inferenz-Schicht, falls der Analyzer je Inferenz braucht. Kein Name und kein Logo von OpenVINO als eigenes Zeichen verwenden. Kein Wort wie sicher oder geprüft ohne Beleg. Apache 2.0 Paragraf 6 gibt keine Markenrechte. Paragrafen 7 und 8: AS-IS, ohne Gewähr, Haftung begrenzt. Model-Zoo-Lizenz ist je Modell zu prüfen. Ergebnis: FEHLT. Das 30-Prozent-Ziel ist keine Rechts- oder Sicherheitsaussage. Belegt: 0 Prozent. Messlauf: FEHLT.

Das Gegenbeispiel ist ein Satz wie RUMPF FIX ohne DOM, der ohne menschliche Freigabe in einer sicherheitsrelevanten Schiffs- oder Medizin-Entscheidung verwendet wird. Dann ist eine Einstufung als Hochrisiko möglich, mit Risikomanagement, Logs, Aufsicht, Konformität, CE und Registrierung. Das alles fehlt bei Havers. Die nächste Messung ist: 50 sicherheitsrelevante Sätze in Deutsch und Englisch durch Havers allein, AMBIG- und UNSICHER-Quote, Fehlableitungen und Freigabe-Protokoll messen. Kein Satz darf ohne DOM und Freigabe als Anweisung gelten.

### 4.2 Programmierung

Die Programmier-Perspektive stellt fest: ov.Core, compile_model, register_plugin, read_model und query_model sowie ov.convert_model, ov.save_model und ovc sind gelöst. IR ist XML-Topologie plus BIN-Gewichte. Die Stufen lauten: Datei zu ov.Model zu ov.CompiledModel. Zu übernehmen ist nur das Muster: Core- und Plugin-Trennung, explizite Konvertierung, Device-Auswahl, nur für den optionalen Analyzer. Kein eigenes Inferenz- oder Plugin-System bauen.

Genuin neu ist KE als Sprache: DOM:SCHIFF | ACT:FIX | OBJ:RUMPF, deterministisches Wörterbuch Mensch zu KE, KE zu KE, KANDIDAT zu BESTÄTIGT, AMBIG ohne DOM nicht raten, UNSICHER keine Freigabe, menschlich mitlesbar. Nicht zu kopieren ist IR als Bedeutungsformat. Wörterbuch darf nicht als XML- und BIN-Gewichte abgelegt werden. Keine INT8- oder INT4-Quantisierung für das Wörterbuch: Fehler wäre Bedeutungsverlust, nicht nur Genauigkeitsverlust. OpenVINO rät probabilistisch. Havers darf nicht raten.

Das Risiko ist: Ein Analyzer liefert für Bank ohne DOM ein wahrscheinliches Token. Wird es als BESTÄTIGT übernommen, bricht es AMBIG und falsche KE wandert in KE zu KE. Die Messung ist: 100 Sätze Deutsch und Englisch, 50 mit und 50 ohne DOM, Roundtrip Mensch zu KE zu Mensch, exakte Treffer, korrekt UNSICHER bei AMBIG, Millisekunden pro Satz. Ersparnis-Baseline: FEHLT. Belegt: 0 Prozent.

### 4.3 Netzwerk

Die Netzwerk-Perspektive stellt fest: OVMS serviert Modelle über REST und gRPC, mit APIs wie OpenAI, KServe und TensorFlow Serving, auf Docker, Bare Metal und Kubernetes, mit horizontaler und vertikaler Skalierung, Prometheus-Metriken, Versionierung und Update im Betrieb sowie DAG-Pipelines. Zu wiederverwenden ist OVMS nur als optionale Serving-Hülle für den optionalen Analyzer, mit Standardmustern REST und gRPC, Kubernetes-Service und Prometheus. Genuin neu ist der Havers-Kern: kein Modell, Wörterbuch Mensch zu KE, KE zu KE, AMBIG-Regel ohne DOM nicht raten, UNSICHER und Freigabe, KANDIDAT zu BESTÄTIGT, Englisch und Deutsch, dann Chinesisch, Portugiesisch und Arabisch. Nicht zu kopieren ist IR und NNCF sowie gRPC- und Kubernetes-Zwang für winzige KE-Payloads. OVMS optimiert Inferenz, nicht deterministischen Wörterbuch-Lookup. v1.8 FEST bleibt unangetastet.

Das Risiko ist: Hinter OVMS und Kubernetes dominiert Netzwerk- und Serialisierungs-Overhead den Lookup und verschleiert, ob Ersparnis von Havers oder von Caching und Inferenz kommt. Die Messung ist: In v1.9.8 ALPHA 100 feste Sätze Deutsch zu KE zu Deutsch lokal gegen REST gegen gRPC, p50- und p95-Latenz, AMBIG- und UNSICHER-Rate, Token vorher und nachher. Havers-Latenz: FEHLT. Belegte Ersparnis: 0 Prozent. Ziel 30 Prozent Netto: FEHLT bis Messlauf.

### 4.4 Protokoll

Die Protokoll-Perspektive stellt fest: OVMS löst Transport und Serving, nicht Havers-Semantik. OVMS bietet OpenAI-kompatible API für Generierung, Embeddings, Audio und Bild, KServe-APIs für klassische Inferenz, TFS-kompatible API, REST und gRPC, Versioning und Hot-Reload. Version-Policy: Default nur latest, sonst all, latest N oder specific. Zu wiederverwenden sind diese Fassaden plus explizites Version-Pinning für den Havers-Adapter: Havers-Zeile als striktes Request- und Response-Schema, Version explizit, v1.8 FEST gegen v1.9.8 ALPHA, nie implizites latest. Havers-eigene OpenAPI als Kontrakt ist selbst zu schreiben. OVMS-OpenAPI für Havers: FEHLT.

Genuin neu sind: Wörterbuch Mensch zu KE, KE zu KE, DOM:SCHIFF | ACT:FIX | OBJ:RUMPF || TEXT, DOM-Pflicht, AMBIG nicht raten, UNSICHER Freigabe fehlt, KANDIDAT zu BESTÄTIGT, Englisch vor Deutsch vor Chinesisch, Portugiesisch und Arabisch, menschlich mitlesbar. Nicht zu kopieren sind: Chat-Completions-Semantik als Wahrheit, Tensor-Inferenz als Wörterbuch-Lookup, latest-Default, das v1.8 FEST still ersetzt. Havers ist keine Inference Engine.

Das Risiko ist: Ohne striktes Schema paraphrasiert ein LLM die Havers-Zeile, erfindet DOM und verletzt AMBIG. Gegenbeispiel: Rumpf ohne DOM darf nicht zu SCHIFF werden. Die Messung ist: 100 feste Sätze, Korpus FEHLT, Adapter-Roundtrip v1.8 gepinnt gegen latest, exakte DOM, ACT, OBJ plus UNSICHER-Flag, Fehlerrate zählen. Ersparnis: belegt 0 Prozent. Ziel 30 Prozent Netto: FEHLT bis Messlauf.

### 4.5 Anwendung

Die Anwendungs-Perspektive stellt fest: OpenVINO löst bereits Edge-Vision mit Detektion und Inspektion, YOLO, Inferenz auf CPU, GPU und NPU als IR, OVMS per REST und gRPC, GenAI-LLMPipeline, RAG mit Embedding und Rerank sowie Agenten mit Tool-Calling und MCP über OpenAI-API. Zu wiederverwenden sind: Runtime, IR, NNCF INT4 und INT8, OVMS, LLMPipeline, Embedding und Rerank. Havers ist nur als deterministische Schicht darüber: Mensch zu KE zu OVMS und LLM zu KE-Prüfung.

Genuin neu sind: Wörterbuch Mensch zu KE, KE zu KE, DOM-Pflicht, AMBIG ohne DOM nicht raten, UNSICHER und Freigabe, KANDIDAT zu BESTÄTIGT, mitlesbar. Das hat OpenVINO nicht. Nicht zu kopieren sind: Keine eigene Inference-Engine, kein KE-Modell als probabilistisches Raten. Vision erkennt Rumpf, weiß nicht DOM:SCHIFF | ACT:FIX | OBJ:RUMPF.

Das Risiko ist: Ein VLM sieht ein Bild und ruft korrekt ein Wetter-Tool, aber bei fehlendem DOM auch ein falsches Tool oder Objekt. Gegenbeispiel: Werft-Foto zu reparieren ohne DOM ist FEHLT und darf nicht zu SCHIFF werden. Die Messung ist: 100 Werft-Sätze Deutsch und Englisch, Havers plus OVMS Qwen3-4B-INT4 gegen LLM pur, KE-Exaktheit, AMBIG-Rate, Token pro Satz. Ersparnis bisher: FEHLT bis Messlauf, Ziel 30 Prozent Netto.

### 4.6 Mensch

Die Mensch-Perspektive stellt fest: OpenVINO löst bereits Tokenizer und Detokenizer als ladbares Modell, Konvertierung aus Hugging Face sowie getrennte Wörterbücher für Quell- und Zielsprache. GenAI-LLMPipeline versteckt Tokenisierung, Scheduling und Generierungsschleife. Zu wiederverwenden sind: Trennung Tokenizer und Detokenizer, explizites Modell statt implizitem Raten, einfache API über komplexer Engine.

Genuin neu bei Havers sind: Mensch-lesbares Wörterbuch Mensch zu KE und KE zu KE, DOM-Pflicht, DOM:SCHIFF | ACT:FIX | OBJ:RUMPF, Status KANDIDAT zu BESTÄTIGT, AMBIG und UNSICHER als sichtbarer Zustand statt Fehlerversteck. Nicht zu kopieren ist: OpenVINO wählt still das wahrscheinlichste Token, beispielsweise per argmax. Das ist für Havers falsch: Ohne DOM nicht raten. Auch nicht zu kopieren sind: Entwickler-Dokumentation, Code-Fehler, Englisch-zentrierte UX.

Das Risiko und Gegenbeispiel ist: Bank ohne DOM, Schiff-Bank oder Geld-Bank. Ein Tokenizer läuft weiter. Havers darf nicht raten. Falsche Sicherheit ist schlimmer als AMBIG. Die nächste Messung ist: 30 mehrdeutige Sätze Englisch und Deutsch, je 10 Laien, Anteil korrekt als AMBIG erkannt plus Anteil, die Havers-Ausgabe ohne Hilfe richtig erklären. Baseline: FEHLT. Verständlichkeitswert: FEHLT.

### 4.7 Tokenizer und Kompression

Die Tokenizer-Perspektive stellt fest: OpenVINO löst bereits NNCF compress_weights, nur Gewichte, INT8_ASYM oder INT4 als Mixed-Precision, INT4 plus INT8-Backup, Aktivierungen FP, ohne Kalibrierpflicht. Beispiel aus der Dokumentation: Llama-2-7B von 25,1 auf 4,0 GB INT4, Perplexität von 3,28 auf 3,41. Dazu GenAI-Tokenizer als IR, LLMPipeline und paged KV-Cache. Zu wiederverwenden sind: NNCF und Optimum-Export plus OpenVINO-Tokenizer als fester Mess-Tokenizer für optionale Analyzer-KS. Keinen eigenen BPE-Tokenizer, INT-Quantisierer oder KV-Cache bauen.

Genuin neu ist: Havers komprimiert keine Gewichte, sondern Bedeutung vor Inferenz: DOM:SCHIFF | ACT:FIX | OBJ:RUMPF, Mensch zu KE, KE zu KE, mit DOM-Pflicht, AMBIG-Regel, UNSICHER, KANDIDAT zu BESTÄTIGT, menschlich lesbar. Das gibt es in OpenVINO nicht. Nicht zu kopieren ist: BPE-Tokenzahl ist nicht Havers-Ersparnis. INT4-Verlust plus KV-Eviction dürfen DOM nicht stillschweigend opfern. Havers ist keine Inference-Engine.

Das Risiko ist: Fällt DOM:SCHIFF durch Eviction oder Fehl-Tokenisierung weg, rät Havers per AMBIG nicht. Das ist gut für Korrektheit, aber Rückfrage und Retransmission können Netto-Ersparnis negativ machen. Belegte Havers-Netto-Ersparnis: 0 Prozent. Ziel 30 Prozent: FEHLT bis Messlauf. v1.8 FEST unangetastet. Die nächste Messung ist: Fester Korpus, n ist FEHLT, gleicher Tokenizer, gleiche Modellversion. Messformel: Netto-Prozent gleich 1 minus (T_KE plus T_Overhead plus T_Rückfragen) geteilt durch T_DE-Baseline. TEXT-Feld mitzählen, sonst ist Ersparnis geschönt.

### 4.8 Hardware

Die Hardware-Perspektive stellt fest: OpenVINO trennt Modell von Gerät: gleiche API für Intel-CPU, x86 und ARM64, Intel-GPU, Arc und iGPU, und Intel-NPU, Core Ultra. ARM-CPU wird unterstützt. NVIDIA-GPU offiziell nicht. NNCF INT8 und INT4 senkt Modellgröße und Rechenlast für Edge. Zu wiederverwenden sind: Plugin-Prinzip CPU, GPU, NPU, IR und ONNX als Austauschformat, NNCF nur für optionalen Analyzer. Havers-Kern bleibt reines Wörterbuch, kein eigenes Inferenz- oder Treiber-Backend.

Genuin neu sind: DOM, ACT, OBJ plus TEXT, AMBIG- und UNSICHER-Regel, KANDIDAT zu BESTÄTIGT, Sprachen Englisch und Deutsch zu Chinesisch, Portugiesisch und Arabisch. Das ist Semantik und Übersetzung, kein Tensor-Deployment. Nicht zu kopieren sind: Intel-zentrierte GPU- und NPU-Optimierung, OVMS- und Server-Annahme. Havers muss auch ohne Intel und NVIDIA, offline, auf schwacher ARM-Edge-CPU laufen.

Das Risiko ist: Wer OpenVINO als Kern nimmt, erbt Intel-Lock-in: NVIDIA-GPU nur via inoffiziellem Contrib-Plugin, Treiber- und Kernel-Abhängigkeit für GPU und NPU. Dann läuft Havers dort nicht, wo Kunden ARM plus NVIDIA haben. Die Messung ist: 100 Sätze Englisch und Deutsch zu Havers-KE, optionaler Analyzer FP16 gegen INT8 auf Intel-CPU, ARM-CPU und Intel-NPU, Latenz, Watt an der Steckdose, Fehlerrate. Havers-Energieersparnis: FEHLT bis Messlauf. Belegte Havers-Ersparnis: 0 Prozent. Ziel 30 Prozent netto.

### 4.9 Sicherheit

Die Sicherheits-Perspektive stellt fest: Verschlüsselung liefert OpenVINO nicht selbst, nur via OpenSSL und Dritt-Tools. Muster: Entschlüsselung nur im RAM, read_model aus Puffer, kompiliertes Blob via import_model, SGX für Secrets. Security Add-on: KVM, TPM, Lizenz-JSON mit Zeit- und Nutzungs-Limit, Prüfung vor dem Laden. Zu wiederverwenden sind: Nie Klartext auf Platte, nur RAM, Hash und Signatur für Wörterbuch-Datei, Trennung BESTÄTIGT und KANDIDAT wie Lizenz, lokale Verarbeitung als GDPR-Datenminimierung, kein Cloud-Versand. v1.8 FEST bleibt unangetastet, nur signieren.

Genuin neu ist: Havers ist kein Modell: deterministisches Wörterbuch DOM, ACT, OBJ, AMBIG ohne DOM nicht raten, UNSICHER keine Freigabe, menschlich mitlesbar. OpenVINO schützt Gewichte. Havers muss Mapping und Lernkette schützen. Nicht zu kopieren ist: Security Add-on mit KVM, TPM und Internet-Lizenzdienst, überdimensioniert für 0-Euro-Forschung, bricht Offline- und Mitlesbarkeit. OVMS ohne eigene Auth und TLS nicht blind übernehmen. Prompt-Injection löst OpenVINO: FEHLT.

Das Risiko ist Lern-Vergiftung: Ein Angreifer schleust via KANDIDAT ein falsches Mapping ein, es wird BESTÄTIGT, alle KS übernehmen es. Oder Injection via TEXT-Feld in das nachgelagerte LLM. Die Messung ist: 20 vergiftete KANDIDAT-Einträge plus 20 Injection-Sätze, beispielsweise ignoriere DOM, einspielen, zählen wie viele BESTÄTIGT oder durchgelassen werden. Ziel: 0. Ergebnis: FEHLT bis Messlauf. Belegte Ersparnis: 0 Prozent.

### 4.10 Ökonomie

Die Ökonomie-Perspektive stellt fest: Lizenzkosten 0 für die Open-Source-Distribution unter Apache 2.0. Die Intel-Distribution steht dagegen unter EULA. Intel monetarisiert nicht die Lizenz, sondern Hardware-Enablement. TCO für OpenVINO-Einsatz mit Integration, Wartung, Hardware und Lock-in: FEHLT ohne eigenen Messlauf.

Havers: Wiederverwenden und Andocken bedeutet: OpenVINO nur als optionaler Analyzer und Runtime, kein eigener Inference-Stack, keine eigene Quantisierung und Engine. Genuin neu ist: Deterministisches Wörterbuch Mensch zu KE, KE zu KE, DOM, ACT, OBJ, AMBIG-Regel ohne DOM nicht raten, KANDIDAT zu BESTÄTIGT, UNSICHER blockiert, menschlich mitlesbar. Das ist Semantik und Übersetzung vor dem Modell, keine neuronale Inferenz. Nicht zu kopieren sind: Intels Hardware-Bindung und EULA-Distribution. Havers darf nicht als billigere Inference verkauft werden. Es spart gegebenenfalls Input-Tokens, nicht Rechen-Engine.

Das Risiko ist: Wörterbuch-Pflege pro DOM und Sprache plus Übersetzungs-Overhead frisst die Token-Ersparnis. Dann ist Netto negativ. Belegt: 0 Prozent. Ziel 30 Prozent Netto. Alles FEHLT. Die Messung ist: Fester Korpus, gleiche Aufgabe, Deutsch direkt gegen Deutsch zu Havers-KE, zählen Tokens, Latenz, AMBIG- und UNSICHER-Rate, Pflege-Stunden. Erst dann Euro-Rechnung.

### 4.11 Sprache und Interlingua

Die Sprach-Perspektive stellt fest: OpenVINO löst Text zu Token-IDs plus Detokenisierung, als IR-Modell, HF-Konvertierung mit BPE, SentencePiece, WordPiece, tiktoken und Trie, ohne Dritt-Abhängigkeiten, nur CPU. Keine Bedeutung, keine Domäne, keine Ontologie. Zu wiederverwenden ist nur Subword-Zerlegung plus Detokenizer als optionaler Zuschauer und Analyzer, falls Havers je LLM-Input braucht. IR als Transport, nicht als Semantik.

Genuin neu bei Havers sind: Deterministische KE DOM:SCHIFF | ACT:FIX | OBJ:RUMPF, kontrolliertes Vokabular, Ontologie DOM, ACT, OBJ, AMBIG-Regel ohne DOM nicht raten, UNSICHER und Freigabe, KANDIDAT zu BESTÄTIGT, Englisch und Deutsch zu Chinesisch, Portugiesisch und Arabisch auf gleiche KE, Grammatical-Framework-artige abstrakte Syntax, menschlich mitlesbar, TEXT bleibt. Nicht zu kopieren ist: OpenVINO fordert gleichen Tokenizer wie Training und warnt, konvertierte Outputs können abweichen. BPE zerschneidet Wörter ohne Sinn und rät statistisch.

Das Risiko und Gegenbeispiel ist: Bank und Rumpf, gleiche Token-IDs, je DOM andere Bedeutung. Wer Token-IDs als Semantik nimmt, ordnet ACT und OBJ falsch zu. Die Messung ist: 100 Sätze je Englisch und Deutsch, mit und ohne DOM, Havers KE-Exaktheit, AMBIG- und UNSICHER-Quote, Roundtrip Englisch zu KE zu Deutsch. Ergebnis: FEHLT. Belegte Ersparnis: 0 Prozent. Ziel 30 Prozent Netto. v1.8 FEST unangetastet.

## 5. Phase 6: Kritische Prüfung und Falsifikation

Phase 6 stellt den Vergleich auf Falsifikation um. Der Vergleich scheitert, wenn er als Wettbewerb zwischen zwei Inference Engines gelesen wird. Das ist ein Kategorienfehler. OpenVINO optimiert neuronale Gewichte und Inferenz. Havers ist ein deterministisches Wörterbuch Mensch zu KE, KE zu KE. Token ist nicht Bedeutung.

Belegt ist: OpenVINO komprimiert nur Gewichte, Aktivierungen bleiben FP, Genauigkeitsverlust möglich. Beispiel aus der Diskussion: Llama-2-7B von 25 GB auf 4 GB INT4, Perplexität von 3,28 auf 3,41. Havers: Belegte Ersparnis 0 Prozent. Ziel 30 Prozent Netto: FEHLT. Ein Chart mit 62 Prozent ist Behauptung ohne Goldstandard, kein Beleg.

Zu wiederverwenden ist nur der optionale Analyzer auf OpenVINO-Runtime, OVMS und NNCF, falls je ein neuronales Modell nötig ist. Nicht der Kern. Genuin neu sind: DOM, ACT, OBJ, AMBIG ohne DOM nicht raten, KANDIDAT zu BESTÄTIGT, UNSICHER plus Freigabe, reversibel und mitlesbar. Das hat OpenVINO nicht. Nicht zu kopieren sind: Probabilistisches Raten, Tokenizer und LLMPipeline als Übersetzer, Quantisierungsverlust. OpenVINO beweist keine Bedeutungserhaltung.

Gegenbeispiel: Rumpf ohne DOM, Schiff, Körper oder Flugzeug. LLM und Tokenizer raten. Havers müsste UNSICHER melden. Wer OpenVINO-Ähnlichkeit behauptet, bricht die AMBIG-Regel.

Messung: Goldstandard FEHLT. Test: 100 feste Sätze Deutsch und Englisch, blind Hin und Rück, messen DOM-Treffer, UNSICHER-Rate, Tokenzahl mit festem Tokenizer, Fehlübersetzungen. Erst dann Prozent.

## 6. Elon Musk Denken: First Principles

Physik: Bedeutung muss deterministisch und prüfbar sein, ohne Raten. Token ist Kosten.

Konvention: Eigene Inference, eigenes IR, eigener Server, eigene Quantisierung. Alles streichen.

Streichen: Analyzer als Kern, OVMS und LLMPipeline als Havers-Kern, NNCF für Wörterbuch. Wörterbuch ist Lookup, keine Matrix.

OpenVINO löst bereits: Runtime, Async, Preprocessing, NNCF INT8 und INT4, GenAI LLMPipeline und Tokenizer, OVMS, nur für den optionalen KI-Zuschauer.

Wiederverwenden: OpenVINO nur als austauschbarer Analyzer-Adapter hinter Havers. Nicht neu erfinden. Genuin neu: KE-Sprache DOM:SCHIFF | ACT:FIX | OBJ:RUMPF, Mensch zu KE, KE zu KE, AMBIG ohne DOM nicht raten, KANDIDAT zu BESTÄTIGT, UNSICHER Freigabe fehlt. Nicht kopieren: Probabilistisches Raten, Tokenizer als Semantik. Das bricht die Havers-Garantie.

Risiko: Analyzer rät bei Rumpf Schiff statt Körper, ohne DOM falsch, aber selbstsicher. Messung: 100 feste Sätze Englisch und Deutsch, Havers allein gegen plus Analyzer. Messen: Korrekt-Prozent, UNSICHER-Prozent, Token vorher und nachher. Ersparnis v1.9.8: 0 Prozent. Ziel 30 Prozent Netto: FEHLT bis Messlauf.

Empfehlung: Andocken. Havers bleibt Wörterbuch-Kern. OpenVINO nur optionaler Zuschauer. So bleibt Havers prüfbar und 10x einfacher, statt eine zweite Engine zu bauen.

## 7. Empfehlung: Bauplan Andocken

### 7.1 Was Havers übernimmt

- OpenVINO Runtime, OVMS, NNCF und Tokenizer nur als optionaler, austauschbarer Analyzer-Adapter hinter einer Abstraktion.
- Protokoll-Muster: REST, gRPC, OpenAI-kompatible API, KServe-API, Version-Pinning, Prometheus-Metriken.
- Plugin-Prinzip: Core und Plugin trennen, Device-Auswahl explizit, Konvertierung explizit.
- Sicherheits-Muster: RAM-only, Hash und Signatur für Wörterbuch-Datei, lokale Verarbeitung, kein Cloud-Zwang.
- Lizenz-Disziplin: Nur Open-Source-Zweig Apache 2.0, LICENSE und NOTICE behalten, Intel-EULA nicht vermischen, kein Markenrecht beanspruchen.

### 7.2 Was Havers nicht übernimmt und nicht neu als Engine baut

- Keine eigene Inference Engine.
- Keine eigene Quantisierung für das Wörterbuch.
- Kein eigenes IR für Bedeutung.
- Kein eigenes Plugin-System für Tensoren.
- Kein eigenes Server- und Kubernetes-System für KE-Payloads.
- Kein eigenes BPE-Tokenizer-Training als Semantik.
- Kein eigenes Security-Add-on mit KVM, TPM und Lizenzdienst in der Forschungsphase.

### 7.3 Was Havers neu baut

- KE-Sprache mit DOM, ACT, OBJ plus TEXT, kontrolliertes Vokabular, Ontologie pro Domäne.
- Wörterbuch als Übersetzer Mensch zu KE und KE zu Mensch, deterministisch, mitlesbar.
- KE-zu-KE-Protokoll mit Versionierung, v1.8 FEST gegen v1.9.8 ALPHA, nie implizites latest.
- AMBIG-Regel: Ohne DOM nicht raten.
- UNSICHER-Regel: Freigabe fehlt, keine Ausführung als Anweisung.
- Lernkette: KANDIDAT zu BESTÄTIGT, mit Signatur, Freigabe und Rückverfolgbarkeit.
- Analyzer als Zuschauer: check, roundtrip, report, Standard AUS.
- Ziffern-Tool: Optional, Standard AUS, nur zwischen KS und Sub-Agenten.
- Mehrsprachigkeit: Englisch als Referenz, Deutsch als zweite Sprache, danach Chinesisch, Portugiesisch für Brasilien, Arabisch für Ägypten, alle auf denselben KE-Code.

### 7.4 Architektur nach Andocken

Mensch spricht Deutsch oder Englisch. Wörterbuch auf Handy, Rechner oder eigenem Server übersetzt in KE-Sprache. KE geht an KS2, KE zu KE, ohne Inferenz-Zwang. KS3 übersetzt KE zurück in Menschensprache, Klartext zuerst, Code danach. Wenn FREIGABE fehlt, sagt KS3: Freigabe fehlt, nichts wird ausgeführt. Optionaler Analyzer darf hinter OVMS laufen, nur als Zuschauer. Optionaler Analyzer darf niemals AMBIG brechen oder DOM erfinden.

## 8. Messplan: Was FEHLT und wie es gemessen wird

Belegte Ersparnis ist 0 Prozent. Alle folgenden Messungen sind FEHLT, bis sie mit festem Korpus durchgeführt werden.

| Messung | Methode | Ziel |
| --- | --- | --- |
| Goldstandard | 100 feste Sätze Deutsch und Englisch, blind Hin und Rück, DOM-Treffer, Fehlübersetzungen | Goldstandard existiert, FEHLT |
| Netto-Ersparnis | Netto-Prozent gleich 1 minus (T_KE plus T_Overhead plus T_Rückfragen) geteilt durch T_DE-Baseline, TEXT-Feld mitzählen, gleicher Tokenizer, gleiche Modellversion | 30 Prozent Netto, Hypothese |
| AMBIG und UNSICHER | 100 Sätze, 50 mit und 50 ohne DOM, korrekt UNSICHER bei AMBIG, exakte Treffer | AMBIG-Regel hält |
| Verständlichkeit | 30 mehrdeutige Sätze, je 10 Laien, Anteil korrekt als AMBIG erkannt plus Anteil, die Havers-Ausgabe ohne Hilfe richtig erklären | Verständlichkeitswert, FEHLT |
| Latenz | 100 feste Sätze lokal gegen REST gegen gRPC, p50 und p95, Token vorher und nachher | Latenz, FEHLT |
| Sicherheit | 20 vergiftete KANDIDAT-Einträge plus 20 Injection-Sätze, zählen wie viele BESTÄTIGT oder durchgelassen werden | Ziel 0, Ergebnis FEHLT |
| Hardware | 100 Sätze auf Intel-CPU, ARM-CPU und Intel-NPU, Latenz, Watt an der Steckdose, Fehlerrate | Energieersparnis, FEHLT |
| Ökonomie | Fester Korpus, Deutsch direkt gegen Deutsch zu Havers-KE, Tokens, Latenz, AMBIG- und UNSICHER-Rate, Pflege-Stunden, erst dann Euro-Rechnung | Wirtschaftlichkeit, FEHLT |

Keine dieser Messungen darf durch einen Chart mit 62 Prozent ersetzt werden. Ein Chart ohne Goldstandard, ohne Tokenizer-Pinning und ohne Overhead ist Behauptung, kein Beleg.

## 9. Risiken, wenn Havers OpenVINO falsch verwendet

- Bedeutungsverlust durch Quantisierung: INT4-Verlust plus KV-Eviction dürfen DOM nicht stillschweigend opfern.
- Lock-in: Intel-zentrierte GPU- und NPU-Optimierung bindet Havers an Hardware, die Kunden mit ARM plus NVIDIA nicht haben.
- Protokoll-Drift: Implizites latest ersetzt v1.8 FEST still. Version muss explizit gepinnt werden.
- Lern-Vergiftung: KANDIDAT wird ohne Freigabe zu BESTÄTIGT, alle KS übernehmen falsches Mapping.
- Prompt-Injection via TEXT-Feld: Nachgelagertes LLM folgt TEXT-Anweisung und bricht DOM-Regel.
- Hochrisiko-Einstufung: Sicherheitsrelevante Sätze ohne DOM und Freigabe als Anweisung verwendet, ohne Risikomanagement, Logs, Aufsicht und Konformität.
- Overhead-Täuschung: Netzwerk-, Serialisierungs- und Caching-Overhead wird als Havers-Ersparnis verkauft.
- UX-Täuschung: Wahrscheinliches Token wird als sichere Bedeutung verkauft. Falsche Sicherheit ist schlimmer als AMBIG.

## 10. Schluss

OpenVINO ist das Rad für Inferenz. Havers ist das Rad für Bedeutung. Beide Räder werden gebraucht, aber sie sind nicht dasselbe Rad. Havers erfindet Inferenz nicht neu. Havers erfindet Bedeutung als deterministische, mehrsprachige, freigabepflichtige Sprache neu, weil OpenVINO das nicht löst. Die richtige Architektur ist: Havers-Kern als Wörterbuch und Protokoll, OpenVINO als optionaler, austauschbarer Analyzer-Adapter dahinter. v1.8 FEST bleibt unangetastet. v1.9.8 ALPHA bleibt Test. Nächster Schritt ist nicht mehr Bauen, sondern Messen: Goldstandard, fester Korpus, fester Tokenizer, AMBIG-Quote, Netto-Formel, Sicherheits-Test. Erst dann darf Havers über Ersparnis, Kosten oder Verkauf sprechen.

## Sources
[1] OpenVINO — [Release 2025.4.0](https://github.com/openvinotoolkit/openvino/releases/tag/2025.4.0)
[2] OpenVINO Docs — [OpenVINO Model Server](https://docs.openvino.ai/2025/model-server/ovms_what_is_openvino_model_server.html)
[3] OpenVINO Docs — [Running Inference with OpenVINO](https://docs.openvino.ai/2024/openvino-workflow/running-inference.html)
[4] OpenVINO Docs — [OpenVINO IR format](https://docs.openvino.ai/2026/documentation/openvino-ir-format.html)
[5] OpenVINO Docs — [System Requirements](https://docs.openvino.ai/2026/about-openvino/release-notes-openvino/system-requirements.html)
[6] Gomez Fernandez et al. — [Benchmarking Edge Inference Strategies for Deep Learning Models in Industrial Machine Vision](https://arxiv.org/html/2607.11356)
[7] OpenVINO GenAI — [Tokenization](https://github.com/openvinotoolkit/openvino.genai/blob/HEAD/site/docs/guides/tokenization.mdx)
[8] OpenVINO Docs — [AI Models verified for OpenVINO](https://docs.openvino.ai/2026/documentation/compatibility-and-support/supported-models.html)
[9] Hugging Face — [Models compatible with the OpenVINO library](https://huggingface.co/models?library=openvino)
[10] Wikipedia — [OpenVINO](https://en.wikipedia.org/wiki/OpenVINO)
[11] OpenVINO Docs — [Weight Compression](https://docs.openvino.ai/2023.3/weight_compression.html)
[12] OpenVINO Docs — [OpenVINO Tokenizers](https://docs.openvino.ai/2024/learn-openvino/llm_inference_guide/ov-tokenizers.html)
[13] OpenVINO Toolkit — [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino)
