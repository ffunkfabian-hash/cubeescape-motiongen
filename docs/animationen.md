# Animationen – Beschreibungen im Animator-Steckbrief (Destiny 2, The Division 2)

REF 0.45 „Cadence“ (29.11.2026). Jede Beschreibung hier ist **aus vorhandenen Messzeilen von REF 0.25–0.44 zusammengesetzt** –
keine neue Videomessung, kein Download. REF 0.46 „Killcam“ ergänzt D01, D06, D11, D18 und V12 und fügt V13 hinzu – aus den Messzeilen in
[repertoire › 8](repertoire.md#8-ref-046-killcam--todeskamera-fishing-glitch-und-twitch); REF 0.47 „Prowl“ ergänzt D06, D07, D11 und D18 aus
[repertoire › 9](repertoire.md#9-ref-047-prowl--zwei-glitch-clips-bei-60s); REF 0.48 „Fieldwork“ ergänzt V04, V05, V07, V11 und V12 und fügt V14 hinzu – aus
[repertoire › 10](repertoire.md#10-ref-048-fieldwork--division-2-aus-drei-60s-clips). Abnehmer sind Cube Escape (`Docs/FIRST_PERSON_EQUIPMENT.md`, Isometrie-Roboter), Critic und Toolgen
(Hände, Clips): Hier steht, **was zu sehen ist**, mit Bildnummern und Zeiten aus den Messzeilen. Keyframes, Kurven und Startwerte entscheidet
das abnehmende Repo. Maschinenlesbar: [`data/animationen.json`](../data/animationen.json) (Index mit Phasen, Ankern und Lücken).

**Lesart**

- **Bild 0** = erstes Bild der Bewegung nach der Messzeile. „Bild a → b“ zählt ab Bild 0. Bei 60er-Containern ist Zeit = Bild ÷ 60, bei
  Quellen mit 30er-Container steht das an der Beschreibung. Die Bildnummern der Quelle (n bzw. f) stehen daneben, damit jede Zahl nachschlagbar bleibt.
- **Status je Phase:** **[M]** in der Messzeile am Einzelbild bei echter Rate ≥ 55/s gemessen (Zusätze wie „HUD“, „Lage“, „Winkel“ übernommen);
  **[O]** beobachtet, ohne belastbare Zahl (dazu jede Zeit aus 30/s-Quellen); **[B]** Entwicklerquelle; **–** nicht belegt.
- **Jede Zahl ist das Beispiel einer Figur oder Waffe in einer Aufnahme** – kein Klassenmittel, Perks und Talente unbekannt. Höhen in **Körperhöhen (KH)**
  der stehenden Figur, Winkel zur Waagrechten (+ = Mündung oben), wie in den Quellen.
- **Kurvenverlauf** steht nur, wo Bilder bei ≥ 55/s gezählt sind, und nennt dann nur die gezählten Abstände. Easing innerhalb einer Phase ist in
  keiner Quelle gemessen.
- **Was die Messzeile nicht sagt, steht unter „Lücken“** – nicht als Beschreibung. Glitch- und Bug-Kameras sind markiert; ob ihre Posen der
  normalen Spielanimation entsprechen, ist meist nicht belegt.

**Bewertung:** Dieses Doc bringt keine neuen Quellen und darum auch keine neue Bewertung. „Gut / nicht so gut / für wen“ stehen in
[repertoire › 4](repertoire.md#4-bewertung-gut-nicht-so-gut-für-wen) und [aussenansicht › 5](aussenansicht.md#5-bewertung-gut-nicht-so-gut-für-wen).

## Übersicht

| Kürzel | Spiel | Animation | stärkster Status | Anker |
|---|---|---|---|---|
| D01 | Destiny 2 | Ducken: Stand → Hocke → Stand | [M] (ohne und mit Glitch) | [an-d2-ducken](#an-d2-ducken) |
| D02 | Destiny 2 | Geduckt Gehen | [O] | [an-d2-geduckt](#an-d2-geduckt) |
| D03 | Destiny 2 | Rutschen | [M] | [an-d2-rutschen](#an-d2-rutschen) |
| D04 | Destiny 2 | Fall und Landung aus dem Lauf | [M] | [an-d2-landung](#an-d2-landung) |
| D05 | Destiny 2 | Jäger: Sprung mit Schwert und Luftangriff | [M] | [an-d2-jaeger-schwertsprung](#an-d2-jaeger-schwertsprung) |
| D06 | Destiny 2 | Titan: Sprung mit Lift | [O] | [an-d2-titan-lift](#an-d2-titan-lift) |
| D07 | Destiny 2 | Warlock: Gleiten und Landung | [O] | [an-d2-warlock-gleiten](#an-d2-warlock-gleiten) |
| D08 | Destiny 2 | Super-Aktivierung | [M] | [an-d2-super](#an-d2-super) |
| D09 | Destiny 2 | Schwert in der Schulteransicht | [M] Medienzeit | [an-d2-schwert](#an-d2-schwert) |
| D10 | Destiny 2 | Sparrow auf- und absteigen | [M] | [an-d2-sparrow](#an-d2-sparrow) |
| D11 | Destiny 2 | Nachladen Primärwaffe (Gewehr, MP, Scout) | [M] Ego, [M HUD] außen | [an-d2-nachladen-primaer](#an-d2-nachladen-primaer) |
| D12 | Destiny 2 | Nachladen Handkanone und Seitenwaffe | [M] Ego, [M HUD] außen | [an-d2-nachladen-pistole](#an-d2-nachladen-pistole) |
| D13 | Destiny 2 | Nachladen Schrotflinte | [M] Ego | [an-d2-nachladen-schrot](#an-d2-nachladen-schrot) |
| D14 | Destiny 2 | Nachladen Scharfschützengewehr | [M] Ego | [an-d2-nachladen-sniper](#an-d2-nachladen-sniper) |
| D15 | Destiny 2 | Nachladen Fusions- und Linearfusionsgewehr | [M] Ego | [an-d2-nachladen-fusion](#an-d2-nachladen-fusion) |
| D16 | Destiny 2 | Nachladen Werfer (Granate, Rakete) | [M] Ego, [M HUD] außen | [an-d2-nachladen-werfer](#an-d2-nachladen-werfer) |
| D17 | Destiny 2 | Nachladen Maschinengewehr | [M] Ego | [an-d2-nachladen-mg](#an-d2-nachladen-mg) |
| D18 | Destiny 2 | Waffenwechsel (Wegstecken, leer, Ziehen) | [M] Ego | [an-d2-wechsel](#an-d2-wechsel) |
| D19 | Destiny 2 | Lauf von hinten (Takt und Arme) | [M, vorläufig] | [an-d2-lauf](#an-d2-lauf) |
| D20 | Destiny 2 | Halteposen je Körperpose | [M Lage] | [an-d2-halteposen](#an-d2-halteposen) |
| V01 | The Division 2 | Einrasten und Höhen in der Deckung | [M] | [an-dv-deckung](#an-dv-deckung) |
| V02 | The Division 2 | Deckung zu Deckung (geduckter Lauf) | [M] | [an-dv-c2c](#an-dv-c2c) |
| V03 | The Division 2 | Ausweichrolle | [M] | [an-dv-rolle](#an-dv-rolle) |
| V04 | The Division 2 | Über Hindernisse: Mauer, Geländer, Vault, Hochziehen | [M] | [an-dv-hindernis](#an-dv-hindernis) |
| V05 | The Division 2 | Seil klettern | [M] Dauer | [an-dv-seil](#an-dv-seil) |
| V06 | The Division 2 | Lauf, Sprint und Wende mit Anschlag | [M] | [an-dv-lauf-wende](#an-dv-lauf-wende) |
| V07 | The Division 2 | Nachladen Magazinwaffen | [M] | [an-dv-nachladen-magazin](#an-dv-nachladen-magazin) |
| V08 | The Division 2 | Nachladen Gurt-MG | [M] | [an-dv-nachladen-gurt](#an-dv-nachladen-gurt) |
| V09 | The Division 2 | Nachladen Einzelpatronen und Repetieren | [M] | [an-dv-nachladen-einzel](#an-dv-nachladen-einzel) |
| V10 | The Division 2 | Nachladen Pistole und Revolver | [M] | [an-dv-nachladen-seitenwaffe](#an-dv-nachladen-seitenwaffe) |
| V11 | The Division 2 | Ziehen und Wegstecken der Seitenwaffe | [M] | [an-dv-ziehen](#an-dv-ziehen) |
| V12 | The Division 2 | Halteposen je Körperpose | [M Lage] | [an-dv-halteposen](#an-dv-halteposen) |
| V13 | The Division 2 | Am Boden und Wiederbeleben ohne knienden Helfer | [M] Marker | [an-dv-boden](#an-dv-boden) |

Nicht beschreibbar (keine Grundlage in den Messzeilen): [Liste am Ende](#nicht-beschreibbar).

## 1. Destiny 2

<a id="an-d2-ducken"></a>
### D01 · Destiny 2 · Ducken: Stand → Hocke → Stand (Warlock ohne Glitch und mit Schwert im Glitch, Titan mit Primärwaffe)

Quelle D-KC (60/s, Trials-Todeskamera, Warlock-Gegner mit Scout, ohne Glitch) · Messzeilen [v-d2-kc-ab](repertoire.md#v-d2-kc-ab), [v-d2-kc-hocke-kh](repertoire.md#v-d2-kc-hocke-kh),
[v-d2-kc-auf](repertoire.md#v-d2-kc-auf); Quelle MD6-RB (59/s, Gleit-Glitch, Warlock, Schwert Arc in der Hand) · Messzeilen [v-d2-rb-ab](repertoire.md#v-d2-rb-ab), [v-d2-rb-kh](repertoire.md#v-d2-rb-kh),
[v-d2-rb-auf](repertoire.md#v-d2-rb-auf), [v-d2-rb-schwert](repertoire.md#v-d2-rb-schwert); Titan MD5-JB (echt ≈ 30/s): [v-d2-titan-hocke-kh](repertoire.md#v-d2-titan-hocke-kh),
[v-d2-titan-aufstehen](repertoire.md#v-d2-titan-aufstehen) · Ohne Glitch hinunter und hinauf **je 12–13 Bilder (0,20 s) ±1**; im Glitch hinunter **9–11 Bilder (0,15–0,18 s) ±2**, hinauf je nach Fall 5 Bilder oder ≈ 20 Bilder

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| A1 Absenken (Warlock, ohne Glitch) | 0 → 12 (8 Zyklen: 13 / 12 / 12 / 12 / 12 / 12 / 12 / 12; z. B. n 817 → 829) | 0,00–0,20 s | Kopf sinkt am Anfang und am Ende je ≈ 2,1 pp H je Bild (Mitte nicht lesbar); der linke Fuß bleibt stehen | Scout im Anschlag, Schaft an der rechten Schulter, sinkt nur mit den Schultern | [M] |
| A2 Hocke (Warlock, ohne Glitch) | Halt 2–5 Bilder (z. B. n 829–831) | – | **0,62 KH** am stehenden linken Fuß; am versetzten rechten Fuß ≈ 0,70 (Zweitablesung 0,65–0,77); ±0,03 ist nur der Ablesefehler; beide Knie stark gebeugt | Bildwinkel der Waffe 28,6° im Stand, 27° in der Hocke (±5°) | [M] KH, [O] Form |
| A3 Aufstehen ohne Angriff (Warlock, ohne Glitch) | 0 → 12 (8 Zyklen: 12 / 12 / 13 / 13 / 12 / 12 / 13 / 12; z. B. n 831 → 843) | 0,00–0,20 s | symmetrisch zum Absenken, am Anfang und am Ende je ≈ 2,1 pp H je Bild (Mitte nicht lesbar) | – | [M] |
| 1 Absenken (Warlock) | 0 → 11 / 11 / 9 (n 526 → 537; 1265 → 1276; 1390 → 1399) | 0,00–0,18 s | Knie knicken zuerst, der Rumpf sinkt fast senkrecht; Ende = Plateau der Rückenwaffen-Unterkante | Schwert steht senkrecht und erlischt | [M] Glitch-Zustand |
| 2 Hocke (Warlock) | Lage n 1276–1284 | – | **0,65 KH** (±0,04; Helm 43,0 → 56,8 % H über demselben Bodenpunkt, 26 gegen 40 pp) | Klinge senkrecht (< 1°), rechte Hand vor der rechten Schulter; das Schwert sinkt nur ≈ 0,06–0,09 KH, der Kopf 0,35 KH | [M] Glitch-Zustand |
| 3 Aufstehen (Warlock) | 0 → 5 (n 444 → 449; 1184 → 1189) | 0,00–0,08 s | richtet sich **beim Ausholen** eines Schwertschlags auf | Klinge schwingt über die rechte Schulter | [M] Glitch-Zustand |
| 2′ Hocke (Titan) | geduckt gehend n 1786–1798, kniend n 1774/1780 | – | geduckt gehend **0,78–0,85 KH**, kniend 0,74–0,80 KH (±0,04; KH nur in diesem Fenster) | Primärwaffe gezogen | [O] 30/s |
| 3′ Aufstehen (Titan) | 0 → ≈ 20 (n 1798 → 1818–1824) | ≈ 0,33 s | Aufstehen im Schritt, ohne Halt | – | [O] 30/s, ±4 |

- **Schlüsselposen:** (1) Stand → (2) Hocke mit fast senkrecht abgesenktem Rumpf. Ohne Glitch bleibt der linke Fuß stehen, der rechte erscheint tiefer (nach hinten oder Knie tief,
  [v-d2-kc-form](repertoire.md#v-d2-kc-form), [O]). Im Glitch bleibt beim Warlock die Klinge senkrecht und relativ hoch gehalten ([v-d2-rb-schwert](repertoire.md#v-d2-rb-schwert)).
  Die Beinlage der eingefrorenen Hockpose: rechtes Bein vorn angewinkelt, linkes Knie tief ([v-d2-rb-gleiten](repertoire.md#v-d2-rb-gleiten)).
- **Kurvenverlauf:** ohne Glitch an 8 Zyklen bei 60/s: der Kopf bewegt sich am Anfang und am Ende gleich schnell (≈ 2,1 pp H je Bild), kein Ein- oder Auslaufen über
  mehr als 1 Bild; die Mitte jeder Bewegung ist nicht lesbar ([v-d2-kc-ab](repertoire.md#v-d2-kc-ab)). Im Glitch gezählt nur Anfang und Ende – hinunter 9–11 Bilder, hinauf über den Schlag 5 Bilder (±1).
- **Varianten:**
  - **Hock-Spam ohne Glitch (Teabag):** Periode ≈ 28 Bilder (0,47 s), die volle Hocke wird jedes Mal erreicht, Halt unten 2–5 Bilder ([v-d2-kc-takt](repertoire.md#v-d2-kc-takt));
    die Todeskamera neigt sich mit der Hocke ([v-d2-kc-kamera](repertoire.md#v-d2-kc-kamera)).
  - **Ausholhocke Sentinel Shield (Titan, Super):** ≤ 0,68 KH, Bezug ein Ausfallschritt ([r-sentinel](repertoire.md#r-sentinel)) – in [D08](#an-d2-super).
  - **Ducken-Spam im Arc Staff:** 10 Zyklen in 87 Bildern = 8,7 Bilder je Zyklus, Hub nur ≈ 0,07 KH – die volle Hocke wird bei diesem Takt nicht erreicht ([r-teabag](repertoire.md#r-teabag), vorläufig, Eingabe unbekannt).
  - **Gegner in der Todeskamera (Jäger):** geduckt, breitbeinig, Rumpf vorgebeugt; n 23380–23396 geduckt, ab n 23400 aufrecht, n 23406 laufend – keine KH, keine Übergangsdauer ([r-d2-gegner-hocke](repertoire.md#r-d2-gegner-hocke)).
- **Lücken:** Ein Aufstehen **ohne** Angriff kommt im Glitch-Clip nicht vor (ohne Glitch: A3). Ob die eingefrorene Glitch-Hockpose der normalen Hocke entspricht, ist nicht belegt
  (Höhe 0,65 im Glitch gegen 0,62 ohne – die KH ohne Glitch hängt am Bezugsfuß; die Beinseiten sind gespiegelt). Mitte der Bewegung, Rumpfneigung (Rückansicht), Hocke anderer Klassen ohne Glitch, Titan-Absenken (der Glitch beginnt in Ego) und der Unterschied Klasse gegen Waffe sind offen ([repertoire › 5](repertoire.md#5-offen-und-nicht-messbar)).

<a id="an-d2-geduckt"></a>
### D02 · Destiny 2 · Geduckt Gehen (Jäger im Turm, Titan im Einsatz)

Quelle MD3-GH (30/s, Glitch-Kamera, Turm), MD5-JB (echt ≈ 30/s, Mars) · Messzeilen [v-d2-geduckt](repertoire.md#v-d2-geduckt),
[v-d2-titan-geduckt-gehen](repertoire.md#v-d2-titan-geduckt-gehen), [v-d2-titan-hocke-kh](repertoire.md#v-d2-titan-hocke-kh), [v-d2-titan-aufstehen](repertoire.md#v-d2-titan-aufstehen) · keine Gesamtdauer

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Übergang in den geduckten Gang (Jäger) | 0 → ≈ 14 bei 30/s (n 126 → 140) | – | – | – | [O] 30/s, Größenordnung |
| 2 Gang (Jäger) | n 140–152 | – | Knie stark gebeugt, kurze Schritte, Rumpf ≈ 15–25° vorgeneigt (Schätzung) | Arme angewinkelt; im Turm sind Waffen stets verstaut | [O] 30/s |
| 2′ Gang (Titan) | n 1540–1798 (KH nur n 1786–1798) | – | beide Knie stark gebeugt, kurze Schritte; **0,78–0,85 KH** | Arme vorn auf Brusthöhe, Waffe vor dem Körper verdeckt | [O] 30/s |
| 3 Aufstehen im Schritt (Titan) | 0 → ≈ 20 (n 1798 → 1818–1824) | ≈ 0,33 s | ohne Halt | – | [O] 30/s, ±4 |

- **Schlüsselpose:** stark gebeugte Knie mit kurzen Schritten; beim Titan die Arme vorn auf Brusthöhe.
- **Kurvenverlauf:** nicht gemessen (nur 30/s, kein Takt).
- **Varianten:** Turm (Jäger, Hände leer, Waffe verstaut) gegen Einsatz (Titan, gezogene Primärwaffe). Im Stand kniet der Titan mit einem Knie fast am Boden ([v-d2-titan-geduckt-gehen](repertoire.md#v-d2-titan-geduckt-gehen)).
- **Lücken:** Takt und Schrittlänge; Jäger-KH (die Kamera ändert beim Ducken den Abstand); geduckt Gehen bei 60/s; Armhaltung mit Waffe im Einsatz außer „vorn auf Brusthöhe“.
  Hände leer im Turm sagen nichts über das geduckte Gehen im Einsatz ([LESSONS](LESSONS.md)).

<a id="an-d2-rutschen"></a>
### D03 · Destiny 2 · Rutschen aus dem Lauf (PvP, Handkanone laut HUD aktiv)

Quelle H-NC n 2290–2327 (60/s, Bug-Kamera) · Messzeile [a-m-rutschen](aussenansicht.md#a-m-rutschen) · Gesamt **≈ 33 Bilder (0,55 s) ±3** vom Absenken bis aufrecht

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 0 Lauf | n 2290 | – | aufrecht | goldene Langwaffe auf dem Rücken (n 2290: 41°) | [M] Lage |
| 1 Absenken | 0 → 3 (n 2293 → 2296) | 0,00–0,05 s | Einsatz n 2293 (±2), tief ab n 2296 | – | [M] |
| 2 Rutschlage | 3 → 28 (n 2296 → 2321) | 0,05–0,47 s | tief; Haltung n 2314: sitzt tief, **ein Bein gestreckt nach vorn**, das andere untergeschlagen, Rumpf aufrecht bis leicht zurück | ein Arm nach vorn gestreckt, Hand leer; Langwaffe bleibt auf dem Rücken; die Handkanone ist in keinem Bild zu sehen | [M] |
| 3 Aufrichten | 28 → 33 (n 2321 → 2326) | 0,47–0,55 s | aufrecht n 2326 (±2) | – | [M] |
| Anschluss | ab 34 (n 2327) | – | Übergang in einen Sprung | – | [M] |

- **Schlüsselpose:** Phase 2 – tiefe Sitzlage mit einem gestreckten Vorderbein, Rumpf aufrecht bis leicht zurück.
- **Kurvenverlauf:** gezählt 3 Bilder hinunter, ≈ 25 Bilder Lage, 5 Bilder hinauf (Marker ±2) – kurze Flanken, lange Lage. Wie sich die Figur innerhalb der Lage bewegt, ist nicht gemessen.
- **Varianten:**
  - **Mit Langwaffe in der Hand (Jäger):** ein Bein vorn gestreckt, das andere untergeschlagen, Rumpf aufrecht; Waffe **beidhändig vor der Brust, Mündung ≈ −30 bis −40°**;
    Absenken → Aufrichten ≈ 0,53 s ([v-d2-rutschen-waffe](repertoire.md#v-d2-rutschen-waffe), [O] 30/s, ein Beispiel, Glitch-Kamera, Typ unbekannt).
  - **Mit Schwert (Titan, von vorn):** ein Bein gestreckt vorn, das andere angewinkelt, Rumpf aufrecht; **Schwert bleibt senkrecht in der rechten Hand** wie im Stand ([r-rutschen-vorn](repertoire.md#r-rutschen-vorn), [O]/[M Lage], Selfie-Glitch, keine KH).
  - **Umriss eines Gegners:** Rumpf tief, Beine weit vor und zurück, fast waagrecht ([v-d2-rutschen-umriss](repertoire.md#v-d2-rutschen-umriss), [O], keine Dauer, keine KH).
  - **Ego, Handkanone:** Waffe ≈ 10 % nach unten rechts, geneigt (Bestand in [repertoire › 3.4](repertoire.md#34-waffenhaltung-je-körperpose)).
  - **Kein Rutschen:** das Gleiten in eingefrorener Hockpose (Glitch) hat **kein gestrecktes Vorderbein** ([v-d2-rb-gleiten](repertoire.md#v-d2-rb-gleiten)).
- **Lücken:** Tempo in m/s, KH der Rutschlage, Ausrollen ohne Sprung. Ob die Waffe beim Rutschen in der Hand bleibt oder verstaut wird, zeigen die zwei Beispiele gegensätzlich – keine Regel.
  Für den Waffen-Fall sind die Marker n 1336, 1346, 1350–1358 und 1362 in der Messzeile nicht einzeln benannt.

<a id="an-d2-landung"></a>
### D04 · Destiny 2 · Fall und Landung aus dem Lauf (Titan)

Quelle H-CC (59,94/s, Bug-Kamera) · Messzeile [a-m-landung](aussenansicht.md#a-m-landung) · Fall ≈ 80 Bilder (Absprung ±5), Aufsatz → Laufschritt **4–7 Bilder**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Fall | 0 → ≈ 80 (Absprung n ≈ 3405 ±5 → Aufsatz n 3487 ±1) | ≈ 1,3 s | ein Knie hochgezogen, Unterschenkel hängen | Rückenwaffe unverändert | [M] |
| 2 Aufsatz | n 3487 | – | **keine sichtbare Abfanghocke** | – | [M] |
| 3 Laufschritt | Aufsatz + 4 → + 7 (n 3491–3494) | 0,07–0,12 s nach dem Aufsatz | nächster Laufschritt | – | [M] |

- **Schlüsselpose:** Fall mit einem hochgezogenen Knie und hängenden Unterschenkeln; die Landung geht ohne Hocke in den Lauf.
- **Kurvenverlauf:** gezählt nur Aufsatz → Laufschritt 4–7 Bilder; die Fallkurve ist nicht gemessen.
- **Varianten:**
  - **Stufe hinauf ohne Hände (Titan):** Knie hoch, Waffe bleibt in Rückenlage, ≈ 14 Bilder (±3) ([r-d2-stufe](repertoire.md#r-d2-stufe), [O]) – kein Hochziehen.
  - **Nach Luftangriff mit Schwert:** tiefe Kniebeuge, 8 Bilder bis aufrecht ([D05](#an-d2-jaeger-schwertsprung)).
  - **Nach dem Titan-Lift:** ohne Abfanghocke direkt in den Lauf ([D06](#an-d2-titan-lift)).
  - **Nach dem Gleiten (Warlock):** Laufschritt ≈ 8 Bilder nach dem Aufsatz ([D07](#an-d2-warlock-gleiten)).
  - **Aus dem Super:** tiefe Hocke ≈ 44–45 Bilder bis aufrecht (±4), keine KH ([v-d2-super-landung](repertoire.md#v-d2-super-landung), [O]).
- **Lücken:** Fallhöhe, Gipfel, harte Landung aus großer Höhe ohne Fähigkeit. Eine Falldauer von ≈ 50 Bildern aus einer Zuarbeit wurde verworfen ([repertoire › 1](repertoire.md#1-quellen-und-methode)).

<a id="an-d2-jaeger-schwertsprung"></a>
### D05 · Destiny 2 · Jäger: Sprung mit Schwert und Luftangriff

Quelle MD-SW n 7524–7597 (60/s, Showcase, Normaltempo nicht über eine Uhr belegt) · Messzeile [r-schwertsprung](repertoire.md#r-schwertsprung) · Gesamt **≈ 72–73 Bilder** bis aufrecht (Messzeile n ≈ 7596, Koordinatorprüfung n 7597 in [repertoire › 6](repertoire.md#6-prüfung-und-zählung))

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Absprung | 0 (n 7524) | 0,00 s | – | Klinge −11° rechts-hinten | [M] |
| 2 Luft mit Angriff | 0 → ≈ 65 (n 7524 → 7589) | 0,00–1,08 s (±2 Bilder) | Luftphase **einschließlich Angriff in der Luft** – keine reine Sprungdauer | – | [M] |
| 3 Aufsatz | ≈ 65 (n 7589) | 1,08 s | **tiefe Kniebeuge**, Staub | Klinge +7° waagrecht rechts | [M] |
| 4 Aufrichten | ≈ 65 → ≈ 72–73 (n 7589 → ≈ 7596/7597) | 1,08–≈ 1,22 s | 8 Bilder bis aufrecht (±2) | Stand −14° | [M] |

- **Schlüsselposen:** Absprung mit Klinge tief rechts-hinten → Landung in tiefer Kniebeuge mit waagrechter Klinge.
- **Kurvenverlauf:** gezählt Luft ≈ 65 Bilder und Aufrichten 8 Bilder; der Verlauf in der Luft ist nicht gemessen.
- **Varianten:** Schwert-Slam (Fall mit Klinge nach unten, Staub, Aufrichten), Schwert-Skaten (Gleiten in hockeähnlicher Lage) und Sword-Fly – nur [O] ([repertoire › 2.2](repertoire.md#22-destiny-2--messzeilen)).
- **Lücken:** Sprunghöhe in KH (die Figur läuft von der Kamera weg), Jäger-Sprung **ohne** Schwert, Doppel- und Dreifachsprung.

<a id="an-d2-titan-lift"></a>
### D06 · Destiny 2 · Titan: Sprung mit Lift (zwei Fälle)

Quelle MD5-JB (60er-Container, echt ≈ 30/s, Mars, Glitch) · Messzeilen [v-d2-titan-lift](repertoire.md#v-d2-titan-lift), [v-d2-titan-lift-ablauf](repertoire.md#v-d2-titan-lift-ablauf) ·
Absprung → Landung **≈ 104 Bilder (1,73 s)** bzw. **≈ 160 Bilder (≈ 2,7 s)**, ±0,1 s

| Phase | Fall A (Bild) | Fall B, von einer Dachkante (Bild) | Körper | Status |
|---|---|---|---|---|
| 1 Absprung, Laufsprung | 0 → 32 (n ≈ 4576 → 4608), 0,53 s | 0 → ≈ 61 (n ≈ 1970 → 2031) | Laufsprung, **ein Knie hoch** | [O] 30/s |
| 2 Lift-Zündung | 32 (n 4608) | ≈ 61 (n 2031) | **beide Beine fast gestreckt senkrecht nach unten, eng zusammen**, Rumpf aufrecht – symmetrisch | [O], 8 Lifts gesehen |
| 3 Lift | 32 → ≈ 104 | ≈ 61 → ≈ 160 | danach Sitzhaltung: Knie gebeugt, Beine zusammen | [O] |
| 4 Landung | ≈ 104 (n ≈ 4680), 1,73 s | ≈ 160 (n ≈ 2128–2134), ≈ 2,7 s | **ohne Abfanghocke** direkt in den Lauf | [O] |

- **Schlüsselposen:** (1) Knie hoch → (2) Beine gestreckt und geschlossen nach unten → (3) Sitz mit gebeugten Knien.
- **Kurvenverlauf:** nicht gemessen (echt 30/s); wie schnell die Wechsel 1 → 2 und 2 → 3 laufen, ist nicht bildgenau.
- **Varianten:** Die Dauer hängt am Absprung (Fall B von einer Kante) – nicht als feste Länge lesen. Laut JSON-Eintrag „Titan-Lift: Blitze im Clip“ ([`data/repertoire.json`](../data/repertoire.json))
  sind im Blitz die Arme vorn und der Ring ≈ 8–10 Bilder sichtbar.
- **Bei 60/s (0.46, Glitch, [O]):** Absprung → Lift **24 Bilder**, Luftzeit **141 Bilder (2,35 s)**, Landung ohne Abfanghocke direkt im Schritt ([v-d2-kc-jb-lift2](repertoire.md#v-d2-kc-jb-lift2));
  ein Lift mit Dauerfeuer, Zündung → Landung ≈ 91 Bilder, die Arme bleiben vorn ([v-d2-kc-jb-lift1](repertoire.md#v-d2-kc-jb-lift1)). Marker sind Leuchten und Schatten, nicht der Körper.
- **0.47, Zündung am Einzelbild (Glitch, PR-CP):** erstes Bild mit Lichtkranz um Beine und Hüfte n 1279 bzw. n 1539 [M]; Absprung → Zündung ≈ 11–13 Bilder,
  Zündung → Landung ≈ 66–76 bzw. ≈ 55–61 Bilder [O]; Beine im Kranz gestreckt geschlossen, Landung ohne Abfanghocke (Fall 2; Fall 1 landet im Dunkeln) ([v-d2-pr1-lift](repertoire.md#v-d2-pr1-lift)).
- **Lücken:** Gipfelhöhe und -zeit (die Kamera folgt), Armhaltung im Lift über „vorn“ hinaus, Körperzeiten bei 60/s außerhalb eines Glitches.

<a id="an-d2-warlock-gleiten"></a>
### D07 · Destiny 2 · Warlock: Gleiten und Landung

Quelle H-KW (56–60/s, Glitch, Figur 8–10 % H im Gegenlicht), D-JV (57,8/s, Glitch) · Messzeilen [a-m-gleiten](aussenansicht.md#a-m-gleiten), [a-g-d2-gleiten](aussenansicht.md#a-g-d2-gleiten) · keine Gesamtdauer

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Gleiten | vor Bild 0; Luftphase gesehen ab n ≈ 39350 (H-KW) | – | Knie angezogen, Unterschenkel hängen (H-KW); schwebt mit hängenden Beinen, Silhouette sinkt langsam (D-JV) | rechter Arm gebeugt vor der Brust, hält etwas vor dem Körper | [O] |
| 2 Aufsatz | 0 (n ≈ 39521 ±3) | 0,00 s | – | – | [O] |
| 3 Laufschritt | ≈ 8 (n ≈ 39529) | ≈ 0,13 s | nächster Laufschritt ohne beschriebene Hocke | – | [O] |

- **Schlüsselpose:** hängende Unterschenkel bei angezogenen Knien.
- **Kurvenverlauf:** nicht gemessen.
- **Varianten:** In MD4-JB lädt ein Warlock mit gebauschter Robe nach, vermutlich im Sprung oder Gleiten ([v-d2-nachladen-steil](repertoire.md#v-d2-nachladen-steil), [O] 30/s).
  0.47 bei 60/s (Glitch, vermutlich Warlock): weißblauer Lichtstoß an den Beinen (2–8 Bilder), danach hängende Unterschenkel, Robe weht nach unten und hinten; fünf Fälle, keine Dauer;
  Sprung, Gleiten oder Wasserspritzer nicht sicher getrennt ([v-d2-pr2-sprung](repertoire.md#v-d2-pr2-sprung), [O]).
- **Lücken:** Absprung, Gleitdauer und Sinkrate (bei D-JV sind Absprung und Landung nicht getrennt), Robe gegen Beine (die Robe verdeckt die Beine), was der rechte Arm hält.

<a id="an-d2-super"></a>
### D08 · Destiny 2 · Super-Aktivierung (Kamera Ego → dritte Person bis Blitz)

Quelle MD-AB (60/s, Showcase, Normaltempo nicht über eine Uhr belegt) · Messzeilen [r-super](repertoire.md#r-super), [r-sentinel](repertoire.md#r-sentinel), [r-wirkposen](repertoire.md#r-wirkposen) ·
meist **35–37 Bilder (0,58–0,62 s)**, über 12 Supers 12–55 Bilder (±2)

| Phase | Bild (Beispiel Sentinel Shield) | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Schnitt in die dritte Person | 0 (n 18856) | 0,00 s | harter Schnitt, danach weicht die Kamera zurück | – | [M] |
| 2 Ausholhocke | 18 (n 18874) | 0,30 s | **≤ 0,68 KH** (±0,06) gegen den Stand mit Schild | – | [M] |
| 3 Blitz | 36 (n 18892) | 0,60 s | – | – | [M] |
| 4 Stand mit Schild | 56 (n 18912) | 0,93 s | Ausfallschritt (Bezug der KH) | Schild | [M] |

- **Dauer je Super** (Schnitt → Blitz): Jäger Arc Staff 37, Spectral Blades 28; Titan Fists of Havoc 31, Thundercrash 36 (startet in der Luft), Sentinel Shield 36, Bladefury 35;
  Warlock Stormtrance 24, Daybreak 35, Well of Radiance 47, Song of Flame 37, Nova Warp 12, Winter's Wrath 55 Bilder. Kürzer, wo die Figur schwebt oder verschwindet; länger bei Bodenkreisen ([r-super](repertoire.md#r-super)).
- **Schlüsselposen (Wirkposen, [O]):** Stormtrance – Arme vor der Brust gekreuzt, steigt auf, krümmt sich nach vorn, schwebt mit hängenden Beinen; Well – steigt mit Schwert auf,
  sticht in den Boden; Fists – vorgebeugter Lauf mit geballten Fäusten ([r-wirkposen](repertoire.md#r-wirkposen)).
- **Kurvenverlauf:** gezählt Schnitt → Blitz je Super; die Kamera weicht beim Well in ≈ 15 Bildern zurück (Figur ≈ 60 → 18 % H). Körperkurven nicht gemessen.
- **Varianten:** Arc-Staff-Haltung im Stand: Stab beidhändig quer ≈ 25°, Jäger leicht gebückt ([r-arcstaff](repertoire.md#r-arcstaff)).
- **Lücken:** Normaltempo; Bezug der Sentinel-Hocke ist ein Ausfallschritt (die volle Standhöhe liegt eher höher); Rift- und Barrikaden-Animation nicht gemessen.

<a id="an-d2-schwert"></a>
### D09 · Destiny 2 · Schwert in der Schulteransicht (Ruhe, Angriffe, Block, Kamerawechsel)

Quelle Io (Adaptive, „w/ Slow-Motion“ im Titel), Ultraclocked 2026 (Lightweight), Aztecross-Clip (Ausstieg); Status [M] nach `data/nahkampf.json` › `third_person` (nur Medienzeit) · Messzeilen [n-s-ein](nahkampf.md#n-s-ein), [n-s-aus](nahkampf.md#n-s-aus), [n-s-ruhe](nahkampf.md#n-s-ruhe),
[n-s-leicht](nahkampf.md#n-s-leicht), [n-s-schwer](nahkampf.md#n-s-schwer), [n-s-block](nahkampf.md#n-s-block) · **alle Zeiten Medienzeit, Normaltempo für keinen Schwertablauf belegt** – Größenordnung

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| Einstieg (Menüschnitt → Schulter) | 0 → 9 Ego ohne Waffe, dann Rückzug 20 Bilder (f17367 → f17396) | Medienzeit | Figur bildfüllend links, Kamera fährt zurück | – | [M] Medienzeit |
| Ruhe (Adaptive) | f17808, f18000 | – | Figur links der Mitte | Schwert **senkrecht** in der rechten Hand rechts neben der Figur, Spitze unter dem Mittenkreuz | [M] Lage |
| Leichter Angriff (Adaptive) | 0 (f17440) → über den Kopf 2 → erste Bahn bis 12 → zweite Bahn 14–26 seitlich tief → Ruhe ≈ 54 | erster Schlag ≈ 14 Bilder, Folge bis Ruhe ≈ 54 (0,90 s) | Ausfallschritt nach vorn | Schwert über den Kopf, dann zwei Bahnen | [M] Medienzeit |
| Schwerer Angriff (Adaptive) | 0 (f17734) → Ducken mit Klinge tief hinten bis 4 → Aufwärtsbahn 6–12 → Weißblitz 14–22 → Effekt bis 28 → Rückkehr bis ≈ 50 | 14 Bilder Ausholen, 50 gesamt (0,83 s) | Ducken beim Ausholen | Klinge tief hinten, dann aufwärts | [M] Medienzeit |
| Block | Kuppel ≤ 9 Bilder nach f11808, gehalten ≥ 90 Bilder | – | – | Klinge aus der Tiefe vor die Brust | [M] Medienzeit |
| Ausstieg (Schulter → Ego) | 0 → 6 (f2660 → f2666) | – | Kamera fährt auf die Figur zu | – | [M] Medienzeit |

- **Schlüsselposen:** senkrechte Klinge in der rechten Hand (Ruhe) → Klinge über dem Kopf (leichter Angriff) bzw. tief hinten in der Duckhaltung (schwerer Angriff) → Klinge vor der Brust (Block).
- **Kurvenverlauf:** gezählt nur die Phasengrenzen oben (Medienzeit); keine Kurve.
- **Varianten:** Lightweight (2026): Ruhe tief nach vorn-rechts; Drehschlag 18 Bilder bis zur Spur, 58 bis Ruhe ([nahkampf › 4](nahkampf.md#4-destiny-schwert-in-der-schulteransicht)).
  Titan mit Lament: Klinge schräg vor dem Körper ≈ 58°, Griff rechts unten auf Bauchhöhe ([r-schwert-titan](repertoire.md#r-schwert-titan)). Schwert in Hocke, Rutschen, Sprung: [D01](#an-d2-ducken), [D03](#an-d2-rutschen), [D05](#an-d2-jaeger-schwertsprung).
- **Lücken:** Normaltempo; Zahl der Schläge im leichten Angriff (2–3, im 2-Bild-Bogen nicht sicher); Ablegen des Blocks (Schnitt); Sprint mit Schwert.

<a id="an-d2-sparrow"></a>
### D10 · Destiny 2 · Sparrow aufsteigen und absteigen

Quelle MD-SP (Fenster 54–57/s, Showcase) · Messzeile [r-sparrow](repertoire.md#r-sparrow) · Aufsteigen ≈ 10–12 Bilder, Absteigen 22 Bilder bis Fuß am Boden

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| Aufsteigen | 0 → ≈ 10–12 (n 38 → 48) | ≈ 0,17–0,20 s | seitlicher Sprung vom Kamerawechsel bis Sitzen | – | [M] wie in der Messzeile, Fenster 54–57/s |
| Absteigen | 0 (Sitzen n 8758) → 22 (n 8780, Figur neben dem Fahrzeug) | 0,37 s | Fuß am Boden – bei n 8780 am Bild nicht sicher | – | [M], teilweise bestätigt |
| Schnitt in Ego | 36 (n 8794) | 0,60 s | – | – | [M] wie in der Messzeile, Fenster 54–57/s |

- **Schlüsselposen:** seitlicher Sprung auf den Sitz; Figur neben dem Fahrzeug.
- **Kurvenverlauf:** nicht gemessen (Fenster teils unter 55/s, ±2).
- **Lücken:** Normaltempo, Armhaltung auf dem Sparrow.

<a id="an-d2-nachladen-primaer"></a>
### D11 · Destiny 2 · Nachladen Primärwaffe (Gewehr, MP, Scout) – Ego und von außen

Quellen Ego WD-NIS (60/s, Normaltempo vierfach belegt), außen H-CT (60/s, Bug, Warlock), H-CC (59,94/s, Bug, Titan), MD4-JB (echt 26–38/s, Warlock) ·
Messzeilen [r-gewehr](repertoire.md#r-gewehr), [a-h-nachladen](aussenansicht.md#a-h-nachladen), [r-d2-nachladen-aussen](repertoire.md#r-d2-nachladen-aussen),
[v-d2-nachladen-steil](repertoire.md#v-d2-nachladen-steil), [v-d2-primaer-hud](repertoire.md#v-d2-primaer-hud), [a-h-scout-nachladen](aussenansicht.md#a-h-scout-nachladen) ·
Ego: MP und Gewehre **1,77–3,35 s** (Median 2,39, 18 Abschnitte) bis ruhig; außen am HUD **51–72 Bilder** vom letzten Schuss bis voll

**Von außen, H-CT (Primär, Typ offen):** Bild 0 = erste Bewegung n ≈ 8350

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Drehen | 0 → 6 (n ≈ 8350 → 8356) | 0,00–0,10 s | Rumpf und Beine stehen (Muster 3.5) | Waffe dreht | [O] Ablauf |
| 2 Senkrecht | 6 → 39 (n 8356–8389) | 0,10–0,65 s | – | **Waffe steht senkrecht neben dem Kopf** | [O] Ablauf |
| 3 Gesenkt | 42 → 57 (n 8392–8407) | 0,70–0,95 s | – | zur rechten Hüfte gesenkt | [O] Ablauf |
| 4 Wieder senkrecht | 60 → 75 (n 8410–8425) | 1,00–1,25 s | – | wieder senkrecht; **Zähler voll bei n 8413** (Bild 63) | [O] Ablauf, [M] HUD |
| 5 Zurück | → ≈ 78 (n ≈ 8428, ±3) | ≈ 1,3 s | – | schräg nach vorn-oben | [M] Dauer |

**Von außen, PR-LS (Teilnachladen 46 → 50, vermutlich Warlock, Glitch, 60/s):** Bild 0 = erstes Bild mit der Waffe über der rechten Schulter, n 2940 ([v-d2-pr2-steil](repertoire.md#v-d2-pr2-steil))

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Heben | 0 → 4 (n 2940 → 2944) | 0,00–0,07 s | läuft weiter | Waffe erscheint über der rechten Schulter und dreht nach oben | [M] Marker |
| 2 Senkrecht | 4 → 105 (n 2944 → 3045) | 0,07–1,75 s | läuft weiter | **senkrecht rechts neben dem Kopf, +85 bis +87°**; Zähler voll bei n 3009 (Bild 69) | [M] Marker, [O] Form |
| 3 Senken | 105 → 108 (n 3045 → 3048) | 1,75–1,80 s | – | kippt nach vorn, ab Bild 108 vorn rechts (verkürzt, Lesart waagrecht) | [M] Marker, [O] Form |

- **Ego-Grundform (Kastenmagazin von unten):** Mündung steil hoch nach rechts, altes Magazin fällt, linke Hand bringt das neue von unten; 2,18 / 2,33 s (Ende groß / ruhig),
  Spanne 1,77–2,50 ([r-gewehr](repertoire.md#r-gewehr), WD-NIS n 7145 → 7285). Andere Bauformen: Rundtrommel 3,08 / 3,35 s ([r-trommel](repertoire.md#r-trommel)), Batterie im Seitenschacht 2,50 / 2,93 s ([r-batterie](repertoire.md#r-batterie)).
- **Schlüsselpose:** die Langwaffe **steil neben dem Kopf** – H-CT senkrecht, H-CC ≈ 65–70° **links** neben dem Kopf bei n 5106–5126 (Bild 13–33 nach dem letzten Schuss n 5093),
  MD4-JB ≈ +75 bis +85° **rechts** neben dem Kopf, KC-TB ≈ +85 bis +90° rechts ([v-d2-kc-tb-steil](repertoire.md#v-d2-kc-tb-steil), [O], erstes steiles Bild 25 Bilder nach dem letzten Schuss),
  PR-LS +85 bis +87° rechts (Tabelle oben). Im Fishing-Glitch von KC-JB (Titan) ist keine steile Phase zu sehen ([v-d2-kc-jb-nachladen-koerper](repertoire.md#v-d2-kc-jb-nachladen-koerper)),
  im Fishing-Glitch von PR-LS (vermutlich Warlock) ganz – ob Klasse, Waffe oder Verdeckung den Unterschied macht, ist offen.
- **HUD am Körper vorbei:** H-CC letzter Schuss → Zähler voll **60–61 Bilder** (n 218 → 279, n 5093 → 5153), die Figur läuft dabei weiter; H-CT 72 Bilder (n 8341 → 8413);
  MD3-IG 59, MD3-LA 51 Bilder; Scout (Night Watch) 68 Bilder ([a-h-scout-nachladen](aussenansicht.md#a-h-scout-nachladen)). In MD4-JB springt der Zähler **9–13 Bilder vor dem Ende** der steilen Phase
  (≈ 1,23 bzw. 0,87 s steil) – „Zähler voll“ ist nicht das Ende der Körperanimation. 0.46: KC-JB **65**, KC-TB **72 Bilder** ([v-d2-kc-jb-nachladen](repertoire.md#v-d2-kc-jb-nachladen),
  [v-d2-kc-tb-nachladen-leer](repertoire.md#v-d2-kc-tb-nachladen-leer)). 0.47: PR-CP leer **101 Bilder** mit möglicher Pause ([v-d2-pr1-nachladen](repertoire.md#v-d2-pr1-nachladen)), PR-LS Teilnachladen
  11 → 50 **79 Bilder** ([v-d2-pr2-teil-b](repertoire.md#v-d2-pr2-teil-b)); in PR-LS springt der Zähler **36 Bilder vor dem Ende** der steilen Phase (Tabelle oben).
- **Kurvenverlauf:** gezählt nur die Phasengrenzen von H-CT und PR-LS bei 60/s (oben); innerhalb der Phasen nicht gemessen. Zwischen den Phasen 2/3 und 3/4 liegen je 3 Bilder ohne Beschreibung.
- **Varianten:** Teilnachladen H-CC n 838–878 [O]: Waffe zweimal steil (≈ 66° / 64°), dazwischen in Rückenlage ([r-d2-nachladen-aussen](repertoire.md#r-d2-nachladen-aussen)).
  Teilnachladen KC-TB [O]: rechter Arm mit der Waffe hoch über der rechten Schulter (≈ 45–55° im Bild), dann tief an der rechten Hüfte (≈ −30 bis −40°); der Zähler springt
  12 Bilder nach dem Ende der hohen Phase ([v-d2-kc-tb-teil](repertoire.md#v-d2-kc-tb-teil)).
  Destiny 1, Entwickler-Reel: Gewehr hängt an der Hüfte, schwingt aus, steht senkrecht neben dem Kopf, dann ≈ +55° an der Schulter ([v-d2-d1-hochnehmen](repertoire.md#v-d2-d1-hochnehmen), [O/B], ein Hochnehmen, kein Nachladen).
- **Lücken:** Seite (links bei H-CC, rechts bei MD4-JB, KC-TB und PR-LS – Kamera, Klasse oder Waffe?); wo die Hand am Magazin greift (von außen nicht lesbar, [a-h-finger](aussenansicht.md#a-h-finger)); Untertypen
  Automatik/Impuls/Scout/MP im Ego-Katalog (keine Waffennamen im Video).

<a id="an-d2-nachladen-pistole"></a>
### D12 · Destiny 2 · Nachladen Handkanone und Seitenwaffe – Ego und von außen

Quellen Ego WD-NIS (60/s), H-HK (Ego); außen MD2-AN (60/s, Bug), MD3-HD (60/s, Dawning-Glitch) · Messzeilen [r-revolver](repertoire.md#r-revolver), [r-klapp](repertoire.md#r-klapp),
[r-seitenwaffe](repertoire.md#r-seitenwaffe), [a-h-hk-ego](aussenansicht.md#a-h-hk-ego), [r-d2-hk-aussen](repertoire.md#r-d2-hk-aussen), [v-d2-hk-nachladen](repertoire.md#v-d2-hk-nachladen),
[v-d2-hk-koerper](repertoire.md#v-d2-hk-koerper) · Ego: Pistolen **2,07–3,10 s** (Median 2,41, 6 Abschnitte); außen am HUD 92 Bilder (leer)

**Ego, Revolver-Handkanone (WD-NIS n 622 → 757 / 770, Phasen aus Bögen ±4):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Kippen | ab 0 (n 622) | 0,00 s | – | einhändig; Mündung kippt hoch | [M]/[O] |
| 2 Trommel aus | ≈ 30 (≈ n 652) | ≈ 0,50 s | – | **Trommel schwenkt nach links aus** | [M]/[O] |
| 3 Senkrecht | – | – | – | Waffe steht senkrecht, Hülsen fallen | [O] |
| 4 Quer | – | – | – | Waffe quer vor die Brust | [O] |
| 5 Schnelllader | – | – | – | linke Hand bringt den Schnelllader von links | [O] |
| 6 Schließen | → 135 (n 757) | 2,25 s | – | **Trommel schließt per Aufwärtsschwung**; Ende der großen Bewegung | [M] |
| 7 Ruhig | 148 (n 770) | 2,47 s | – | – | [M] |

- **Schlüsselposen:** Trommel ausgeschwenkt bei steiler Waffe → Waffe quer vor der Brust mit dem Schnelllader von links.
- **Kurvenverlauf:** gezählt Beginn, Trommel offen, Ende groß und ruhig; die Zwischenphasen 3–5 tragen in der Messzeile keine Bildnummer.
- **Varianten:**
  - Zwei weitere Revolver-Abschnitte 2,07–2,90 s ([r-revolver](repertoire.md#r-revolver)); H-HK (Ego): hebt die Waffe in ≈ 30 Bildern fast senkrecht (n 125), linke Hand mit Schnelllader an der Trommel (n 155) ([a-h-hk-ego](aussenansicht.md#a-h-hk-ego), [O]).
  - **Klapprahmen-Pistole:** Rahmen kippt auf, linke Hand lädt von vorn oben, 1,50 / 1,75 s ([r-klapp](repertoire.md#r-klapp)).
  - **Seitenwaffe mit Kastenmagazin:** senkrecht, großes Magazin unten links, 2,67 / 3,10 s ([r-seitenwaffe](repertoire.md#r-seitenwaffe)).
  - **Von außen:** MD2-AN letzter Schuss → voll **92 Bilder (1,53 s)**, Körper nicht lesbar ([r-d2-hk-aussen](repertoire.md#r-d2-hk-aussen)); MD3-HD Wechsel + Teilnachladen 2 → 13 **100 Bilder** ([v-d2-hk-nachladen](repertoire.md#v-d2-hk-nachladen));
    Körper dabei **senkrecht rechts neben dem Kopf (+80 bis +90°)**, rechter Arm hoch, vor dem Zählersprung, danach Arme vor dem Körper ([v-d2-hk-koerper](repertoire.md#v-d2-hk-koerper), [O], Glitch wahrscheinlich).
- **Lücken:** Ablauf der Handkanone von außen ohne Glitch; Seitenwaffe von außen; ob die Außen-Handkanone einhändig lädt.

<a id="an-d2-nachladen-schrot"></a>
### D13 · Destiny 2 · Nachladen Schrotflinte (Einzelhülsen, Ego)

Quelle Ultraclocked Hawthorne (60/s, Showcase) · Messzeile [rl-d2-hawthorne-native](nachladen.md#rl-d2-hawthorne-native) · Gesamt **5,88 s (5,83–5,98) bis ruhig**, 7 Hülsen

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Beginn | 0 (322,283 s) | 0,00 s | – | Waffe verlässt die Hüftlage | [M] |
| 2 Öffnung zur Kamera | 7 (322,400 s) | 0,12 s | – | Ladeöffnung dreht zur Kamera | [M] |
| 3 Hülsen 1–7 | 36 → 260 (Hülse 1 322,883 s … Hülse 7 326,617 s) | 0,60–4,33 s | – | eine Hülse je 37–38 Bilder | [M] |
| 4 Repetieren | 323 (327,667 s) | 5,38 s | – | **ein** Repetieren erst nach der siebten Hülse | [M] |
| 5 Hüfte | 347 (328,067 s) | 5,78 s | – | zurück hüftähnlich | [M] |
| 6 Ruhig | 353 (328,167 s) | 5,88 s | – | ruhige Hüftlage, weiches Ende | [M] |

- **Schlüsselpose:** Ladeöffnung zur Kamera gedreht, Hülse für Hülse; Repetieren am Schluss.
- **Kurvenverlauf:** gezählt ist der Hülsentakt 37–38 Bilder bei 60/s (±1 je Marker); keine Kurve je Hülse.
- **Varianten:**
  - **Baligant:** 5 Hülsen im Takt 51–52 Bilder, bis ruhig 5,77 s ([rl-d2-baligant-native](nachladen.md#rl-d2-baligant-native)).
  - **Pumpflinte (WD-NIS):** Mündung ≈ 60° hoch, Hülsen **von unten**, Pumpen am Ende bei steiler Waffe; die Abschnitte zeigen nur 2–3 Hülsen, Teilladung 3,22–3,48 s ([r-pumpe](repertoire.md#r-pumpe)).
  - **Ego im Glitch, ohne Arme:** ≈ 27 Bilder (0,45 s) je Hülse ([v-d2-schrot-huelse](repertoire.md#v-d2-schrot-huelse), [M HUD]).
  - **Häkke-Schrotflinte mit Perk:** +3 je Zuführbewegung, 24 Bilder zwischen den Schritten – nur für diese Perk-Kombination ([rl-d2-shotgun-three-round-hud](nachladen.md#rl-d2-shotgun-three-round-hud)).
- **Lücken:** **von außen nicht gefunden** ([repertoire › 5](repertoire.md#5-offen-und-nicht-messbar)); Normaltempo des Hawthorne-Clips über eine Uhr.

<a id="an-d2-nachladen-sniper"></a>
### D14 · Destiny 2 · Nachladen Scharfschützengewehr (Ego)

Quelle Ultraclocked Far Future (60/s, Showcase, aus der Hüfte) · Messzeile [rl-r-h01](nachladen.md#rl-r-h01) · Gesamt **2,18 s (2,12–2,25) bis ruhig**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Beginn | 0 (15,867 s) | 0,00 s | – | – | [M] |
| 2 Magazin heraus | 17 (16,150 s) | 0,28 s | – | Luftspalt sichtbar | [M] |
| 3 Magazin ein | 42 (16,567 s) | 0,70 s | – | – | [M] |
| 4 Kammer | 72 (17,067 s) | 1,20 s | – | Griff am Kammerstängel | [M] |
| 5 Hüfte | 124 (17,933 s) | 2,07 s | – | – | [M] |
| 6 Ruhig | 131 (18,050 s) | 2,18 s | – | Ende der großen Rückkehrbewegung | [M] |

- **Schlüsselpose:** Magazin unten heraus bei senkrechter Waffe ([r-sniper](repertoire.md#r-sniper), WD-NIS 2,27 / 2,45 s).
- **Kurvenverlauf:** gezählt nur die Marker oben (±1); keine Kurve.
- **Varianten:** aus dem Zielfernrohr 2,23 s, enthält das Verlassen der Zielachse ([rl-r-h02](nachladen.md#rl-r-h02)); Ego-Katalog 5 Abschnitte 2,12–3,55 s ([repertoire › 3.1](repertoire.md#31-destiny-2--nachladen-je-waffentyp-ego)).
  Scharfschütze von außen nur in der Hand an der rechten Schulter, **ohne Nachladen** ([v-d2-sniper-hand](repertoire.md#v-d2-sniper-hand), [O] 30/s).
- **Lücken:** Nachladen von außen; die Power-Waffe mit Magazin 3 (112 Bilder am HUD) ist nach Typ nicht bestimmbar ([v-d2-power-nachladen](repertoire.md#v-d2-power-nachladen)).

<a id="an-d2-nachladen-fusion"></a>
### D15 · Destiny 2 · Nachladen Fusions- und Linearfusionsgewehr (Batterie, Ego)

Quelle Ultraclocked Cartesian Coordinate (60/s, Showcase) · Messzeile [rl-d2-cartesian-native](nachladen.md#rl-d2-cartesian-native) · Gesamt **1,92 s (1,88–1,98) bis ruhig**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Beginn | 0 (161,317 s) | 0,00 s | – | Waffe verlässt die Hüftlage | [M] |
| 2 Batterie ab | 19 (161,633 s) | 0,32 s | – | Batterie sichtbar vom Schacht getrennt | [M] |
| 3 Neue Batterie | 57 → 60 (162,267 → 162,317 s) | 0,95–1,00 s | – | vor dem Schacht → sitzt | [M] |
| 4 Hand löst | 71 (162,500 s) | 1,18 s | – | – | [M] |
| 5 Schlag | 85 (162,733 s) | 1,42 s | – | **Handballenschlag gegen die Seite** | [M] |
| 6 Hüfte | 104 (163,050 s) | 1,73 s | – | – | [M] |
| 7 Ruhig | 115 (163,233 s) | 1,92 s | – | weiches Ende | [M] |

- **Schlüsselpose:** Batterie seitlich am Schacht, danach der Handballenschlag.
- **Kurvenverlauf:** gezählt nur die Marker oben; keine Kurve.
- **Varianten:** **Shock and Awe** gleiche Figur, 2,87 s bis ruhig ([rl-d2-shock-awe-native](nachladen.md#rl-d2-shock-awe-native)); **Threaded Needle** (Linear): Magazin ein +1,53 s, tiefer Halt,
  ruhig 3,30 s ([rl-r-h04](nachladen.md#rl-r-h04)); WD-NIS Fusion/Linear: Mündung steil hoch, Batterie seitlich, Schlag; zwei Abschnitte 2,80 und 3,63 s bis ruhig ([r-fusion](repertoire.md#r-fusion)).
- **Lücken:** von außen nicht gefunden; die orange Modellanzeige ist kein HUD-Zähler.

<a id="an-d2-nachladen-werfer"></a>
### D16 · Destiny 2 · Nachladen Werfer (Granatwerfer, Raketenwerfer) – Ego und von außen

Quellen Ego WD-NIS und Ultraclocked Prospector (60/s); außen MD3-IG (58–60/s), MD4-AN (60/s) · Messzeilen [r-rakete](repertoire.md#r-rakete), [r-granat](repertoire.md#r-granat),
[rl-r-h05](nachladen.md#rl-r-h05), [v-d2-rl-nachladen](repertoire.md#v-d2-rl-nachladen), [v-d2-rl-zieh](repertoire.md#v-d2-rl-zieh), [v-d2-rl-koerper](repertoire.md#v-d2-rl-koerper),
[v-d2-gl-zieh](repertoire.md#v-d2-gl-zieh), [v-d2-gl-koerper](repertoire.md#v-d2-gl-koerper) · Ego Werfer **2,85–3,72 s** (Median 3,33, 6 Abschnitte); Raketenwerfer außen am HUD **169 Bilder**

**Ego, Prospector (schwerer Trommelgranatwerfer, Exotic):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Beginn | 0 (14,267 s) | 0,00 s | – | Start überlappt den Schussrücklauf | [M] |
| 2 Trommel offen | 14 (14,500 s) | 0,23 s | – | – | [M] |
| 3 Magazin heraus | 47 (15,050 s) | 0,78 s | – | – | [M] |
| 4 Magazin ein | 118 (16,233 s) | 1,97 s | – | – | [M] |
| 5 Hüfte | 265 (18,683 s) | 4,42 s | – | – | [M] |
| 6 Ruhig | 277 (18,883 s) | 4,62 s | – | – | [M] |

- **Raketenwerfer (Ego, legendär):** quer, Rakete von oben, **171 Bilder (2,85 s)** von n 11998 bis ruhig n 12169; zweite Form steil hoch 3,72 s ([r-rakete](repertoire.md#r-rakete)).
- **Granatwerfer (Ego):** Kipplauf – Hülse fällt, Hand setzt von unten ein; schwerer Werfer mit **Revolvertrommel** (6 Kammern seitlich heraus, Waffe senkrecht) 2,75 / 3,13 s; übrige 3,03–3,47 s ([r-granat](repertoire.md#r-granat)).
- **Von außen am HUD:** Raketenwerfer Schuss → voll **169 Bilder (2,82 s)** (n 5452 → 5621), Wechsel leer → geladen 108 Bilder ([v-d2-rl-nachladen](repertoire.md#v-d2-rl-nachladen), [v-d2-rl-zieh](repertoire.md#v-d2-rl-zieh));
  Granatwerfer (Magazin 1) Wechsel leer → geladen **73 bzw. 58 Bilder** ([v-d2-gl-zieh](repertoire.md#v-d2-gl-zieh)).
- **Von außen am Körper [O]:** Raketenwerfer in Glitch-Haltung – Rohr senkrecht vor der rechten Schulter, Mündung oben, Beginn und Ende nicht abgrenzbar ([v-d2-rl-koerper](repertoire.md#v-d2-rl-koerper));
  Granatwerfer ≈ waagrecht an der rechten Seite auf Brusthöhe, keine steile Phase sichtbar ([v-d2-gl-koerper](repertoire.md#v-d2-gl-koerper)).
- **Schlüsselposen:** Ego Raketenwerfer quer mit Rakete von oben; Ego Trommelwerfer Trommel offen.
- **Kurvenverlauf:** gezählt nur die Marker; keine Kurve.
- **Varianten:** zweiter Prospector-Wechsel 4,48 s ([rl-r-h06](nachladen.md#rl-r-h06)).
- **Lücken:** Körperablauf von außen ohne Glitch; die Phasenzeiten zwischen Beginn und Ende beim Raketenwerfer.

<a id="an-d2-nachladen-mg"></a>
### D17 · Destiny 2 · Nachladen Maschinengewehr (Deckel und Gurt, Ego)

Quelle Ultraclocked Shattered Cipher (60/s, Showcase, Mai 2021) · Messzeile [rl-r-h03](nachladen.md#rl-r-h03) · Gesamt **4,87 s (4,80–4,93) bis ruhig**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Beginn | 0 (11,800 s) | 0,00 s | – | – | [M] |
| 2 Deckel auf | 38 (12,433 s) | 0,63 s | – | – | [M] |
| 3 Trommel hoch | 79 (13,117 s) | 1,32 s | – | – | [M] |
| 4 Gurt | 102 (13,500 s) | 1,70 s | – | – | [M] |
| 5 Deckel zu | 167 (14,583 s) | 2,78 s | – | – | [M] |
| 6 Seitliche Hand | 214 (15,367 s) | 3,57 s | – | – | [M] |
| 7 Hüfte | 265 (16,217 s) | 4,42 s | – | – | [M] |
| 8 Ruhig | 292 (16,667 s) | 4,87 s | – | – | [M] |

- **Schlüsselpose:** Waffe **flach quer**, Deckel senkrecht hochgeklappt ([r-mg](repertoire.md#r-mg)).
- **Kurvenverlauf:** gezählt nur die Marker; keine Kurve.
- **Varianten:** WD-NIS MG mit Deckel und Gurt 5,20 / 5,47 s, MG mit Seitenkasten 3,88 / 4,23 s ([r-mg](repertoire.md#r-mg)).
- **Lücken:** von außen nicht gefunden; die Quelle von 2021 belegt keine heutigen MG-Regeln.

<a id="an-d2-wechsel"></a>
### D18 · Destiny 2 · Waffenwechsel: Wegstecken, leere Sicht, Ziehen (Ego) und was außen zu sehen ist

Quellen Ego DFP und weitere (60/s), außen H-CT, MD3-HD/IG/LA · Messzeilen [sw-d01](wechsel.md#sw-d01), [sw-h01](wechsel.md#sw-h01), [sw-h02](wechsel.md#sw-h02), [sw-d05](wechsel.md#sw-d05),
[a-h-wechsel](aussenansicht.md#a-h-wechsel), [v-d2-wechsel-koerper](repertoire.md#v-d2-wechsel-koerper) · Beispiel Scoutgewehr → Schrotflinte **40 Bilder** bis zur ersten hüftähnlichen Passage

**Ego, Scoutgewehr → Schrotflinte ([sw-d01](wechsel.md#sw-d01)):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Wegstecken | 0 → 11 (f27422 → f27433, letztes Bild mit alter Waffe) | 0,00–0,18 s | – | alte Waffe verlässt das Bild (12 Bilder) | [M] |
| 2 Leere Sicht | 12 → 25 (f27434 → f27447) | 0,20–0,42 s | – | keine Waffe im Bild (14 Bilder) | [M] |
| 3 Ziehen | 26 → 40 (f27448 → f27462) | 0,43–0,67 s | – | neue Waffe bis zur ersten hüftähnlichen Passage (14 Bilder) | [M] |

- **Spannen aus sieben Wechseln** ([wechsel › 4](wechsel.md#4-muster)): Wegstecken 5–16 Bilder, leere Sicht 4–18 Bilder, Ziehen bis zur ersten Passage 4–14 Bilder bei kurzen Waffen.
  Raketenwerfer und Gewehr ziehen **direkt in ADS** ohne Hüftpassage (17–18 bzw. 31 Bilder bis zur Pose; [sw-h01](wechsel.md#sw-h01), [sw-h02](wechsel.md#sw-h02)).
- **Schlüsselpose:** erste hüftähnliche Passage; danach Überschwingen von 8–10 pp in drei gemessenen Fällen – „hüftähnlich“ ist kein Endpunkt.
- **Kurvenverlauf:** gezählt die Phasengrenzen; nach dem Ziehen nach Menüschnitt folgen bis ruhig weitere 16–37 Bilder (z. B. Bad News +19, [sw-d05](wechsel.md#sw-d05)).
- **Von außen:** am HUD 3–4 Bilder Blende, am Körper **nicht abgrenzbar** (dunkel bzw. von hinten; [v-d2-wechsel-koerper](repertoire.md#v-d2-wechsel-koerper)); H-CT vom HUD-Wechsel bis zum ersten Schuss
  **21 Bilder (0,35 s ±2)** – obere Grenze fürs Ziehen, am Körper von einer Explosion verdeckt ([a-h-wechsel](aussenansicht.md#a-h-wechsel)). Werfer von außen am HUD: [D16](#an-d2-nachladen-werfer).
- **0.46 am HUD:** Blende **4–6 Bilder** in fünf Wechseln zwischen Primär-, Spezial- und Power-Waffe ([v-d2-kc-tb-wechsel-hud](repertoire.md#v-d2-kc-tb-wechsel-hud)); Wechsel auf die leere
  Primärwaffe plus Nachladen **80 Bilder** ab Blendenbeginn ([v-d2-kc-tb-wechsel-nachladen](repertoire.md#v-d2-kc-tb-wechsel-nachladen)). Am Körper auch hier nicht abgrenzbar.
- **0.47 am HUD:** Blende **4–7 Bilder** in vier weiteren Wechseln ([v-d2-pr1-wechsel](repertoire.md#v-d2-pr1-wechsel), [v-d2-pr2-wechsel](repertoire.md#v-d2-pr2-wechsel)); ein verstautes Rückenobjekt
  springt einmal ein Bild vor der Blende um und bleibt dann stehen – keine Ziehbewegung.
- **Varianten:** Schwert: Einstieg und Ausstieg sind Kamerawechsel ([D09](#an-d2-schwert), [sw-h06](wechsel.md#sw-h06)).
- **Lücken:** Ziehen und Wegstecken **am Körper von außen** (kein Fenster ohne Verdeckung).

<a id="an-d2-lauf"></a>
### D19 · Destiny 2 · Lauf von hinten (Titan, Warlock): Takt und Arme

Quellen H-CC (59,94/s, Bug, Titan, Waffe auf dem Rücken), D-HG (60/s, Titan mit Schwert), D-JV (57,8/s, Warlock) · Messzeilen [a-m-takt](aussenansicht.md#a-m-takt),
[a-s-titan-lauf](aussenansicht.md#a-s-titan-lauf), [a-s-titan-hub](aussenansicht.md#a-s-titan-hub), [a-g-d2-lauf](aussenansicht.md#a-g-d2-lauf), [a-m-lauf-scout](aussenansicht.md#a-m-lauf-scout) ·
Zyklus **35,1 Bilder (0,585 s) = 3,41 Schritte/s** [M, vorläufig]

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| Zyklus (Titan, H-CC) | 0 → 35 / 70 / 105 / 141 (n 3560 / 3595 / 3630 / 3665 / 3701) | Zyklen 35 / 35 / 35 / 36 Bilder | ganze Figur an fester Vorlage, vier Zyklen | Langwaffe auf dem Rücken | [M, vorläufig] |
| Auf und Ab (Titan, D-HG) | Hochpunkte im Abstand 16–18 Bilder | – | **ein Ausschlag je Schritt** senkrecht, **einer je Zyklus** seitlich (≈ 35 Bilder) | – | [O] |
| Haltung (Titan, D-HG, [a-s-titan-haltung](aussenansicht.md#a-s-titan-haltung)) | n 4260 | – | hinterer Fuß schwingt mit der Sohle zur Kamera bis etwa Kniehöhe, Schultern rollen | Ellbogen stark gebeugt und seitlich abstehend – **zum gezogenen Schwert** gehörig | [O] |

- **Schlüsselposen:** nicht abgrenzbar (Spiegelpose nach ≈ 17 Bildern nur als flache Spitze, [a-s-titan-lauf](aussenansicht.md#a-s-titan-lauf)).
- **Kurvenverlauf:** gezählt die Zykluslänge (oben); die Hubgröße ist kein Messwert (grob 10–20 px senkrecht bei 300 px Figurhöhe, NCC unter der Schwelle).
- **Varianten:** Titan mit Schwert 35,1 Bilder = 3,42 Schritte/s ([a-s-titan-lauf](aussenansicht.md#a-s-titan-lauf), vorläufig); Warlock 3,2–3,3 Schritte/s, Robe verdeckt die Beine ([a-g-d2-lauf](aussenansicht.md#a-g-d2-lauf), vorläufig, Normaltempo belegt);
  Titan im Turm: kleiner Armschwung, Arme leicht gebeugt neben dem Körper, Oberkörper ruhig ([a-s-titan-turm](aussenansicht.md#a-s-titan-turm), [O]); Lauf mit Scout in der Hand: Waffe vorn an der rechten Schulter ≈ 32° ([a-m-lauf-scout](aussenansicht.md#a-m-lauf-scout)).
- **Lücken:** Lauf gegen Sprint (keine Eingabeanzeige); Schrittlänge, Fußaufsatz, Kniehub; Gehen; Sprinthaltung mit Waffe.

<a id="an-d2-halteposen"></a>
### D20 · Destiny 2 · Halteposen je Körperpose (von außen)

Keine Phasen – Einzelposen aus den Messzeilen. Winkel zur Waagrechten, wo nicht anders genannt.

| Körperpose | Haltung | Winkel / Maß | Status | Messzeile |
|---|---|---|---|---|
| Stand im Nav-Modus (Titan) | Hände leer, Langwaffe schräg auf dem Rücken, oberes Ende rechts über der Schulter | 54°, 0,65 KH | [M] | [a-h-ruecken](aussenansicht.md#a-h-ruecken) |
| Kampf, verstaute zweite Waffe (Warlock) | aktive Waffe in der Hand, schwere Waffe zugleich auf dem Rücken | 59°, ≤ 0,91 KH | [M] | [a-h-ruecken-ct](aussenansicht.md#a-h-ruecken-ct) |
| Rücken, PvE / PvP | Langwaffe auf dem Rücken | 48° bzw. ≈ 58° | [M] | [a-h-ruecken-nc](aussenansicht.md#a-h-ruecken-nc) |
| Feuern, Langwaffe | vorn an der rechten Schulter, Mündung zum Fadenkreuz, rechter Ellbogen seitlich abgespreizt; Mündungsfeuer auf Kopf-/Kinnhöhe | – | [O]/[M Lage] | [a-h-feuern](aussenansicht.md#a-h-feuern) |
| Lauf mit Scout (Warlock) | vorn an der rechten Schulter, Mündung neben dem Kopf; schwere Waffe steil links am Rücken | ≈ 32°; Rücken ≈ 77° | [M] | [a-m-lauf-scout](aussenansicht.md#a-m-lauf-scout) |
| Handkanone im Anschlag, Hocke (Jäger, Sicht eines zweiten Spielers) | Arme fast gestreckt, linke Hand stützt unter/um die rechte | ≈ 11° nach unten (Kamera von oben) | [M Lage], 30/s | [a-h-hk-beidhaendig](aussenansicht.md#a-h-hk-beidhaendig) |
| Menü-Pose (Jäger / Warlock) | Jäger: schräg aufrecht vor der rechten Schulter, linke Hand hängt; Warlock: gesenkt einhändig an der Hüfte, linke Hand erhoben | ≈ 54° / −44 bis −48° | [M] | [a-h-menue](aussenansicht.md#a-h-menue) |
| Emote „Gun Flip“ | einhändig von unten am Griff, Arm fast gestreckt, Hände 0,54 KH auseinander | ≈ 25° | [M] | [a-h-emote](aussenansicht.md#a-h-emote) |
| Schwere Waffe auf der Schulter (Turm) | diagonal auf der linken Schulter | 24° gegen die Senkrechte, ≈ 0,8–0,9 KH | [M] | [a-d2-schulter](aussenansicht.md#a-d2-schulter) |
| Glitch-Diagonale (Trageform, kein Anschlag) | Gehäuse auf der rechten Schulter, Lauf diagonal zur linken Hüfte bzw. nach vorn-unten | 31–48° | [M Winkel] | [a-h-trage](aussenansicht.md#a-h-trage) |
| Kurzwaffe verstaut (Titan) | waagrecht quer über dem unteren Rücken | – | [O] | [v-d2-kreuz-verstaut](repertoire.md#v-d2-kreuz-verstaut) |
| Schwert, Stand / Hocke / Rutschen | senkrecht in der rechten Hand | < 1° Abweichung in der Hocke | [M Lage] | [v-d2-rb-schwert](repertoire.md#v-d2-rb-schwert), [r-rutschen-vorn](repertoire.md#r-rutschen-vorn) |
| Schwert, Titan (Lament) | schräg vor dem Körper, Griff rechts unten auf Bauchhöhe | ≈ 58° | [M Winkel] | [r-schwert-titan](repertoire.md#r-schwert-titan) |
| Super-Waffe Arc Staff | beidhändig quer, links oben nach rechts unten | ≈ 25° | [M Lage] | [r-arcstaff](repertoire.md#r-arcstaff) |
| Rutschen mit Langwaffe | beidhändig vor der Brust | ≈ −30 bis −40° | [O] 30/s | [v-d2-rutschen-waffe](repertoire.md#v-d2-rutschen-waffe) |

- **Lücken:** Sprinthaltung und Hüfthaltung mit Feuerwaffe von außen; Haltung im Ducken mit sichtbarer Waffe (beim Titan verdeckt, Projektionen beim Kameraschwenk ≈ −22° / ≈ −54° sind kein Haltungswinkel,
  [v-d2-titan-hocke-waffe](repertoire.md#v-d2-titan-hocke-waffe)); im Turm sind Waffen stets verstaut ([LESSONS](LESSONS.md)).

## 2. The Division 2

<a id="an-dv-deckung"></a>
### V01 · The Division 2 · Einrasten in die Deckung und Höhen in der Deckung

Quellen MV-TM (57–60/s in den Messfenstern, linkes Teilbild), MV-LG (Fenster 52–60/s) · Messzeilen [r-dv-deckung](repertoire.md#r-dv-deckung), [r-dv-einrasten](repertoire.md#r-dv-einrasten),
[repertoire › 3.4](repertoire.md#34-waffenhaltung-je-körperpose) · Einrasten **22 Bilder (0,37 s) ±3** [M, vorläufig]; Hocke **0,64 KH**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Abbremsen → ruhige Hocke (Auto) | 0 → 22 (n 25748 → 25770) | 0,00–0,37 s | Abbremsen → ruhige Hocke; Figur ≈ 25 % H, Kamera dreht mit | – | [M, vorläufig] wie in der Messzeile, Quelle abschnittsweise 52–60/s |
| 2a Hoch an der Barrikade | n 5494 | – | aufrecht, Bezug **1,0 KH** (59 pp) | schräg vor der Hüfte −45°, rechte Hand am Griff, linke am Handschutz | [M] |
| 2b Seitlich am Pfeiler | n 6456 / 6500 | – | angelehnt **0,92 KH** | senkrecht dicht am Körper ≈ −90°, beidhändig | [M] |
| 2c Niedrig (Hocke) | n 5650 | – | **0,64 KH** (±0,05; Koordinator 0,63) | vor dem Oberschenkel ≈ −35° (Verlauf n 5630–5670 −25 bis −38°), beidhändig | [M] |
| 2d Niedrig, Bereitschaft (Präzisionsgewehr) | MV-AB n 9120 | – | – | steil vor Brust und Gesicht ≈ +70° | o. M., ein Beispiel |

- **Schlüsselposen:** drei Höhenstufen 1,0 / 0,92 / 0,64 KH; die Mündung zeigt in Ruhe nach unten, in Bereitschaft nach oben.
- **Kurvenverlauf:** gezählt nur Abbremsen → Hocke (22 Bilder, ±3); kein Verlauf.
- **Varianten:** Nachladen in niedriger Deckung (kniend, Waffe ≈ −30°, Talente, 50/s, [O]) – [r-dv-nachladen-deckung](repertoire.md#r-dv-nachladen-deckung); Pistole in der Deckung: [V10](#an-dv-nachladen-seitenwaffe).
- **Lücken:** Einrasten in hohe Deckung, Hervorkommen zum Zielen, Blindfeuer; freies Ducken gibt es in keiner der neun Quellen (als Spielregel unbelegt).

<a id="an-dv-c2c"></a>
### V02 · The Division 2 · Deckung zu Deckung (geduckter Lauf)

Quelle MV-TM (57–60/s in den Messfenstern) · Messzeilen [r-dv-c2c](repertoire.md#r-dv-c2c), [r-dv-geduckt](repertoire.md#r-dv-geduckt), [r-dv-deckung](repertoire.md#r-dv-deckung) ·
Gesamt **78 Bilder (1,30 s) ±2**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Hohe Deckung verlassen | 0 (n 5548) | 0,00 s | – | – | [M] |
| 2 Geduckter Lauf | 0 → 78 | – | Lage aus einem **anderen** Lauf (MV-TM n 6404, seitlich): Rumpf **≈ 45° vorgeneigt**, Kopf vor den Hüften, Knie tief; der Lauf n 5548–5626 selbst ist in der Messzeile nicht beschrieben | Gewehr tief zweihändig ≈ −50° | [M Lage] |
| 3 Ruhige Hocke in niedriger Deckung | 78 (n 5626) | 1,30 s | Hocke (0,64 KH, V01) | – | [M] |

- **Schlüsselpose:** geduckter Lauf mit ≈ 45° vorgeneigtem Rumpf und tiefer Waffe.
- **Höhe beim Losgehen:** **0,83 KH** am Bild n 5520 ([r-dv-deckung](repertoire.md#r-dv-deckung)); die Messzeile nennt dieses Bild vor dem Startmarker n 5548 – wie die beiden Marker zusammenhängen, sagt sie nicht.
- **Kurvenverlauf:** gezählt nur Start → Ende; kein Verlauf.
- **Varianten:** Nachladen der Pistole beim Deckungswechsel: Deckung verlassen 15, neu hocken 33 Bilder nach dem letzten Schuss, Füllung trotzdem nach 94 Bildern
  ([v-dv-93r-wechsel](repertoire.md#v-dv-93r-wechsel); Marker im JSON-Eintrag „Nachladen in Bewegung (Deckungswechsel)“).
- **Lücken:** Strecke (Lauf von der Kamera weg), Takt des geduckten Laufs, Haltung von vorn.

<a id="an-dv-rolle"></a>
### V03 · The Division 2 · Ausweichrolle (aus der Deckung, aus dem Lauf)

Quellen MV-AB (59/s im Fenster), V-DS (50–59/s) · Messzeilen [r-dv-rolle](repertoire.md#r-dv-rolle), [a-g-rolle](aussenansicht.md#a-g-rolle) · bis Boden **18–28 Bilder**, bis Hocke **28–48 Bilder**, je nach Start

| Phase | aus der Deckung (Bild) | aus dem Lauf (Bild) | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Absprung | 0 (n 3117) | 0 (n 3335) | waagrechter Hechtsprung | Waffe bleibt am Rucksack | [M] |
| 2 Boden | 28 (n 3145), Hände/Schulter am Boden | 18 (n 3353) | Überschlag | Hände stützen | [M] |
| 3 Hocke | 48 (n 3165), 0,80 s | 28 (n 3363), 0,47 s | – | – | [M] |
| 4 Aufrecht | 54 | – | – | – | [M] |

- **Schlüsselposen:** waagrechter Hechtsprung → Überschlag → Hocke.
- **Kurvenverlauf:** gezählt die Phasengrenzen (±2); die Dauer hängt vom Start ab – aus dem Lauf ist der Weg bis zum Boden 10 Bilder kürzer.
- **Varianten:** Bestand V-DS 22 Bilder bis Boden, 38 bis Hocke hinter der Kiste ([a-g-rolle](aussenansicht.md#a-g-rolle)) – liegt zwischen beiden Fällen.
- **Lücken:** Strecke in KH (kein Weltmaßstab), Richtung zur Kamera.

<a id="an-dv-hindernis"></a>
### V04 · The Division 2 · Über Hindernisse: Mauersprung, Geländer, Vault, Hochziehen

Quellen MV-AB (59–60/s in 87–99 und 106–113 s; 30/s für Hochziehen), MV-SH · Messzeilen [r-dv-mauer](repertoire.md#r-dv-mauer), [r-dv-gelaender](repertoire.md#r-dv-gelaender),
[r-dv-hochziehen](repertoire.md#r-dv-hochziehen) · Mauer: Landung **≈ 66 Bilder ab der Krone**, danach Hocke +18 oder Abrollen +48

**Mauersprung (MV-AB, geteiltes Bild, zwei Spieler):**

| Phase | Bild (n) | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Hände auf der Mauer | n 6487–6490 | – | – | Hände auf der Mauer | [M] |
| 2 Oben | n 6499–6505 | – | – | – | [M] |
| 3 Luft | bis n ≈ 6556 | – | laufende Beine | Arme seitlich ausgestreckt | [M] |
| 4 Landung | n ≈ 6556 (≈ 66 Bilder ab Krone) | – | links: Hocke; rechts: Abrollen | – | [M] |
| 5 Aufrecht | links Landung + 18, rechts Landung + 48 | – | – | – | [M] |

- **Schlüsselposen:** Hände auf der Krone → Luftphase mit seitlich ausgestreckten Armen → Hocke oder Rolle.
- **Kurvenverlauf:** gezählt die Phasengrenzen; kein Verlauf.
- **Varianten:**
  - **Hinabspringen über Geländer:** Hand aufs Geländer, Beine darüber, Fall mit hängenden Beinen, Landung aufrecht, ≈ 32 Bilder (±3) ([r-dv-gelaender](repertoire.md#r-dv-gelaender), [M, vorläufig]).
  - **Hochziehen an der Mauerkrone:** beide Hände auf der Krone, ein Knie hoch ([r-dv-hochziehen](repertoire.md#r-dv-hochziehen), [O] 30/s).
  - **Vault:** Gewehr senkrecht in der rechten Hand, Mündung oben ([r-dv-hochziehen](repertoire.md#r-dv-hochziehen), MV-SH, [O]). 0.48 durch ein Schaufenster mit Magazin-Schrot (FW-HO, 59/s):
    rechte Hand stützt **leer** auf der Fensterbank, Langwaffe diagonal über dem Rucksack, Hand an der Bank → drüben **≈ 24–28 Bilder** ([v-dv-fw3-vault](repertoire.md#v-dv-fw3-vault), [O]).
  - **Fall aus großer Höhe:** Landung in tiefer Hocke, dann Rolle oder Bauchlage ([r-dv-hochziehen](repertoire.md#r-dv-hochziehen), [O] 30/s).
- **Lücken:** Die Lesart „weiche gegen harte Landung“ beim Mauersprung ist ohne Sprechertext nicht gesichert; Höhe der Mauer; Vault-Dauer nur [O] (Kamera dreht mit); ob die Waffe beim Vault in der Hand bleibt, unterscheidet sich zwischen den Beispielen.

<a id="an-dv-seil"></a>
### V05 · The Division 2 · Seil und Leiter klettern

Quelle V-HC (60/s ab 7,9 s, PvP) · Messzeile [v-dv-seil](repertoire.md#v-dv-seil) · Gesamt **240 Bilder (4,0 s)**, Marker ±6

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Abheben | 0 (n ≈ 604) | 0,00 s | Arme hoch | **beide Langwaffen bleiben am Rucksack** | [M] Dauer, [O] Form |
| 2 Klettern | 0 → ≈ 160–168 | – | Beine angezogen; Fußhübe 16–32 Bilder ohne festen Takt (vorläufig) | Hände über dem Kopf | [O] |
| 3 Hand an der Kante | ≈ 160–168 (n ≈ 764–772) | ≈ 2,7 s | – | – | [M] Dauer |
| 4 Hochziehen | 208 → 236 (n 812–840) | – | über die Kante | – | [O] |
| 5 Auf dem Dach | 240 (n ≈ 844) | 4,0 s | – | – | [M] Dauer |

**Leiter hinauf (FW-NR, 59,6/s, 0.48, [v-dv-fw2-leiter](repertoire.md#v-dv-fw2-leiter)):** gesamt **156 Bilder (2,60 s)** ±4

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Arm hoch | 0 (n 11246 ±2) | 0,00 s | – | rechter Arm hoch | [M] Dauer |
| 2 Hand an der Leiter | 6 (n ≈ 11252) | 0,10 s | Knie hoch bei 10 (n 11256) | **keine Waffe in der Hand**, Langwaffen am Rucksack | [M] Marker, [O] Form |
| 3 Klettern | 6 → 138 | – | – | Hände an Holmen und Sprossen | [O] |
| 4 Haltebügel | 138 → 144 (n 11384–11390) | 2,30–2,40 s | – | beide Hände an den Haltebügeln | [O] |
| 5 Über die Kante | 147 → 153 (n 11393–11399) | – | Körper über die Kante | – | [O] |
| 6 Aufrecht auf dem Dach | 156 (n 11402 ±3) | 2,60 s | Gehen ab 159 | – | [M] Dauer |

- **Schlüsselpose:** Seil: Hände über dem Kopf, Beine angezogen; Leiter: Hände an den Holmen, oben an den Haltebügeln.
- **Kurvenverlauf:** gezählt nur Abheben, Kante und Dach (±6) bzw. Arm hoch und Dach (±4); kein Takt.
- **Lücken:** Höhe des Seils und der Leiter (kein Maßstab), Takt der Hände, Leiter hinab.

<a id="an-dv-lauf-wende"></a>
### V06 · The Division 2 · Lauf, Sprint und Wende mit Anschlag

Quellen V-DZ (Twitch-Clip, 60/s), MV-AB (59–60/s abschnittsweise) · Messzeilen [a-dv-wende](aussenansicht.md#a-dv-wende), [a-dv-sprint](aussenansicht.md#a-dv-sprint), [a-dv-aim](aussenansicht.md#a-dv-aim),
[r-dv-takt](repertoire.md#r-dv-takt) · Wende bis Laufschritt **12 Bilder (0,20 s) ±1**

**Richtungswechsel 180° mit Anschlag (fremder Agent):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Sprint nach links | 0 (f926) | 0,00 s | Oberkörper vorgeneigt | Gewehr tief vor dem Bauch, Mündung 30–45° unter der Waagrechten | [M] |
| 2 Frontal | 3 (f929) | 0,05 s | – | – | [M] |
| 3 Silhouette steht | 4 → 7 (f930–f933) | 0,07–0,12 s | steht 4 Bilder | – | [M] |
| 4 Anschlag | 9 (f935) | 0,15 s | – | **Waffe waagrecht nach rechts angelegt** | [M] |
| 5 Laufschritt nach rechts | 12 (f938) | 0,20 s | Beine im Laufschritt | – | [M] |

- **Schlüsselposen:** Sprint mit tiefer Waffe → Stand frontal → waagrechter Anschlag zur neuen Seite.
- **Kurvenverlauf:** gezählt die Phasengrenzen (Zuarbeit, Koordinator am Bogen jedes 3. Bilds ±3 nachgeprüft).
- **Varianten:** Lauf von hinten: Zyklus ≈ 36–37 Bilder ≈ 3,3 Schritte/s, nur 3 Zyklen ([r-dv-takt](repertoire.md#r-dv-takt), vorläufig); Zielen im Laufen: Waffe angelegt 15–20° unter der
  Waagrechten, Beine und Waffe ohne Gierversatz (≈ 0° ±10°) ([a-dv-aim](aussenansicht.md#a-dv-aim)).
- **Lücken:** Sprint gegen Lauf nicht trennbar (keine Eingabeanzeige), Sprinttakt, Schrittlänge.

<a id="an-dv-nachladen-magazin"></a>
### V07 · The Division 2 · Nachladen Magazinwaffen (MP, Sturmgewehr, Gewehr, Magazin-LMG, Magazin-Schrot, SR-1)

Quelle OrcCorp-Showcases V-OC1–3 (60/s, Schießstand, Basiswaffen, Talente unbekannt) · Messzeilen in [repertoire › 3.3](repertoire.md#33-the-division-2--nachladen-je-waffenklasse-dritte-person) ·
Start = Kamera und Figur verlassen den Anschlag (±2), Ende = HUD springt (±1); **das Ende der Körperanimation ist in den Showcases nicht sichtbar** – einmal seit 0.48 im Kampf (FW-NR, unten)

**Ablauf, Beispiel FAMAS 2010 ([r-dv-famas](repertoire.md#r-dv-famas)):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Start | 0 (n 881) | 0,00 s | Figur verlässt den Anschlag | – | [M] |
| 2 Steile Haltung | – | – | Figur geht dabei weg | Waffe **steil vor der rechten Schulter, Mündung oben** | [M Lage] |
| 3 HUD | 90 (n 971, Reserve 714 → 678) | 1,50 s | Nachladen läuft beim Weggehen weiter | – | [M] |

**Dauer bis HUD je Waffe:**

| Waffe | bis HUD | Haltung | Messzeile |
|---|---|---|---|
| MP Converted SMG-9 | 72 Bilder (1,20 s) | aufrecht vor der rechten Schulter, linke Hand am Magazin | [r-dv-smg9](repertoire.md#r-dv-smg9) |
| MP MP5-N | 83 Bilder (1,38 s) | schräg ≈ 60°, dann aufrecht neben dem Kopf | [r-dv-mp5](repertoire.md#r-dv-mp5) |
| Sturmgewehr FAMAS 2010 | 90 Bilder (1,50 s) | steil vor der rechten Schulter | [r-dv-famas](repertoire.md#r-dv-famas) |
| Gewehr SOCOM M1A | 113 Bilder (1,88 s) | fast senkrecht ≈ 80°, linke Hand unten am Schacht | [r-dv-socom](repertoire.md#r-dv-socom) |
| LMG Classic RPK-74 | 117 Bilder (1,95 s); zurück in den Anschlag +137 | senkrecht ≈ 85° rechts neben dem Kopf (n 1997), linke Hand am Schacht | [r-dv-rpk](repertoire.md#r-dv-rpk) |
| Magazin-Schrot ACS-12 | 93 Bilder (1,55 s) | steil ≈ 75° rechts neben dem Kopf, Hände verdeckt; Start ohne Pause nach dem letzten Schuss | [r-dv-acs](repertoire.md#r-dv-acs) |
| Magazin-Schrot Tactical SASG-12 K | 113–122 Bilder (1,9–2,0 s), bereit 147 | Lauf fast senkrecht ≈ 85° vor der rechten Schulter | [r-dv-sasg](repertoire.md#r-dv-sasg) |
| Magazin-Schrot Black Market SASG-12 S | 128 Bilder (2,13 s), bereit 153 | ≈ 85° | [r-dv-sasg-s](repertoire.md#r-dv-sasg-s) |
| Präzisionsgewehr SR-1 | 136 Bilder (2,27 s) | fast senkrecht ≈ 84° vor der rechten Schulter | [r-dv-sr1](repertoire.md#r-dv-sr1) |

**Ablauf mit Ende, Langwaffe Magazin 42 im Stand (FW-NR, 58/s, 0.48, [v-dv-fw2-nachladen-stand](repertoire.md#v-dv-fw2-nachladen-stand)):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 0 Letzter Schuss | −13 (n 20457, Zähler 01 → 00) | – | im Anschlag | – | [M HUD] |
| 1 Start | 0 (n 20470 ±2) | 0,00 s | Kopf neigt sich zur Waffe | Mündung verlässt die Ziellinie | [M] |
| 2 Steile Haltung | 30 → 70 (n 20500–20540) | 0,50–1,17 s | – | **steil vor der rechten Schulter, ≈ +70 bis +80°** | [M Lage] |
| 3 HUD | 81 (n 20551, Reserve schon bei 77) | 1,35 s | – | – | [M] |
| 4 Wieder im Anschlag | ≈ 92 (n 20562 ±3) | ≈ 1,53 s | – | Mündung ruht auf Zielhöhe | [M] |

**Außerhalb des Schießstands (0.48, alle 57–60/s, Waffennamen nicht eingeblendet):**

| Lage | bis HUD | Haltung | Messzeile |
|---|---|---|---|
| Sturmgewehr, Deckungswechsel (geduckter Lauf → Hocke) | 75 Bilder ab Start ±3 (letzter Schuss 115) | steil ≈ +70° im Lauf, ≈ +40–45° beim Einrasten, in der Hocke verdeckt | [v-dv-fw1-nl-deckung](repertoire.md#v-dv-fw1-nl-deckung) |
| Sturmgewehr, Stand → Deckungswechsel | 86 Bilder ab Start ±2 | ≈ +85° rechts neben dem Kopf, in der Deckung nach vorn bis waagrecht | [v-dv-fw1-nl-stand-deckung](repertoire.md#v-dv-fw1-nl-stand-deckung) |
| Sturmgewehr, Laufen (2 Schuss Rest) | 108 Bilder ab Start ±1 | schräg ≈ +35°, dann waagrecht links vor dem Körper | [v-dv-fw1-nl-lauf](repertoire.md#v-dv-fw1-nl-lauf) |
| Langwaffe Magazin 42, niedrige Deckung | 94 / ≈ 98 ab letztem Schuss | **tief vor der Brust, fast waagrecht (0 bis −10°)** | [v-dv-fw2-nachladen-deckung](repertoire.md#v-dv-fw2-nachladen-deckung) |
| Langwaffe Magazin 71, niedrige Deckung | 72 / 69 Bilder ab Start ±1 | fast waagrecht vor der Brust (−15 bis +5°) | [v-dv-fw3-nachladen-deckung](repertoire.md#v-dv-fw3-nachladen-deckung), [2](repertoire.md#v-dv-fw3-nachladen-deckung2) |
| Magazin-Schrot (20), hinter dem Ballistikschild, leer | 92 Bilder ab Start (letzter Schuss 101) | Hände verdeckt | [v-dv-fw3-schild-nachladen](repertoire.md#v-dv-fw3-schild-nachladen) |

- **Schlüsselpose (alle):** Waffe steil bis senkrecht (60–85°) vor der rechten Schulter bzw. neben dem Kopf, linke Hand am Schacht (wo sichtbar) – **im Stand und in Bewegung**;
  in ruhiger niedriger Deckung liegt die Langwaffe fast waagrecht vor der Brust (0.48, zwei Clips), im Laufen schräg (≈ +35°, ein Fall).
- **Kurvenverlauf:** gezählt nur Start → HUD, einmal HUD → Anschlag (+11, FW-NR); die steile Phase ist nicht in Bildern begrenzt.
- **Varianten:** Die Klasse ändert in diesen Beispielen vor allem die Dauer, nicht die Form ([repertoire › 3.5](repertoire.md#35-muster-beobachtung)). Ausnahmen mit anderer Form: [V08](#an-dv-nachladen-gurt) (Gurt), [V09](#an-dv-nachladen-einzel) (Röhrenflinte).
- **Lücken:** Ende der Körperanimation in Deckung (fällt mit dem Hervorkommen zusammen) und in Bewegung; Nachladen in hoher Deckung, Sprint, Vault, Rolle; links/rechts.
  Sturmgewehr AK-M und MP P90 ohne Abschluss ([repertoire › 3.3](repertoire.md#33-the-division-2--nachladen-je-waffenklasse-dritte-person)).

<a id="an-dv-nachladen-gurt"></a>
### V08 · The Division 2 · Nachladen Gurt-MG (Classic M60)

Quelle V-OC2 (60/s, Schießstand) · Messzeile [r-dv-m60](repertoire.md#r-dv-m60) · bis HUD **186 Bilder (3,10 s)**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Start | 0 (n 1749) | 0,00 s | Figur dreht seitlich | – | [M] |
| 2 Haltung | – | – | – | **Waffe waagrecht in Hüfthöhe**, beide Hände oben am Gehäuse | [M Lage] |
| 3 HUD | 186 (n 1935) | 3,10 s | – | – | [M] |

- **Schlüsselpose:** waagrecht in Hüfthöhe statt steil – die längste und flachste Form der gemessenen Klassen.
- **Kurvenverlauf:** gezählt nur Start → HUD.
- **Varianten:** Entwickler: in TU6 (16.09.2019) durchdrang die M60 die Figur beim Nachladen, behoben ([repertoire › 4.1](repertoire.md#41-quellen-der-bewertung), K6) [B].
- **Lücken:** Teilschritte (Deckel, Gurt) von außen; Ende der Körperanimation.

<a id="an-dv-nachladen-einzel"></a>
### V09 · The Division 2 · Nachladen Einzelpatronen und Repetieren (Pumpflinte, Röhrenflinte, Repetierer)

Quellen V-OC2, V-OC3 (55–60/s in den Messfenstern) · Messzeilen [r-dv-m870](repertoire.md#r-dv-m870), [r-dv-super90](repertoire.md#r-dv-super90), [r-dv-m700](repertoire.md#r-dv-m700),
[r-dv-bolt](repertoire.md#r-dv-bolt) · **≈ 28–43 Bilder je Patrone**, Repetieren 66–67 Bilder außerhalb des Fernrohrs

**Repetieren mit Ausstieg aus dem Zielfernrohr (Model 700 / M44, drei Zyklen):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Schuss | 0 | 0,00 s | – | – | [M] |
| 2 Fernrohr verlassen | 11 | 0,18 s | – | Waffe bleibt an der Schulter, Hand am Kammerstängel | [M] |
| 3 Rückkehr ins Fernrohr beginnt | 77–78 (Verlassen + 66–67) | 1,28–1,30 s | – | – | [M] |

**Takt je Patrone:**

| Waffe | je Patrone | Haltung | Messzeile |
|---|---|---|---|
| Pumpflinte M870 | 28 / 36 / 29–30 Bilder (≈ 0,5 s) | steil vor der rechten Schulter, projiziert ≈ 45° (Blick von links hinten), linke Hand lädt von unten | [r-dv-m870](repertoire.md#r-dv-m870) |
| Röhrenflinte Super 90 | 29 / 29 / 29 / 28 Bilder (0,48 s) im 57/s-Fenster; 7 Patronen ab Start 180 | **tief vor der Hüfte ≈ +20 bis +30°**, rechte Hand am Griff | [r-dv-super90](repertoire.md#r-dv-super90) |
| Repetierer Model 700 | 43 / 43 / 37 Bilder (0,62–0,72 s) | steil ≈ 70° | [r-dv-m700](repertoire.md#r-dv-m700) |

- **Schlüsselposen:** Pumpflinte steil, Röhrenflinte tief – am selben Blickwinkel steht die M870 steiler (≈ 45° gegen ≈ 21° beim Koordinator).
- **Kurvenverlauf:** gezählt der Patronentakt und die Repetier-Grenzen; je Patrone keine Kurve.
- **Varianten:** Marine Super 90 (leer, 46/s, [O]): 8 Patronen in 215 Bildern, Mittel 28,7 ([r-dv-super90](repertoire.md#r-dv-super90)).
- **Lücken:** Abschluss (Pumpen/Kammer schließen) nach der letzten Patrone; Halbautomat von außen (die SVD wird im Showcase nicht nachgeladen).

<a id="an-dv-nachladen-seitenwaffe"></a>
### V10 · The Division 2 · Nachladen Pistole und Revolver

Quellen V-DF (59–60/s, 93R), V-DS2 (≈ 60/s, Diceros, DCH), V-EK (≈ 60/s, Regulus, DCH, Normaltempo über die TTK-Uhr) · Messzeilen [v-dv-93r-leer](repertoire.md#v-dv-93r-leer),
[v-dv-93r-teil](repertoire.md#v-dv-93r-teil), [v-dv-93r-deckung](repertoire.md#v-dv-93r-deckung), [v-dv-diceros-leer](repertoire.md#v-dv-diceros-leer), [v-dv-regulus-leer](repertoire.md#v-dv-regulus-leer),
[v-dv-sb-pose](repertoire.md#v-dv-sb-pose) · 93R leer **94 Bilder (1,57 s)** vom letzten Schuss bis Füllung

**Pistole 93R, leer, in niedriger Deckung (erster Fall n 2872):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Letzter Schuss | 0 (n 2872, 01 → 00) | 0,00 s | Hocke hinter Deckung | – | [M] |
| 2 Start (Ziffern gedimmt) | + 7 bis + 10 (dieser Fall n 2880 = Bild 8) | ≈ 0,13 s | – | – | [M] |
| 2b Lage beim Nachladen | 46 (n 2918; in den anderen Fällen n 3364 = Bild 45, n 3616 = Bild 39) | ≈ 0,77 s | – | Pistole **waagrecht vor der Brust ≈ +4°** bzw. tief am rechten Oberschenkel ≈ −10°, eine Hand unten am Griff | [M Lage] |
| 3 Füllung | 94 (n 2966, 00 → 31) | 1,57 s | – | – | [M] |

**Revolver Diceros, leer (n 746):** letzter Schuss Bild 0 → Start 15 (n 761) → **Füllung 79** (n 825) → hell 86 (n 832); Start → Füllung **64 Bilder (1,07 s)**.

- **Schlüsselposen:** in der Deckung **waagrecht oder tief**, im Stand **steil** rechts neben Schulter und Kopf ≈ +67° ([v-dv-sb-pose](repertoire.md#v-dv-sb-pose), [O] 30/s); Revolver aufrecht bzw. steil vor der rechten Schulter ≈ 70–90° ([v-dv-regulus-leer](repertoire.md#v-dv-regulus-leer), [O]).
- **Kurvenverlauf:** gezählt nur Schuss, Start und Füllung.
- **Varianten:**
  - 93R teilweise: Start → Füllung **74 / 76 Bilder**, ≈ 11 kürzer als leer (85–87) ([v-dv-93r-teil](repertoire.md#v-dv-93r-teil)); im Kampf mit anderem Build 59 / 76 / 80 ab Start ([v-dv-93r-kampf](repertoire.md#v-dv-93r-kampf)).
  - Bewegung in der Deckung verlängert das Nachladen nicht ([v-dv-93r-wechsel](repertoire.md#v-dv-93r-wechsel), [V02](#an-dv-c2c)).
  - Regulus: Start → Füllung **60 bzw. 88 Bilder** an derselben Stelle, Ursache nicht sichtbar ([v-dv-regulus-leer](repertoire.md#v-dv-regulus-leer)); 0.43 [O]: rechte Hand hebt den Revolver steil neben den Kopf ≈ 80–90° ([r-dv-regulus](repertoire.md#r-dv-regulus)).
  - Pistole Rapid 50: 67 Bilder ab letztem Schuss bis voll, Hände nicht sichtbar ([r-dv-rapid50](repertoire.md#r-dv-rapid50), [O], 28/s).
  - 13 Showcase-Vorgänge ohne Waffennamen: Start → bereit 100–116 Bilder ([v-dv-sb-seiten](repertoire.md#v-dv-sb-seiten), [O], 30/s).
- **Lücken:** welche Hand die 93R in der Deckung hält (von hinten nicht sicher); Wirkung des Holster-Talents (DCH); Streuung beim Regulus.

<a id="an-dv-ziehen"></a>
### V11 · The Division 2 · Ziehen und Wegstecken der Seitenwaffe, Wechsel der Langwaffen

Quelle V-DS6 (60/s, 0 Doppelbilder, Holster nicht genannt, Build unbekannt) · Messzeilen [v-dv-zieh-rev](repertoire.md#v-dv-zieh-rev), [v-dv-weg-rev](repertoire.md#v-dv-weg-rev),
[a-r-dv-wechsel](aussenansicht.md#a-r-dv-wechsel), [r-dv-ziehen](repertoire.md#r-dv-ziehen), [v-dv-weg-abbruch](repertoire.md#v-dv-weg-abbruch), [v-dv-zieh-lauf](repertoire.md#v-dv-zieh-lauf) ·
Ziehen **19 Bilder (0,32 s)**, Wegstecken **22–24 Bilder (≈ 0,38 s)**

**Ziehen: Langwaffe → Revolver, aus dem Anschlag in niedriger Deckung:**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Start | 0 (n 193 ±1) | 0,00 s | – | Unterarm senkt sich | [M] |
| 2 Hand an der Hüfte | 3 → 10 (n 196–203) | 0,05–0,17 s | – | Hand an der rechten Hüfte | [M] |
| 3 Nach vorn | 11 → 14 (n 204–207, JSON-Eintrag „Ziehen Langwaffe → Revolver“) | 0,18–0,23 s | – | Hand kommt tief vor dem Bauch nach vorn | [M] |
| 4 Anschlag | 19 (n 212) | 0,32 s | – | Arm wieder im Anschlag | [M] |

HUD: ∞ nach 7, Magazinzahl nach 17 Bildern. Die Langwaffe ist dabei vor dem Körper verdeckt.

**Wegstecken: Revolver → Langwaffe im Gehen:**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Start | 0 (n 318 ±2) | 0,00 s | Gehen | – | [M] |
| 2 Hand leer | 4 (n 322) | 0,07 s | – | Revolver im Holster | [M] |
| 3 Langwaffe vom Rücken | 12 → 14 (n 330–332) | 0,20–0,23 s | – | Langwaffe kippt vom Rücken | [M] |
| 4 Anschlag | 22 → 24 (n 340–342) | 0,37–0,40 s | – | Langwaffe im Anschlag | [M] |

- **Schlüsselposen:** beim Ziehen die Hand an der rechten Hüfte; Reihenfolge beim Wegstecken: **erst Revolver weg, dann Langwaffe vom Rücken**.
- **Kurvenverlauf:** gezählt die Phasengrenzen bei 60/s.
- **Varianten:**
  - **Bestand V-DS (53/s, Untergrenze):** Langwaffe schwingt ab n 2925, Revolver in der Hand +12, Arm im Anschlag +18 (0,30 s), ruhig +22 ([a-r-dv-wechsel](aussenansicht.md#a-r-dv-wechsel)).
  - **Pistole TDI Kard (24–28/s, [O]):** Gewehr über die rechte Schulter zum Rucksack → rechte Hand an die rechte Hüfte → Pistole in der Hand, dann einhändig tief vor der Hüfte; ≈ 18–20 Bilder ab Gewehr weg ([r-dv-ziehen](repertoire.md#r-dv-ziehen)).
  - **Wechsel mit Abbruch des Nachladens (DCH):** Revolver steil über der rechten Schulter, vom Verschwinden des Revolvers bis Langwaffe im Anschlag ≈ 12 Bilder ([v-dv-weg-abbruch](repertoire.md#v-dv-weg-abbruch)).
  - **Im geduckten Lauf (DCH, [O]):** rechter Arm vorn in Schulterhöhe, Langwaffe senkrecht am Rücken, ≤ 9 Bilder, Beginn verdeckt ([v-dv-zieh-lauf](repertoire.md#v-dv-zieh-lauf)).
  - **Pistole → Langwaffe im Gehen (FW-MK, 52/s, [O]):** Leiste → Gewehr tief vor dem Körper ≈ 28 Bilder, Weg vom Rücken hinter dem Rucksack verdeckt ([v-dv-fw1-zieh-gewehr](repertoire.md#v-dv-fw1-zieh-gewehr)).

**Ziehen: Gewehr → Pistole im Stand, ohne Anschlag (FW-MK, Messteil ohne Doppelbild ≈ 60/s, Fenster 54,8/s, Kamera steht, 0.48, [v-dv-fw1-weg-gewehr](repertoire.md#v-dv-fw1-weg-gewehr)):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Start | 0 (n 37783 ±2) | 0,00 s | erste Rumpf-/Armbewegung | Waffenleiste bei 3 | [M] |
| 2 Gewehr an der Seite | 5 → 13 (n 37788–37796) | 0,08–0,22 s | – | **Gewehr senkrecht an der rechten Körperseite, Mündung unten** (≈ −90°), rechte Hand in Hüfthöhe | [M] |
| 3 Gewehr auf dem Rücken, Pistole in der Hand | 14 → 16 (n 37797–37799) | 0,23–0,27 s | – | Gewehr senkrecht hinter der linken Schulter, Mündung oben; Pistole rechts an der Hüfte; **leere Hand nicht sichtbar** (≤ 2 Bilder) | [M] |
| 4 Ruhe | ≈ 30 (n ≈ 37813) | ≈ 0,50 s | – | Pistole hängend an der rechten Hüfte (≈ −90°) | [M] |

**Wechsel Langwaffe → Langwaffe in niedriger Deckung (FW-NR, 60/s, 0.48, [v-dv-fw2-wechsel](repertoire.md#v-dv-fw2-wechsel)):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 0 Waffenleiste | −4 (n 1204) | – | Hocke | alte Waffe diagonal tief in den Händen | [M HUD] |
| 1 Start | 0 (n 1208 ±2) | 0,00 s | – | alte Waffe senkrecht an der linken Körperseite (2), oben an Rücken/Schulter (6) | [M] Marker, [O] Weg |
| 2 Hände ohne Waffe | 10 → 30 (n 1218–1238) | 0,17–0,50 s | – | Hände an der Brust, keine Waffe erkennbar (Figur ≈ 15 % H) | [O] |
| 3 Neue Waffe | 32 → 33 (HUD n 1240, Waffe n 1241) | 0,53–0,55 s | – | neue Waffe senkrecht vorn links, Mündung unten | [M] |
| 4 Bereit | ≈ 40 (n 1248 ±2) | ≈ 0,67 s | – | tief diagonal in Bereitschaft | [M] |

- **Varianten Langwaffe ↔ Langwaffe (FW-HO, 59–60/s, [M HUD], Körper [O]):** Waffenleiste → Magazinfeld **39–40** (A → B im Gehen) und **37 Bilder** (B → A im Stand);
  eine Langwaffe steht dabei steil bis senkrecht an der rechten Rucksackseite ([v-dv-fw3-wechsel-ab](repertoire.md#v-dv-fw3-wechsel-ab), [v-dv-fw3-wechsel-ba](repertoire.md#v-dv-fw3-wechsel-ba)).
  Langwaffe ↔ Langwaffe dauert damit rund doppelt so lang wie Langwaffe ↔ Seitenwaffe (16–24 Bilder).
- **Lücken:** Lage der Hand beim Wegstecken (die Messzeile sagt nur „Hand leer, Revolver im Holster“), Weg der Langwaffe beim Ziehen aus dem Anschlag (vor dem Körper verdeckt), Wirkung des Holster-Talents, wann die Hand beim Langwaffenwechsel leer ist (nur FW-NR [O], Figur klein), Weg der neuen Langwaffe vom Rücken.

<a id="an-dv-halteposen"></a>
### V12 · The Division 2 · Halteposen je Körperpose

Keine Phasen – Einzelposen. Sturmgewehr/Gewehr, wo nicht anders genannt; Winkel zur Waagrechten, − = Mündung unten; „o. M.“ = in der Quelle ohne Statusmarke. Quelle der Zeilen: [repertoire › 3.4](repertoire.md#34-waffenhaltung-je-körperpose), dazu die genannten Anker.

| Körperpose | Haltung | Winkel | Status | Messzeile |
|---|---|---|---|---|
| Menü / Inventar | diagonal vor der Brust, beidhändig | ≈ −20° | [M] (Katalog 2.1) | 3.4 (V-OC1 n 60, 1100) |
| Gehen (Tragen) | tief, Schaft an der Hüfte bzw. Brust | −22 bis −45° | [M Lage] (Katalog 2.1) | 3.4 |
| Tragen frontal | tief vor dem Körper, Schaft an der rechten Schulter, Mündung schräg unten-vorn, projiziert 0,58 KH | – | [M] | [a-dv-trage](aussenansicht.md#a-dv-trage) |
| Sprint | tief vor dem Bauch, beidhändig | −30 bis −45° | [M] | [a-dv-sprint](aussenansicht.md#a-dv-sprint) |
| Geduckter Lauf | tief zweihändig | ≈ −50° | [M Lage] | [r-dv-geduckt](repertoire.md#r-dv-geduckt) |
| Deckung hoch / seitlich / niedrig | schräg vor der Hüfte / senkrecht dicht am Körper / vor dem Oberschenkel | −45° / ≈ −90° / ≈ −35° | [M] | [V01](#an-dv-deckung) |
| Deckung niedrig, Bereitschaft (Präzisionsgewehr) | steil vor Brust und Gesicht | ≈ +70° | o. M., ein Beispiel | [V01](#an-dv-deckung) |
| Vault | senkrecht in der rechten Hand | +90° | [O] | [r-dv-hochziehen](repertoire.md#r-dv-hochziehen) |
| Vault durch ein Fenster (Magazin-Schrot) | **stützende Hand leer**, Langwaffe diagonal über dem Rucksack | – | [O] | [v-dv-fw3-vault](repertoire.md#v-dv-fw3-vault) |
| Nachladen in niedriger Deckung (Langwaffe) | tief vor der Brust, fast waagrecht | −15 bis +5° | [M Lage] | [v-dv-fw2-nachladen-deckung](repertoire.md#v-dv-fw2-nachladen-deckung), [v-dv-fw3-nachladen-deckung](repertoire.md#v-dv-fw3-nachladen-deckung) |
| Nachladen im Laufen (Sturmgewehr) | schräg, Mündung oben links über der linken Schulter | ≈ +35° | [M Lage], ein Beispiel | [v-dv-fw1-nl-lauf](repertoire.md#v-dv-fw1-nl-lauf) |
| Zielen im Laufen | angelegt | −15 bis −20° | [M] | [a-dv-aim](aussenansicht.md#a-dv-aim) |
| Rolle, Sprung, Fall, Hochziehen, Seil, Leiter | **keine Waffe in der Hand**, Waffen am Rucksack | – | [M]/[O] | [V03](#an-dv-rolle), [V05](#an-dv-seil) |
| Holster am Rucksack | zwei Langwaffen senkrecht bis steil, Mündung oben, links und rechts der Rucksackmitte | 60–80° | [M Lage] | [a-dv-holster](aussenansicht.md#a-dv-holster) |
| Holster am Rucksack, Unterhebel-Langwaffe | kopfüber: Kolben über der linken Schulter, Mündung unten zur rechten Hüfte; zweite Langwaffe senkrecht, Mündung oben | −69 bis −79° (im Bild) | [M Lage], ein Beispiel | [v-dv-kc-ruecken](repertoire.md#v-dv-kc-ruecken) |
| Am Boden (sitzend, kniend) | **keine Waffe in der Hand**, beide Langwaffen am Rucksack | – | [O] | [V13](#an-dv-boden) |
| Gehen mit gezogenem Revolver | hängend an der rechten Hüfte | ≈ −90° | [O] | 3.4 (V-TB n 1200) |
| Stand mit gezogener Pistole | hängend an der rechten Hüfte; Gewehr senkrecht hinter der linken Schulter, Mündung oben | ≈ −90° | [O] | [v-dv-fw1-pistole-haengend](repertoire.md#v-dv-fw1-pistole-haengend) |
| Pistole mit Ballistikschild | gestreckter rechter Arm auf Augenhöhe, einhändig | ≈ 0° | [O] | 3.4 (V-TB n 1440) |
| Pistole im Menü | senkrecht hängend rechts | −90° | o. M. | 3.4 (MV-NB n 30960) |
| Emote | Waffen am Rucksack, Hände frei | – | [O] | 3.4 (MV-SB) |

- **Lücken:** Je Klasse fehlen die meisten Posen (LMG, Schrot, MP, Pistole in Lauf oder Vault) – die Schießstand-Showcases zeigen nur den Stand.

<a id="an-dv-boden"></a>
### V13 · The Division 2 · Am Boden und Wiederbeleben ohne knienden Helfer (Raid, Twitch-Clip)

Quelle V-KC2 (≈ 60/s, Twitch, zwei Episoden am Boden) · Messzeilen [v-dv-kc-niedergehen](repertoire.md#v-dv-kc-niedergehen), [v-dv-kc-boden](repertoire.md#v-dv-kc-boden),
[v-dv-kc-wiederbeleben](repertoire.md#v-dv-kc-wiederbeleben), [v-dv-kc-aufstehen](repertoire.md#v-dv-kc-aufstehen) · Wiederbeleben vom Ring bis Ring weg **391 Bilder (6,51 s) ±2**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 1 Niedergehen (Episode 2) | 0 = Ring und „Give up / Stem Bleeding“ (n 836) → kniend ≈ 15–20 (n ≈ 851–857) | ≈ 0,25–0,35 s | Splitter-Effekt überdeckt den Fall, danach kniend | Langwaffe vorher in der Hand (nicht benannt) | [M] Marker, [O] Körper |
| 2 Am Boden | Episode 1 n 0–690, Episode 2 ab n 851 (≥ 553 Bilder bis Clipende) | – | sitzend, Rumpf fast aufrecht, rechte Hand stützt; bzw. kniend, Rumpf ≈ 40–50° vor (Schätzung), rechte Hand am Boden | **keine Waffe in der Hand**, beide Langwaffen am Rucksack | [O] |
| 3 Wiederbeleben (Episode 1) | 0 = türkiser Ringbogen (n 300) → 391 = Ring weg (n 691); ab Bodenscheibe (n 224) 467 | 0,00–6,51 s | bleibt sitzen | – | [M] |
| 4 Aufstehen | 0 (n 692, liegend auf Rücken oder Seite) → ≈ 25–30 (n ≈ 716–722, aufrecht) | ≈ 0,45 s | Oberkörper hoch n 702–710, dann aufrecht | Langwaffen senkrecht am Rucksack | [O] ±4 |

- **Schlüsselposen:** sitzend mit stützender rechter Hand; kniend mit vorgebeugtem Rumpf.
- **Kurvenverlauf:** nicht gemessen – Effekte und Kameradrehung verdecken die Übergänge; gezählt sind nur die HUD- und Ring-Marker.
- **Varianten:** kein kniender Helfer im Bild; ein Gegenstand am Boden deutet auf eine Wiederbelebungs-Fähigkeit (Lesart [O], Talente unbekannt).
- **Lücken:** Wiederbeleben durch einen Mitspieler, Kriechen (nicht abgrenzbar, die Kamera folgt), KH am Boden, Ablaufzeit bis zum Tod; der Ring taugt nicht als lineare Uhr.

<a id="an-dv-faehigkeit"></a>
### V14 · The Division 2 · Fähigkeit auslösen: Geschütz setzen, Drohne, Ballistikschild

Quellen FW-NR (60/s; zweites Geschütz 54/s), FW-HO (59/s) · Messzeilen [v-dv-fw2-geschuetz](repertoire.md#v-dv-fw2-geschuetz), [v-dv-fw2-geschuetz2](repertoire.md#v-dv-fw2-geschuetz2),
[v-dv-fw2-drohne](repertoire.md#v-dv-fw2-drohne), [v-dv-fw3-schild](repertoire.md#v-dv-fw3-schild) · Geschütz aus niedriger Deckung: Aufrichten → Hocke **32 Bilder (0,53 s)** ±3

**Geschütz setzen aus niedriger Deckung (FW-NR):**

| Phase | Bild | Zeit | Körper | Arme / Waffe | Status |
|---|---|---|---|---|---|
| 0 Hocke | −4 (n 17354) | – | Hocke hinter der Barriere | – | [M] |
| 1 Aufrichten | 0 (n 17358 ±2) | 0,00 s | Rumpf halb aufrecht | Geschützfeld am HUD rot bei 4 | [M] |
| 2 Arm gestreckt | 6 → 18 (n 17364–17376) | 0,10–0,30 s | – | **rechte Hand mit dem Gerät nach vorn-rechts und abwärts gestreckt**, größte Streckung 10 → 14 | [M] Marker, [O] Form |
| 3 Hand zurück | 20 → 24 (n 17378–17382) | 0,33–0,40 s | – | Hand an der Brust | [O] |
| 4 Gerät steht | 30 (n 17388) | 0,50 s | – | Gerät auf der Barriere | [M] |
| 5 Hocke | 32 (n 17390) | 0,53 s | wieder in der Hocke | – | [M] |

- **Schlüsselpose:** halb aufgerichtet über der Deckung, rechter Arm abwärts gestreckt – **Setzen, kein Wurf im Bogen**.
- **Kurvenverlauf:** gezählt nur die Phasengrenzen.
- **Varianten:**
  - **Zweites Geschütz aus der Hocke am Geländer** (54/s, [O]): gleiche Form, Aufrichten → Arm zurück ≈ 20–25 Bilder.
  - **Drohne:** startet **ohne Wurf- oder Handgeste**, die Waffe bleibt beidhändig vor dem Körper; Anschlag verlassen → Drohne sichtbar 12–16 Bilder (Marker [M], Form [O]).
  - **Ballistikschild:** links vor dem Körper ≈ 25 Bilder nach dem Aufrichten; die Auslösung ist verdeckt (Kamera im Körper), danach einhändig mit der Langwaffe über den Schildrand ([O]).
- **Lücken:** Granatenwurf; die Hand der Langwaffe beim Setzen (gehalten oder am Rucksack); Auslösen von Drohne und Schild am Körper; KH (Beine verdeckt).

<a id="nicht-beschreibbar"></a>
## 3. Nicht beschreibbar

Keine Messzeile mit Bild oder Form – deshalb kein Abschnitt. Gründe und Wege stehen in [repertoire › 5](repertoire.md#5-offen-und-nicht-messbar) und [aussenansicht › 7](aussenansicht.md#7-offen-und-nicht-messbar).

| Spiel | Animation | Stand |
|---|---|---|
| Destiny 2 | Jäger-Ausweichen | nur Ego bekannt, von außen nicht gefunden |
| Destiny 2 | Doppel- und Dreifachsprung (Jäger), Warlock-Sprung ohne Gleiten | nur Destiny 1 als Form ([v-d2-d1-doppelsprung](repertoire.md#v-d2-d1-doppelsprung)) |
| Destiny 2 | Hochziehen an Kanten (Mantle) | im Spiel vorhanden, von außen nicht gefunden |
| Destiny 2 | Sprint und Sprinthaltung von außen | vom Lauf nicht trennbar, Waffe beim Laufen meist nicht zu sehen |
| Destiny 2 | Nahkampf ohne Schwert (Schlag, Fähigkeitsnahkampf) | keine Messzeile |
| Destiny 2 | Nachladen Schrot, Scharfschütze, Fusion, MG **von außen** | nicht gefunden (0.47: in zwei Glitch-Clips Spezialwaffen ohne Reserve) |
| Destiny 2 | Ziehen und Wegstecken am Körper von außen | verdeckt oder dunkel |
| Destiny 2 | Finisher, Emotes, Angeln | nur Form bei 24–34/s ([repertoire › 2.2](repertoire.md#22-destiny-2--messzeilen)) |
| The Division 2 | freies Ducken, freier Sprung, Rutschen | gibt es in keiner der Quellen als freie Bewegung |
| The Division 2 | Abseilen, Kriechen | nur 30/s-Clips (Wiederbeleben ohne knienden Helfer seit 0.46: [V13](#an-dv-boden); Leiter seit 0.48: [V05](#an-dv-seil)) |
| The Division 2 | Granatenwurf, Blindfeuer | nicht bildgenau gefunden (Fähigkeiten seit 0.48: [V14](#an-dv-faehigkeit); Hervorkommen zeigt keinen Körperübergang, [v-dv-fw1-hervor](repertoire.md#v-dv-fw1-hervor)) |
| The Division 2 | Schulterwechsel | ≤ 35/s, Kamera springt, Figur dreht nicht |
| The Division 2 | Nachladen in hoher Deckung, im Sprint, Vault oder Rolle | nicht gefunden (niedrige Deckung und Laufen seit 0.48: [V07](#an-dv-nachladen-magazin)) |
| The Division 2 | Nachladen Halbautomat Präzision | SVD wird im Showcase nicht nachgeladen |

## 4. Muster über die Beschreibungen (Beobachtung)

1. **Zähler ≠ Ende der Animation:** In Destiny springt der Zähler in zwei Fällen 9–13 Bilder vor dem Ende der steilen Phase ([D11](#an-d2-nachladen-primaer)), bei H-CT liegt er in der zweiten steilen Phase
   (Bild 63 von ≈ 78), in PR-LS (0.47, 60/s) 36 Bilder vor dem Ende einer 101 Bilder langen senkrechten Phase; in Division ist das Ende der Körperanimation einmal sichtbar: Zähler 11 Bilder vor „wieder im Anschlag“ (FW-NR, 0.48, [V07](#an-dv-nachladen-magazin)). Zeiten „bis HUD“ sind keine Animationsdauern.
2. **Steil neben dem Kopf** ist die häufigste Nachladeform der Langwaffen beider Spiele von außen ([D11](#an-d2-nachladen-primaer), [V07](#an-dv-nachladen-magazin)). Ausnahmen bei Langwaffen: Gurt-MG
   (waagrecht, [V08](#an-dv-nachladen-gurt)), Röhrenflinte (tief, [V09](#an-dv-nachladen-einzel)), Destiny-Granatwerfer von außen (≈ waagrecht, keine steile Phase sichtbar, [D16](#an-d2-nachladen-werfer))
   und Division in niedriger Deckung (≈ −30° kniend mit Talenten, [V01](#an-dv-deckung); seit 0.48 in zwei Clips fast waagrecht, −15 bis +5°, [V07](#an-dv-nachladen-magazin)). Seitenwaffen in Division: im Stand steil, in der Deckung waagrecht oder tief ([V10](#an-dv-nachladen-seitenwaffe)).
3. **Kurze Übergänge beim Rutschen und beim Ducken des Warlocks:** Rutschen 3 + 25 + 5 Bilder ([D03](#an-d2-rutschen)); Ducken ohne Glitch hinunter und hinauf je 12–13 Bilder, im Glitch hinunter 9–11, hinauf über den Schwertschlag 5 Bilder ([D01](#an-d2-ducken)) – wie lange die Hocke gehalten wird, entscheidet der Spieler. Gegenbeispiel: das Titan-Aufstehen im Schritt dauert ≈ 20 Bilder (0,33 s, [O] 30/s).
4. **Landungen aus dem Lauf ohne Hocke, nach Angriff oder großer Höhe mit Hocke:** Titan 4–7 Bilder bis Laufschritt ([D04](#an-d2-landung)), Lift ohne Abfanghocke ([D06](#an-d2-titan-lift)); Hocke nach
   Luftangriff 8 Bilder ([D05](#an-d2-jaeger-schwertsprung)), Division Mauer +18 bzw. Rolle +48 ([V04](#an-dv-hindernis)).
5. **Division-Akrobatik mit freien Händen** (Rolle, Mauer, Seil, Leiter, Vault durchs Fenster; ein älteres Vault-Beispiel mit Gewehr in der Hand), **Destiny-Schwert in der Hand** (Hocke, Rutschen, Sprung) – zwei Lösungen für Waffe und Bewegung.

## 5. Prüfung und Zählung

- **Grundlage:** nur Messzeilen und JSON-Einträge von REF 0.25–0.44 ([repertoire.md](repertoire.md), [aussenansicht.md](aussenansicht.md), [nachladen.md](nachladen.md), [wechsel.md](wechsel.md),
  [nahkampf.md](nahkampf.md), [`data/repertoire.json`](../data/repertoire.json)); kein Download, keine neue Messung, keine neue Bewertung.
- **Bildnummern relativ zu Bild 0** sind aus den Quellbildern der Messzeile gerechnet; Zeiten der nachladen.md-Zeilen (Quellzeit in s) sind als (t − t₀) × 60 auf ganze Bilder gerundet.
- **Neue Anker in Bestandsdocs:** 49 Messzeilen ohne Anker in [repertoire.md](repertoire.md) und [aussenansicht.md](aussenansicht.md) haben einen benannten Anker bekommen (Inhalt unverändert), damit jede Zahl hier
  über einen Anker verweist.
- **Zählung:** 32 Beschreibungen (Destiny 20, Division 12), 14 Zeilen „nicht beschreibbar“; `data/animationen.json` › `animations` mit denselben 32 Einträgen.
- **0.46 „Killcam“:** D01, D06, D11, D18 und V12 um neue Messzeilen aus [repertoire › 8](repertoire.md#8-ref-046-killcam--todeskamera-fishing-glitch-und-twitch) ergänzt, V13 neu (Grundlage ist dort jetzt eine 60/s-Messung);
  **33 Beschreibungen (Destiny 20, Division 13), 14 Zeilen „nicht beschreibbar“** (Wiederbeleben in der Division-Zeile gestrichen).
- **0.47 „Prowl“:** D06, D07, D11 (neue Phasentabelle PR-LS) und D18 um Messzeilen aus [repertoire › 9](repertoire.md#9-ref-047-prowl--zwei-glitch-clips-bei-60s) ergänzt; Zählung unverändert
  (33 Beschreibungen, 14 Zeilen „nicht beschreibbar“).
- **0.48 „Fieldwork“:** V04, V05 (Leiter, Titel „Seil und Leiter klettern“), V07 (Ablauf mit Ende, Nachladen außerhalb des Schießstands), V11 (Gewehr → Pistole,
  Langwaffe ↔ Langwaffe; Titel erweitert) und V12 aus [repertoire › 10](repertoire.md#10-ref-048-fieldwork--division-2-aus-drei-60s-clips) ergänzt, V14 neu;
  **34 Beschreibungen (Destiny 20, Division 14), 14 Zeilen „nicht beschreibbar“** (drei Division-Zeilen eingeschränkt).
