# Repertoire – Posen, Bewegungsarten und Waffenaktionen von außen

Referenzanalyse REF 0.43 „Repertoire“ (27.11.2026), erweitert durch REF 0.44 „Vantage“ (28.11.2026, [7](#7-ref-044-vantage--neue-quellen-für-die-offenen-punkte)). Abnehmer sind **Critic** (Roboter-Ganzkörper), **BALLON** (Waffe am Körper) und **Cube Escape**
(die Isometrie-Kamera zeigt den eigenen Roboter). Die Fragen kamen vom Nutzer: alle Posen, Animationen und Bewegungen, die Destiny 2 und The Division 2 zeigen –
Ducken, Rutschen, geduckt Gehen, Springen und mehr, möglichst von außen. Dazu kamen die Nachladeanimationen je Waffentyp und die Haltung der Waffe
in verschiedenen Posen. Daraus ergeben sich zwei Hauptziele:

- **(1) Bewegung und Posen:** ein Katalog der Zustände mit Zahlen, wo die Quelle sie trägt.
- **(2) Waffenaktionen:** Nachladen je Typ und Haltung der Waffe je Körperpose.

Hier stehen Beobachtungen und Zahlen; entschieden wird in Critic, BALLON und Cube Escape. Maschinenlesbar: [`data/repertoire.json`](../data/repertoire.json).
Bestand, auf dem diese Version aufbaut und den sie nicht wiederholt:
- [aussenansicht.md](aussenansicht.md): REF 0.32–0.42 – Gang, Rutschen, Landungen, Rückenwaffe, Nachladen von außen
- [nachladen.md](nachladen.md): Ego-Nachladezeiten Destiny 2
- [wechsel.md](wechsel.md)
- [nahkampf.md › 4](nahkampf.md#4-destiny-schwert-in-der-schulteransicht): Schwert in der Schulteransicht

Aus diesen Messzeilen zusammengesetzte Animationsbeschreibungen (Phasen, Schlüsselposen, Lücken): [animationen.md](animationen.md) (REF 0.45).

**Status:** **[M]** am eigenen Einzelbild gemessen (echte 60/s je Messfenster geprüft); **[O]** Sichtung ohne belastbare Zahl; **[C]** Spielerstimme;
**[S]** Fachquelle; **[B]** Entwickler. **Jede Zahl ist das Beispiel einer Figur oder Waffe in einer Aufnahme** – kein Klassenmittel; Perks, Talente und
Reload-Wert sind unbekannt. Höhen in **Körperhöhen (KH)** der stehenden Figur am selben Bildausschnitt, Lagen in % B/H, Winkel zur Waagrechten
(+ = Mündung oben), ±5°.

**Kurzbefund**

- **Destiny 2 zeigt die eigene Figur von außen nur in Sonderlagen:** Super, gezogenes Schwert, Sparrow, Angeln, Emote, Finisher, Bug- und Glitch-Kameras.
  Den vollständigen Katalog mit dem Stand „von außen belegt / nur Ego / nicht gefunden“ zeigt [2.1](#21-katalog-was-es-gibt-und-was-von-außen-belegt-ist).
- **Neu gemessen (Destiny 2):**
  - [Super-Aktivierung](#r-super): meist **35–37 Bilder (≈ 0,6 s)** vom Kamerawechsel bis zum Blitz; über alle 12 Supers 12–55 Bilder.
  - [Ausholhocke Sentinel Shield](#r-sentinel): **≤ 0,68 KH** (Bezug ist ein Ausfallschritt, die volle Standhöhe liegt eher höher).
  - [Jäger-Sprung mit Schwert](#r-schwertsprung): 65 Bilder Luft, danach 8 Bilder Kniebeuge.
  - [Sparrow](#r-sparrow): Aufsteigen ≈ 10–12 Bilder, Absteigen 22.
- **Destiny 2, nicht belegt:**
  - echtes Ducken und geduckt Gehen von außen;
  - Sprungarten je Klasse ohne Schwert;
  - Hochziehen an Kanten.
- **The Division 2 kennt kein freies Ducken** – in allen neun Quellen nicht zu sehen; eine Hocke gibt es nur in und zwischen Deckungen ([O], als Spielregel unbelegt).
  - **Deckungshöhen:** [hoch 1,0 KH, seitlich am Pfeiler 0,92, beim Losgehen geduckt 0,83, niedrig **0,64**](#r-dv-deckung).
  - **Deckung zu Deckung:** [78 Bilder](#r-dv-c2c).
  - **Rolle:** [18–28 Bilder bis Boden, 28–48 bis Hocke](#r-dv-rolle), je nach Start.
  - **Mauersprung:** [66 Bilder ab der Krone](#r-dv-mauer), danach Hocke (+18) oder Abrollen (+48).
  - **Akrobatik:** Rolle, Sprung und Fall laufen mit freien Händen, die Waffen bleiben am Rucksack.
- **Nachladen Destiny 2 je Typ (Ego, 63 Abschnitte, 59 mit Dauer, Normaltempo vierfach belegt)** – Dauer bis ruhig ([3.1](#31-destiny-2--nachladen-je-waffentyp-ego)):

  | Typ | Dauer bis ruhig |
  |---|---|
  | Pistolen | 2,07–3,10 s |
  | Gewehre/MP | 1,77–3,35 s |
  | Scharfschütze | 2,12–3,55 s |
  | Fusion/Linear | 2,80–3,63 s |
  | Werfer | 2,85–3,72 s |
  | MG | 4,23–5,47 s |

  Die Typen überlappen stark: Die **Bauform** (Revolver, Kastenmagazin, Trommel, Deckel) trennt die Abläufe mehr als der Typ. Von außen ist das
  Nachladen je Typ in Destiny weiter nicht lesbar.
- **Nachladen The Division 2 je Klasse (dritte Person)** ([3.3](#33-the-division-2--nachladen-je-waffenklasse-dritte-person)):
  - **Magazinwaffen:** eine Grundform – Waffe steil bis senkrecht (60–85°) vor der rechten Schulter, linke Hand am Schacht. Die Klasse ändert nur die
    Dauer bis HUD: MP 72/83, Sturmgewehr 90, Gewehr 113, Magazin-LMG 117 Bilder.
  - **Gurt-MG:** waagrecht in Hüfthöhe, 186 Bilder.
  - **Einzelpatronen:** Pumpflinte ≈ 31 Bilder je Patrone, Repetierer ≈ 41.
  - **Repetieren:** verlässt das Zielfernrohr für 66–67 Bilder.
- **Waffenhaltung je Pose** ([3.4](#34-waffenhaltung-je-körperpose)):
  - **Division:** In Ruhe zeigt die Mündung nach unten (Tragen −20 bis −45°, Deckung −35 bis −45°, geduckter Lauf −50°, seitlich am Pfeiler senkrecht),
    in Bereitschaft nach oben (+70°, ein Beispiel; Vault +90° [O]).
  - **Destiny-Schwert:** bleibt beim Rutschen senkrecht in der Hand. Sprung und Landung messen nur die Klingenstellung im Jäger-Luftangriff mit Schwert:
    −11° beim Absprung, +7° bei der Landung.
  - **Sprint, Rutschen und Sprung mit Feuerwaffe:** sind von außen in keinem der beiden Spiele gemessen.

- **Nachtrag 28.11.2026** (nach Ende der YouTube-Sperre, zwei weitere Messagenten, 10 Ladungen: 7 Videos, davon eines Bestand H-CC, und 3 Abschnitte):
  - **Division, Schrot und Präzision:** Magazin-Schrot [ACS-12 93, SASG-12 113–128 Bilder bis HUD](#r-dv-sasg), steil 75–85°.
    [Röhrenflinte Super 90](#r-dv-super90): 29 Bilder je Patrone, lädt **tief vor der Hüfte (+20 bis +30°)**, flacher als die Pumpflinte.
    Das Präzisionsgewehr SR-1 braucht 136 Bilder bis HUD.
  - **Division, Seitenwaffen:** nur 24–28 echte Bilder/s, daher [O]. Ziehen der Pistole [≈ 18–20 Bilder](#r-dv-ziehen), Revolver steil neben dem Kopf.
  - **Destiny 2, Nachladen von außen am HUD:** Langwaffe [60–61 Bilder vom letzten Schuss bis voll](#r-d2-nachladen-aussen), Waffe steil links neben dem
    Kopf; Handkanone 92 Bilder. Ducken von außen gibt es weiter nur [ohne Maß](#r-d2-gegner-hocke).

- **REF 0.44 „Vantage“** ([7](#7-ref-044-vantage--neue-quellen-für-die-offenen-punkte)):
  - **Destiny 2 von außen am HUD:** [Raketenwerfer 169 Bilder](#v-d2-rl-nachladen) vom Schuss bis geladen, [Handkanone 100](#v-d2-hk-nachladen)
    (Wechsel + Teilnachladen), Primärwaffen 51–59 (Bestand H-CC 60–61, H-CT 72).
  - **Destiny 2, Form bei 30/s:** [Rutschen mit der Feuerwaffe beidhändig vor der Brust](#v-d2-rutschen-waffe) – ein Beispiel, der Bestand H-NC zeigt beim
    Rutschen die Waffe verstaut; [geduckt Gehen](#v-d2-geduckt) mit stark gebeugten Knien, aufgenommen im Turm (dort sind Waffen stets verstaut, die
    Waffe beim geduckten Gehen im Einsatz bleibt offen). Hocke in KH: seit Runde 3 zwei Beispiele (unten).
  - **Division, Pistole bei 60/s:** [93R ab Start leer 85–87, teilweise 74–76 Bilder](#v-dv-93r-leer) (leer ab letztem Schuss 94); [in Deckung waagrecht](#v-dv-93r-deckung),
    im Stand steil. [Seil klettern 240 Bilder](#v-dv-seil) mit den Waffen am Rucksack.
  - **Runde 2:** Division [Ziehen 19](#v-dv-zieh-rev) und [Wegstecken 22–24 Bilder](#v-dv-weg-rev) bei 60/s am Körper; Revolver
    [Diceros 64](#v-dv-diceros-leer), [Regulus 60–88 Bilder](#v-dv-regulus-leer) ab Start. Destiny: [Granatwerfer 58–73](#v-d2-gl-zieh);
    [Schrot ≈ 27 Bilder je Hülse](#v-d2-schrot-huelse) (Ego); [Zähler springt 9–13 Bilder vor Ende der steilen Nachladehaltung](#v-d2-nachladen-steil) [O, 30/s, zwei Fälle].
  - **Runde 3 – erste Duckhocke von außen mit Maß** (außerhalb einer Fähigkeit): Warlock mit Schwert [0,65 KH](#v-d2-rb-kh) bei fester Kamera und 59/s, [Stand → Hocke 9–11 Bilder](#v-d2-rb-ab),
    [hinauf nur über einen Schwertschlag in 5 Bildern](#v-d2-rb-auf) – alles im Gleit-Glitch. Titan mit gezogener Waffe [geduckt ≈ 0,8 KH](#v-d2-titan-hocke-kh),
    [Aufstehen im Schritt ≈ 20 Bilder](#v-d2-titan-aufstehen) und [Titan-Lift in zwei Fällen: Absprung → Landung ≈ 104 bzw. ≈ 160 Bilder](#v-d2-titan-lift-ablauf) (je nach Absprung), Beine im Lift gestreckt
    zusammen [O, 30/s].
- **REF 0.46 „Killcam“** ([8](#8-ref-046-killcam--todeskamera-fishing-glitch-und-twitch)):
  - **Destiny 2, Hocke ohne Glitch bei 60/s:** Warlock-Gegner in der Trials-Todeskamera [0,62 KH am stehenden Fuß (am versetzten ≈ 0,70)](#v-d2-kc-hocke-kh), [hinunter](#v-d2-kc-ab) und [hinauf ohne Angriff](#v-d2-kc-auf)
    je 12–13 Bilder in 8 Zyklen.
  - **Destiny 2, Nachladen von außen:** Primärwaffe [65](#v-d2-kc-jb-nachladen) und [72 Bilder](#v-d2-kc-tb-nachladen-leer) am HUD, [steil rechts neben dem Kopf](#v-d2-kc-tb-steil) [O];
    [Wechsel-Blende 4–6 Bilder](#v-d2-kc-tb-wechsel-hud); [Titan-Lift bei 60/s](#v-d2-kc-jb-lift2) [O].
  - **Division:** [Wiederbeleben ohne knienden Helfer 391 Bilder](#v-dv-kc-wiederbeleben), [Unterhebel-Langwaffe kopfüber am Rucksack](#v-dv-kc-ruecken); [kein Langwaffen-Wechsel](#v-dv-kc-kein-wechsel) im Kandidaten.
- **REF 0.47 „Prowl“** ([9](#9-ref-047-prowl--zwei-glitch-clips-bei-60s)): zwei Glitch-Clips bei 60/s ganz gesichtet – [steile Nachladephase rechts neben dem Kopf mit Beginn und Ende](#v-d2-pr2-steil)
  (101 Bilder senkrecht, Zähler 36 Bilder vor dem Ende), [leer nachladen am HUD 101 Bilder](#v-d2-pr1-nachladen) mit möglicher Pause, [Titan-Lift-Zündung am Einzelbild](#v-d2-pr1-lift),
  [Warlock-Sprungform](#v-d2-pr2-sprung) [O]. Hocke, geduckt Gehen, Schrot und Scharfschütze von außen: nicht in den Clips (Spezialwaffen ohne Reserve).
- **REF 0.48 „Fieldwork“** ([10](#10-ref-048-fieldwork--division-2-aus-drei-60s-clips)): drei Division-Clips bei 60/s – Nachladen der Langwaffe [in Deckung fast waagrecht](#v-dv-fw2-nachladen-deckung),
  im Stand steil, [im Laufen ≈ +35°](#v-dv-fw1-nl-lauf); erstes [Ende der Nachladebewegung](#v-dv-fw2-nachladen-stand) (Zähler 11 Bilder vor dem Anschlag); [Wechsel Langwaffe ↔ Langwaffe 37–40 Bilder](#v-dv-fw3-wechsel-ab);
  [Pistole ziehen: Gewehr erst senkrecht rechts, dann auf dem Rücken](#v-dv-fw1-weg-gewehr); [Geschütz gesetzt, nicht geworfen](#v-dv-fw2-geschuetz), [Drohne ohne Geste](#v-dv-fw2-drohne);
  [Leiter 156 Bilder](#v-dv-fw2-leiter). Destiny: zwei neue Suchen ohne Treffer für Schrot/Scharfschütze von außen.

## 1. Quellen und Methode

- **Arbeitsweise:** Fünf Unteragenten mit je eigenem Ordner unter `~/Library/Caches/CubeEscape/reference/aussenansicht/repertoire/`:
  - vier Messagenten, Opus, Denkaufwand high: Destiny Bewegung `md/`, Division Bewegung `mv/`, Destiny Nachladen `wd/`, Division Nachladen `wv/`;
  - ein Rechercheagent, Sonnet, Denkaufwand medium: Spielerstimmen und Fachquellen `st/`.

  Ein gemeinsamer Auftrag (`AUFTRAG.md`) mit Nachtrag „Waffenhaltung je Pose“. **Ein Lader** lud alle Videos nacheinander aus einer Warteschlange
  (Lehre 0.41): 43 Video-IDs eingereiht, 42 geladen, eine scheiterte an der YouTube-Sperre (`hiIqzpBSMvk`). Keiner der Agenten schrieb ins Repo.
- **Bildrate:** Die echte Rate ist je Messfenster über den Anteil wiederholter Bilder geprüft. Zeiten stammen nur aus Fenstern mit ≈ 60 echten Bildern/s (Schwelle ≥ 55/s, Marker dann ±2),
  30/s-Quellen nur für Form. Bildindex n = Containerbild (Zeit × Containerrate). Bei Abschnitts-Clips (`<id>_<a>-<b>`) zählt n ab dem Abschnittsbeginn,
  Videozeit = a + n/60. Marker ±1–3 Bilder je nach Zeile.
- **Nachtrag (28.11.2026):** Alle YouTube-Abrufe liefen über einen Lader mit Pausen (Suche, Metadaten, Download). Zwei Messagenten (Opus, high):
  Division Schrot/Präzision/Seitenwaffen `wv2/`, Destiny außen `md2/`. Der Koordinator prüfte 8 Stellen am Einzelbild: 6 bestätigt, 2 verworfen.
  - **Verworfen 1:** Der Destiny-Agent las die Rückenwaffe in H-CC als neue „Tragehaltung −42°“. Der Bestand ([aussenansicht › Rücken](aussenansicht.md#a-h-ruecken))
    hat genau diese Lage schon als verstaute Waffe gemessen (54° / 47°), die Hände sind leer.
  - **Verworfen 2:** Seine Falldauer von ≈ 50 Bildern widerspricht dem Bestand (Aufsatz n 3487). Am Bild ist die Figur bei n 3468–3482 noch in der Luft.
- **YouTube-Sperre:** Ab ≈ 23:25 verlangte YouTube für jeden yt-dlp-Abruf eine Bot-Prüfung, auch für Metadaten. Kanal, Datum und Titel prüften die
  Agenten vorher mit yt-dlp. Die Koordinator-Gegenprobe von Kanal und Titel lief danach über die oEmbed-Schnittstelle (ohne Datum).

**Videoquellen, gemessen oder ausgewertet** (Kanal | Datum | Titel aus yt-dlp; echte Rate im Messfenster)

| Kürzel | ID | Kanal \| Datum \| Titel (gekürzt) | Rate | Art / Sicht | hier |
|---|---|---|---|---|---|
| <a id="q-ab"></a>**MD-AB** | [`RMLZqmCW4q4`](https://www.youtube.com/watch?v=RMLZqmCW4q4) | Ultraclocked \| 04.06.2026 \| Destiny 2 vs Warframe - Abilities | 60 | showcase / außen (Super) | Super-Aktivierung, Sentinel-Hocke |
| **MD-SW** | [`tTjwM26ilgo`](https://www.youtube.com/watch?v=tTjwM26ilgo) | Ultraclocked \| 21.04.2026 \| Destiny 2 vs Warframe - Sword Animations | 60 | showcase / außen (Schwert) | Schwertsprung, Landung, Slam |
| **MD-SP** | [`leq_6q7wcZs`](https://www.youtube.com/watch?v=leq_6q7wcZs) | Ultraclocked \| 07.11.2026 \| Destiny 2 Sparrow vs Warframe Atomicycle | 54–57 | showcase / außen | Sparrow auf-/absteigen |
| **MD-TB** | [`MX6PRar-Iyw`](https://www.youtube.com/watch?v=MX6PRar-Iyw) | elitebeat DURNT \| 28.12.2021 \| how to D2 teabag faster | 59,94 | retail (Gambit) / außen (Arc Staff) | Ducken-Spam, Stabhaltung |
| **MD-SF** | [`r29lliwIu_s`](https://www.youtube.com/watch?v=r29lliwIu_s) | JB3 \| 13.02.2022 \| Third Person Selfie Glitch | 60 | glitch (Titan, Schwert) / außen von vorn | Rutschen von vorn |
| MD-FI, MD-EM, MD-SK, MD-FL, MD-LA | `kr9Urtv9H9M`, `jwPRB86SfGY`, `3JghPtGYdUI`, `EmNirZEBzuk`, `79Bn2_BdXQA` | Ultraclocked (Angeln), GameSpot (Emotes 2017), Aoterra, FLTR, glitchtutorial (Schwert-Skaten/-Fliegen) | 24–59 | showcase/retail | nur Form [O] |
| MD2-AN, MD2-MT (Nachtrag) | [`eFXF-P8dtPQ`](https://www.youtube.com/watch?v=eFXF-P8dtPQ), [`noqzBxvSqy4`](https://www.youtube.com/watch?v=noqzBxvSqy4) | ANDI \| 12.02.2025 \| Destiny 2 3rd person all weapons glitch??; Mtashed \| 19.09.2019 \| Making Some Destiny 2 T-Baggers Cry: | 60 | bug / außen (Titan, klein); retail PvP, Todeskamera | Handkanone am HUD; Gegnerhocke |
| H-CC (Bestand, Nachtrag erneut) | [`vzcGQI-O_qc`](https://www.youtube.com/watch?v=vzcGQI-O_qc) | Canoecarver \| 06.02.2025 \| Destiny 2 in 3rd person. (bug) | 59,94 (in den Messfenstern 0–1 Doppelbilder) | bug / außen (Titan, Schulterkamera) | Nachladen am HUD und Körper; ganz durchgesehen: kein Ducken, Rutschen, Ausweichen, Gleiten, Hochziehen |
| MD-AJ, MD-AG, MD-FN, MD-FS | `2V_jR5JdK8I`, `q8WndXSY6f8`, `zWxsBjXG_g8`, `CP_YvP_TTM8` | AJ (Bug 2024), Mr. Dweebs (Bug 2023), CantWant und AditRaidaa (Finisher) | 30–60 | bug/showcase | nur Form [O] |
| H-KW (Bestand) | [`3fClbInDPHo`](https://www.youtube.com/watch?v=3fClbInDPHo) 880–1440 s | Kawffee \| 10.01.2021 \| Destiny 2: Third-Person | 60 | glitch | erstmals durchgesehen: kein Rutschen, Ducken, keine Kante |
| <a id="q-nis"></a>**WD-NIS** | [`nis07-5BXuo`](https://www.youtube.com/watch?v=nis07-5BXuo) | Ultraclocked \| 13.09.2026 \| Destiny 2 - All Weapon Reload Animations in 3 minutes 33 seconds (FINAL) | 60 (≈ 0,1 % Doppelbilder) | showcase / Ego, ohne HUD | 63 Nachlade-Abschnitte (64 Schnitte) |
| **WD-XBI** | [`xBiUSxDcd2g`](https://www.youtube.com/watch?v=xBiUSxDcd2g) | Ultraclocked \| 22.10.2026 \| Destiny 2 vs Warframe - Weapon Reload Animations | 60 | Destiny Ego (dieselben Aufnahmen, Kapitel je Typ), Warframe außen | Typzuordnung, Warframe-Vergleich |
| WD-K12, WD-8UW | [`kal12oig1oU`](https://www.youtube.com/watch?v=kal12oig1oU), [`8uW8m_W8akk`](https://www.youtube.com/watch?v=8uW8m_W8akk) | Ultraclocked \| 16.07.2026 \| All Exotic Weapon Reloads in 37 seconds \| Year 8/9; Ultraclocked \| 12.07.2025 \| … in 41 seconds \| Year 7 | 60 (0–2 Doppelbilder je Vorgang) | Ego, Normaltempo im Bestand belegt | Tempoprüfung WD-NIS |
| WD-EV | [`F7WYbe19p-U`](https://www.youtube.com/watch?v=F7WYbe19p-U) | Evelyn-8 \| 09.02.2025 \| All Destiny 2 reload animations (Revenant) | ≈ 59 | Ego | Zweitaufnahme (Tempo) |
| WD-JB, WD-MA | `n7s9zSdDpyo`, `6YVvs3x76rY` | Just-B-You \| 13.04.2024; Mackenzie Adalaide \| 03.04.2024 (3rd-Person-Bugs) | 54–60 | bug / außen | Schwerthaltung Titan; Nachladen von Effekten verdeckt |
| <a id="q-tm"></a>**MV-TM** | [`VzjtHWEFrNw`](https://www.youtube.com/watch?v=VzjtHWEFrNw) | TerraMantis \| 19.03.2019 \| 10 Advanced Tips for The Division 2 | 57–60 nur in 89–97 und 105–125 s (97–105 s: 30–40) | retail / außen (teils geteiltes Bild) | Deckungshöhen, Deckung zu Deckung |
| **MV-AB** | [`g0iFqDZC_Qw`](https://www.youtube.com/watch?v=g0iFqDZC_Qw) | aBL1NDnoob \| 29.04.2022 \| Tips on HOW TO MOVE Efficiently in The Division 2 | 59–60 nur in 17–56, 87–99, 106–113, 150–164 s | retail / außen | Rolle, Mauersprung, Takt |
| MV-SH, MV-LG, MV-DV | `jqb7H3HV7gY` (240–840 s), `yIjip7WxhS8`, `X89yYnSbFR8` | Shirrako \| 12.03.2019 (Prolog); LugovoisesGames \| 24.01.2026 (ohne HUD); Dark Veil \| 24.03.2019 („Crouch“) | 52–60 abschnittsweise | retail / außen | Joggen, Vault, Einrasten, Gehen |
| MV-SB, MV-AC, MV-RH, MV-NB | `JR8nS448aq8`, `FDYTVF-xP1M`, `mpTVp8KgQk8`, `bft3kqhKh-c` | ScereBro PSNU (Emotes), Acez (Schulterwechsel), Rachel H (Wiederbeleben, Bug), NothingButSkillz (Menü) | ≤ 35 bzw. Menü | retail/bug | nur Form [O] |
| <a id="q-oc"></a>**V-OC1–3** | [`-CqNxaKFcD8`](https://www.youtube.com/watch?v=-CqNxaKFcD8), [`mk3V564-iHs`](https://www.youtube.com/watch?v=mk3V564-iHs), [`rb3hM7o6gxA`](https://www.youtube.com/watch?v=rb3hM7o6gxA) | OrcCorp \| 05.05.2019 (übrige Reihe ≈ Mai 2019) \| The Division 2 All Basic Assault Rifles & SMGs / LMGs & Shotguns / Marksman Rifles & Rifles (Showcase) | 60 (0–6 Wiederholungen je Fenster) | showcase (Schießstand) / außen | Nachladen je Klasse |
| V-SW | `GjYMr8s8wjQ` | Sweitz \| 18.04.2020 \| That Reload Speed. | 50 | retail, Nachladetalente | nur Form: Nachladen kniend in Deckung |
| V-TB (Nachtrag) | [`hiIqzpBSMvk`](https://www.youtube.com/watch?v=hiIqzpBSMvk) 161–240, 513–589 s | TuxedoBandido \| 01.08.2026 \| I Ranked All 13 Must-Have Sidearms in Division 2 | Container 60, **echt 24–28** | retail + Schießstand / außen | Seitenwaffen, Ziehen – nur [O] |
| V-OC2/3 (Nachtrag) | `mk3V564-iHs` 376–649 s (Schrot-Kapitel), `rb3hM7o6gxA` 74–99 s (neu) | OrcCorp (wie oben) | 55–60 in den Messfenstern (Super 90 ab n 10712 47, Marine Super 90 46 – dort nur [O]) | showcase / außen | Magazin- und Röhrenschrot, SR-1 |

**Verworfen:**
- `y1qCBaVKiQc`: Rainbow Six Siege, kein Destiny.
- `DTLIrhw5UsQ`: Destiny 1, 30/s.
- `p0SbjaEtyLA`: Battlefield 1, kein Division.
- `6z9BfWiVIEQ`: fast nur Ego.
- `0iClaH6VxhE`: 20–39/s.
- `VZZtKZjewzY`: andere, ältere Aufnahmen; nur zur Typzuordnung versucht.
- Nachtrag: `zOuaFLYJlCQ` (echt ≈ 30/s), `0wUsEQk5J2M` (nur Ego, ≈ 27/s), `d1gWKPQFZ18` (48/s, zu dunkel), `l7CkRni4ga8` (31.05.2017, Destiny 1, 30/s), `BaLjswEh_jA` (JB3, Kameramodus blendet die Figur aus), Division-Leiterclips
  `OBp-9D77Ips`, `KcJdUXUDXEE`, `pRWOUUYrO4A` (30/s, nichts Neues gegenüber 0.43).

**Nicht ladbar:**
- `cdTDQpC6bh4`, `w4pH16hxehM`: Zeitlupe und Rückwärtsfassung von WD-NIS, nur für Kanalmitglieder.
- `hiIqzpBSMvk`: Seitenwaffen Division – am 28.11. nachgeladen (Nachtrag), aber nur 24–28 echte Bilder/s.

**Kandidaten für eine Folgesitzung** (Metadaten geprüft, nicht geladen):
- **Division 60/s:** `bq3zuO7ZN1A`, `npHOc_HehsI`, `wKi980DRHe8`, `oLfOl6bNMfc`, `Ve_d57J6ZbY`, `EoBZ9IcAO2A`, `jH5yrWsAYZg` – 0.48: `bq3zuO7ZN1A` (0–900 s), `wKi980DRHe8` (0–420 s) und `oLfOl6bNMfc` geladen und gemessen ([10](#10-ref-048-fieldwork--division-2-aus-drei-60s-clips)).
- **Division-Kapitel:** im Nachtrag erledigt – das Schrot-Kapitel lag schon im Abschnitt 376–649 s (in 0.43 fälschlich „nicht geladen“), 74–99 s nachgeladen.
- **Destiny:** `JjU2L3fBKNQ` Metadaten im Nachtrag geprüft (Ultraclocked \| 29.07.2023, 60/s, Schwertornament); `1ITfE8_Ux6I`, `dnw6p9nT8dQ` (Ultraclocked-Schwertornamente) ungeprüft.

## 2. Ziel 1 – Bewegung und Posen

### 2.1 Katalog: was es gibt und was von außen belegt ist

„außen [M]“ = gemessen in dritter Person, „außen [O]“ = gesichtet, „Ego“ = nur aus der Ich-Sicht bekannt, „–“ = gibt es nicht oder nicht gefunden
(Grund in [5](#5-offen-und-nicht-messbar)). Bestand = frühere Version, hier nur zitiert.

| Zustand | Destiny 2 | The Division 2 |
|---|---|---|
| Stand / Leerlauf | außen [O] (Turm, Menü; Bestand aussenansicht › 2.2) | außen [M] Menü/Gehen, Emote-Neutralstand [O] |
| Gehen | außen [O] (Turm, Oberkörper; Bestand) | außen [M Lage] Gewehr −45° |
| Laufen | außen [M vorl.] Titan 3,41 / Warlock 3,2–3,3 Schritte/s (Bestand) | außen [M vorl.] ≈ 3,3 Schritte/s; Joggen im Prolog ≈ 42 Bilder je Zyklus |
| Sprint | nicht trennbar vom Lauf (keine Eingabeanzeige) | Bestand: Gewehr tief vor dem Bauch −30 bis −45°; von Lauf nicht trennbar |
| **Ducken (Stand)** | **von außen nicht gemessen** – nur Ducken-Spam im Super ([Hub 0,07 KH](#r-teabag)), Ausholhocke ([≤ 0,68 KH](#r-sentinel)) und eine Gegnerhocke in der Todeskamera ohne Maß ([O, Nachtrag](#r-d2-gegner-hocke)) | **kein freies Ducken** [O]; Hocke nur in Deckung ([0,64 KH](#r-dv-deckung)) |
| **Geduckt gehen** | von außen nur Form ([O, 30/s, 0.44](#v-d2-geduckt): Knie stark gebeugt, Rumpf leicht vor; aufgenommen im Turm, Waffe dort verstaut) | nur als geduckter Lauf zwischen Deckungen ([Rumpf ≈ 45° vor](#r-dv-geduckt), 0,83 KH beim Losgehen) |
| **Rutschen** | außen [M] Bestand H-NC ≈ 33 Bilder; [von vorn mit Schwert](#r-rutschen-vorn) [O]; [mit Feuerwaffe vor der Brust](#v-d2-rutschen-waffe) [O, ein Beispiel, 0.44] | – (gibt es nicht als freie Bewegung; „Rutschen über die Motorhaube“ als Vault in Stimmen) |
| **Sprung** | außen [M] nur [Jäger mit Schwert und Luftangriff](#r-schwertsprung); Klassen-Sprünge (Lift, Gleiten, Dreifach) nur Bestand/Glitch [O] | kein freier Sprung; Sprung nur an Kanten ([Mauer](#r-dv-mauer), Geländer) |
| Fall / Landung | außen [M] Bestand Titan ohne Abfanghocke 4–7 Bilder; [nach Luftangriff Hocke 8 Bilder](#r-schwertsprung) | außen [M] [Hocke +18 oder Abrollen +48](#r-dv-mauer); aus großer Höhe tiefe Hocke und Rolle [O, 30/s] |
| Hochziehen / Klettern | Mantle im Spiel vorhanden, **von außen nicht gefunden** | Hochziehen an Mauerkrone [O, 30/s]; Vault mit senkrechter Waffe [O] |
| Ausweichen / Rolle | Jäger-Ausweichen nur Ego | außen [M] [Hechtrolle](#r-dv-rolle) |
| Deckung | – (kein Deckungssystem) | außen [M] hoch / seitlich / niedrig, [Deckung zu Deckung 78 Bilder](#r-dv-c2c), Einrasten 22 Bilder (vorl.) |
| Leiter / Abseilen / Kriechen / Seil | – | [Leiter hinauf 156 Bilder](#v-dv-fw2-leiter) [M, 0.48]; Abseilen, Kriechen nur 30/s-Clips; [Seil klettern 240 Bilder](#v-dv-seil) [M, 0.44] |
| Super / Fähigkeit | außen [M] [12 Supers](#r-super), Wirkposen [O] | [Geschütz setzen 32 Bilder](#v-dv-fw2-geschuetz) [M, 0.48], [Drohne ohne Geste](#v-dv-fw2-drohne) [O], [Schild](#v-dv-fw3-schild) [O]; Granate nicht bildgenau gefunden |
| Schwert | außen [M] (Bestand nahkampf › 4; hier Sprung, Landung, Rutschen) | – |
| Reiten | außen [M] [Sparrow auf/ab](#r-sparrow) | – |
| Angeln | außen [O] Wurf (24–34/s) | – |
| Emote | Vorschau [O], 40 Emotes ohne Waffe (2017), Taunt-Hocke ≈ 0,7–0,8 | [O] ≤ 30/s, Waffen bleiben am Rucksack |
| Finisher | außen [O] (Zusammenschnitte 30/s) | – |
| Am Boden / Wiederbeleben | Geist statt Animation (nicht untersucht) | [O] 30/s: Helfer kniet auf einem Knie |
| Schulterwechsel | – | [O] ≤ 35/s, Kamera springt, Figur dreht nicht |

### 2.2 Destiny 2 – Messzeilen

| Vorgang | Quelle, Zeit (Bilder) | Messung |
|---|---|---|
| **Super-Aktivierung: Kamera Ego → dritte Person bis Blitz** [M] <a id="r-super"></a> | MD-AB, je Super ein Kapitel (Bilder in `data/repertoire.json`) | **Jäger:** Arc Staff 37, Spectral Blades 28. **Titan:** Fists of Havoc 31, Thundercrash 36 (startet in der Luft), Sentinel Shield 36, Bladefury 35. **Warlock:** Stormtrance 24, Daybreak 35, Well of Radiance 47, Song of Flame 37, Nova Warp 12, Winter's Wrath 55 Bilder (±2). Häufung **35–37 Bilder (0,58–0,62 s)**; kürzer, wo die Figur schwebt oder verschwindet; länger bei Bodenkreisen. Der Wechsel ist ein harter Schnitt; danach weicht die Kamera zurück (Figur ≈ 60 → 18 % H in ≈ 15 Bildern beim Well). Normaltempo nicht über eine Uhr belegt, kein Zeitlupenhinweis |
| **Ausholhocke Sentinel Shield (Titan)** [M] <a id="r-sentinel"></a> | MD-AB n 18874 gegen n 18912 (≈ 0,6 s später) | Figur in der Hocke 27 pp H, stehend mit Schild 40 pp H, Sohle gleich tief → **0,68 KH** (±0,06); Koordinator 0,66–0,69. Die stehende Vergleichspose ist ein Ausfallschritt – die volle Standhöhe liegt eher höher. Einziger KH-Wert einer Hocke bei 60/s, **aber kein freies Ducken** |
| Wirkposen Stormtrance, Well, Fists [O] <a id="r-wirkposen"></a> | MD-AB n 25890–25914, 33931–33976, 12960–13030 | Stormtrance: Arme vor der Brust gekreuzt, steigt auf, krümmt sich nach vorn, schwebt danach mit hängenden Beinen. Well: steigt mit Schwert auf, sticht in den Boden. Fists: vorgebeugter Lauf mit geballten Fäusten |
| **Sprung mit Schwert und Luftangriff (Jäger)** [M] <a id="r-schwertsprung"></a> | MD-SW, Absprung n 7524 → Aufsatz n 7589 → aufrecht n ≈ 7596 | **Luft ≈ 65 Bilder (1,08 s, ±2)** einschließlich Angriff in der Luft – keine reine Sprungdauer. **Landung in tiefer Kniebeuge, 8 Bilder bis aufrecht** (±2). Klinge: Absprung −11° rechts-hinten, Landung +7° waagrecht rechts, Stand −14°. Sprunghöhe in KH nicht messbar (Figur läuft von der Kamera weg). Koordinator: Absprung, Aufsatz mit Staub und aufrecht am Einzelbild bestätigt |
| **Sparrow rufen/aufsteigen, absteigen** [M] <a id="r-sparrow"></a> | MD-SP n 38 → 48; n 8758 → 8780 → 8794 | Aufsteigen **≈ 10–12 Bilder** vom Kamerawechsel bis Sitzen (seitlicher Sprung); Absteigen **22 Bilder** bis Fuß am Boden, 36 bis zum Schnitt in Ego (±2, Fenster 54–57/s). Koordinator: Sitzen n 8758 und Figur neben dem Fahrzeug n 8780 bestätigt; ob der Fuß bei n 8780 schon aufsetzt, ist am Bild nicht sicher |
| **Ducken-Spam („Teabag“) im Arc Staff** [M, vorläufig] <a id="r-teabag"></a> | MD-TB n 2557 → 2644 | Hochpunkte über die rote Rüstung: **10 Zyklen in 87 Bildern = 8,7 Bilder je Zyklus**, Hub nur **≈ 0,07 KH** – bei diesem Takt erreicht die Figur die volle Hocke nicht. Vorläufig: Super-Haltung, Eingabe unbekannt (Makro wahrscheinlich) |
| Haltung Arc Staff im Stand [M Lage] <a id="r-arcstaff"></a> | MD-TB n 2520 | Stab beidhändig quer, links oben (22 / 57 %) nach rechts unten (52 / 82 %), **≈ 25°**, Jäger leicht gebückt |
| **Rutschen von vorn mit Schwert (Titan)** [O]/[M Lage] <a id="r-rutschen-vorn"></a> | MD-SF n 186 → 192–200 → 240 | ein Bein gestreckt vorn, das andere angewinkelt, Rumpf aufrecht; **Schwert bleibt senkrecht in der rechten Hand** wie im Stand. Kamera fährt zurück → keine KH. Selfie-Glitch, keine Retail-Kamera. Koordinator: n 194 am Bild gesehen (Figur klein) |
| Schwert-Slam, Schwert-Skaten, Sword-Fly [O] | MD-SW n 11040–11127; MD-SK; MD-FL | Fall mit Klinge nach unten, Staub, Aufrichten; Gleiten in hockeähnlicher Lage mit Rückenwaffe neben dem Schwert; Fliegen über Sprung-Angriff-Folgen (Figur 10–20 % H) |
| Angeln, Emote-Vorschau, Finisher [O] | MD-FI n 1250–1320; MD-EM; MD-FN, MD-FS | Angeln: Rute beidhändig über die rechte Schulter zurück, Wurf, Rute ≈ 80° steil. Emotes (2017): keines mit Waffe; Taunt Dance in breiter Hocke ≈ 0,7–0,8 der Standhöhe (30/s, Kamera je Emote evtl. verschieden). Finisher mit Kamerafahrt, nur Form |
| Lauf mit Langwaffe an der Schulter (Warlock, Bug 2024) [O] | MD-AJ n 120–2040 | weiße Langwaffe diagonal vorn an der rechten Schulter – bestätigt Bestand H-KW n 29060 |
| Aufsteigen auf eine Stufe ohne Hände (Titan, Nachtrag) [O] <a id="r-d2-stufe"></a> | H-CC n 3290–3310 | Knie hoch, keine Hände, Waffe bleibt in Rückenlage; ≈ 14 Bilder (±3). Kein Hochziehen |
| **Hocke eines Gegners aus Sicht eines zweiten Spielers (Jäger, Nachtrag)** [O] <a id="r-d2-gegner-hocke"></a> | MD2-MT (`noqzBxvSqy4`) n 23366–23412, echte 60/s | Todeskamera folgt dem Gegner: n 23380–23396 **geduckt, breitbeinig, Rumpf vorgebeugt** (Umriss 24–27 pp H), ab n 23400 aufrecht, n 23406 laufend (44 pp H). Die Kamera rückt nach – **keine KH, keine Übergangsdauer**. Erste Hocke ohne Super von außen |

### 2.3 The Division 2 – Messzeilen

| Vorgang | Quelle, Zeit (Bilder) | Messung |
|---|---|---|
| **Kein freies Ducken** [O] | MV-DV n 0–790 („Crouch“), alle neun Quellen | Das Video mit dem Titel „Crouch“ zeigt nur aufrechtes Gehen. In allen neun Quellen kommt eine Hocke nur **in Deckung** und **zwischen Deckungen** vor. Als Spielregel nicht durch eine Fach- oder Entwicklerquelle belegt |
| **Deckungshöhen** [M] <a id="r-dv-deckung"></a> | MV-TM linkes Teilbild: hoch n 5494, niedrig n 5650; seitlich n 6456/6500; Losgehen n 5520 | Hoch an der Barrikade: Kappe 37 / Sohle 96 % H = Bezug **1,0 KH (59 pp)**. **Niedrig (Hocke): 38 pp = 0,64 KH** (±0,05). Seitlich angelehnt am Pfeiler **0,92 KH**. Beim Losgehen in den geduckten Lauf **0,83 KH**. Koordinator: n 5494 und n 5650 am Bild bestätigt (eigene Lesung 0,63) |
| **Deckung zu Deckung (geduckter Lauf)** [M] <a id="r-dv-c2c"></a> | MV-TM n 5548 → 5626 | hohe Deckung verlassen → ruhige Hocke in niedriger Deckung **78 Bilder (1,30 s)**, ±2; Strecke unbekannt (Lauf von der Kamera weg) |
| **Geduckter Lauf seitlich** [M Lage] <a id="r-dv-geduckt"></a> | MV-TM n 6404 | Rumpf **≈ 45° vorgeneigt**, Kopf vor den Hüften, Knie tief; Gewehr tief zweihändig ≈ −50° |
| Einrasten in niedrige Deckung (Auto) [M, vorläufig] <a id="r-dv-einrasten"></a> | MV-LG n 25748 → 25770 | Abbremsen → ruhige Hocke **22 Bilder (0,37 s)**, ±3; Figur ≈ 25 % H, Kamera dreht mit |
| **Ausweichrolle** [M] <a id="r-dv-rolle"></a> | MV-AB aus der Deckung n 3117 → 3145 → 3165; aus dem Lauf n 3335 → 3353 → 3363 | Aus der Hocke: Hände/Schulter am Boden **+28**, Hocke **+48 Bilder (0,80 s)**, aufrecht +54. Aus dem Lauf: Boden **+18**, Hocke **+28**. Waagrechter Hechtsprung, Überschlag, Waffe bleibt am Rucksack. Bestand V-DS 22 / 38 liegt dazwischen – die Dauer hängt vom Start ab. Koordinator: Marker n 3117/3145/3165 am Bild bestätigt |
| **Über Mauer springen, zwei Landungen** [M] <a id="r-dv-mauer"></a> | MV-AB geteiltes Bild n 6487 → 6604 | Hände auf der Mauer n 6487–6490, oben n 6499–6505, Luftphase mit seitlich ausgestreckten Armen und laufenden Beinen, **Landung n ≈ 6556 (≈ 66 Bilder ab Krone)**; links Hocke, aufrecht **+18**; rechts Abrollen, aufrecht **+48**. Die Lesart weich/hart ist ohne Sprechertext nicht gesichert |
| Hinabspringen über Geländer [M, vorläufig] <a id="r-dv-gelaender"></a> | MV-AB n 5354 → 5386 | Hand aufs Geländer, Beine darüber, Fall mit hängenden Beinen, Landung aufrecht ≈ 32 Bilder (±3) |
| Laufen von hinten, Takt [M, vorläufig] <a id="r-dv-takt"></a> | MV-AB n 5186–5330 | Autokorrelation Beine 36 / 71 / 107, Rucksack 38 / 73 / 111 → **Zyklus ≈ 36–37 Bilder ≈ 3,3 Schritte/s**; nur 3 Zyklen (4-Zyklen-Regel nicht erfüllt) |
| Waffen am Rucksack beim Laufen [M Lage] | MV-AB n 5250 | zwei Langwaffen senkrecht links und rechts der Rucksackmitte; die linke überragt den Kopf um ≈ 5 pp H (Bestand V-KR mit Schalldämpfer ≥ 15 pp) |
| Hochziehen, Fall aus großer Höhe, Vault [O] <a id="r-dv-hochziehen"></a> | MV-AB n 6024–6048 und 6058–6230 (30/s); MV-SH n 8876–8892 | Hochziehen: beide Hände auf der Krone, ein Knie hoch. Große Höhe: Landung in tiefer Hocke, dann Rolle/Bauchlage. Vault: Gewehr senkrecht in der rechten Hand, Mündung oben |
| Schulterwechsel, Wiederbeleben, am Boden, Emotes [O] | MV-AC, MV-RH, MV-SB (≤ 35/s) | Schulterwechsel: Kamera springt, Figur dreht nicht. Wiederbeleben: Helfer kniet auf einem Knie. Emotes: Waffen bleiben am Rucksack, Neutralstand mit hängenden Armen |

### 2.4 Muster (Beobachtung)

1. **Destiny zeigt Bewegung von außen nur dort, wo das Spiel die Kamera wechselt.** Super, Schwert, Sparrow, Emote und Finisher sind gemessen oder
   gesichtet; die Grundbewegungen Ducken, geduckt Gehen, Klassensprünge und Hochziehen sind Ego-Zustände und von außen nur über seltene
   Bug-/Glitch-Aufnahmen zugänglich – in den durchgesehenen nicht gefunden. Der Kamerawechsel beim Super ist ein harter Schnitt mit ≈ 0,6 s Ansage.
2. **Division bindet die Hocke an die Deckung.** Statt eines freien Duckens gibt es drei Deckungshöhen (1,0 / 0,92 / 0,64 KH) und den geduckten Lauf
   zwischen Deckungen (0,83 KH, Rumpf ≈ 45° vor). Sprung gibt es nur an Kanten (Vault, Mauer, Geländer).
3. **Gewicht über Übergänge:** Landungen nach Angriff (Destiny) oder hohem Sprung (Division) gehen in eine Hocke mit 8–18 Bildern bis aufrecht oder in eine
   Rolle (+48); Landungen aus dem Lauf ohne Angriff kommen ohne Abfanghocke aus (Bestand 4–7 Bilder). Die Rolle dauert je nach Start 18–28 Bilder bis zum Boden.
4. **Zwei Hocken-Werte nahe beieinander:** Destiny-Ausholhocke ≤ 0,68 KH (Bezug Ausfallschritt), Division-Deckungshocke 0,64 KH – zwei Spiele, zwei Vorgänge, keine Klassenwerte.

## 3. Ziel 2 – Waffenaktionen und Waffenhaltung

### 3.1 Destiny 2 – Nachladen je Waffentyp (Ego)

Hauptquelle [WD-NIS](#q-nis): 64 Schnitte, davon 63 Nachlade-Abschnitte (einer ohne Bewegung), 59 mit Dauer (ohne: Abschnitte 0, 54, 55, 63).
- **Typ je Abschnitt** über die Kapitel von WD-XBI (dieselben Aufnahmen, 63 von 63 per Bildvergleich wiedergefunden). Untertypen (Automatik/Impuls/Scout/MP,
  Handkanone/Seitenwaffe) sind **nicht** belegt: keine Waffennamen im Video.
- **Normaltempo vierfach belegt:**
  1. legendärer Raketenwerfer 171 Bilder gegen Bestand 2,58–3,03 s;
  2. Zweitaufnahme WD-EV (201 gegen 203 bzw. 254 gegen 263 Bilder);
  3. sechs Abschnitte gleich den Exotic-Reihen WD-K12/WD-8UW mit belegtem Normaltempo (≤ 3 %; Startmarker gegen Bestand ±1);
  4. eigene Zeitlupenfassung des Kanals (`cdTDQpC6bh4`, 405 s ≈ 1,9 × 213 s) – das Hauptvideo ist die Normalfassung.

  Hinweis: Dass in der Bewegung kaum Doppelbilder vorkommen, schließt nur eine Verdopplung aus, keine Zeitlupe aus einer Hochraten-Aufnahme.
- **Marker:** „Beginn“ = erste Bewegung, „ruhig“ = 6 Bilder ohne Bewegung, ±3 Bilder.
- **Schrotflinten:** Die Abschnitte zeigen nur 2–3 Hülsen – keine Volladung.

| Typ (Kapitel) | Abschnitte | Beginn → ruhig | Bestand zum Vergleich ([nachladen.md](nachladen.md#2-messtabelle); Raketenwerfer [destiny2 › z-bb-rl-nachladen](destiny2.md#z-bb-rl-nachladen), Glefe [z-glefe-vexcalibur](destiny2.md#z-glefe-vexcalibur), [z-nk-glefe-lubrae](destiny2.md#z-nk-glefe-lubrae), übrige aus der Bestandsmatrix in destiny2.md) |
|---|---|---|---|
| Pistolen (Handkanone, Seitenwaffe) | 6 | 2,07–3,10 s (Median 2,41) | Seitenwaffe 1,1–1,75 s |
| MP und Gewehre | 18 | 1,77–3,35 s (Median 2,39) | MP 2,55 s bis Hüfte, Impuls 1,65, Scout 1,7–1,85 |
| Schrotflinte (Teilladung) | 3 | 3,22–3,48 s | Hawthorne 7 Hülsen 5,88, Baligant 5,77 |
| Scharfschütze | 5 | 2,12–3,55 s (Median 2,98) | Far Future 2,18 / 2,23 |
| Fusion / Linear / Spur | 2 | 2,80–3,63 s | Threaded Needle 3,30 |
| Werfer (Granat, Rakete) | 6 | 2,85–3,72 s (Median 3,33) | Raketenwerfer legendär 2,58–3,03, Prospector 4,48–4,62 |
| Maschinengewehr | 2 | 4,23–5,47 s | Shattered Cipher 4,87 |
| Bogen (Nachziehen) | 1 | 2,63 s (ein Showcase-Zyklus) | – |

**Abgleich mit dem Bestand:** Die Spannen überlappen mit dem Bestand. Außerhalb liegen Seitenwaffe (1,1–1,75 s), Impuls und Scout (1,65–1,85 s),
Raketenwerfer legendär (ab 2,58 s), Prospector (4,48–4,62 s), die Glefe des Bestands (2,28–3,07 s) und das MG mit Deckel (5,47 s, 0,6 s über Shattered Cipher) –
andere Modelle bzw. andere Endpunkte (z. B. MP „bis Hüfte“), kein Widerspruch.

**Abläufe je Bauform** (Phasen aus Bögen, ±4 Bilder)

| Bauform | Quelle | Ablauf | Beginn → Ende groß / ruhig |
|---|---|---|---|
| **Revolver-Handkanone** [M]/[O] <a id="r-revolver"></a> | WD-NIS n 622 → 757 / 770 | einhändig. Ablauf: (1) Mündung kippt hoch, (2) **Trommel schwenkt nach links aus** (≈ n 652), (3) Waffe steht senkrecht, Hülsen fallen, (4) Waffe quer vor die Brust, (5) linke Hand bringt den Schnelllader von links, (6) **Trommel schließt per Aufwärtsschwung**. Koordinator: Ruhe, Trommel offen, Rückkehr am Bild bestätigt | 2,25 / 2,47 s (zwei weitere 2,07–2,90 s) |
| Klapprahmen-Pistole <a id="r-klapp"></a> | WD-NIS n 168 → 273 | Rahmen kippt auf, linke Hand lädt von vorn oben | 1,50 / 1,75 s (schnellster Pistolenablauf) |
| Seitenwaffe mit Kastenmagazin <a id="r-seitenwaffe"></a> | WD-NIS n 1202 → 1388 | senkrecht, großes Magazin unten links (vermutlich Raketen-Seitenwaffe) | 2,67 / 3,10 s |
| **Gewehr, Kastenmagazin von unten** (Grundform) <a id="r-gewehr"></a> | WD-NIS n 7145 → 7285; gleiche Form in fünf weiteren | Mündung steil hoch nach rechts, altes Magazin fällt, linke Hand bringt neues von unten | 2,18 / 2,33 s (Spanne 1,77–2,50) |
| Gewehr, Rundtrommel <a id="r-trommel"></a> | WD-NIS n 5755 → 5956; WD-EV | Trommel unten heraus, neue von links, Waffe steil | 3,08 / 3,35 s (Zweitaufnahme 3,39) |
| Gewehr, Batterie im Seitenschacht <a id="r-batterie"></a> | WD-NIS n 3946 → 4122 | senkrecht, linke Hand seitlich am Gehäuse, Ladegriff oben | 2,50 / 2,93 s |
| Pumpflinte, Einzelhülsen <a id="r-pumpe"></a> | WD-NIS n 2580 → 2773 | Mündung ≈ 60° hoch, Hülsen **von unten**, **Pumpen am Ende** bei steiler Waffe | Teilladung |
| Scharfschütze, Magazin unten <a id="r-sniper"></a> | WD-NIS n 9176 → 9323 | Magazin unten heraus, Waffe senkrecht, neues Magazin, Kammer | 2,27 / 2,45 s |
| **MG mit Deckel und Gurt** <a id="r-mg"></a> | WD-NIS n 10268 → 10596 | Deckel klappt senkrecht hoch, Gurt eingelegt, Deckel zu, Schlag – Waffe **flach quer** | 5,20 / 5,47 s; MG mit Seitenkasten 3,88 / 4,23 |
| Fusion / Linear <a id="r-fusion"></a> | WD-NIS Abschnitt 51, 52 | Mündung steil hoch, Batterie seitlich, Schlag | 2,80 / 3,63 s bis ruhig |
| Granatwerfer: Kipplauf, Revolvertrommel, Wechseltrommel, Kasten <a id="r-granat"></a> | WD-NIS n 11069 → 11257 u. a. | Kipplauf: Hülse fällt, Hand setzt von unten ein. **Schwerer Werfer mit Revolvertrommel** (6 Kammern seitlich heraus, Waffe senkrecht) – im Bestand gab es bisher nur Prospector | 2,75 / 3,13 s (Revolvertrommel); übrige 3,03–3,47 s |
| **Raketenwerfer** <a id="r-rakete"></a> | WD-NIS n 11998 → 12169 | quer, Rakete von oben (wie Bestand); zweite Form steil hoch. Koordinator: Bewegung ab n 11998/11999, ruhig ab n 12169 per Bilddifferenz bestätigt | **171 Bilder (2,85 s)**; zweite Form 3,72 s |
| Bogen <a id="r-bogen"></a> | WD-NIS Abschnitt 44, 45 | kein Magazin: Bogen dreht, neuer Pfeil von rechts | 2,62 / 2,63 s |
| Glefe (Sonderform) | WD-NIS n 8066 → 8291 | Schaft hochgeworfen und gedreht, Klingenteil getauscht | 3,63 / 3,75 s (Bestand 2,28–3,07) |

**Sonderformen der Exotics** zerlegen die Waffe, werfen Teile hoch oder tauschen ganze Trommeln. Einige liegen am unteren Rand ihres Typs (1,83 und 1,92 s, unter dem Gewehr-Median 2,39) – ihre
Zeiten nicht als Typ lesen.

### 3.2 Destiny 2 – Waffenaktionen von außen

| Vorgang | Quelle, Zeit | Messung |
|---|---|---|
| **Nachladen Langwaffe von außen, Titan (Nachtrag)** [M HUD]/[O Körper] <a id="r-d2-nachladen-aussen"></a> | Bestand H-CC (`vzcGQI-O_qc`): n 218 → 279 und n 5093 → 5153 | Automatik o. ä. (Magazin 33, Kadenz am Zähler 10 Bilder je Schuss [O]): **letzter Schuss → Zähler voll 60–61 Bilder (1,0 s), zweimal** (±1; Koordinator am Zähler bestätigt). Körper [O]: Waffe **steil ≈ 65–70° links neben dem Kopf** bei n 5106–5126, also vor dem Zählersprung; die Figur läuft dabei weiter. Bestand H-CT: 72 Bilder bis voll, ≈ 78 am Körper. Teilnachladen n 838–878 [O]: Waffe zweimal steil (≈ 66° / 64°), dazwischen in Rückenlage. Perks unbekannt |
| **Nachladen Handkanone von außen, Titan (Nachtrag)** [M HUD] <a id="r-d2-hk-aussen"></a> | MD2-AN (`eFXF-P8dtPQ`) n 587 → 679 | HUD-Symbol Trommelrevolver, Magazin 24: **letzter Schuss → voll 92 Bilder (1,53 s)**, Pause vor der Eingabe möglich; Körper klein bzw. verdeckt, nicht lesbar |
| Nachladen von außen je Typ, sonst | WD-JB, WD-MA, WD-AJ, Bestand H-CT/H-KW | **weiter nicht lesbar**. Im Bug-Video WD-MA springt der Zähler 0 → 59 in 96 Bildern, die Figur ist dabei von Fähigkeitseffekten verdeckt; bei WD-JB fällt der Zähler ohne Nachladen. Am Körper: Bestand – Langwaffe senkrecht neben dem Kopf, ≈ 78 Bilder ([aussenansicht › 3.5](aussenansicht.md#a-h-nachladen)) – und Nachtrag H-CC [O] ([steil 65–70°](#r-d2-nachladen-aussen)) |
| **Schwert von außen (Titan, Lament)** [M Winkel] <a id="r-schwert-titan"></a> | WD-JB n 2220 (gleiche Form n 1620, 1920, 2520); n 2820 | Klinge **schräg vor dem Körper ≈ 58°**, Griff rechts unten auf Bauchhöhe, Klinge über die linke Schulter; beim Laufen quer auf Hüfthöhe nach rechts |
| Primärwaffe feuern (Titan, Bug) [O] | WD-JB n 3720 | an der rechten Schulter, Oberkörper verdreht – bestätigt Bestand |
| **Vergleich Warframe: Nachladen von außen** [M] | WD-XBI n 18322 → 18442 / 18491 | Schulterkamera hinten links; Gewehr aus der Vorhalte **≈ 52–55° nach rechts oben** gekippt, Rumpf und Schultern stehen, der Kopf neigt sich zur Waffe; 2,00 / 2,82 s (Warframe-Tempo nicht unabhängig belegt) |

### 3.3 The Division 2 – Nachladen je Waffenklasse (dritte Person)

Quelle: [OrcCorp-Showcases](#q-oc), Schießstand, Basiswaffen Stufe 30, Talente unbekannt.
- **Start:** Kamera und Figur verlassen den Anschlag (±2).
- **HUD:** Reserve- oder Magazinzähler springt (±1).
- **Ende der Körperanimation:** in keinem Fall sichtbar, weil die Figur danach abdreht, weggeht oder wieder anlegt. Deshalb „bis HUD“; in Titanfall und Gears lag
  HUD 0,2–0,3 s vor „ruhig“ ([aussenansicht › 3.4](aussenansicht.md#34-feuern-nachladen-und-wechsel-von-außen--ref-033)).

| Klasse, Waffe | Quelle, Bilder | Ablauf und Haltung | bis HUD |
|---|---|---|---|
| **MP, Converted SMG-9** [M] <a id="r-dv-smg9"></a> | V-OC1 `_408-500` n 880 → 952 | MP aufrecht vor der rechten Schulter, linke Hand am Magazin; Figur dreht danach ab | **72 Bilder (1,20 s)** |
| MP, MP5-N [M] <a id="r-dv-mp5"></a> | V-OC1 `_589-683` n 932 → 1015 | schräg ≈ 60°, dann aufrecht neben dem Kopf | **83 Bilder (1,38 s)** |
| **Sturmgewehr, FAMAS 2010** [M] <a id="r-dv-famas"></a> | V-OC1 `_131-204` n 881 → 971 | Waffe steil vor der rechten Schulter, Mündung oben; Nachladen läuft beim Weggehen weiter. Koordinator: Start n 881 und Reserve 714 → 678 bei n 971 am HUD bestätigt | **90 Bilder (1,50 s)** |
| Gewehr, SOCOM M1A [M] <a id="r-dv-socom"></a> | V-OC3 `_404-542` n 2728 → 2841 | fast senkrecht ≈ 80°, linke Hand unten am Schacht | **113 Bilder (1,88 s)** |
| **LMG mit Magazin, Classic RPK-74** [M] <a id="r-dv-rpk"></a> | V-OC2 `_0-80` n 1890 → 2007 | **senkrecht ≈ 85° rechts neben dem Kopf**, linke Hand am Schacht, zurück in den Anschlag +137. Koordinator: senkrechte Waffe n 1997 am Bild bestätigt | **117 Bilder (1,95 s)** |
| **LMG mit Gurt, Classic M60** [M] <a id="r-dv-m60"></a> | V-OC2 `_237-305` n 1749 → 1935 | Figur dreht seitlich, **Waffe waagrecht in Hüfthöhe**, beide Hände oben am Gehäuse | **186 Bilder (3,10 s)** |
| Pumpflinte M870, Einzelpatronen [M] <a id="r-dv-m870"></a> | V-OC2 `_376-649` n 1134–1228 | Flinte steil vor der rechten Schulter, **projiziert ≈ 45°** (n 1200, Blick von links hinten; Nachtrag: Koordinator und Richter lesen 40–45°, die 0.43-Angabe 60–70° hatte kein weiteres Bild), linke Hand lädt von unten | **28 / 36 / 29–30 Bilder je Patrone (≈ 0,5 s)** |
| **Magazin-Schrotflinte, ACS-12** (20 Schuss) [M] <a id="r-dv-acs"></a> | V-OC2 `_376-649` n 5508 → 5605 | Start ohne Pause nach dem letzten Schuss (n 5512 ±3), Waffe **steil ≈ 75°** rechts neben dem Kopf, Hände verdeckt; Fenster 55/s, Marker ±2 | **93 Bilder (1,55 s)** |
| **Magazin-Schrotflinte, Tactical SASG-12 K** (7 Schuss) [M] <a id="r-dv-sasg"></a> | V-OC2 `_376-649` n 7990 → 8112, bereit n 8137 | Lauf **fast senkrecht ≈ 85°** vor der rechten Schulter, Mündung oben; Kamera zurück im Anschlag ≈ +140. Koordinator: Reserve 74 → 67 zwischen n 8111 und 8114 bestätigt; der Kopf senkt sich deutlich erst ab ≈ n 7999 – Start daher n 7990–7999 | **113–122 Bilder (1,9–2,0 s)**, bereit 147 |
| Magazin-Schrotflinte, Black Market SASG-12 S [M] <a id="r-dv-sasg-s"></a> | V-OC2 `_376-649` n 9108 → 9236, bereit n 9261 | gleiche Form ≈ 85° (n 9170); Fenster 59/s | **128 Bilder (2,13 s)**, bereit 153 |
| **Röhrenflinte Super 90, Einzelpatronen** [M] <a id="r-dv-super90"></a> | V-OC2 `_376-649` n 10590–10770 | **Flinte tief vor der Hüfte, ≈ +20 bis +30°** (n 10700; Koordinator ≈ 21°, Agent 27–29°), rechte Hand am Griff. Am selben Blickwinkel steht die M870 steiler (≈ 45°) – die Röhrenflinte lädt also flacher als die Pumpflinte. Koordinator: Reserve 98 → 97 bei n 10626 bestätigt. Marine Super 90 (leer, 46/s) [O]: 8 Patronen in 215 Bildern, Mittel 28,7 | **29 / 29 / 29 / 28 Bilder je Patrone (0,48 s)** im 57/s-Fenster [M]; zwei weitere Abstände 29 / 29 im 47/s-Teil [O]; 7 Patronen ab Start 180 |
| **Präzisionsgewehr mit Magazin, SR-1** [M] <a id="r-dv-sr1"></a> | V-OC3 `_74-99` n 1310 → 1446 | Fernrohr verlassen = Start (n 1310 ±1), Gewehr **fast senkrecht ≈ 84°** vor der rechten Schulter; die SR-1 verlässt auch zwischen den Schüssen das Fernrohr – ein Repetierer mit Magazin, kein Halbautomat [O] | **136 Bilder (2,27 s)** |
| Halbautomat Paratrooper SVD [O] | V-OC3 `_13-74` n 1990–3640 | alle Schüsse im Fernrohr, nach dem letzten Schuss geht die Figur ohne Nachladen weg – **kein Nachladen von außen** in dieser Quelle | – |
| Revolver Regulus [O] <a id="r-dv-regulus"></a> | V-TB `_161-240` n 1975 → 2067; Teilnachladen n ≈ 2596–2630 | rechte Hand hebt den Revolver **steil neben den Kopf (≈ 80–90°)** – dieselbe Kippform wie die Langwaffen; 28/s | ≤ 92 Bilder ab letztem Schuss |
| Pistole Rapid 50 [O] <a id="r-dv-rapid50"></a> | V-TB `_513-589` n 696 → 763 | Figur im Gegenlicht hinter Deckung, Hände nicht sichtbar; 28/s | 67 Bilder ab letztem Schuss bis voll |
| **Ziehen: Langwaffe → Pistole (TDI Kard)** [O] <a id="r-dv-ziehen"></a> | V-TB `_513-589` n 4104–4140 | Gewehr über die rechte Schulter zum Rucksack (n 4112–4114) → rechte Hand an die rechte Hüfte → **Pistole in der Hand n 4130–4132**, dann einhändig tief vor der Hüfte. Bestand V-DS ≥ 18 Bilder passt; 24–28/s | ≈ 18–20 Bilder ab Gewehr weg |
| Repetierer Model 700, Einzelpatronen [M] <a id="r-dv-m700"></a> | V-OC3 `_13-74` n 1745–1916 | steil ≈ 70° | **43 / 43 / 37 Bilder je Patrone (0,62–0,72 s)** |
| **Repetieren mit Ausstieg aus dem Zielfernrohr** [M] <a id="r-dv-bolt"></a> | V-OC3: Model 700 n 1183–1268; M44 n 744–828, 863–946 | Schuss → Fernrohr verlassen +11 → Hand am Kammerstängel, Waffe bleibt an der Schulter → Rückkehr ins Fernrohr beginnt **+66–67 Bilder** nach dem Verlassen; drei Zyklen, zwei Waffen gleich | 66–67 Bilder (1,1 s) |
| Nachladen in niedriger Deckung [O] <a id="r-dv-nachladen-deckung"></a> | V-SW n 1316–1416 (50/s, Talente) | Figur kniet hinter Sandsäcken, Waffe **tief, ≈ 30° unter der Waagrechten** – andere Form als im Stand; nur ein Beispiel | – |
| Sturmgewehr AK-M, MP P90 [O] | V-OC1 | HUD verdeckt bzw. Figur verlässt den Stand vor dem Zählersprung (P90 ≥ 74 Bilder ohne Abschluss) | – |

### 3.4 Waffenhaltung je Körperpose

**Destiny 2** (Ego aus dem Bestand, außen wo belegt; „–“ = nicht gefunden):

| Typ | Sprint (Ego, Bestand) | Rutschen / Sprung | Nachladen (Ego, neu) | Außen (Halten, Feuern, Nachladen) |
|---|---|---|---|---|
| Handkanone | Waffe senkrecht, Lauf am oberen Rand | Rutschen: ≈ 10 % nach unten rechts, geneigt (Bestand) | einhändig, Trommel links, 2,1–2,9 s | – (Bestand H-CF2, 30/s: beidhändig); Nachladen nur am HUD 92 Bilder (Nachtrag); [0.44](#v-d2-hk-koerper): senkrecht neben dem Kopf [O, Glitch] |
| Seitenwaffe | senkrecht, ≈ 13° | – | senkrecht, Magazin unten links, 3,1 s | – |
| Automatik/Impuls/Scout/MP | Gewehr quer unten Mitte, Lauf nach links unten; Impuls fast aus dem Bild | – | Mündung steil hoch rechts, linke Hand unten, 1,8–3,4 s | Feuern und Lauf vorn an der rechten Schulter (Bestand H-CT, H-KW ≈ 32°), Nachladen senkrecht neben dem Kopf (Bestand), Tragen diagonal am Rücken |
| Langwaffe, Typ unbekannt (0.44) | – | Rutschen: [beidhändig vor der Brust ≈ −30 bis −40°](#v-d2-rutschen-waffe) [O, 30/s, ein Beispiel; Bestand H-NC: Waffe verstaut] | – | – |
| Schrotflinte | fast aus dem Bild | – | ≈ 60° hoch, Hülsen von unten, Pumpen am Ende | – (auch 0.44 nicht gefunden) |
| Scharfschütze | höher und mittiger, ≈ 30° links oben | Bestand unsicher | Magazin unten, senkrecht | Glitch: über dem Rücken (Bestand) |
| MG | – | – | flach quer, Deckel/Seitenkasten, 4,2–5,5 s | Lauf mit MG an der rechten Schulter; am Rücken (Bestand) |
| **Schwert** | (Stimmen: nur Quickfang mit „Ninja“-Haltung hinter dem Rücken) | **Rutschen: senkrecht rechts, unverändert** ([vorn](#r-rutschen-vorn)); **Sprung −11°, Landung +7°** ([Jäger](#r-schwertsprung)) | kein Nachladen | Stand senkrecht bzw. tief vorn-rechts (Bestand); Titan Lament ≈ 58° schräg vor dem Körper ([WD-JB](#r-schwert-titan)) |
| Super-Waffe (Arc Staff) | – | Ducken-Spam: Stab bleibt quer | – | quer ≈ 25°, links hoch |

**The Division 2** (Sturmgewehr/Gewehr, wo nicht anders genannt; Winkel zur Waagrechten, − = Mündung unten):

| Pose | Haltung | Winkel | Hände | Quelle |
|---|---|---|---|---|
| Menü / Inventar | diagonal vor der Brust | ≈ −20° | beidhändig | V-OC1 n 60, 1100 |
| Gehen (Tragen) | tief, Schaft an der Hüfte bzw. Brust | **−22 bis −45°** | rechte am Griff, linke am Handschutz | V-OC1 n 654, V-OC2 n 708, MV-DV n 60 |
| Sprint | tief vor dem Bauch | −30 bis −45° | beidhändig | Bestand V-DZ |
| Geduckter Lauf | tief zweihändig | ≈ −50° | beidhändig | [MV-TM n 6404](#r-dv-geduckt) |
| Deckung hoch (Barrikade) | schräg vor der Hüfte | −45° | rechte am Griff, linke am Handschutz | MV-TM n 5494 |
| Deckung hoch, seitlich am Pfeiler | senkrecht dicht am Körper | ≈ −90° | beidhändig | MV-TM n 6500 |
| Deckung niedrig | vor dem Oberschenkel | **≈ −35°** (Richter, Linienfit; Verlauf n 5630–5670 −25 bis −38°; Agent las −54°) | beidhändig | MV-TM n 5650 |
| Deckung niedrig, Bereitschaft (Präzisionsgewehr) | steil vor Brust und Gesicht | **≈ +70°** | beidhändig | MV-AB n 9120 |
| Vault | senkrecht in der rechten Hand | +90° [O] | rechte Hand | MV-SH n 8876 |
| Nachladen (Magazinwaffen) | steil bis senkrecht vor der rechten Schulter | **+60 bis +85°** | rechte am Griff, linke am Schacht | 3.3 |
| Nachladen Gurt-MG | waagrecht in Hüfthöhe | ≈ 0° | beide oben am Gehäuse | 3.3 |
| Nachladen Magazin-Schrot, Präzisionsgewehr mit Magazin | steil vor der rechten Schulter | **+75 bis +85°** | verdeckt | [3.3](#r-dv-sasg) |
| Nachladen Röhrenflinte (Super 90) | tief vor der Hüfte | **≈ +20 bis +30°** | rechte am Griff | [3.3](#r-dv-super90) |
| Nachladen Revolver | steil neben dem Kopf, einhändig | ≈ +80 bis +90° [O] | rechte Hand | 3.3 |
| Pistole mit Ballistikschild | gestreckter rechter Arm auf Augenhöhe | ≈ 0° [O] | einhändig (Schild links) | V-TB n 1440 |
| Gehen mit gezogenem Revolver | hängend an der rechten Hüfte | ≈ −90° [O] | rechte Hand | V-TB n 1200 |
| Nachladen Pistole in niedriger Deckung | waagrecht vor der Brust bzw. tief am Oberschenkel | **≈ +4°** bzw. ≈ −10° | eine Hand unten am Griff | [0.44](#v-dv-93r-deckung) |
| Nachladen Pistole im Stand | steil neben Schulter und Kopf | ≈ +67° [O] | – | [0.44](#v-dv-sb-pose) |
| Nachladen Revolver (Diceros, Regulus) | aufrecht bzw. steil vor der rechten Schulter | ≈ +70 bis +90° [O] | – | [0.44](#v-dv-regulus-leer) |
| Ziehen Revolver | Hand an die rechte Hüfte, Revolver tief vor dem Bauch nach vorn, dann Anschlag | – | rechte Hand | [0.44, 19 Bilder](#v-dv-zieh-rev) |
| Wegstecken Revolver | Revolver ins Holster, dann Langwaffe vom Rücken nach vorn | – | rechte Hand zuerst leer | [0.44, 22–24 Bilder](#v-dv-weg-rev) |
| Seil klettern | **keine Waffe in der Hand**, Langwaffen am Rucksack | – | beide über dem Kopf | [0.44](#v-dv-seil) |
| Nachladen in niedriger Deckung | tief, kniend | ≈ −30° [O] | – | V-SW |
| Zielen im Laufen | angelegt | −15 bis −20° | beidhändig | Bestand V-DZ |
| Rolle, Sprung, Fall, Hochziehen | **keine Waffe in der Hand**, Waffen am Rucksack | – | Hände stützen, Arme seitlich | MV-AB |
| Emote | Waffen am Rucksack | – | frei | MV-SB |
| Pistole im Menü | senkrecht hängend rechts | −90° | rechte Hand an der Hüfte | MV-NB n 30960 |

Je Klasse fehlen die meisten Posen (LMG, Schrot, MP, Pistole in Deckung, Lauf oder Vault): Die Schießstand-Showcases zeigen nur den Stand, die
Bewegungsquellen meist ein Gewehr.

### 3.5 Muster (Beobachtung)

1. **Nachladen von außen ist in beiden Spielen ein Arm- und Waffenvorgang mit großer Kippbewegung.** In Division steht die Magazinwaffe steil bis senkrecht
   vor der rechten Schulter – bei MP, Sturmgewehr, Gewehr und Magazin-LMG dieselbe Form. Bei Destiny (Bestand) steht die Langwaffe senkrecht neben dem
   Kopf; Warframe kippt ≈ 52–55° nach außen-oben, der Rumpf bleibt stehen.
2. **Division unterscheidet die Klasse über die Dauer, Destiny über die Bauform.** In Division: MP 72–83 < Sturmgewehr 90 < Gewehr 113 < Magazin-LMG 117 <
   Gurt-LMG 186 Bilder bis HUD; Magazin-Schrot 93–128, SR-1 136 (Nachtrag). Destiny zeigt im Ego je Bauform einen eigenen Ablauf (Revolver, Trommel, Deckel, von oben), die Dauern überlappen stark.
   Ausnahmen in beiden Spielen: Gurt-MG flach statt steil und am längsten; in Division lädt auch die Röhrenflinte Super 90 tief (+20 bis +30°).
3. **Ruhe unten, Bereitschaft oben (Division).** Die Mündung zeigt in Ruhe, Deckung und geduckt nach unten (Tragen −20 bis −45°, Deckung −35 bis −45°,
   geduckter Lauf −50°, seitlich am Pfeiler senkrecht), in Bereitschaft nach oben (+70°, ein Beispiel; Vault +90° [O]). Akrobatik geschieht mit freien Händen; die Waffen bleiben am Rucksack sichtbar.
4. **Destiny-Schwert bleibt in der Hand.** Beim Rutschen steht es unverändert senkrecht, beim Sprung tief rechts-hinten, bei der Landung waagrecht. Mit
   Feuerwaffen sind Sprint, Rutschen und Sprung von außen nicht belegt – in Bug-Aufnahmen ist die aktive Waffe beim Laufen oft nicht zu sehen (Bestand 0.42).

## 4. Bewertung: gut, nicht so gut, für wen

**Quellen:**
- **Spielerstimmen:** 37 Reddit-Beiträge, je mit Datum, Punktzahl, Zustimmungsanteil und Top-Kommentaren über das Archiv Arctic Shift geprüft. Punktzahlen
  sind Archivstand. Reddit selbst lud per curl nicht (403).
- **Fach- und Entwicklerquellen:** 9; zwei davon nur Suchauszug.
- **Kürzel:** sind die Reddit-IDs, Liste in [4.1](#41-quellen-der-bewertung).
- **Nicht wiederholt:** die Quellen P/Q/B/W aus [aussenansicht › 5.1](aussenansicht.md#51-quellen-der-bewertung). Eigene Einschätzungen sind als solche markiert.

| Spiel | Gegenstand | Gut (warum) | Nicht so gut (warum) | Für wen | Spielerstimmen | Entwickler/Fach |
|---|---|---|---|---|---|---|
| **Destiny 2** | Figur von außen (Turm, Menü) | Animationen „so gut wie in Ego“ (10awbks, 209 P.); Fähigkeiten in dritter Person als Wunsch (zsx06x, 548 P.) | Umhang klebt an den Schulterblättern, Roben durchdringen den Boden (10awbks); Warlock-Menüstand „schwebt“, D1-Stand gewünscht (jqibag, 255 P.); Haltung wählbar gewünscht (oi1chw, 1058 P.) | Mode-Spieler, Warlock-Spieler (geteilt) | wiederkehrend; Gegenstimme „Schwebestand einzigartig“ | K1 (nur Ego) |
| Destiny 2 | Super- und Fähigkeitsanimationen | [Einschätzung] klare, kurze Ansage (≈ 0,6 s, Kamera weicht zurück) | Rift-/Barrikaden-Wirkanimation „unerträglich langsam“ (ka3wqt, 291 P.); Super sperrt Momentum (cetman, klein) | PvE, PvP | wiederkehrend; Gegenstimme Balance | – |
| Destiny 2 | Emote „Power Rising“ | – | soll in der Ladehaltung schleifen (i8aljs, 2244 P., 97 %) | Käufer | Einzel, hoch bewertet | K2: Community-Antwort „keine Versprechen“; Änderung nicht gefunden |
| Destiny 2 | Schwerthaltung im Sprint | Quickfang-„Ninja“-Haltung beliebt (75j3e2) | Ergo Sum ohne die Leichtrahmen-Haltung (1dc7yeo, 102 P.; 1d8rsqv) | Schwertspieler | wiederkehrend | Änderung nicht gefunden |
| Destiny 2 | Nachladeanimationen | Exotics mit eigener Animation beliebt (13v34pk, 483 P.; qeluma; ac5qm9) | wenige Rigs für Legendaries, Schrot immer Einzelpatrone (gu5age, 112 P.; zfv8zm, 214 P., 81 %; 8tzlt5, 406 P.) | Waffenliebhaber | wiederkehrend 2018 → 2022 | K4 (TWAB 21.05.2020: Reload-Stat setzt die Animationsgeschwindigkeit je Archetyp) |
| Destiny 2 | Nachladen in dritter Person | – | Quicksilver Storm zeigte in dritter Person die Sonder-Nachladeanimation auch beim normalen Nachladen | – | Einzel (Bug) | **K5: behoben 28.11.2023** – belegt, dass Destiny eigene Nachladeanimationen für die Außenansicht hat |
| **The Division 2** | Sprint und Laufen von außen | „schwer und realistisch“ (9z5180, Kommentar); „beste Charakteranimationen“, Rutschen über die Motorhaube in Deckung gelobt (15q4nv4, 69 P.) | „Windel-Watscheln“ (9z5180, 93 P.; cv91pu, 164 P.; apgcxl), 45°-Neigung (aom0ce, 0 P.); seit 2023 Sprint → Stopp ohne Überblenden (11s4686, 42 P.), 2024 nach Spielerangabe unverändert (1bzstxx) | Realismus-Spieler (gespalten) | wiederkehrend seit der Vorabversion 2018 | – (kein Entwicklerzitat gefunden) |
| The Division 2 | Deckung, Klettern, Wiederbeleben | [Einschätzung] Höhenstufen klar lesbar (1,0 / 0,64 KH); Deckungs-Tipps gelobt (15tbpwv, 114 P.) | Animationssperre nach dem Klettern (1twefo9, 37 P., 2026); Hänger beim Wiederbeleben | Alle | wiederkehrend | K7 (TU4: Bewegung um runde Deckung), K8 (TU7: Wiederbeleben-Hänger behoben) |
| The Division 2 | Nachladen | Nachladeanimation „außerordentlich schön“ (15q4nv4, Kommentar); [Einschätzung] Klasse an der Dauer lesbar | Nachladen blockiert Aufheben und Wiederbeleben (b3x5y4); RPK mit fremder Nachladeanimation (gz8w2v); Verzögerung mit Schild (j70h8n) | PvP, Waffenkenner | wiederkehrend | **K6 (TU6, 16.09.2019): M60 durchdrang die Figur beim Nachladen, behoben**; K7 (Schild-Nachladen mit falscher Animation, behoben) |
| The Division 2 | Waffenhaltung im Sprint | „Himmelwärts“-Haltung mit Mündung oben beliebt (1c6fwcc, Kommentar) | SMG-Sprint: drei Haltungen „ohne Logik“, SMG-9 wie Pistole (1c6fwcc); Zwei-Hand-Wunsch schon in Division 1 (7ky957, D1) | MP-Spieler | wiederkehrend D1 2017 → D2 2024 | – |

**E2 – Lehren für Critic, BALLON und Cube Escape (Vorschlag, dort entscheiden)**

- **Übernehmen:**
  - **Eine** steile Nachladeform für alle Magazinwaffen (Waffe senkrecht neben dem Kopf). Die Klasse zeigt sich über die Dauer (Division 72–186 Bilder) und
    eine Ausnahme für Gurtwaffen. Einschätzung: von oben in der Isometrie lesbar ([3.3](#33-the-division-2--nachladen-je-waffenklasse-dritte-person)).
  - Waffe in Ruhe mit der Mündung nach unten (Division −20 bis −50°), in Bereitschaft nach oben ([3.4](#34-waffenhaltung-je-körperpose)).
  - Fähigkeiten mit kurzer Ansage von ≈ 0,6 s ([Super](#r-super)).
- **Übernehmen oder testen:** Hocke als Höhenstufe von ≈ 0,64 KH ([Division](#r-dv-deckung)) bzw. ≤ 0,68 KH ([Destiny](#r-sentinel), Bezug Ausfallschritt). Ob der Roboter frei ducken darf oder
  nur an Deckung (Division), entscheidet Cube Escape.
- **Testen:**
  - Akrobatik (Rolle, Sprung, Klettern) mit freien Händen und der Waffe am Rücken (Division) gegen Waffe in der Hand (Destiny-Schwert).
  - Rolle 18–28 Bilder bis zum Boden und Landung mit Hocke +18 bzw. Rolle +48 als Startwerte.
- **Vermeiden:**
  - Stopp ohne Überblenden: Division-Spieler kritisieren ihn seit 2023.
  - Waffenhaltungen ohne erkennbare Regel je Waffe, z. B. SMG-Sprint in Division.
  - Gurtwaffen, die beim Nachladen den Körper durchdringen (Division TU6).

### 4.1 Quellen der Bewertung

**Spieler** (alle `https://www.reddit.com/r/<Sub>/comments/<id>/`, geprüft über Arctic Shift am 27.11.2026; Datum in UTC)

| Spiel und Thema | Beiträge (Datum) |
|---|---|
| Destiny 2, Bewegung und Posen | [10awbks](https://www.reddit.com/r/DestinyTheGame/comments/10awbks/) (13.01.2023) · [zsx06x](https://www.reddit.com/r/DestinyTheGame/comments/zsx06x/) (22.12.2022) · [oi1chw](https://www.reddit.com/r/DestinyTheGame/comments/oi1chw/) (11.07.2021) · [jqibag](https://www.reddit.com/r/DestinyTheGame/comments/jqibag/) (08.11.2020) · [i8aljs](https://www.reddit.com/r/DestinyTheGame/comments/i8aljs/) (12.08.2020) · [9br2ip](https://www.reddit.com/r/DestinyTheGame/comments/9br2ip/) (31.08.2018) · [cetman](https://www.reddit.com/r/DestinyTheGame/comments/cetman/) (18.07.2019) · [ka3wqt](https://www.reddit.com/r/DestinyTheGame/comments/ka3wqt/) (09.12.2020) · [1dc7yeo](https://www.reddit.com/r/DestinyTheGame/comments/1dc7yeo/) (09.06.2024) · [1d8rsqv](https://www.reddit.com/r/DestinyTheGame/comments/1d8rsqv/) (05.06.2024) · [75j3e2](https://www.reddit.com/r/DestinyTheGame/comments/75j3e2/) (10.10.2017) |
| Destiny 2, Nachladen | [13v34pk](https://www.reddit.com/r/DestinyTheGame/comments/13v34pk/) (29.05.2023) · [qeluma](https://www.reddit.com/r/DestinyTheGame/comments/qeluma/) (24.10.2021) · [gu5age](https://www.reddit.com/r/DestinyTheGame/comments/gu5age/) (31.05.2020) · [ac5qm9](https://www.reddit.com/r/DestinyTheGame/comments/ac5qm9/) (03.01.2019) · [zfv8zm](https://www.reddit.com/r/DestinyTheGame/comments/zfv8zm/) (08.12.2022) · [15ye6g5](https://www.reddit.com/r/DestinyTheGame/comments/15ye6g5/) (22.08.2023) · [dovdjy](https://www.reddit.com/r/DestinyTheGame/comments/dovdjy/) (29.10.2019) · [8tzlt5](https://www.reddit.com/r/DestinyTheGame/comments/8tzlt5/) (26.06.2018) · [a3wqw7](https://www.reddit.com/r/DestinyTheGame/comments/a3wqw7/) (07.12.2018) |
| The Division 2, Bewegung | [9z5180](https://www.reddit.com/r/thedivision/comments/9z5180/) (21.11.2018) · [15q4nv4](https://www.reddit.com/r/thedivision/comments/15q4nv4/) (13.08.2023) · [cv91pu](https://www.reddit.com/r/thedivision/comments/cv91pu/) (25.08.2019) · [apgcxl](https://www.reddit.com/r/thedivision/comments/apgcxl/) (11.02.2019) · [aom0ce](https://www.reddit.com/r/thedivision/comments/aom0ce/) (08.02.2019) · [11s4686](https://www.reddit.com/r/thedivision/comments/11s4686/) (15.03.2023) · [1bzstxx](https://www.reddit.com/r/thedivision/comments/1bzstxx/) (09.04.2024) · [1twefo9](https://www.reddit.com/r/thedivision/comments/1twefo9/) (04.06.2026) · [15tbpwv](https://www.reddit.com/r/thedivision/comments/15tbpwv/) (17.08.2023) |
| The Division 2, Nachladen und Haltung | [b3x5y4](https://www.reddit.com/r/thedivision/comments/b3x5y4/) (21.03.2019) · [b6ymr8](https://www.reddit.com/r/thedivision/comments/b6ymr8/) (29.03.2019) · [b7sr8n](https://www.reddit.com/r/thedivision/comments/b7sr8n/) (31.03.2019) · [j70h8n](https://www.reddit.com/r/thedivision/comments/j70h8n/) (07.10.2020) · [gz8w2v](https://www.reddit.com/r/thedivision/comments/gz8w2v/) (08.06.2020) · [lhq3a4](https://www.reddit.com/r/thedivision/comments/lhq3a4/) (11.02.2021) · [1c6fwcc](https://www.reddit.com/r/thedivision/comments/1c6fwcc/) (17.04.2024) · [7ky957](https://www.reddit.com/r/thedivision/comments/7ky957/) (20.12.2017, **Division 1**) |

**Fach und Entwickler**

| Kürzel | Quelle | Inhalt |
|---|---|---|
| K1 | [GDC 2015, Helsby (Bungie): The Art of First Person Animation for Destiny](https://www.gdcvault.com/play/1022297/The-Art-of-First-Person) | nur Ego |
| K2 | [Community-Antwort zu Power Rising](https://devtrackers.gg/destiny2/p/45fcdace-bungie-please-change-the-power-rising-super-saiyan-emote-to-loop-in-its-charge-up-stance-until-user-input-cancels) | Zuordnung zu Bungie nur über PCGamesN (Bestand W10) |
| K3 | TheGamer zu 3-Peeking | 404, Suchauszug; Inhalt im Bestand W4/W10 |
| K4 | [This Week At Bungie 21.05.2020](https://devtrackers.gg/destiny2/p/6806283e-this-week-at-bungie-5-21-2020) | Reload-Stat und Animationsgeschwindigkeit je Archetyp |
| K5 | [Update 7.3.0, 28.11.2023 (ComicBook)](https://comicbook.com/gaming/news/destiny-2-season-of-the-wish-d2-update-patch-notes/) | Quicksilver-Storm-Fix in dritter Person |
| K6 | [Division 2 TU6, 16.09.2019 (MP1st)](https://mp1st.com/news/division-2-title-update-6-patch-notes-revealed-ahead-release) | M60 durchdrang die Figur beim Nachladen; falsche Animation beim Zielen an der Wand |
| K7 | [Division 2 TU4 (Newsweek)](https://www.newsweek.com/division-2-update-109-title-4-gunner-gunslinger-patch-notes-exotic-1444454) | Schild-Nachladen mit falscher Animation; Bewegung um runde Deckung |
| K8 | [Division 2 TU7](https://devtrackers.gg/the-division/p/96a85f97-title-update-7-episode-3-patch-notes) | Hänger beim Wiederbeleben |
| K9 | Division 2 TU 18.2 (dsogaming) | 403, Suchauszug |

Die vollständige Liste mit Punkten, Zustimmung und Gegenstimmen steht in `data/repertoire.json` › `player_voices`, `dev_sources`.

## 5. Offen und nicht messbar

Mit Grund – nicht mit denselben Quellen wiederholen:

- **Destiny 2, Grundbewegungen von außen:**
  - **Was fehlt:** echtes Ducken, geduckt Gehen, Übergang Stand ↔ Hocke, Sprungarten je Klasse ohne Schwert (Lift, Gleiten, Dreifachsprung),
    Hochziehen an Kanten, Jäger-Ausweichen und Sprinthaltung.
  - **Warum:** In 21 geprüften Quellen und in H-KW 880–1440 s findet sich keine Aufnahme bei echten 60/s mit stehender Vergleichsfigur. 0.44 prüfte
    weitere 12 Quellen (Sicht eines zweiten Spielers, Glitches): geduckt Gehen und Rutschen nur bei 30/s oder ohne Maßstab, Klassensprünge nur Destiny 1. Nachtrag: H-CC ganz durchgesehen
    (keiner dieser Zustände), MD2-AN grob; die einzige Hocke von außen ist ein Gegner in der Todeskamera ohne festen Maßstab.
  - **Seit 0.44 Runde 3:** Hocke in KH zweimal, aber nur in Glitch-Clips ([Warlock 0,65](#v-d2-rb-kh) [M] im Gleit-Glitch, [Titan ≈ 0,8](#v-d2-titan-hocke-kh) [O] 30/s),
    Stand → Hocke 9–11 Bilder, Titan-Lift [O]. **Weiter offen:** Hocke ohne Glitch bei 60/s, geduckt Gehen bei 60/s (Runde 3 nur Titan [O] 30/s), Aufstehen ohne
    Angriff (im Gleit-Glitch nur über einen Schwertschlag), Lift, Gleiten und Dreifachsprung bei 60/s, Hochziehen, Ausweichen, Waffenwinkel im Sprint. Entwickler-Reels (Final Shape, 60/s) zeigen keine Spielerfigur.
  - **Seit 0.46:** [Hocke ohne Glitch](#v-d2-kc-hocke-kh) und [Aufstehen ohne Angriff](#v-d2-kc-auf) bei 60/s an einem Warlock-Gegner (Todeskamera); [Titan-Lift bei 60/s](#v-d2-kc-jb-lift2) nur [O] im Glitch.
    **Weiter offen:** geduckt Gehen bei 60/s, Hocke anderer Klassen ohne Glitch, Klassensprünge ohne Glitch, Hochziehen, Ausweichen. Weg: Todeskamera-Clips aus Trials ab 2023.
  - **Seit 0.47:** `z0J5M45t_gM` und `G0strqKKb7I` ganz gesichtet ([9](#9-ref-047-prowl--zwei-glitch-clips-bei-60s)) – keiner der offenen Zustände; nur [Titan-Lift-Zündung](#v-d2-pr1-lift) am Einzelbild
    und eine [Warlock-Sprungform](#v-d2-pr2-sprung) [O], beides im Glitch.
  - **Weg:** Sicht eines zweiten Spielers (Crucible-Clips mit Ducken von vorn, Twitch), Beta-Vergleiche nur für Form (`wXqpcJXcK_k`, `5JTOhdfcC_c`, 30/s)
    oder eigener Mitschnitt.
- **Destiny 2, Nachladen von außen je Typ:** Schrot und Scharfschütze sind von außen nicht gefunden (auch nicht in 0.44; `eFXF-P8dtPQ` lückenlos geprüft:
  nur MG, Handkanone, Granatwerfer; Schrot je Hülse nur Ego; Runde 3: [Power-Waffe Magazin 3](#v-d2-power-nachladen) nur am Symbol, Typ offen). Raketenwerfer und Handkanone
  gibt es seit 0.44 am HUD, den Körper nur in der Dawning-Glitch-Haltung. 0.47: in beiden gesichteten Glitch-Clips haben die Spezialwaffen keine Reserve – kein Nachladen ([9.2](#v-d2-pr1-keine-reserve)).
  Die steile Phase der Primärwaffe ist seit 0.47 einmal [ganz bei 60/s](#v-d2-pr2-steil) belegt. Die Bug-Videos zeigen den Vorgang
  verdeckt oder zu klein, Suchen nach „both viewpoints“ treffen Destiny 1 oder 30/s. Dass es eigene Außenanimationen gibt, belegt K5.
- **Destiny 2, Untertypen im Nachladekatalog** (Automatik/Impuls/Scout/MP, Handkanone/Seitenwaffe): Das Video blendet keine Namen ein. Weg: Ultraclocked-Einzelshowcases
  mit Menübild.
- **Destiny 2, Waffenhaltung im Rutschen und Sprung je Typ (Ego):** Showcases bewegen sich nicht.
- **The Division 2, Pistole/Revolver:** seit 0.44 bei 60/s gemessen: Pistole ([93R](#v-dv-93r-leer)), Revolver ([Diceros, Regulus](#v-dv-regulus-leer)),
  [Ziehen](#v-dv-zieh-rev) und [Wegstecken](#v-dv-weg-rev). Offen: Weg der Langwaffe beim Ziehen (vor dem Körper verdeckt), Wirkung des Holster-Talents (Weg: `zTo5IvDfdoo` „Testing DodgeCity Holster with D25“, 30/s, als [O]),
  Streuung 60/88 beim Regulus, Waffennamen der 13 Showcase-Vorgänge (V-SB, 30/s).
  0.46: ein Kandidat für den Wechsel Langwaffe ↔ Langwaffe war eine Kameradrehung ([v-dv-kc-kein-wechsel](#v-dv-kc-kein-wechsel)); das Holster-Talent gibt es weiter nur bei 30/s (`qYgSt_lFS7c`, `zTo5IvDfdoo`).
  0.48: [Langwaffe ↔ Langwaffe 37–40 Bilder](#v-dv-fw3-wechsel-ab) ab Leiste (Weg [O]), [Gewehr beim Ziehen der Pistole erst senkrecht rechts, dann auf dem Rücken](#v-dv-fw1-weg-gewehr); offen bleibt, wann die Hand beim Langwaffenwechsel leer ist (nur [FW-NR](#v-dv-fw2-wechsel) [O]).
- **The Division 2, Ende der Körperanimation beim Nachladen:** in allen Showcases verdeckt. Halbautomatisches Präzisionsgewehr: die SVD wird im Showcase
  nicht nachgeladen, die SR-1 ist ein Repetierer – ein Halbautomat von außen fehlt weiter. 0.48: Ende einmal im Stand sichtbar ([FW-NR](#v-dv-fw2-nachladen-stand), Zähler 11 Bilder vor
  dem Anschlag); in Deckung fällt es mit dem Hervorkommen zusammen.
- **The Division 2, Nachladen in hoher Deckung, links/rechts, im Laufen, Sprint, Vault oder Rolle je Klasse:** nicht gefunden (Schießstand). Ob sich der Ablauf in Deckung
  ändert, zeigt nur ein Beispiel mit Talenten (V-SW, 50/s). 0.48: niedrige Deckung, Deckungswechsel, Laufen und Schild für Sturmgewehr/Langwaffe und Magazin-Schrot bei 60/s
  ([10.2](#102-the-division-2--messzeilen)); offen bleiben hohe Deckung, Sprint, Vault und Rolle.
- **The Division 2, weitere Bewegungen:**
  - **Nur 30/s-Clips:** Abseilen, Kriechen (Leiter seit 0.48 bei 60/s: [156 Bilder](#v-dv-fw2-leiter)), Wiederbeleben durch einen knienden Mitspieler (ohne knienden Helfer seit 0.46 bei 60/s: [391 Bilder](#v-dv-kc-wiederbeleben)).
  - **Nicht bildgenau gefunden:** Granatenwurf, Blindfeuer (seit 0.48: [Geschütz](#v-dv-fw2-geschuetz), [Drohne](#v-dv-fw2-drohne), [Hervorkommen ohne Körperübergang](#v-dv-fw1-hervor)).
  - **Nur ≤ 35/s:** Schulterwechsel, Emotes.
  - **Nicht trennbar:** Sprint gegen Laufen (keine Eingabeanzeige).
  - **Kein Weltmaßstab:** Strecken in KH (Rolle, Deckung zu Deckung).
- **Normaltempo:** belegt für WD-NIS. Für MD-AB, MD-SW, die Division-Showcases und Warframe ist es nicht über eine Uhr belegt; kein Zeitlupenhinweis.
- **Freies Ducken in Division als Spielregel:** nur beobachtet, keine Entwickler- oder Wikiquelle.

## 6. Prüfung und Zählung

- **Unteragenten:** fünf, wie in [1](#1-quellen-und-methode); keiner schrieb ins Repo oder lud selbst.
- **Nachmessung durch den Koordinator: 11 Stellen, 10 bestätigt, 1 teilweise** (eigene Einzelbilder bzw. Bilddifferenz):
  - Sentinel-Hocke 0,66–0,69 gegen 0,68 KH;
  - Super-Wechsel Sentinel n 18856/18892;
  - Jäger-Schwertsprung n 7520/7524/7589/7597;
  - Rutschen von vorn n 194;
  - Revolver n 622/652/757/770;
  - Raketenwerfer 171 Bilder per Bilddifferenz;
  - FAMAS Start n 881 und Reserve 714 → 678 bei n 971;
  - RPK senkrecht n 1997;
  - Division-Deckungshöhen n 5494/5650 (eigene Lesung 0,63);
  - Rolle n 3117/3145/3165;
  - **teilweise:** Sparrow-Absteigen – Fuß am Boden bei n 8780 nicht sicher.
- **Quellen:**
  - Die Agenten prüften Kanal, Datum und Titel aller Videos per yt-dlp vor der Sperre.
  - Der Koordinator prüfte 5 IDs (`nis07-5BXuo`, `VzjtHWEFrNw`, `-CqNxaKFcD8`, `RMLZqmCW4q4`, `g0iFqDZC_Qw`) per oEmbed: Kanal und Titel passen.
  - Fach- und Spielerquellen selbst nachgeladen: K5 mit Fix-Text, K6 mit M60-Text; **alle 37 Reddit-IDs** über Arctic Shift (Sub, Titel, Datum,
    Punkte) – drei Daten um einen Tag auf UTC korrigiert.
- **Übernommen und nicht übernommen:**
  - **Übernommen:** die Mess- und Sichtzeilen der vier Messagenten (MD 33, MV 26, WD 63 Katalogabschnitte, 17 Phasen- und 7 Außenzeilen, WV 22) und
    37 Spieler- sowie 9 Fachquellen.
  - **Korrigiert:**
    - Die Kürzel R1–R39 des Rechercheagenten waren zwischen Tabelle und Liste verschoben; hier stehen die Reddit-IDs.
    - Die Sentinel-Vergleichspose ist ein Ausfallschritt; die Hocke steht als ≤ 0,68 KH.
    - Nach dem Richter (Runde 1): Gewehrwinkel in niedriger Deckung −54° → ≈ −35° (Linienfit am Einzelbild), Ruhe-Spanne neu gefasst; 63 statt 64 Abschnitte,
      59 statt 57 mit Dauer; Normaltempo vierfach statt fünffach; Abgleich mit dem Bestand und Sonderformen umformuliert; Zählung der Stellen; Exotic-Reihen in › 1; Eintrag für V-OC3 in `clips.json`.
  - **Nicht übernommen:**
    - Zeiten aus Quellen unter ≈ 50 echten Bildern/s, nur als Form geführt.
    - Die Warframe-Mediane aus der automatischen Segmentierung, nur [O] im JSON.
    - Die Deutung „weiche gegen harte Landung“ beim Mauersprung, nur als Beobachtung geführt.
- **Zählung:**
  - 2 Spiele, Warframe als Vergleich.
  - 43 Video-IDs eingereiht (42 geladen, 1 gescheitert), dazu weitere nur per Metadaten geprüft. Gemessen bzw. ausgewertet je Agent:
    MD 9, MV 6, WD 8, WV 4 (einzelne Videos bei zwei Agenten).
  - `data/repertoire.json` › `examples`: 149 Einträge = 63 Katalogabschnitte des Nachladevideos, 8 Phasenzeilen zu Katalogabschnitten derselben Aufnahme
    (Feld `same_segment`), 57 weitere Mess- und Sichtzeilen und 21 aus dem Nachtrag (Feld `agent` „wv2/md2 (Nachtrag 28.11.2026)“).
  - 37 Spieler- und 9 Fachquellen.
  - ≈ 20 eigene Prüfbilder des Koordinators.
- **Nachtrag 28.11.2026:**
  - **Nachmessung des Koordinators: 8 Stellen, 6 bestätigt, 2 verworfen.**
  - **Bestätigt:**
    - Tactical SASG-12 K: Reserve 74 → 67 zwischen n 8111 und 8114. Der Start ist unscharf (n 7990–7999), daher steht 113–122.
    - Super 90: Reserve 98 → 97 bei n 10626.
    - Haltung M870 gegen Super 90 am selben Blickwinkel: ≈ 45° gegen ≈ 21°.
    - Destiny-Zähler 1 → 0 → 33 bei n 218/279 und 5093/5153: 60–61 statt 61–62 Bilder.
    - Steile Waffe neben dem Kopf bei n 5116.
    - Kapitel-Übersicht des Schrot-Abschnitts: 8 Bilder.
  - **Verworfen:**
    - „Tragehaltung −42°“: Das ist die Rückenwaffe des Bestands.
    - Fall ≈ 50 Bilder: Bei n 3468–3482 ist die Figur noch in der Luft.
  - **Klasse:** In H-CC laut Bestand Titan, nicht Warlock.
  - **Nicht übernommen:** Lauf-Takt (2 Zyklen, Bestand hat 4), Lanzensprung (unklar) und Feuerhaltung +32 bis +38° (bestätigt nur den Bestand H-KW ≈ 32°).
  - **Quellen:** 10 Ladungen (7 Videos, davon `vzcGQI-O_qc` Bestand H-CC, und 3 Abschnitte), 26 IDs per Metadaten geprüft. Die Kanäle stammen aus `info:` des Laders, also yt-dlp nach der Sperre.

## 7. REF 0.44 „Vantage“ – neue Quellen für die offenen Punkte

Auftrag des Nutzers am 28.11.2026: „Suche nach weiteren Quellen und analysiere die fehlenden Punkte“ aus [5](#5-offen-und-nicht-messbar). Gesucht wurde
gezielt nach der Sicht eines zweiten Spielers, nach Third-Person-Glitches mit Feuerwaffen und nach Seitenwaffen in Division. Alle Abrufe liefen über den
einen Lader (18 Suchen, 25 Metadaten, 16 Downloads, keine Sperre). Jede Video-ID wurde vor dem Auftrag gegen Bestand und Cache gesucht (Lehre 0.43):
vier Kandidaten waren schon Bestand (D-HD, D-IGN, `fFRqOJsNYx4`, `tyaeI_vF-Ww`); zwei davon tragen hier nur neue Größen (Nachladen am HUD).

### 7.1 Quellen

| Kürzel | ID | Kanal \| Datum \| Titel | echte Rate | Art / Sicht | hier |
|---|---|---|---|---|---|
| <a id="q-v-ig"></a>MD3-IG (Bestand D-IGN) | [`HCI6oocEksk`](https://www.youtube.com/watch?v=HCI6oocEksk) | IGN \| 24.12.2017 \| How to Play Destiny 2 in Third Person | 58–60 in den Messfenstern (n 4950–5020, 5440–5630); der Bestandswert 53/s gilt für f 3618–4056 | Dawning-Glitch (Warlock) | Raketenwerfer, Primärwaffe am HUD |
| MD3-HD (Bestand D-HD) | [`gABu34ErU88`](https://www.youtube.com/watch?v=gABu34ErU88) | xHOUNDISHx \| 24.12.2017 \| THIRD PERSON GUN GLITCH | 60 im Messfenster | Dawning-Glitch (Warlock) | Handkanone am HUD und Körper |
| MD3-LA | [`o2TuO8Zn2m0`](https://www.youtube.com/watch?v=o2TuO8Zn2m0) | LeoAlpha8 \| 05.09.2025 \| Destiny 2 3rd person mode | 59 | Bug (Warlock), dunkel | Primärwaffe am HUD |
| MD3-MK | [`wAktjyymA7U`](https://www.youtube.com/watch?v=wAktjyymA7U) | Mickley \| 13.08.2017 \| Warlock doing Hunter's double jump [Destiny] | 22–32 | Bug, **Destiny 1** | nur Form eines Doppelsprungs |
| MD3-DJ, MD3-GH | [`FImBONDORbY`](https://www.youtube.com/watch?v=FImBONDORbY), [`8xQiV78EcxQ`](https://www.youtube.com/watch?v=8xQiV78EcxQ) | DiabloJr_6668 \| 26.11.2021 \| Destiny 2 Hunter Slide vs A Titan; ItsGhostifyyy \| 08.06.2021 \| Why do guardians look so weird when we crouch walk | 30 | Glitch-Kamera (Jäger) | **nur Form:** Rutschen mit Waffe, geduckt Gehen |
| MD3-DM | [`tZc-W3bgj4k`](https://www.youtube.com/watch?v=tZc-W3bgj4k) | Death by Misadventure \| 17.12.2022 \| What is that slide animation | ≈ 58 im Ausschnitt | Zuschauerkamera | Rutsch-Umriss eines Gegners |
| MD3-CC | [`m6Pv1SEauU8`](https://www.youtube.com/watch?v=m6Pv1SEauU8) | kcinobro \| 07.11.2014 \| Destiny Animation Reel - Christopher Cox 2014 | 30 | Entwickler-Reel **[B], Destiny 1** | Waffe hochnehmen im Gehen |
| <a id="q-v-df"></a>V-DF | [`_iBCjbCOm3Q`](https://www.youtube.com/watch?v=_iBCjbCOm3Q) | DADEFUYE \| 27.06.2020 \| NEWLY BUFFED 93R PISTOL (93R Sidearm) / DIVISION 2 | 59–60 in den Messfenstern | retail, Schießstand und Mission / außen | Pistole bei 60/s |
| V-SB | [`FaAZPqJZuTg`](https://www.youtube.com/watch?v=FaAZPqJZuTg) | ScereBro PSNU \| 21.03.2019 \| The Division 2 - ALL WEAPONS (Gameplay/Showcase/Gun Sounds) | Container 60, **echt 29–32** | Showcase / außen | 13 Seitenwaffen, **nur [O]** |
| MD4-AN (Bestand MD2-AN), MD4-JB, MD4-SS (Runde 2) | [`eFXF-P8dtPQ`](https://www.youtube.com/watch?v=eFXF-P8dtPQ), [`NjnDNhS4DZQ`](https://www.youtube.com/watch?v=NjnDNhS4DZQ), [`XeDgey8lFPw`](https://www.youtube.com/watch?v=XeDgey8lFPw) | ANDI \| 12.02.2025 \| Destiny 2 3rd person all weapons glitch??; JB3 \| 08.12.2017 \| Destiny 2 \| 3rd Person Glitch (NEW); ShellShock4D \| 25.03.2023 \| 3rd Person Glitch \| Destiny 2 | 60; **JB3 echt 26–38**; 60 | Glitch: Titan „The Nether“ (außen nur n 0–1440); Warlock Merkur (kein Turm); Raid, Ego bis n 1060 | Werfer, Nachladeform, Scharfschütze in der Hand, Schrot je Hülse (Ego) |
| <a id="q-v-ds"></a>V-DS2 (Runde 2) | [`T1WrMf5IzhI`](https://www.youtube.com/watch?v=T1WrMf5IzhI) | Dan Silverhound \| 27.06.2019 \| The Division 2 - Pistol Play {The Gunslinger Build} {Diceros + Dodge City Holster} | ≈ 60 | retail, **DCH** | Diceros nachladen |
| V-DS3 | [`e_JY98srRHY`](https://www.youtube.com/watch?v=e_JY98srRHY) | Dan Silverhound \| 02.07.2019 \| The Division 2 - Freeroaming {Gunslinger Build} {1886 + Diceros + Dodge City Holster} | ≈ 60 in den Messfenstern | retail, **DCH** | Wechsel mit Abbruch, Ziehen im Lauf [O] |
| V-DS4 | [`w_VLFjI5BIQ`](https://www.youtube.com/watch?v=w_VLFjI5BIQ) | Dan Silverhound \| 16.01.2020 \| The Division 2 \| PVE MAYHEM IN THE WILD WEST \| 1886 + Diceros + DCH \| Cowboy Gunslinger Gambler | 55–60 | retail, **DCH**, dunkel | HUD-Übergänge [O] |
| V-DS5 | [`WDe_gD-i_Zc`](https://www.youtube.com/watch?v=WDe_gD-i_Zc) | Dan Silverhound \| 12.03.2020 \| DICEROS CAN HIT UP TO 6 MILLION! \| The Division 2 \| Warlords of New York | ≈ 60 | retail, **Holster nicht genannt** | Wechsel statt Nachladen [O] |
| V-DS6 | [`Rw3jENGwQaQ`](https://www.youtube.com/watch?v=Rw3jENGwQaQ) | Dan Silverhound \| 13.03.2020 \| The Blind Gunslinger ZATOICHI \| The Division 2 \| Warlords Of New York | **60, 0 Doppelbilder** in beiden Fenstern | retail, **Holster nicht genannt**, Build unbekannt | **Ziehen und Wegstecken [M]** |
| V-EK | [`w2AvMW_0WS8`](https://www.youtube.com/watch?v=w2AvMW_0WS8) | EK1 Gaming \| 27.05.2020 \| THE DIVISION 2 - REGULUS AND DODGE CITY HOLSTER - HUGE DAMAGE | ≈ 60; Normaltempo über die TTK-Uhr des Schießstands belegt | retail, **DCH**, Schießstand | Regulus nachladen |
| <a id="q-md5-jb"></a>MD5-JB (Runde 3) | [`u6fV-y_PWHo`](https://www.youtube.com/watch?v=u6fV-y_PWHo) | JB3 \| 27.09.2018 \| Destiny 2 \| NEW 3rd Person Glitch for Titans | Container 60, **echt ≈ 30** in jedem Fenster (jedes 2. Bild doppelt; n 3124–3300 Mischbilder) | Glitch (Titan), Mars, öffentliches Event – kein Turm; außen n 1540–5150 | Hocke ≈ KH, Lift, Power-Nachladen – **alles [O]** |
| <a id="q-md6-rb"></a>MD6-RB (Runde 3) | [`WJra3bauUnk`](https://www.youtube.com/watch?v=WJra3bauUnk) | Rabbit \| 29.03.2023 \| Destiny 2 - Funny Sliding Glitch | 57,6–60, 0–2 Doppelbilder je Fenster; Normaltempo über die Missionsuhr belegt (79 s in 4740 Bildern) | Glitch (Warlock, Schwert Arc in der Hand, Langwaffe verstaut), Mission „Desperate Measures“ (Neomuna) | Hocke in KH, Übergänge [M, Glitch-Zustand] |
| V-HC | [`zfl1iTPvM-8`](https://www.youtube.com/watch?v=zfl1iTPvM-8) | [HOS] HOSTILES CLAN \| 04.10.2022 \| The Division 2 PVP: Synchronized Rope Climb | 60 ab 7,9 s (davor 14–34) | retail PvP / außen | Seil klettern |

**Verworfen:**
- `VslS2KhOH44`: **Halo Infinite**, nicht Destiny – der Titel nannte kein Spiel; am Bild erkannt (Bewegungsmelder, Waffe).
- `ZrI9N2-AKRg`: Mod-Kamera, dunkel, Zählersprünge ohne Nachladebild.
- `DBH-G5gaetM`, `hiIXKOxZ1OU`: Ego, Mitspieler fern und dunkel – keine Hocke lesbar.
- `zPBoCVDAAY8`: Seitenwaffen nur im Inventar.
- Runde 2: `lnXfyBJUuR4` (Ego, Schrot ohne Hände); `yQaeKi9LK9o`, `rx4YoiefZWs`, `OSDQU1D2jb4`, `umhhT0hSkQs`, `zTo5IvDfdoo` (24–30/s, nicht geladen);
  Bestand und nicht wiederholt: `vHMvNFzeC0g` (V-MB), `NOeeQJrEbDk` (V-DS).
- Runde 3: Entwickler-Reels `y_c31RDz3UU`, `fu-HRFxQDu4` (60/s, Nate Thomas, The Final Shape: nur Bosse, Gegner und Ego-Fähigkeitshände, keine Spielerfigur von außen);
  `GnO3Y6PrhIA`, `neVQdVG3ay0`, `eE_24X6x7vY`, `DOaFbR-woRs`, `5s8T7uzIzUE` (Division-1-Reel), `XzMOxoONfxc`, `cx9EyLXapD8`, `MQhyJyaXVL4`, `NQjj-zP3718`
  (≤ 30/s, nicht geladen); `W0ND8kimfnQ` „Instant Crouch – Bug Analysis“ ist **PlanetSide 2** (Titel ohne Spielnamen, am Bild erkannt); `8QcNYBiJOAM`, `BaLjswEh_jA`,
  `pk1FiuyQRVA`, `CqamDVIIQpU`, `StvGHilGzq8`, `vHMvNFzeC0g`, `p0SbjaEtyLA`, `DTLIrhw5UsQ`: Bestand, nicht wiederholt.
- `9svKZX6EFLw`, `T3g3ZWr37mE`, `GK6z-rNSOFY`, `zqhT1d41moY`, `-Tg2FdKs6YY`, `HPSjIRGNmvw`, `nhwIDdoon_Q`, `Kjt1AwPpRIo`, `MmvyG_ffdxM`, `lAoIpgMUcfE`: nur 30/s, nicht geladen.

### 7.2 Destiny 2 – Messzeilen

| Vorgang | Quelle, Bilder | Messung |
|---|---|---|
| **Raketenwerfer: Schuss → Zähler voll** [M HUD] <a id="v-d2-rl-nachladen"></a> | MD3-IG n 5452 → 5621 | **169 Bilder (2,82 s)** ±1, Pause vor der Eingabe möglich. Koordinator: Zähler rot bei n 5452, 0 bei 5454, 1 bei 5621 am Bild bestätigt. Ego-Katalog WD-NIS: 171 Bilder bis ruhig |
| Raketenwerfer: Wechsel leer → geladen [M HUD] <a id="v-d2-rl-zieh"></a> | MD3-IG n 4529 → 4674; n 5252 → 5360 | **108 Bilder (1,80 s)** (n 5252 → 5360); der erste Fall (n 4529 → 4674) mit 145 Bildern enthält wohl eine Pause vor der Eingabe |
| Raketenwerfer am Körper [O, **Glitch-Haltung**] <a id="v-d2-rl-koerper"></a> | MD3-IG n 4770–4790, 5444–5622 | Rohr senkrecht vor der rechten Schulter, Mündung oben; zweite Langwaffe auf dem Rücken. Körperbeginn und -ende nicht abgrenzbar |
| **Handkanone: Wechsel + Teilnachladen 2 → 13** [M HUD] <a id="v-d2-hk-nachladen"></a> | MD3-HD n 10636 → 10736 | **100 Bilder (1,67 s)** ±2, Fenster ohne Doppelbild. Zum Vergleich MD2-AN (leer): 92 Bilder |
| Handkanone am Körper beim Nachladen [O, Glitch wahrscheinlich] <a id="v-d2-hk-koerper"></a> | MD3-HD n 10656–10770 | **senkrecht rechts neben dem Kopf (+80 bis +90°)**, rechter Arm hoch, vor dem Zählersprung; danach Arme vor dem Körper, die Primärwaffe liegt auf dem Rücken |
| Primärwaffe Magazin 56 / 54: letzter Schuss → voll [M HUD] <a id="v-d2-primaer-hud"></a> | MD3-IG n 4955 → 5014; MD3-LA n 710 → 761 | **59 bzw. 51 Bilder** (±1); MD3-LA mit unendlicher Reserve (Regeln unklar). Bestand H-CC 60–61, H-CT 72 |
| **Rutschen mit Langwaffe in der Hand (Jäger)** [O, 30/s] <a id="v-d2-rutschen-waffe"></a> | MD3-DJ n 1336 → 1346 → 1350–1358 → 1362 | ein Bein vorn gestreckt, das andere untergeschlagen, Rumpf aufrecht; **Langwaffe beidhändig vor der Brust, Mündung ≈ −30 bis −40°**. Absenken → Aufrichten ≈ 0,53 s (Bestand H-NC 0,55 s). Erstes Bild einer Feuerwaffe in der Hand beim Rutschen – **ein Beispiel**, Glitch-Kamera, Typ unbekannt; der Bestand H-NC zeigt beim Rutschen die Hand leer und die Waffe verstaut |
| Rutsch-Spreizlage eines Gegners [O] <a id="v-d2-rutschen-umriss"></a> | MD3-DM n 92–108 | Rumpf tief, Beine weit vor und zurück, fast waagrecht; Beginn verdeckt, keine Dauer, keine KH |
| **Geduckt Gehen (Jäger, im Turm)** [O, 30/s] <a id="v-d2-geduckt"></a> | MD3-GH n 126 → 140–152 | Knie stark gebeugt, kurze Schritte, Rumpf ≈ 15–25° vorgeneigt (Schätzung), Arme angewinkelt. **Aufgenommen im Turm** (Sozialraum, „Exotic Archive“ eingeblendet): dort sind Waffen stets verstaut – Hände leer und Langwaffe auf dem Rücken sagen nichts über das geduckte Gehen im Einsatz. Übergang ≈ 14 Bilder bei 30/s (Größenordnung). Keine KH: die Kamera ändert beim Ducken den Abstand |
| Doppelsprung (Warlock mit Jägersprung, Bug, **Destiny 1**) [O] <a id="v-d2-d1-doppelsprung"></a> | MD3-MK n 736–800 (≈ 31/s) | Knie zur Brust, dann ein Bein nach hinten gestreckt, wieder gehockt, gestreckt im Fall; Scharfschützengewehr bleibt in der rechten Hand, Mündung schräg unten. Nur Form |
| Waffe hochnehmen im Gehen (Destiny 1, Entwickler-Reel) [O/B] <a id="v-d2-d1-hochnehmen"></a> | MD3-CC n 1452–1500 | Gewehr hängt an der Hüfte (≈ −80°), schwingt aus, steht senkrecht neben dem Kopf, dann ≈ +55° an der Schulter; ≈ 28 Bilder bei 30/s |
| **Granatwerfer (Magazin 1): Wechsel leer → geladen, außen** [M HUD] <a id="v-d2-gl-zieh"></a> | MD4-AN n 278 → 351; n 1004 → 1062 | **73 bzw. 58 Bilder** (±1; der erste mit Pause vor der Eingabe möglich), Typ nur am HUD-Symbol. Ego (Glitch) n 6963 → 7020: 57; Handkanone Ego Wechsel leer → voll 102 (n 3146 → 3248). Raketenwerfer zum Vergleich 108 ([oben](#v-d2-rl-zieh)). Koordinator: Werfer 0 bei n 1005 und 1061, 1 bei 1063 am Bild |
| Granatwerfer am Körper [O] <a id="v-d2-gl-koerper"></a> | MD4-AN n 278–362 | dunkle Waffe ≈ waagrecht an der rechten Seite auf Brusthöhe, keine steile Phase sichtbar; Kopf und Hände hinter Namensschildern – Ablauf nicht lesbar |
| **Langwaffe nachladen von außen: steile Phase gegen Zähler** [O, 30/s] <a id="v-d2-nachladen-steil"></a> | MD4-JB n ≈ 3432 → 3506 (Zähler 35 → 50 bei n 3497); n ≈ 4000 → 4052 (15 → 33 bei n 4039) | Waffe **steil rechts neben dem Kopf (≈ +75 bis +85°)**, ≈ 1,23 bzw. 0,87 s (der erste Fall vermutlich im Sprung oder Gleiten, Robe gebauscht); **der Zähler springt 9–13 Bilder vor dem Ende der steilen Phase** – „Zähler voll“ ist nicht das Ende der Körperanimation. Merkur, Mission (kein Turm), Warlock |
| Scharfschützengewehr in der Hand von außen [O, 30/s] <a id="v-d2-sniper-hand"></a> | MD4-JB n 4291–4700 | an der rechten Schulter, Mündung vorn-oben; Schuss n 4555; **kein Nachladen**. Daneben n 2644–2956 Waffe quer vor dem Hals mit ausgebreiteten Armen – Stormcaller-Glitch, keine Haltung |
| Schrotflinte Hülse für Hülse [M HUD, **Ego**] <a id="v-d2-schrot-huelse"></a> | MD4-SS n 53–108; n 607–690 | **≈ 27 Bilder (0,45 s) je Hülse** (28 / 26 / 28 / 26 / 28, ±2), Pumpflinte. Ego mit Waffe ohne Arme (Glitch) – Form von außen weiter nicht gefunden |
| Landung aus dem Super in tiefe Hocke [O] <a id="v-d2-super-landung"></a> | MD4-SS n 1092 → ≈ 1136 | Hocke ≈ 44–45 Bilder bis aufrecht (±4); keine KH (Kamera ändert den Abstand), keine Ducktaste |
| Waffenwechsel am Körper [O] <a id="v-d2-wechsel-koerper"></a> | MD3-HD n 10632–10656; MD3-IG n 4527–4560; MD3-LA n 392–396 | am HUD 3–4 Bilder Blende; am Körper nicht abgrenzbar (dunkel bzw. von hinten) |
| **Hocke in KH (Warlock, Schwert in der Hand, Gleit-Glitch)** [M, Glitch-Zustand] <a id="v-d2-rb-kh"></a> | MD6-RB Stand n 1256/1260, Hocke n 1276–1284 (59/s) | Helm 43,0 → 56,8 % H über demselben Bodenpunkt (83 % H): **26 gegen 40 pp = 0,65 KH (±0,04)**. Kamera fest (Hintergrund-Maßstab 0,998–1,006), Schwertlänge 24 / 25 pp als Maßstabsprobe. Koordinator: 0,64 am Einzelbild. Die Figur gleitet im Video in eingefrorener Hockpose – ob das die normale Hocke ist, ist nicht belegt |
| **Stand → Hocke** [M, Glitch-Zustand] <a id="v-d2-rb-ab"></a> | MD6-RB n 526 → 537; 1265 → 1276; 1390 → 1399 | **11 / 11 / 9 Bilder (0,15–0,18 s)** ±2, Ende = Plateau der Rückenwaffen-Unterkante. Knie knicken zuerst, der Rumpf sinkt fast senkrecht, das Schwert steht senkrecht und erlischt. Vergleich [geduckt Gehen im Turm](#v-d2-geduckt) ≈ 14 Bilder bei 30/s |
| **Hocke → Stand nur über einen Schwertschlag** [M, Glitch-Zustand] <a id="v-d2-rb-auf"></a> | MD6-RB n 444 → 449; 1184 → 1189 | **aufrecht nach 5 Bildern (0,08 s)** ±1: der Körper richtet sich beim Ausholen auf, die Klinge schwingt über die rechte Schulter. Ein Aufstehen ohne Angriff kommt im Video nicht vor |
| Schwert in der Hocke [M Lage] <a id="v-d2-rb-schwert"></a> | MD6-RB n 1282 gegen 1256 | Klinge **senkrecht** (< 1°), rechte Hand vor der rechten Schulter; das Schwert sinkt nur ≈ 0,06–0,09 KH, der Kopf 0,35 KH – in der Hocke relativ höher gehalten (Höhen nur unter der Annahme gleicher Tiefe). Bestätigt [Rutschen mit Schwert](#r-rutschen-vorn) |
| Gleiten in eingefrorener Hockpose (Glitch) [O] <a id="v-d2-rb-gleiten"></a> | MD6-RB n 1440–1543 | Beine treten nicht, rechtes Bein vorn angewinkelt, linkes Knie tief, Mantel schleift; **kein gestrecktes Vorderbein wie beim Rutschen** – Glitch, keine Zeiten übernehmen |
| Sprung aus der Gleit-Hocke [O] <a id="v-d2-rb-sprung"></a> | MD6-RB n 3397 → ≈ 3431; 3504 → ≈ 3530 | Beine gestreckt hängend, dann ein Bein angewinkelt, Schwert senkrecht rechts, Landung mit angezogenen Knien; Boden außerhalb des Bildes – nicht bildgenau |
| **Hocke in KH (Titan, gezogene Primärwaffe)** [O, 30/s] <a id="v-d2-titan-hocke-kh"></a> | MD5-JB geduckt n 1786–1798, kniend n 1774/1780, aufrecht gehend n 1824–1848 | geduckt gehend **0,78–0,85 KH**, kniend **0,74–0,80 KH** (Spanne aus dem Kamerabstand: Hornspanne aufrecht +8 %), ±0,04; Bezug aufrechtes Gehen, KH nur in diesem Fenster. Koordinator: ≈ 0,82 am Einzelbild. Höher als die [Sentinel-Ausholhocke 0,68](#r-sentinel) und die Warlock-Hocke oben |
| Hocke und geduckt Gehen mit gezogener Waffe (Titan) [O] <a id="v-d2-titan-geduckt-gehen"></a> | MD5-JB n 1540–1798 | im Stand ein Knie fast am Boden; geduckt gehend beide Knie stark gebeugt, kurze Schritte, Arme vorn auf Brusthöhe, **Waffe vor dem Körper verdeckt**. Mars, kein Sozialraum – erstes Ducken mit gezogener Waffe im Einsatz |
| Übergang Hocke → aufrecht im Gehen (Titan) [O, 30/s] <a id="v-d2-titan-aufstehen"></a> | MD5-JB n 1798 → 1818–1824 | **≈ 20 Bilder (0,33 s)** ±4, Aufstehen im Schritt ohne Halt. Stand → Hocke nicht von außen (Glitch beginnt in Ego) |
| Primärwaffe beim Kameraschwenk in der Hocke (Titan) [O, Glitch-Übergang] <a id="v-d2-titan-hocke-waffe"></a> | MD5-JB n 1544, 1548 | weiß-rote Primärwaffe beidhändig vor dem Körper, Mündung im Bild ≈ −22° bzw. ≈ −54° – die Kamera dreht dabei um die Figur, das sind Projektionen, kein Haltungswinkel. Einziges Bild der aktiven Waffe von außen in diesem Clip |
| Schuss aus der Hocke (Titan) [O, 30/s] <a id="v-d2-titan-hocke-schuss"></a> | MD5-JB n 1760 (Zähler 11 → 10 bei n 1761) | Mündungsblitz vor der rechten Körperseite auf Hüft- bis Bauchhöhe der knienden Figur; Waffe verdeckt, kein Winkel |
| **Titan-Lift** [O, 30/s] <a id="v-d2-titan-lift"></a> | MD5-JB erstes Blitzbild n 2031, 2216, 3250, 3320, 4397, 4447, 4608, 4726 | 8 Lifts (ein weiterer Blitz n 3299 im Mischbild-Abschnitt nicht gezählt); im Blitz **beide Beine fast gestreckt senkrecht nach unten, eng zusammen**, Rumpf aufrecht – symmetrisch, anders als der Laufsprung davor |
| **Titan-Sprung mit Lift: Absprung → Lift → Landung** [O, 30/s] <a id="v-d2-titan-lift-ablauf"></a> | MD5-JB Fall A n ≈ 4576 → 4608 → ≈ 4680; Fall B (von einer Dachkante) n ≈ 1970 → 2031 → ≈ 2128–2134 | **Absprung → Lift 32 bzw. ≈ 61 Bilder, Luftzeit ≈ 104 (1,73 s) bzw. ≈ 160 Bilder (≈ 2,7 s)** ±0,1 s – zwei Fälle, die Dauer hängt vom Absprung ab (Fall B von einer Kante). Vor dem Lift Laufsprung (ein Knie hoch), danach Sitzhaltung (Knie gebeugt, Beine zusammen); **Landung ohne Abfanghocke** direkt in den Lauf. Gipfel nicht bestimmbar (Kamera folgt) |
| Laufen von hinten (Titan) [O] <a id="v-d2-titan-lauf"></a> | MD5-JB n 2400–2460, 3040–3124 | aktive Waffe vor dem Körper verdeckt, linker Arm schwingt frei; Takt **vorläufig** ≈ 3,2 Schritte/s (≈ 2 Zyklen, nicht ≥ 4 an fester Vorlage); Sprint und Laufen nicht trennbar |
| Power-Waffe (Magazin 3) nachladen, HUD + Körper von hinten [O, 30/s] <a id="v-d2-power-nachladen"></a> | MD5-JB 0 ab n 3593, 0 → 3 bei n 3705 | **letzter Schuss → voll 112 Bilder** ±2, Pause vor der Eingabe möglich; keine steile Phase über Schulter oder Kopf sichtbar (verdeckt). Typ nur am Symbol (lang, kastig, Solar) – **Scharfschütze, Linearfusion oder Werfer nicht unterscheidbar** |
| Kurzwaffe waagrecht im Kreuz [O] <a id="v-d2-kreuz-verstaut"></a> | MD5-JB n 1540–4880 | quer über dem unteren Rücken, unverändert in Primär- und Power-Phase → **verstaut**, keine Trage- oder Hüfthaltung |

### 7.3 The Division 2 – Messzeilen

| Vorgang | Quelle, Bilder | Messung |
|---|---|---|
| **Pistole 93R, leer** [M] <a id="v-dv-93r-leer"></a> | V-DF n 2872 → 2966; 3319 → 3413; 3577 → 3672; 4060 → 4154 | **letzter Schuss → Füllung 94 / 94 / 95 / 94 Bilder (1,57 s)**; Start (Ziffern gedimmt) +7 bis +10, **Start → Füllung 85–87 Bilder**. Leer füllt auf 31, teilweise auf 32. Koordinator: 01 → 00 zwischen n 2870 und 2872, 00 → 31 bei n 2966 bestätigt |
| **Pistole 93R, teilweise** [M] <a id="v-dv-93r-teil"></a> | V-DF n 3029 → 3103; 3776 → 3852 | **Start → Füllung 74 / 76 Bilder** – ≈ 11 Bilder kürzer als leer (±2) |
| Pistole 93R im Kampf (anderer Build) [M] <a id="v-dv-93r-kampf"></a> | V-DF n 782 → 847; 1013 → 1099; 1214 → 1294 | ab Start 59 / 76 / 80 Bilder; die Streuung gegenüber dem Schießstand ist ungeklärt (Talente) |
| **Pistole beim Nachladen in niedriger Deckung** [M Lage] <a id="v-dv-93r-deckung"></a> | V-DF n 2918, 3364, 3616 | **waagrecht vor der Brust ≈ +4°** bzw. tief am rechten Oberschenkel ≈ −10°; eine Hand unten am Griff, welche ist von hinten nicht sicher. Koordinator: Lage bei n 2918 gesehen |
| Nachladen beim Wechsel der Deckung [M] <a id="v-dv-93r-wechsel"></a> | V-DF n 3319–3413 | Die Figur verlässt die Deckung, läuft geduckt seitlich und hockt neu – **Füllung trotzdem nach 94 Bildern**; Bewegung unterbricht das Pistolen-Nachladen nicht |
| Seitenwaffen im Showcase, 13 Vorgänge [O] <a id="v-dv-sb-seiten"></a> | V-SB n 61454–65308 | Start → bereit 100–116 Bilder bei Magazinen von 7 bis 20 Schuss; Waffennamen nicht eingeblendet; 30/s |
| Pistole beim Nachladen im Stand [O] <a id="v-dv-sb-pose"></a> | V-SB n 62190 | **steil rechts neben Schulter und Kopf ≈ +67°**; die senkrechte Form daneben ist die verstaute Langwaffe. Im Stand kippen Seitenwaffen steil, in Deckung bleiben sie waagrecht oder tief |
| **Seil klettern** [M Dauer ±6, O Form] <a id="v-dv-seil"></a> | V-HC n 604 → 768 → 844 | Arme hoch, Abheben **n ≈ 604**, Hände über dem Kopf, Beine angezogen; Hand an der Kante n ≈ 764–772, Hochziehen n 812–840, **auf dem Dach n ≈ 844 → 240 Bilder (4,0 s)**, bis zur Kante ≈ 2,7 s; **beide Langwaffen bleiben am Rucksack**. Fußhübe 16–32 Bilder ohne festen Takt (vorläufig). Koordinator: n 596/610/768/844 am Bild bestätigt |
| **Ziehen: Langwaffe → Revolver, aus dem Anschlag in niedriger Deckung** [M] <a id="v-dv-zieh-rev"></a> | V-DS6 n 193 → 196–203 → 212 | Start (Unterarm senkt sich) n 193 ±1, **Hand an der rechten Hüfte n 196–203**, Hand kommt tief vor dem Bauch nach vorn, **Arm wieder im Anschlag n 212 → 19 Bilder (0,32 s)**. HUD ∞ nach 7, Magazinzahl nach 17 Bildern. Bestätigt V-DS ≥ 18 und Kard ≈ 18–20. Holster nicht genannt, Build und Waffenhandhabung unbekannt. Koordinator: n 190/199/212 am Bild bestätigt |
| **Wegstecken: Revolver → Langwaffe im Gehen** [M] <a id="v-dv-weg-rev"></a> | V-DS6 n 318 → 322 → 330–332 → 340–342 | Start n 318 ±2, **Hand leer n 322** (Revolver im Holster), **Langwaffe kippt vom Rücken n 330–332**, im Anschlag n 340–342 → **22–24 Bilder (≈ 0,38 s)**: erst Revolver weg, dann Langwaffe vom Rücken; Build und Waffenhandhabung unbekannt. Koordinator: n 318/326/341 am Bild bestätigt |
| Wechsel Revolver (leer) → Langwaffe, Nachladen abgebrochen (DCH) [M Zeit, O Form] <a id="v-dv-weg-abbruch"></a> | V-DS3 n 12258–12293 | Revolver steil über der rechten Schulter (Nachladehaltung), dann Wechsel; vom Verschwinden des Revolvers bis Langwaffe im Anschlag ≈ 12 Bilder |
| Ziehen im geduckten Lauf, in Deckung, im Innenraum (DCH) [O] <a id="v-dv-zieh-lauf"></a> | V-DS3 n 16200–16248, 11952–11990, 18376–18402 | im Lauf rechter Arm vorn in Schulterhöhe, Langwaffe senkrecht am Rücken (≤ 9 Bilder, Beginn verdeckt); in Deckung Arm tief ≈ waagrecht; HUD-Übergänge 6–10 Bilder (V-DS4) |
| **Revolver Diceros, leer** (DCH) [M] <a id="v-dv-diceros-leer"></a> | V-DS2 n 746 → 761 → 825 → 832 | **Start → Füllung 64 Bilder (1,07 s)**, Start → hell 71, letzter Schuss → Füllung 79 |
| **Revolver Regulus, leer** (DCH) [M] <a id="v-dv-regulus-leer"></a> | V-EK n 12531 → 12591; n 13353 → 13441 | **Start → Füllung 60 bzw. 88 Bilder** bei derselben Waffe und Stelle (Ursache nicht sichtbar); letzter Schuss → Füllung 78 bzw. 101 (0.43 Regulus [O] ≤ 92). Normaltempo über die TTK-Uhr belegt (1,30 s in 76 Bildern). Haltung [O]: aufrecht bzw. steil vor der rechten Schulter ≈ 70–90° |

### 7.4 Muster (Beobachtung)

1. **Destiny-Nachladen von außen am HUD liegt nahe am Ego-Katalog:** Raketenwerfer 169 gegen 171 Bilder (verschiedene Marker: HUD-Zähler mit Reaktionszeit gegen Beginn → ruhig), Primärwaffen 51–72 Bilder vom letzten Schuss bis voll (0.44 51–59, Bestand H-CC 60–61, H-CT 72).
   Der Körper ist in allen Quellen nur in der Dawning-Glitch-Haltung oder verdeckt zu sehen; die Handkanone steht dabei senkrecht neben dem Kopf wie die Langwaffe
   ([Bestand](aussenansicht.md#a-h-nachladen)).
2. **Destiny zeigt Ducken und Rutschen von außen nur bei 30/s oder ohne Maßstab.** Neu ist ein Beispiel, in dem die Feuerwaffe beim Rutschen beidhändig vor
   der Brust bleibt; der Bestand H-NC zeigt die Waffe dabei verstaut – keine Regel. Das geduckte Gehen ist nur im Turm zu sehen, wo die Waffen stets verstaut sind.
3. **Division-Pistole: im Stand steil, in Deckung waagrecht.** Ab Start leer 85–87, teilweise 74–76 Bilder (leer ab letztem Schuss 94); Bewegung in der Deckung verlängert nichts.
4. **Division klettert mit freien Händen** – Seil wie Mauer und Rolle: die Langwaffen bleiben am Rucksack.
5. **Division wechselt in ≈ 0,3–0,4 s, in fester Reihenfolge** (Runde 2, ein Beispiel V-DS6, Build unbekannt): Ziehen 19 Bilder (Hand an die Hüfte,
   Revolver nach vorn), Wegstecken 22–24 (erst Revolver ins Holster, dann Langwaffe vom Rücken). Revolver laden ab Start meist 60–64 Bilder (Diceros, Regulus);
   derselbe Regulus einmal 88 (Ursache offen). Damit meist kürzer als die Pistole 93R (85–87) – die Builds sind verschieden (DCH bzw. Mods unbekannt).
6. **Destiny: Der Zähler ist nicht das Ende** (Runde 2, [O] 30/s, zwei Fälle eines Glitch-Clips von 2017): Die steile Nachladehaltung dauert 9–13 Bilder über
   den Zählersprung hinaus – in diesen zwei Fällen unterschätzt die HUD-Zeit die Körperanimation.
7. **Destiny-Hocke: zwei Beispiele, zwei Höhen** (Runde 3, beide in Glitch-Clips): Warlock mit Schwert 0,65 KH ([M], feste Kamera), Titan mit gezogener
   Primärwaffe ≈ 0,8 KH ([O], 30/s, geduckt gehend). Hinunter geht es in 0,15–0,18 s, hinauf je nach Fall in 5 Bildern (über einen Schwertschlag) oder ≈ 0,33 s
   (im Schritt). Ob Klasse, Waffe oder Glitch den Unterschied macht, zeigen zwei Beispiele nicht.
8. **Titan-Lift ist an den Beinen erkennbar** (Runde 3, [O], ein Clip): im Blitz gestreckt und geschlossen, danach Sitzhaltung, Landung ohne Abfanghocke;
   die Luftzeit schwankt mit dem Absprung (≈ 104 und ≈ 160 Bilder in zwei Fällen).

### 7.5 Prüfung und Zählung

- **Messagenten:** zwei (Opus, high): Destiny `md3/`, Division `wv3/` im Arbeitsordner `~/Library/Caches/CubeEscape/reference/aussenansicht/vantage/`.
- **Richter Runde 1:** Nachbessern – das geduckte Gehen stammt aus dem Turm (Waffen dort verstaut; Deutung „Hände leer“ gestrichen), das Rutschen mit Waffe ist
  ein Beispiel gegen den Bestand H-NC, `wAktjyymA7U` stand zugleich unter „Verworfen“ und im JSON; dazu Zählweisen und Reihenfolgen.
- **Nachmessung des Koordinators: 5 Stellen, 5 bestätigt** (Raketenwerfer-Zähler, 93R-Zähler, 93R-Lage in Deckung, Seil n 596–844, Halo-Erkennung).
  Ein Auftragsfehler des Koordinators: `VslS2KhOH44` stand nach dem Titel als Destiny im Auftrag; der Agent erkannte Halo.
- **Übernommen:** alle Mess- und Sichtzeilen beider Agenten außer den verworfenen Quellen (Destiny 1 nur als Form); im JSON 21 Einträge (Feld `agent` „md3/wv3 (0.44 Vantage)“) , 17 aus Runde 2 („md4/wv4 …, Runde 2“) und 17 aus Runde 3 („md5/md6 …, Runde 3“), `examples` gesamt 204; `clips.json` + 12.
- **Runde 2 (nach „weitermachen“ des Nutzers):** 12 weitere Suchen, 14 Metadaten, 10 Downloads (davon `eFXF-P8dtPQ` erneut); zwei Messagenten (`md4/`, `wv4/`).
  Koordinator: 3 Stellen am Einzelbild, 3 bestätigt (Werfer n 1003–1063, Ziehen n 190–212, Wegstecken n 318–341). Beim Laden liefen kurz zwei Lader zugleich
  (der alte ignorierte das Stoppsignal); alle Clips sind vollständig (Bildzahl = Dauer × 60), der Lader ist korrigiert.
- **Runde 3 (nach „weiter weiter weiter“ des Nutzers):** 14 Suchen (davon 4 nach Entwickler-Reels), 16 Metadaten, 5 Downloads; zwei Messagenten
  (`md5/`, `md6/`, Opus high). Koordinator: 2 Stellen am Einzelbild, 2 bestätigt (Titan-Hocke n 1786/1798 gegen 1842/1848 ≈ 0,82 KH; Warlock n 1256 gegen
  1282 ≈ 0,64 KH, Übergang n 1265–1276 sichtbar). Die zwei 60/s-Reels von The Final Shape zeigen keine Spielerfigur von außen; ein Titel ohne Spielnamen war PlanetSide 2.
- **Zählung Runde 1:** 16 Downloads – 12 Destiny-Kandidaten (davon 1 Halo, 1 Destiny 1, 3 nur Form bei 30/s), 4 Division; 2 davon Bestand mit neuer Größe; 25 Metadaten-Abfragen; 18 Suchen.

## 8. REF 0.46 „Killcam“ – Todeskamera, Fishing-Glitch und Twitch

Auftrag des Nutzers am 29.11.2026: „Such bitte nach weiteren Clips ggf. auch auf Twitch oder andere Quellen“, danach Messung der Funde. Eine Suchsitzung prüfte
64 Kandidaten (31 Twitch-Clips, 33 YouTube-IDs, davon 13 geladen; Reddit ohne Video, Arctic Shift drosselte) gegen Bestand, Kanal und echte Bildrate und maß
die fünf besten Fenster im Cache vor; drei Messagenten (Opus, high) maßen dieselben Fenster unabhängig nach. Übernommen sind die Werte der Messagenten,
die Vormessung steht je Zeile als Zweitablesung. YouTube lief nur über den einen Lader, Twitch über `tools/reference_frames.py`.

### 8.1 Quellen

| Kürzel | ID | Kanal \| Datum \| Titel | echte Rate | Art / Sicht | hier |
|---|---|---|---|---|---|
| <a id="q-kc-d"></a>D-KC | [`zyTUpz3Yrfk`](https://www.youtube.com/watch?v=zyTUpz3Yrfk) | JOverrated \| 30.08.2023 \| teabagger gets instant karma'd | 60 (Messfenster n 770–1020: 0 Doppelbilder) | retail, **Trials-Todeskamera** auf einen Gegner (Warlock, Scout The Jade Rabbit), kein Glitch | Hocke, Übergänge, Takt |
| <a id="q-kc-jb"></a>KC-JB | [`sS7YE7sVbM4`](https://www.youtube.com/watch?v=sS7YE7sVbM4) | JB3 \| 30.05.2023 \| Third Person Fishing Glitch \| Destiny 2 | 60 ab 10 s (alle Messfenster 0 Doppelbilder) | Fishing-Glitch, Titan, EDZ | Nachladen am HUD, Kadenz, Lift |
| <a id="q-kc-tb"></a>KC-TB | [`g6n6uhsBcko`](https://www.youtube.com/watch?v=g6n6uhsBcko) | Trenton Buck \| 23.08.2023 \| Destiny 2: 3rd Person Glitch (Season of the Witch) | 60 in allen 12 Messfenstern (gesamt 58,5) | Glitch, Klasse offen | Nachladen, Wechsel am HUD |
| <a id="q-kc-v1"></a>V-KC1 | [`CleanResoluteFrogTinyFace`](https://www.twitch.tv/dansilverhound/clip/CleanResoluteFrogTinyFace) | DanSilverhound (Clip von tamp89) \| 02.08.2020 \| Drunkin Casual Raid \| Yeehaw build! \| The Division 2 | 60 (0–1 Doppelbild je Fenster) | retail, Raid, von hinten | Rückenlage; **kein** Wechsel |
| <a id="q-kc-v2"></a>V-KC2 | [`PrettyImpartialGazelleOpieOP`](https://www.twitch.tv/dansilverhound/clip/PrettyImpartialGazelleOpieOP) | DanSilverhound \| 11.12.2019 \| Inspecting the floors during Raid \| The Division 2 | ≈ 60: `rate.py` zeigt in n 280–480 nur 43,9–45,1 und die Suchsitzung las 44–50/s, doch der kleinste Bildunterschied ist 0,053 (ein echtes Doppelbild, n 6) und die Unterschiede in n 150–480 liegen gleichmäßig bei 0,18–0,66 ohne Doppelbild-Muster (Richter-Stichprobe) – die ruhige Szene drückt die Schätzung | retail, Raid, am Boden | Wiederbeleben, Form am Boden |

- **Messbar, nicht gemessen:** `z0J5M45t_gM` (CARBON PULSAR, 3rd Person Crucible, 60/s, dunkel), `G0strqKKb7I` (luke stewart, Fishing-Glitch, 57–60/s, Figur klein). Seit 0.47 gemessen ([9](#9-ref-047-prowl--zwei-glitch-clips-bei-60s)).
- **Nur Form:** `PrettySuperSalmonKevinTurtle` (Twitch, Mitspieler im Sprung, Kamera bewegt), `z_1VAgJLW4w` (Angelpose ohne Waffe), `pZeJQwO3sog` 0–240 s (Regulus-Streuung im
  geladenen Teil nicht belegt; Rest ungeprüft), weitere Twitch-Clips unter 55/s oder im Gedränge.
- **Verworfen:** Ego ohne Figur (`d5T4qubhzqc`, `N2GiEI4s9nc`, `uTbswZMmK3Y`, No-Gun-Glitches `-wO80OMTcwQ`, `ArnMTQAHrcE`, `pF63NumjKd0`), Destiny 1 bzw. The Division 1
  (`CYC8sSiesek`, `io3lTug8ZG8`), nur 30/s (u. a. `qYgSt_lFS7c` Holster-Talent, `S_W8pHkEjuo` Beta), Twitch-Clips einer anderen Spielkategorie.
- **Drei Zeitfenster der Kandidatenliste waren falsch** (KC-JB: „Nachladen 21,7–23,3 s“ ist Feuern, „Sprung 19–20 s“ ist Laufen, in 24–27 s fällt kein Schuss), zwei Deutungen
  ebenfalls (V-KC1 „Wechsel zwischen zwei Langwaffen“, KC-TB „Glefe in der Hand“) – alles am Einzelbild korrigiert.

### 8.2 Destiny 2 – Messzeilen

| Vorgang | Quelle, Bilder | Messung |
|---|---|---|
| **Hocke in KH (Warlock, Scout in der Hand, ohne Glitch)** [M] <a id="v-d2-kc-hocke-kh"></a> | D-KC Stand n 815 / 843 / 872, Hocke (Plateau) n 830 / 858 / 886 | Helm-Oberkante (Umriss, `headtop.py`, Median Spalten x 46,5–49,5 %) bis Unterkante linker Fuß im selben Bild: Stand **65,8 / 65,7 / 65,6 pp**, Hocke **41,2 / 41,0 / 40,9 pp** → **0,62 KH (±0,03)**. Gegenprobe über die Welt-Lage (Fuß 90,2, Helm 24,5 → 49,6): 0,62 – derselbe Fuß und Helm, kein unabhängiger Beleg. Vergleich [Warlock 0,65](#v-d2-rb-kh) im Gleit-Glitch: gleich im Rahmen der Fehler (0,62 ± 0,03 gegen 0,65 ± 0,04); [Titan ≈ 0,8](#v-d2-titan-hocke-kh) (geduckt gehend, 30/s) liegt deutlich höher · Zweitablesung der Suchsitzung (unabhängig, Bezugsfuß wechselnd): 0,65–0,77, Mitte ≈ 0,70 – vermutlich der Bezugsfuß (Richter, grob an der Kachel: linker Fuß ≈ 0,61, rechter, in der Hocke 7–8 pp tieferer Fuß ≈ 0,72), am selben Fuß nicht nachgemessen; hier gilt der stehende linke Fuß, ±0,03 ist nur der Ablesefehler. · Koordinator: n 815/830 am Einzelbild grob 0,58–0,62 |
| **Stand → Hocke, 8 Zyklen** [M] <a id="v-d2-kc-ab"></a> | D-KC n 786→799, 817→829, 845→857, 873→885, 903→915, 931→943, 959→971, 987→999 | **13 / 12 / 12 / 12 / 12 / 12 / 12 / 12 Bilder (0,20 s; ±1)**. Beginn = letztes Bild des Stand-Plateaus (Welt-Lage des Helms innerhalb 0,6 pp des Standwerts 24,3–24,6 % H), erstes bewegtes Bild = +1; Ende = erstes Bild innerhalb 0,6 pp des Tiefstwerts (49,3–49,9 % H). Zyklus 1: n 787 nicht lesbar (±1). Die Kopfhöhe ändert sich am Anfang und Ende gleich schnell (**≈ 2,0–2,2 pp H je Bild = 0,032 KH/Bild ≈ 1,9 KH/s**; Mittel 25,1 pp / 12 Bilder = 2,1) – kein sichtbares Ein- oder Auslaufen über mehr als 1 Bild. Mitte der Bewegung (n +4…+9) nicht lesbar (Helm vor dunkler Wand). Vergleich [Warlock im Glitch 9–11 Bilder](#v-d2-rb-ab) (dort Kriterium Unterkante Rückenwaffe) · Zweitablesung der Suchsitzung: 13–15 Bilder ohne Halt (anderes Ende-Kriterium), Periode 28,7 Bilder – stimmt im Takt überein · Koordinator: Absinken des Namensschilds n 817–829 Bild für Bild gesehen |
| **Hocke → Stand ohne Angriff, 8 Zyklen** [M] <a id="v-d2-kc-auf"></a> | D-KC n 801→813, 831→843, 858→871, 886→899, 917→929, 945→957, 974→987, 1003→1015 | **12 / 12 / 13 / 13 / 12 / 12 / 13 / 12 Bilder (0,20–0,22 s; ±1)**, Kriterien wie oben (Beginn = letztes Bild am Tiefstwert, Ende = erstes Bild im Stand-Plateau). Bei den 13er-Fällen ist der letzte Schritt nur ≈ 1 pp (Rest einer gleichförmigen Bewegung). Gleiche Geschwindigkeit wie hinunter (≈ 2,1 pp H je Bild), **symmetrisch**. Erstes Aufstehen **ohne** Angriff von außen – im [Gleit-Glitch](#v-d2-rb-auf) nur über einen Schwertschlag (5 Bilder) |
| **Takt des Hock-Spams (Teabag)** [M] <a id="v-d2-kc-takt"></a> | D-KC n 786–1016 (12,9–16,95 s) | Periode **28 Bilder** (6×), 30 und 31 je 1× → **≈ 0,47 s, ≈ 2,1 Zyklen/s**. Halt am Tiefstwert 2–5 Bilder (799–801, 829–831, 857–858, 885–886, 915–917, 943–945, 971–974, 999–1003), Halt im Stand 1–5 Bilder. Tiefst- und Standwert jedes Zyklus gleich (49,3–49,9 bzw. 24,3–24,7 % H) → **die volle Hocke wird jedes Mal erreicht**; Gegensatz zum [Ducken-Spam im Arc Staff](#r-teabag) (8,7 Bilder je Zyklus, Hub 0,07 KH). Eingabe unbekannt; die Übergangsdauer 12 Bilder ist das Spiel, die Haltezeiten sind der Spieler |
| **Todeskamera folgt der Hocke** [M] <a id="v-d2-kc-kamera"></a> | D-KC n 815 → 830; alle 8 Zyklen | Bildinhalt verschiebt sich je Hocke um **−14,4 bis −14,9 pp H** (Kamera neigt nach unten), Maßstab 1,00 ± 0,01, kein seitlicher Versatz (±0,1 pp B). Die Kamera beginnt **1 Bild vor** der Helm-Oberkante (n 817 gegen 818, 845/846, 931/932) und kehrt 1 Bild früher um (n 831 gegen 832) – sie folgt vermutlich einem tieferen Körperpunkt. Netto sinkt der Helm im Bild nur ≈ 11–12 pp (24,5 → 35,0 % H) statt 25 pp. Das Namensschild des Gegners sinkt mit (≈ 9 → 29 % H im Bild) |
| **Form der Hocke (Beine, Rumpf)** [O] <a id="v-d2-kc-form"></a> | D-KC n 830, 858, 943 gegen n 815, 931 | Von hinten: beide Knie stark gebeugt, Mantel weit gespreizt (links über 36 % B hinaus). **Linker Fuß bleibt stehen** (Welt-Lage ±0,7 pp), **rechter Fuß** erscheint in der Hocke ≈ 7–8 pp H tiefer als der linke → nach hinten zur Kamera versetzt bzw. Knie tief (Rückansicht, Tiefe nicht messbar). Seiten gegen die [Glitch-Beinlage](#v-d2-rb-gleiten) („rechtes Bein vorn angewinkelt, linkes Knie tief“) gespiegelt – offen, siehe (e). Rücken (Helm bis Gürtel) im Bild ≈ 28 → 24 pp kürzer: Rumpf vorgeneigt, Betrag aus der Rückansicht nicht messbar |
| **Waffe in der Hocke** [O] <a id="v-d2-kc-waffe"></a> | D-KC n 815/830, 931/943 | Scout im Anschlag: Schaft (Gitter-Schaft mit rotem Umriss) an der rechten Schulter, Mündung mit grünem Kristall links unten, Richtung Geist/Leiche des Streamers. **Bildwinkel** der Waffenlinie 28,6° (Stand) / 27° (Hocke), ±5°, = Lage gleich; die Waffe sinkt nur mit den Schultern, keine eigene Bewegung. Weltwinkel nicht messbar (zielt schräg nach unten, von hinten gesehen) |
| **Annäherung an die Leiche, Gehen mit Waffe** [O] <a id="v-d2-kc-anlauf"></a> | D-KC n 690–780 (11,5–13,0 s) | Todeskamera fährt aus der Ferne heran und schwenkt hinter die Figur (Maßstab ändert sich): Gegner geht an der Wand entlang auf die Leiche zu, Waffe quer vor der Brust, letzte Schritte im Ausfallschritt (n 738–762), ab n 779 Stand. Nur Form |
| **Weitere Hock-Zyklen bei bewegter Kamera** [O] | D-KC n 1017–1077 (16,97–17,97 s) | Kamera fährt seitlich; Hocke ≈ n 1023–1032 und ≈ n 1050–1060, Stand n 1038–1041 und n 1068–1074; n 1077 Schnitt („CHANGE VIEW“). Keine Zahl (Maßstab und Blickwinkel ändern sich) |
| **Primärwaffe leer: letzter Schuss → voll, Titan im Fishing-Glitch** [M HUD] <a id="v-d2-kc-jb-nachladen"></a> | KC-JB n 1205 → 1270 | Zähler 1 → 0 bei n 1205, 0 → 27 bei n 1270: **65 Bilder (1,08 s)** ±1, Pause vor der Eingabe möglich. Vergleich [H-CC 60–61, MD3-IG 59, MD3-LA 51, H-CT 72](#v-d2-primaer-hud). **Die Kandidatenliste nannte 21,7–23,3 s – das ist das zweite Feuern (27 → 15); das Nachladen liegt bei 20,08–21,17 s** · Koordinator: 1 → 0 bei n 1205 und 0 → 27 bei n 1270 am Zähler bestätigt; Suchsitzung unabhängig 65 |
| Körper beim Nachladen (Fishing-Glitch) [O, Glitch-Zustand] <a id="v-d2-kc-jb-nachladen-koerper"></a> | KC-JB n 1206–1302 | Figur von hinten bzw. schräg hinten, **läuft durchgehend weiter**; aktive Waffe vor dem Rumpf verdeckt, die Arme bleiben vorn; **keine steile Phase neben dem Kopf** – über den Schultern ist nur das obere Ende der Rückenwaffe zu sehen, die unverändert schräg liegt. Gegen [steil 65–70° (H-CC)](#r-d2-nachladen-aussen) und [+75–85° (MD4-JB)](#v-d2-nachladen-steil): ob der Glitch die Außenanimation unterdrückt oder sie verdeckt ist, ist hier nicht zu trennen |
| **Kadenz Primärwaffe (KC-JB)** [M HUD] <a id="v-d2-kc-jb-kadenz"></a> | KC-JB n 1049 → 1205 (27 → 0); n 1310 → 1376 (27 → 15) | **6,0 Bilder je Schuss** (26 Schritte in 156 Bildern; 11 in 66), ≈ 600/min, Dauerfeuer ohne Lücke. Typ am HUD-Symbol nicht bestimmbar (Automatik o. ä.); Blitzketten zu den Gegnern (Perk unbekannt) |
| Feuerhaltung von der Seite (Fishing-Glitch) [O] <a id="v-d2-kc-jb-feuern"></a> | KC-JB n 1330–1366 (Zähler 27 → 15 läuft) | Figur im Profil nach rechts: **Unterarme waagrecht nach vorn auf Brusthöhe, Hände zusammen**, die Waffe selbst vom Arm verdeckt, kein Mündungsfeuer im Bild (n 1338–1349 Bild für Bild). Beim Laufen von hinten (n 1150–1200) ebenfalls Arme vorn, Waffe unsichtbar. Bestätigt [Feuern vorn an der rechten Schulter](aussenansicht.md#a-h-feuern) nur als Lage der Arme |
| Rückenwaffe im Fishing-Glitch [O, Winkel im Bild] <a id="v-d2-kc-jb-ruecken"></a> | KC-JB n 1342, 1354, 1366 (Profil); n 1248 (von hinten) | lange Waffe schräg über den Rücken, unteres Ende hinten auf Hüfthöhe, oberes über der Schulter: **42–49° im Profil**, ≈ 35° von hinten (Projektion); während Feuern, Nachladen und Lift unverändert → verstaut. Bestand [48° / 54° / 58°](aussenansicht.md#a-h-ruecken) |
| **Titan-Lift 1: Zündung → Landung, mit Dauerfeuer** [O, 60/s] <a id="v-d2-kc-jb-lift1"></a> | KC-JB Zündung n 993 → Landung ≈ n 1084 (±2) | erstes Bild mit magentafarbenem Leuchten an den Füßen und blauweißer Wolke darunter **n 993**; Leuchten bis n 1084, Füße im Wasser ab n 1084/1085 (Kamera senkt sich mit): **≈ 91 Bilder (1,52 s)**. Absprung im Gras nicht sichtbar. Beine unter der Hüfte, ein Knie leicht angewinkelt, dann fast gestreckt; **die Figur feuert durch** (Zähler 27 → 21 in der Luft), Arme vorn. Landung im flachen Wasser ohne erkennbare Abfanghocke, danach Gehen. **Die Kandidatenliste nannte „Sprung ≈ 19–20 s“ – dort läuft die Figur; der Sprung liegt bei 16,55–18,07 s** |
| **Titan-Lift 2: Absprung → Zündung → Landung** [O, 60/s] <a id="v-d2-kc-jb-lift2"></a> | KC-JB Absprung n 1422 (±1) → Zündung n 1446 (±1) → Landung n 1563 (±2) | Absprung = erstes Bild, in dem sich der Schatten von beiden Füßen löst; Laufsprung (ein Knie hoch, n 1423–1433); Zündung = erstes Leuchten an den Füßen (n 1444 ohne, n 1447 mit); Landung = Leuchten erlischt und Fuß im Wasser (n 1562 letztes Leuchten). **Absprung → Lift 24 Bilder, Luftzeit 141 Bilder (2,35 s)**; danach ohne Abfanghocke weiter im Schritt (n 1563–1569). Vergleich [MD5-JB 32 / ≈ 61 bzw. 104 / ≈ 160 Bilder](#v-d2-titan-lift-ablauf). Zähler bleibt 15: **in 24–27 s wird nicht gefeuert** (gegen Kandidatenliste) |
| **Primärwaffe leer: letzter Schuss → voll (KC-TB)** [M HUD] <a id="v-d2-kc-tb-nachladen-leer"></a> | KC-TB n 3287 → 3359 | Zähler 1 → 0 bei n 3287, 0 → 50 bei n 3359: **72 Bilder (1,20 s)** ±1, Pause vor der Eingabe möglich. Davor 1 → 0 bei n 3202 und **0 → 1 ohne Nachladen bei n 3248** (eine Patrone kommt zurück; Perk unbekannt) · Suchsitzung unabhängig 72 |
| **Primärwaffe leer: steile Phase gegen Zähler** [O] <a id="v-d2-kc-tb-steil"></a> | KC-TB n 3312–3342, Zähler n 3359 | Waffe (dunkles kastiges Gehäuse) **senkrecht rechts neben dem Kopf, ≈ +85 bis +90° im Bild**, sicher in n 3314–3342 (n 3310 schwach); erstes steiles Bild **25 Bilder nach dem letzten Schuss**; ab n 3344 dreht die Kamera, das Ende der steilen Phase ist nicht abgrenzbar – der Zähler springt 17 Bilder nach dem letzten sicher steilen Bild. Rechte Seite wie [MD4-JB](#v-d2-nachladen-steil), nicht links wie H-CC · Koordinator: dunkle senkrechte Waffe rechts neben dem Kopf bei n 3318/3327/3336 gesehen; bei n 3318–3324 überlagert ein senkrechter Blitz-Effekt |
| Teilnachladen 19 → 50: Körper [M HUD Zeitpunkt]/[O Körper] <a id="v-d2-kc-tb-teil"></a> | KC-TB Zähler n 2296; Körper n 2258–2312 | Letzter Schuss ≈ n 2215, dann Pause. **Rechter Arm mit der Waffe hoch über die rechte Schulter, Lauf ≈ 45–55° im Bild nach rechts oben (n ≈ 2262–2284)**, dann **Waffe tief an der rechten Hüfte, Mündung ≈ −30 bis −40°** (n 2288–2312); der Zähler springt bei n 2296 – **12 Bilder nach dem Ende der hohen Phase**, in der tiefen Phase. Beginn der Bewegung ±4 (Figur von hinten, Effekte); erste hohe Phase bis Zähler ≈ 34 Bilder |
| Teilnachladen am HUD [M HUD Zeitpunkt] <a id="v-d2-kc-tb-teil-hud"></a> | KC-TB 35 → 50 n 2629; 16 → 50 n 3655; 1 → 50 n 6099 | nur Zeitpunkte; der Beginn ist am HUD nicht zu sehen (Pausen vor der Eingabe, Körper verdeckt bzw. nicht geprüft) – keine Dauer |
| **Spezialwaffe (Solar, Magazin 4) nachladen** [M HUD Zeitpunkt]/[O Körper] <a id="v-d2-kc-tb-spezial"></a> | KC-TB n 1752; Körper n 1700–1790 | Zähler 1 → 4, Reserve 17 → 14 bei **n 1752**; der Zähler stand seit ≈ n 1530 auf 1 (keine Dauer). Am Körper von hinten **keine sichtbare Änderung**: das lange Objekt auf dem Rücken steht unverändert ≈ 69° im Bild, die Spezialwaffe selbst ist nicht zu sehen |
| **Waffenwechsel am HUD (Blende)** [M HUD] <a id="v-d2-kc-tb-wechsel-hud"></a> | KC-TB Primär → Spezial n 841 → 847; Spezial → Primär n 1884 → 1889; Power → Spezial n 5086 → 5092; Spezial → Power n 5484 → 5488; Power → Primär n 5658 → 5664 | **Blende 4–6 Bilder** (erstes Bild mit verblassendem Zähler → erstes Bild mit vollem neuem Zähler) in fünf Wechseln; Bestand [3–4 Bilder](#v-d2-wechsel-koerper). Am Körper nicht abgrenzbar (s. u.) |
| **Wechsel auf leere Primärwaffe + Nachladen** [M HUD] <a id="v-d2-kc-tb-wechsel-nachladen"></a> | KC-TB n 1884 → 1964 | Blende ab n 1884 (Primär 0 voll sichtbar n 1889) → Zähler 0 → 50 bei **n 1964: 80 Bilder (1,33 s)** ab Blendenbeginn ±1, ohne erkennbare Pause (kein Schuss dazwischen). Zum Vergleich [Handkanone Wechsel + Teilnachladen 100](#v-d2-hk-nachladen). Körper: Figur füllt das Bild (Kamera dicht), nicht lesbar |
| Kadenz Primärwaffe (KC-TB) [M HUD] <a id="v-d2-kc-tb-kadenz"></a> | KC-TB n 5681 → 5702 (49 → 45) | **≈ 5 Bilder je Schuss** (4 Schritte in 21 Bildern, ±1), ≈ 720/min; ein kurzes Fenster |
| **Langes Objekt auf dem Rücken – keine Glefe in der Hand belegt** [O] <a id="v-d2-kc-tb-ruecken"></a> | KC-TB n 1065, 1140, 1185, 1700–1790, 1870 (Spezial aktiv) gegen n 1958–1974, 2040, 2250, 2700, 3000 (Primär aktiv); n 240, 6720–7140, 9300 | Ein langer Schaft liegt **in Spezial- und Primärphase an derselben Stelle** schräg über dem Rücken (Bildwinkel 47–63°, n 1766 ≈ 69°) – über den Wechsel n 1884 hinweg unverändert (`g_sw_body.jpg`) → **verstaut**. Er zeigt je nach Licht eine weiße gebogene Klinge am unteren Ende (17–60 s) oder eine breite goldene Klinge oben (0–15 s, 95–175 s); ob das die Spezialwaffe oder das Schwert (Power) ist, ist offen. In 18–22 s leuchtet am oberen Ende eine blauweiße Kugel (Herkunft offen). **Die Kandidatenliste nannte „eigene Figur mit Glefe in der Hand“ – das ist dieses verstaute Objekt; die Spezialwaffe in der Hand ist von hinten nicht zu sehen** (vierte Verwechslung verstaut/gehalten nach 0.41, 0.43, 0.44) |

### 8.3 The Division 2 – Messzeilen

| Vorgang | Quelle, Bilder | Messung |
|---|---|---|
| **Kein Wechsel zwischen zwei Langwaffen – Revolver in der Hand, Kamera umkreist die Figur** [O] <a id="v-dv-kc-kein-wechsel"></a> | V-KC1 n 1368–1452 (22,8–24,2 s), Gegenprobe n 0–1559 | **Widerlegt den Kandidaten.** Am HUD steht im ganzen Clip „06“ mit ∞ darunter; die Waffenleiste (n 1232–1268 und ab n ≈ 1460) zeigt Platz 3 (Revolver-Symbol, 06/∞) hervorgehoben, Plätze 1/2 06/493 und 08/169. Bei n 1500 hängt ein **silberner Revolver in der rechten Hand**. Beide Langwaffen bleiben das ganze Fenster am Rucksack. Was wie ein Wechsel aussah: n 1428–1460 dreht die Kamera von hinten-rechts nach hinten-links (die Rückenwaffen tauschen im Bild die Seite), und n 1428–1444 geht ein Mitspieler mit dunkler Waffe dicht hinter der Figur vorbei. Kein Weg, keine Dauer, keine Hand messbar · Koordinator: Waffenleiste mit Revolver-Feld ab n 1464 und Revolver in der rechten Hand (n 1250) gesehen |
| **Rückenlage zweier Langwaffen: Unterhebel-Gewehr kopfüber** [M Lage] <a id="v-dv-kc-ruecken"></a> | V-KC1 n 1250, 1340, 1380 (20,8–23,0 s) | rote Unterhebel-Langwaffe (Holzschaft, goldenes System, Bügel): **Kolben oben über der linken Schulter, Mündung unten zur rechten Hüfte**, im Bild **−69° / −75° / −79°** (±5°, n 1250 / 1340 / 1380; Projektion von hinten-rechts, 60/s, 0 Doppelbilder). Lesart „Kolben oben“ aus Kolbenform oben und Bügel/System unten. Zweite Langwaffe (dunkel, Mündungsteil schwarz, Optik): **senkrecht hinter der linken Schulter, Mündung oben**, oberes Ende ≈ auf Hutkrempenhöhe [O]. Weicht vom Bestand [a-dv-holster](aussenansicht.md#a-dv-holster) („senkrecht bis steil 60–80°, Mündung oben“) ab – ein Beispiel einer Waffe, Grund (Modell/Halterung) unbekannt · Koordinator: Kolben über der linken Schulter bei n 1340 gesehen |
| Überklettern einer Mauer [O] <a id="v-dv-kc-klettern"></a> | V-KC1 n 1018–1086 (17,0–18,1 s; im Auftrag „16 s“) | Figur läuft zur Mauer (n 1018–1030), Arm hoch an der Krone n ≈ 1034–1038, Kamera fährt dicht an den Rucksack (n 1042–1070 Bild fast nur Rucksack), oben/drüben n ≈ 1070–1082. **Nicht bildgenau:** Kamera im Körper, ein zweiter Agent überdeckt n 1010–1046; Dauer nur Größenordnung ≈ 35–45 Bilder ab Arm hoch. Revolver vor dem Klettern rechts an der Hüfte, beim Klettern nicht lesbar |
| **Wiederbeleben: Ring-Bogen erscheint → Ring weg** [M] <a id="v-dv-kc-wiederbeleben"></a> | V-KC2 n 300 → 691 (5,00 → 11,51 s) | **391 Bilder (6,51 s) ±2.** Start = erstes Bild mit türkisem Bogen am Ring (n 299 ohne, n 300 mit; Pixelzahl 5 743 → 22 794) und „Being Revived“ (eingeblendet bis n 312). Ende = erstes Bild ohne Ring (n 690 Ring, n 691 weg; Pixel 39 965 → 122), danach Lichtblitz n 691–692. Vorlauf: türkise Bodenscheibe mit schwarzem Gegenstand ab **n 224** (n 223 ohne) → ab dort **467 Bilder (7,78 s)**. Kein knieender Helfer im Bild; Gegenstand + gepunktete Linie zur Figur deuten auf eine Wiederbelebungs-Fähigkeit (Hive) – **Lesart [O]**, Talente/Stufe unbekannt. Bestand: Dauer nur 30/s ([repertoire › 5](#5-offen-und-nicht-messbar)) · Suchsitzung unabhängig 390 Bilder |
| Aufstehen nach dem Wiederbeleben [O] <a id="v-dv-kc-aufstehen"></a> | V-KC2 n 692 → ≈ 716–722 | n 692 liegt die Figur auf Rücken/Seite, Beine gestreckt; n 702–710 Oberkörper hoch, ab n ≈ 716–722 aufrecht von hinten (Langwaffen senkrecht am Rucksack). **≈ 25–30 Bilder (≈ 0,45 s)** ±4 – Glitzer-/Blitz-Effekt und Kameradrehung verdecken das Plateau; keine KH |
| **Form am Boden (zwei Episoden)** [O] <a id="v-dv-kc-boden"></a> | V-KC2 Episode 1 n 0–690 (sitzend, Kamera hinten-oben); Episode 2 n 836–1388 (kniend) | **Episode 1:** auf dem Boden sitzend, Oberkörper fast aufrecht, rechte Hand stützt seitlich am Boden (n 180), Beine nach vorn; **beide Langwaffen am Rucksack, senkrecht, Mündung oben**; keine Waffe in der Hand sichtbar. **Episode 2:** kniend, Oberkörper ≈ 40–50° vorgebeugt (Schätzung), rechte Hand am Boden (n 1000, 1180), Rückenwaffen kippen mit dem Rumpf (Gewehr mit Schalldämpfer quer bis diagonal). Keine KH (Kamera ändert Abstand, keine stehende Vergleichsfigur im selben Maßstab). Ob die Figur kriecht, ist nicht abgrenzbar (Kamera folgt) |
| **Übergang Stand → am Boden** [M Marker, O Form] <a id="v-dv-kc-niedergehen"></a> | V-KC2 n 833 → 836 → ≈ 851–857 | aufrecht von hinten bis n 833; **Ring + „Give up / Stem Bleeding“ ab n 836** (n 835 ohne, rote Pixel 587 → 15 776); n 836–851 überdeckt ein Splitter-Effekt die Figur, ab n ≈ 851–857 kniet sie → Körperübergang ≈ 15–20 Bilder [O]. Am Clipende (n 1388) noch am Boden: ≥ 553 Bilder (9,2 s) ohne Wiederbeleben |

### 8.4 Muster (Beobachtung)

1. **Destiny-Hocke ohne Glitch: tief und symmetrisch** (ein Warlock-Gegner, Trials, 60/s): [0,62 KH am stehenden Fuß (am versetzten ≈ 0,70)](#v-d2-kc-hocke-kh), [hinunter](#v-d2-kc-ab) und [hinauf](#v-d2-kc-auf)
   je 12–13 Bilder (0,2 s) in 8 Zyklen, am Anfang und am Ende gleich schnell (Mitte nicht lesbar). Das liegt nahe am Warlock im Gleit-Glitch (0,65) und tiefer als der Titan im Glitch (≈ 0,8, 30/s)
   – ein Beispiel je Fall, Klasse gegen Glitch bleibt offen. Die Todeskamera neigt sich mit der Hocke; Zeiten nur über die Welt-Lage messen.
2. **Primärwaffe leer von außen am HUD: 65 und 72 Bilder** in zwei weiteren Glitch-Clips – im Band des Bestands (51–72, [Primärwaffen](#v-d2-primaer-hud)).
   Die steile Phase rechts neben dem Kopf ist einmal zu sehen ([KC-TB](#v-d2-kc-tb-steil)), im Fishing-Glitch von KC-JB nicht ([KC-JB](#v-d2-kc-jb-nachladen-koerper)) – seit 0.47 in einem anderen Fishing-Glitch-Clip ganz ([PR-LS](#v-d2-pr2-steil)).
   Beim Teilnachladen springt der Zähler 12 Bilder nach der hohen Phase ([KC-TB](#v-d2-kc-tb-teil)) – wie in 0.44 ist der Zähler nicht das Ende der Körperbewegung.
3. **Titan-Lift: zwei weitere Fälle bei 60/s** ([O]): Absprung → Lift 24 Bilder, Luftzeit 141 bzw. Zündung → Landung ≈ 91; wieder ohne Abfanghocke; die Waffe
   kann im Lift durchfeuern.
4. **Waffenwechsel am HUD 4–6 Bilder Blende** (fünf Fälle), Wechsel auf die leere Primärwaffe plus Nachladen 80 Bilder. Am Körper von hinten nicht abgrenzbar.
5. **Verstaut ist nicht gehalten – vierte Verwechslung:** Das „Glefe in der Hand“ der Kandidatenliste ist ein verstautes Objekt auf dem Rücken; der „Langwaffen-Wechsel“
   in Division eine Kameradrehung bei gezogenem Revolver. In Division hängt eine Unterhebel-Langwaffe [kopfüber](#v-dv-kc-ruecken) am Rucksack – anders als der Bestand.
6. **Division-Wiederbeleben ohne knienden Helfer: 391 Bilder (6,51 s)** vom Ring bis Ring weg, Aufstehen ≈ 25–30 Bilder [O]; am Boden sitzend oder kniend, beide Langwaffen am Rucksack.

### 8.5 Prüfung und Zählung

- **Messagenten:** drei (Opus, high): `mk1/` (Hocke), `mk2/` (Nachladen, Wechsel, Lift), `mv1/` (Division) im Arbeitsordner
  `~/Library/Caches/CubeEscape/reference/aussenansicht/killcam/`; Vormessung der Suchsitzung in `…/quellen-r4/ergebnis.md`.
- **Zweitablesung (Suchsitzung, unabhängig):** Nachladen 65 und 72 Bilder gleich, Wiederbeleben 390 gegen 391, Takt 28,7 gegen 28–31 Bilder gleich; die KH weicht ab
  (0,65–0,77 gegen 0,62) – vermutlich der Bezugsfuß (rechter Fuß ≈ 0,72), am selben Fuß nicht nachgemessen; übernommen ist der Wert am stehenden linken Fuß.
- **Nachmessung des Koordinators: 7 Stellen, 7 bestätigt** (Kandidat `zyTUpz3Yrfk` am Kontaktbogen; Hocke n 815/830 grob; Absinken n 817–829; KC-JB-Zähler n 1205/1270;
  KC-TB steile Phase n 3318–3336; V-KC1 Revolver und Waffenleiste; V-KC1 Rückenlage n 1340).
- **Übernommen:** alle Mess- und Sichtzeilen der drei Agenten; im JSON 29 Einträge (Feld `agent` „mk1/mk2/mv1 (0.46 Killcam)“), `examples` gesamt 233; `clips.json` + 5.
  Twitch-Quellen stehen im JSON seit 0.46 mit ihrer Clip-Adresse; der Datentest lässt dafür Twitch-Clip-Adressen zu (YouTube-IDs prüft er jetzt auf 11 Zeichen).

## 9. REF 0.47 „Prowl“ – zwei Glitch-Clips bei 60/s

Auftrag des Nutzers am 29.11.2026: die offenen Punkte weiter abarbeiten. Gemessen sind die zwei Clips, die 0.46 als „messbar, nicht gemessen“ notierte
([8.1](#81-quellen)); zwei Messagenten (Opus, high) sichteten je einen Clip ganz, der Koordinator prüfte die Kernwerte am Einzelbild. Kein Download, kein neuer Suchlauf.
**Ergebnis für die offenen Punkte:** keiner der beiden Clips zeigt Hocke, geduckt Gehen, Rutschen, Hochziehen oder Ausweichen; beide Spezialwaffen haben **keine Reserve**
(Zähler bleibt nach dem Schuss stehen, „NO SPECIAL AMMO“) – **Schrot und Scharfschütze werden auch hier nicht nachgeladen**. Neu sind eine steile Nachladephase mit
Beginn und Ende bei 60/s, zwei Titan-Lift-Zündungen am Einzelbild und eine Warlock-Sprungform.

### 9.1 Quellen

| Kürzel | ID | Kanal \| Datum \| Titel | echte Rate | Art / Sicht | hier |
|---|---|---|---|---|---|
| <a id="q-pr-cp"></a>PR-CP | [`z0J5M45t_gM`](https://www.youtube.com/watch?v=z0J5M45t_gM) | CARBON PULSAR \| 19.03.2022 \| 3RD PERSON Crucible: The glitch I discovered works in PvP too (S16) | 60 (alle Messfenster 0 Doppelbilder; n 1404–1411 ein Standbild, wohl Schnitt, in keiner Zeit) | Glitch (Unterdrückung + Barrikade), **Titan**, Schmelztiegel (Zonen-Modus), dritte Person nutzbar n ≈ 650–1855 | Nachladen am HUD, Kadenz, Lift, Wechsel |
| <a id="q-pr-ls"></a>PR-LS | [`G0strqKKb7I`](https://www.youtube.com/watch?v=G0strqKKb7I) | luke stewart \| 02.06.2023 \| Third person glitch destiny 2 | 60 in allen Messfenstern (0 Doppelbilder); n 2640–2860 ≈ 44/s, Angeln n 225–1640 ≈ 21/s (nicht verwendet) | Fishing-Glitch, Thronwelt-Sumpf, **vermutlich Warlock** (Robe) [O]; Laufen ab n ≈ 1900, Kampf ab n ≈ 3150 | steile Nachladephase, Wechsel, Sprungform |

Kanal, Datum und Titel stammen aus der Quellenprüfung der Suchsitzung (0.46, `quellen-r4/kandidaten.md`), nicht neu abgefragt. Die Kandidatenliste nannte für PR-CP
„≈ 4–33 s Titan von hinten“ – bis ≈ 11 s ist die Figur in der Unterdrückungs-Wolke nicht lesbar.

### 9.2 Destiny 2 – Messzeilen

| Vorgang | Quelle, Bilder | Messung |
|---|---|---|
| **Primärwaffe leer: letzter Schuss → voll, Titan im Unterdrückungs-Glitch** [M HUD] <a id="v-d2-pr1-nachladen"></a> | PR-CP Zähler 1 → 0 bei n 660, 0 → 37 bei n 761 | **101 Bilder (1,68 s)** ±1. Der Zähler steht n 660–760 durchgehend auf 0 – eine Pause vor der Eingabe ist möglich, daher kein Widerspruch zum Bestand ([51–72](#v-d2-primaer-hud), [KC-JB 65](#v-d2-kc-jb-nachladen), [KC-TB 72](#v-d2-kc-tb-nachladen-leer)). Körper in der Unterdrückungs-Wolke **nicht lesbar** (keine Waffenlage, kein Beginn) · Koordinator: n 659 „1“, n 660 „0“, n 760 „0“, n 761 „37“ am Einzelbild; Spieluhr 4:40 → 4:38 (durchgehend, kein Schnitt) |
| **Kadenz Primärwaffe (Magazin 37)** [M HUD] <a id="v-d2-pr1-kadenz"></a> | PR-CP 8 → 0: n 630, 631, 635, 639, 643, 648, 652, 656, 660 | Abstände ab n 631: 4/4/4/5/4/4/4 Bilder → **≈ 4,1 Bilder je Schuss (≈ 870/min)**; Typ am Symbol nicht bestimmt |
| **Titan-Lift: Zündung am Einzelbild, Landung beobachtet** [M Zündung / O Rest] <a id="v-d2-pr1-lift"></a> | PR-CP Fall 1: Knie hoch ab n ≈ 1266–1268, Zündung n 1279, Landung ≈ n 1345–1355; Fall 2: Zündung n 1539, Landung ≈ n 1594–1600 | Zündung = erstes Bild mit weißem Lichtkranz um Beine und Hüfte (n 1278 bzw. 1538 ohne). Kranz ≈ 8–9 Bilder, Funken bis ≈ 13–15 Bilder nach der Zündung. **Absprung → Zündung ≈ 11–13 Bilder** (Fall 1, [O], Kamera folgt, ±3); **Zündung → Landung ≈ 66–76** bzw. **≈ 55–61 Bilder** [O] (Landung im Dunkeln bzw. am Wiederanlaufen erkannt). Im Kranz **Beine gestreckt und eng zusammen** (n 1540–1544); Fall 2 landet **ohne Abfanghocke** im Schritt, Fall 1 landet im Dunkeln (Form nicht lesbar). Vergleich [KC-JB: Absprung → Lift 24, Luftzeit 141](#v-d2-kc-jb-lift2), [MD5-JB 32](#v-d2-titan-lift-ablauf) – die Zeiten hängen am Absprung · Koordinator: n 1278/1279 und 1538/1539 am Einzelbild bestätigt |
| **Waffenwechsel am HUD** [M HUD] / Körper [O] <a id="v-d2-pr1-wechsel"></a> | PR-CP Primär → Scharfschütze n 1093 → 1097; Scharfschütze → zweite Spezialwaffe n 1461 → 1468; Körper n 1452–1498 | Blende **4** bzw. **7 Bilder** (±1; Bestand 3–6). Beim zweiten Wechsel (Figur 60 % H): eine lange dunkle Waffe mit Zielfernrohr liegt n 1452–1460 schräg über der linken Schulter (≈ +55° im Bild), **schlägt zwischen n 1460 und 1462 nach unten um** (≈ −55°, unteres Ende unter Hüfthöhe) und hängt so bis ≈ n 1482. Ob das die abgelegte Scharfschützenwaffe oder eine gezogene ist, ist offen |
| **Spezialwaffen ohne Reserve** [M HUD] <a id="v-d2-pr1-keine-reserve"></a> | PR-CP Scharfschütze 2 → 1 bei n 1148/1149; zweite Spezialwaffe (Magazin 3) 3 → 2 bei n 1824 | Beide mit Reserve 0: der Zähler bleibt bis zum Wechsel bzw. Tod stehen, **kein Nachladen**. Der Scharfschütze schießt im Lauf (Figur 25 % H, Waffe vor dem Rumpf nicht abgrenzbar) |
| Feuern und Laufen von hinten [O, Glitch-Zustand] <a id="v-d2-pr1-hinten"></a> | PR-CP n 784–868, 1060–1250, 1500–1640 | Über dem Kopf ragt ein länglicher rot-weißer Gegenstand schräg auf (40–60° im Bild); er liegt bei aktivem Scharfschützen (n 1279) an derselben Stelle → **eher die verstaute Waffe**, keine Anschlaghaltung. Aktive Waffe vor dem Rumpf verdeckt; Laufen und Sprint nicht trennbar. Ein Lichtsaum n 1649–1690 ist **kein** Lift (kein Kranz, Füße am Boden) |
| **Steile Nachladephase rechts neben dem Kopf – Beginn und Ende bei 60/s** [M Marker, O Form] <a id="v-d2-pr2-steil"></a> | PR-LS Teilnachladen 46 → 50: letzter Schuss n 2869, Körper n 2940 → 2944 → 3045 → 3048, Zähler n 3009 | Kriterien: Beginn = erstes Bild, in dem die Waffe über der rechten Schulter erscheint (**n 2940**, n 2939 ohne); Plateau = erstes senkrechtes Bild **n 2944** bis letztes senkrechtes **n 3045**; n 3046 kippt, **n 3048** Waffe vorn rechts waagrecht. **Plateau 101 Bilder (1,69 s), mit Heben und Senken 108 Bilder (1,80 s)**, ±1. Bildwinkel +67° (n 2960, noch drehend), **+87° (n 2990), +85° (n 3020)**, ±5°. **Der Zähler springt 36 Bilder vor dem Ende des Plateaus** (65 nach seinem Beginn). Die Figur läuft dabei weiter, die Rückenwaffe bleibt schräg. Letzter Schuss → voll **140 Bilder** mit Pause; Körperbeginn → Zähler **69 Bilder** · Koordinator: Zähler n 3008 „46“ / n 3009 „50“; Waffe fehlt n 2938/2939, steht n 2942/2944 und n 3044/3045 senkrecht neben dem Helm, n 3047/3048 vorn |
| Teilnachladen 11 → 50 [M HUD] / Körper [O] <a id="v-d2-pr2-teil-b"></a> | PR-LS Zähler 12 → 11 bei n 3368, 11 → 50 bei n 3447; Körper n 3378–3489 | **79 Bilder (1,32 s)** ±1, Pause vor der Eingabe möglich. Körper: Beginn in einer roten Wolke verdeckt (n 3378–3393), n 3396–3411 Waffe schräg vorn-oben rechts (+53°, n 3402), n ≈ 3412–3468 **senkrecht rechts neben dem Kopf** (+82°, n 3440), Zähler in dieser Phase ≈ 20 Bilder vor ihrem Ende (±6, Kamera dreht n 3420–3430) |
| **Kadenz Primärwaffe (Magazin 50)** [M HUD] <a id="v-d2-pr2-kadenz"></a> | PR-LS 50 → 11 in n 3166 → 3368 | **5 Bilder je Schuss (≈ 720/min)** in Feuerstößen, zwei Lücken (9 und 13 Bilder); gleich [KC-TB ≈ 5](#v-d2-kc-tb-kadenz) (dort ebenfalls Magazin 50) |
| **Waffenwechsel am HUD; Rückenobjekt wechselt ein Bild vor der Blende** [M HUD / O Rücken] <a id="v-d2-pr2-wechsel"></a> | PR-LS Primär → Spezial n 2012 → 2017, zurück n 2114 → 2119; Rückenobjekt n 2010 → 2011 | Blende **5 / 5 Bilder** (±1). Bis n 2010 liegt ein gold-weißes langes Objekt schräg über dem Rücken; **n 2011** steht an derselben Stelle eine türkise Klinge mit dunklem Lauf und Zielfernrohr – sie bleibt über drei weitere Wechsel und beide Nachladungen gleich → **verstaut**. Welche Waffe welches Objekt ist, ist offen (vgl. [KC-TB](#v-d2-kc-tb-ruecken)). Die Spezialwaffe hat 0 Schuss |
| Lichtstoß an den Beinen, danach hängende Beine (Lesart: Warlock-Sprung) [O, 60/s] <a id="v-d2-pr2-sprung"></a> | PR-LS erstes Bild des Stoßes n ≈ 2148, 2314, 2536, 3010, 3116 (±2) | weißblaue Wolke um Unterschenkel und Robe (2–8 Bilder), danach **Unterschenkel hängend, Robe weht nach unten und hinten**, Figur im Bild höher; zweimal folgt ein Baumstamm, der überquert wird. Form wie das [Warlock-Gleiten in H-KW](aussenansicht.md#a-m-gleiten). **Keine Dauer, keine Höhe** (Kamera folgt, Füße von der Robe verdeckt); Sprung, Gleiten oder Wasserspritzer nicht sicher getrennt |
| Waffe beim Gehen, Kamera an der Schulter [O, ≈ 44/s] <a id="v-d2-pr2-gehen"></a> | PR-LS n 2680–2850 | dunkle Waffe in der rechten Hand vorn rechts, Bildwinkel ≈ +42° (Projektion, kein Haltungswinkel); Gehen oder Sprint nicht trennbar → kein Sprintwinkel |

### 9.3 Muster (Beobachtung)

1. **Die steile Phase rechts neben dem Kopf hat jetzt eine ganze Länge bei 60/s:** 101 Bilder senkrecht, 108 mit Heben und Senken (PR-LS, ein Warlock vermutlich, Teilnachladen,
   Figur läuft weiter). Der Zähler springt **mitten in der Phase** (36 Bilder vor ihrem Ende) – in [MD4-JB 9–13 Bilder vor dem Ende](#v-d2-nachladen-steil) (30/s),
   in [KC-TB 12 Bilder nach der hohen Phase](#v-d2-kc-tb-teil). Wo der Zähler in der Körperbewegung liegt, schwankt also zwischen den Beispielen; „Zähler voll“ ist weder Beginn noch Ende.
2. **Leer nachladen am HUD 101 Bilder** (PR-CP) liegt über dem Band 51–72 – mit einer möglichen Pause vor der Eingabe. Ohne sichtbaren Körperbeginn ist „letzter Schuss → voll“ nur eine obere Grenze.
3. **Titan-Lift: Zündung zweimal bildgenau** (Lichtkranz), Absprung → Zündung ≈ 11–13 Bilder [O] mit „Knie hoch“ als Absprung (±3) – gegen [KC-JB (24)](#v-d2-kc-jb-lift2) und [MD5-JB (32)](#v-d2-titan-lift-ablauf)
   nicht vergleichbar bestimmt, die Zeiten hängen am Absprung. Beine im Kranz gestreckt geschlossen, Landung ohne Abfanghocke (Fall 2) – dieselbe Form wie im Bestand.
4. **Waffenwechsel-Blende 4–7 Bilder** in vier weiteren Wechseln; am Körper von hinten weiter nicht abgrenzbar. Ein Rückenobjekt kann **beim Wechsel umspringen** (PR-LS n 2011) und
   danach stehen bleiben – das ist ein verstautes Objekt, keine Ziehbewegung.
5. **Spezialwaffen ohne Reserve in beiden Clips:** Glitch-Clips zeigen meist Primärwaffen; für Schrot und Scharfschütze von außen braucht es einen Clip mit Spezialmunition.

### 9.4 Prüfung und Zählung

- **Messagenten:** zwei (Opus, high): `mp1/` (PR-CP), `mp2/` (PR-LS) im Arbeitsordner `~/Library/Caches/CubeEscape/reference/aussenansicht/prowl/`.
- **Nachmessung des Koordinators: 5 Stellen, 5 bestätigt** (PR-CP Zähler n 659/660/760/761 mit Spieluhr; Lift-Zündung n 1278/1279 und 1538/1539; PR-LS Zähler n 3008/3009 und 2869;
  steile Phase Beginn n 2938–2944 und Ende n 3044–3048).
- **Übernommen:** 12 Mess- und Sichtzeilen; im JSON 17 Einträge (Feld `agent` „mp1 (0.47 Prowl)“ bzw. „mp2 (0.47 Prowl)“), `examples` gesamt 250; `clips.json` + 2.
- **Nicht in den Clips** (beide ganz gesichtet: PR-CP n 0–1957, PR-LS n 0–3509): Hocke, geduckt Gehen, Hocke anderer Klassen, Rutschen, Gleiten mit Dauer, Dreifachsprung, Hochziehen,
  Ausweichen, Nachladen von Schrot oder Scharfschütze, Waffenwinkel im Sprint.

## 10. REF 0.48 „Fieldwork“ – Division 2 aus drei 60/s-Clips

Auftrag des Nutzers am 29.11.2026: „Weiter analysieren“. Destiny-Suchen sind weitgehend ausgeschöpft (zwei neue YouTube-Suchen „destiny 2 trials death cam shotgun 2024“ und „destiny 2 third person glitch shotgun 2025“,
je 15 Treffer: nur Waffen-Guides, Builds und Bugs – nicht wiederholen). The Division 2 zeigt die eigene Figur dagegen immer von außen – geladen wurden drei der sieben in 0.43 notierten, nie geladenen
60/s-Kandidaten ([1](#1-quellen-und-methode), „Kandidaten für eine Folgesitzung“), je ein Messagent (Opus, high) sichtete einen Clip ganz, der Koordinator prüfte
sieben Stellen am Einzelbild. **Ergebnis für die offenen Punkte:** Nachladen der Langwaffe **in Deckung, im Laufen und hinter dem Schild** bei 60/s, zum ersten Mal ein
**Ende der Nachladebewegung** (Waffe zurück im Anschlag), der **Wechsel Langwaffe ↔ Langwaffe** mit Zeit (Weg nur [O]) und der **Weg des Gewehrs beim Ziehen der Pistole**,
**Geschütz und Drohne** als Fähigkeit, die **Leiter** bei 60/s. Nicht in den Clips: Granatenwurf, Abseilen, Kriechen, Blindfeuer, Schulterwechsel, Rolle, Halbautomat.

### 10.1 Quellen

| Kürzel | ID | Kanal \| Datum \| Titel | echte Rate | Art / Sicht | hier |
|---|---|---|---|---|---|
| <a id="q-fw-mk"></a>FW-MK | [`bq3zuO7ZN1A`](https://www.youtube.com/watch?v=bq3zuO7ZN1A) | MKIceAndFire \| 11.03.2019 \| THE DIVISION 2 Gameplay Walkthrough Part 1 FULL GAME [1080p HD 60FPS PC] - No Commentary | Messfenster 54,8–59,9 (Doppelbilder streng bzw. im Figurausschnitt gezählt, s. u.); 0–150 s und 370–500 s Menü/Zwischensequenz | Durchlauf, PC, Spielstand März 2019; nur **0–900 s** geladen (Prolog, Washington); Sturmgewehr (Magazin 30) und Startpistole | Wechsel Gewehr ↔ Pistole, Nachladen in Deckung/Laufen, Hervorkommen |
| <a id="q-fw-nr"></a>FW-NR | [`wKi980DRHe8`](https://www.youtube.com/watch?v=wKi980DRHe8) | NotReliance \| 09.07.2023 \| The Division 2 - Build - Skill Damage with Turret/Drone - Showcase | Messfenster 54–60 (je Zeile) | Fähigkeits-Showcase, nur **0–420 s** geladen; Langwaffe Magazin 42 (rot) und eine goldene zweite | Geschütz, Drohne, Wechsel Langwaffe ↔ Langwaffe, Ende des Nachladens, Leiter |
| <a id="q-fw-ho"></a>FW-HO | [`oLfOl6bNMfc`](https://www.youtube.com/watch?v=oLfOl6bNMfc) | HOOT \| 18.01.2024 \| The Division 2- Shredding the enemy 4k settings no HUD max UI removed gameplay | ab 90 s 57–60 (0–90 s 12–40, nicht verwendet) | Kampf ohne festes HUD – das **Kontext-HUD neben der Figur bleibt** (Magazin, Reserve), dazu die Waffenleiste beim Wechsel; Langwaffe A (Magazin 71), Magazin-Schrot B (20, rote Hülsen) [O] | Nachladen in Deckung und hinter dem Schild, Wechsel A ↔ B, Vault |

Kanal, Datum und Titel aus den Metadaten des Laders (`yt/info/`). Waffennamen werden in keinem Clip eingeblendet – jede Zahl ist das Beispiel einer Waffe.
**Rate:** die Schwelle 0,5 von `rate.py` zählt in dunklen, ruhigen Szenen echte Bilder als doppelt (FW-MK n 37770–37840: 8,6/s); dort zählt der Doppelbild-Test
streng (< 0,15) bzw. im Figurausschnitt (< 0,3). Ein Fenster unter 55/s im Figurausschnitt (FW-MK W2, 51,6/s) bleibt [O]. Für W1 (Gewehr → Pistole) zählt der **Messteil** n 37779–37812: 0 Doppelbilder im Figurausschnitt
(≈ 60/s); das weitere Fenster n 37770–37840 hat 54,8/s (6 Doppelbilder vor und nach dem Messteil) – deshalb [M].

### 10.2 The Division 2 – Messzeilen

| Vorgang | Quelle, Bilder | Messung |
|---|---|---|
| **Wechsel Langwaffe → Pistole im Stand: Gewehr senkrecht an der rechten Seite, dann auf den Rücken** [M] <a id="v-dv-fw1-weg-gewehr"></a> | FW-MK n 37783 → 37786 → 37788–37796 → 37797–37799 → ≈ 37812 (630,35–630,57 s); Messteil n 37779–37812 ohne Doppelbild im Figurausschnitt (≈ 60/s; Fenster n 37770–37840 54,8/s) | Kamera steht (Baum/Pfeiler im Hintergrund fest), Figur von hinten-links, Tutorial „Draw sidearm“. **Start n 37783 ±2** (erste Rumpf-/Armbewegung; Figurdifferenz 0,85 → 1,23), Waffenleiste erscheint n 37786 (Pistole gelb ab n ≈ 37788). **Gewehr hängt senkrecht an der rechten Körperseite, Mündung unten, n 37788–37796** (rechte Hand am Gewehr in Hüfthöhe, ≈ −90° ±5°, Projektion von hinten). **n 37797–37799: Gewehr an der Seite weg, dunkle senkrechte Waffe über dem Rucksack hinter der linken Schulter/neben dem Kopf, Mündung oben** – Langwaffe auf dem Rücken. **Pistole in der rechten Hand an der Hüfte ab n 37799** (schwarzer Gegenstand an der Hand mit leuchtendem Uhrring). Eine leere Hand ist nicht sichtbar: Gewehr weg und Pistole da liegen in ≤ 2 Bildern. **Start → Pistole in der Hand 16 Bilder (0,27 s) ±2**; Arm ruhig (Figurdifferenz < 0,4) ab n ≈ 37813 → **≈ 30 Bilder (0,50 s) bis Ruhe**. Die Pistole bleibt danach hängend an der rechten Hüfte (≈ −90°, wie Bestand V-TB „Gehen mit gezogenem Revolver“). HUD unten wechselt 18/720 → 15/∞ (n 37830 noch 18, n 37870 15). Vergleich Bestand [r-dv-ziehen](#r-dv-ziehen) (Kard, 24–28/s: „Gewehr über die rechte Schulter zum Rucksack“, ≈ 18–20 Bilder) und [v-dv-zieh-rev](#v-dv-zieh-rev) (19 Bilder): Dauer passt; **neu ist der Weg: im Stand ohne Anschlag senkt die Figur das Gewehr erst senkrecht an der rechten Seite**, der Sprung auf den Rücken ist ein Schnitt bzw. sehr kurzer Übergang (≤ 2 Bilder), kein sichtbarer Schulterbogen |
| Wechsel Pistole → Langwaffe im Gehen [O] <a id="v-dv-fw1-zieh-gewehr"></a> | FW-MK n 37990 → 38002 → 38004–38020 → 38030–38036 (633,80–634,57 s); Figur 51,6/s | Tutorial „grenade … Cancel with switching to any of your firearms“. Pistole hängt in der rechten Hand (n 37990); **Waffenleiste springt auf das Gewehr n 38002** (±2); n 38004 rechter Arm hebt sich zur rechten Schulter, n 38006–38020 linker Unterarm vor dem Bauch angewinkelt, rechte Seite vom Rucksack verdeckt; ab n 38024 dreht die Kamera nach rechts (Kamerafahrt, kein Wechsel); **Gewehr tief vor dem Körper, Mündung unten rechts, ab n ≈ 38030** → **≈ 28 Bilder (0,47 s) ab Leistenwechsel** [O]: der Weg vom Rücken ist hinter dem Rucksack verdeckt, Ende fällt in die Kameradrehung. Bestand Revolver → Langwaffe 22–24 Bilder ([v-dv-weg-rev](#v-dv-weg-rev)) – Größenordnung gleich |
| **Nachladen beim Wechsel in hohe/niedrige Deckung (Sturmgewehr)** [M] <a id="v-dv-fw1-nl-deckung"></a> | FW-MK n 12695 → 12735 → 12745 → 12757 → 12806/12810 → 12814 (211,80–213,78 s); 59,9/s | Letzter Schuss: Magazin **01 → 00 n 12695** (n 12694 „01“). Figur bleibt im Anschlag bis n 12734. **Start n 12735 ±3** = Anschlag verlassen, zugleich Deckung-zu-Deckung-Bewegung (Hinweis „Ctrl“). Gewehr **steil vor der rechten Schulter ≈ +70° (n 12745)** im geduckten Lauf, beim Einrasten ≈ +40 bis +45° (n 12751, 12757, Projektion von hinten-rechts, ±5°); in der Hocke hinter der Deckung n 12757–12811 vom Körper verdeckt. **HUD: Reserve 810 → 780 n 12806, Magazin 00 → 30 n 12810.** **Start → Magazin 75 Bilder (1,25 s) ±3**, letzter Schuss → Magazin 115. **Ende der Körperanimation:** n 12814 kommt die Figur zum Zielen hoch (Eingabe), also Körper **spätestens 4 Bilder nach der Füllung** wieder im Anschlag – das Nachladen-Ende selbst bleibt in der Hocke verdeckt. Vergleich Bestand FAMAS im Stand 90 Bilder ([r-dv-famas](#r-dv-famas)) – ein Beispiel, Waffe nicht eingeblendet |
| **Nachladen im Stand, fortgesetzt beim Wechsel in die Deckung** [M] <a id="v-dv-fw1-nl-stand-deckung"></a> | FW-MK n 13566 → 13587 → 13594–13640 → 13646–13658 → 13673 → 13694 (226,33–228,46 s); 59,9/s | Letzter Schuss **01 → 00 n 13566**; Figur zielt weiter bis n ≈ 13586. **Start n 13587 ±2** (Mündung kippt nach oben). **Gewehr fast senkrecht ≈ +85° rechts neben dem Kopf, n 13594–13640** (±5°, Blick von hinten; Figur steht). Ab n 13640 Deckung-zu-Deckung, Gewehr bleibt steil (n 13646 ≈ +80°), in der Deckung kippt es nach vorn auf ≈ +30° (n 13660) und ≈ waagrecht (n 13670). **HUD: Reserve 780 → 750 und Magazin 00 → 30 im selben Bild n 13673.** **Start → HUD 86 Bilder (1,43 s) ±2**, letzter Schuss → HUD 107. Ziffern werden erst **n 13693–13694 hell** (99,5-%-Helligkeit 42–45 → 58) – Zähler 20 Bilder nach der Füllung „bereit“. **Bewegung bricht das Nachladen nicht ab** (wie Pistole [v-dv-93r-wechsel](#v-dv-93r-wechsel)). Gleiche Waffe wie R1: 86 gegen 75 Bilder (Start in R1 unsicher wegen Deckungsbewegung) |
| **Nachladen im Laufen (Sturmgewehr, 2 Schuss im Magazin)** [M] <a id="v-dv-fw1-nl-lauf"></a> | FW-MK n 14701 → 14702 → 14760 → 14800 → 14809/14810 (245,26–247,08 s); 59,5/s | Magazin **02 → 00 n 14702** beim Verlassen des Anschlags (kein Schuss, n 14701 „02“) = Start (±1; Teilnachladen). Figur steht auf und läuft von der Kamera weg (n 14720–14800). **n 14760: Gewehr schräg ≈ +35° (±5°, Projektion von hinten), Mündung oben links über der linken Schulter**; n 14780–14812 Gewehr ≈ waagrecht links vor dem Körper (Laufen). **HUD: Reserve 750 → 720 n 14809, Magazin 00 → 30 n 14810.** **Start → Magazin 108 Bilder (1,80 s) ±1** – länger als R1/R2 (75/86) trotz Teilnachladen; Ursache (Laufen, Eingabe) nicht trennbar. Die steile Schulterform des Stands (+60 bis +85°) ist im Laufen flacher. Körperende verdeckt (Figur läuft weiter) |
| **Hervorkommen zum Zielen aus niedriger Deckung** [M Marker, O Form] <a id="v-dv-fw1-hervor"></a> | FW-MK n 12811 → 12813 → 12814 → 12817 (213,73–213,83 s); 59,9/s | Hocke hinter der Deckung bis **n 12813**; **n 12814 Figur aufgerichtet, Gewehr im Anschlag über der Deckung** – 1 Bild (Figurdifferenz 0,43 → 17,5); die Kamera wechselt im selben Bild auf die Zielschulter und zoomt n 12814–12819 nach. **Hervorkommen ≤ 1–3 Bilder (≤ 0,05 s)**: das Spiel zeigt keinen Körperübergang (Schnitt bzw. Mischung in der Kamera) – Form nur [O] |
| Kniender Helfer am verletzten Agenten (Skript im Prolog) [O] <a id="v-dv-fw1-helfer"></a> | FW-MK n 15064–15072 → 15104–15256 → 15264–15272 → 15280 (251,3–254,8 s); 59,5/s | Missionshinweis „Revive“. Grüner Bogen um den Liegenden am Boden **ab n 15064–15072** (±4), wächst bis n ≈ 15256; die Figur **hockt/kniet tief neben ihm** (n 15104–15256, Kamera hinten-oben, Hände verdeckt, Langwaffen am Rucksack), **aufrecht n 15264–15272**, Abblende in Zwischensequenz ab n 15280. Bogen bis Aufstehen **≈ 192–208 Bilder (≈ 3,3 s)**. Lesart Wiederbeleben **[O]**: der Bogen kann auch der Ausblutring sein, Fortschritt nicht eindeutig, skriptgesteuert. Bestand ohne knienden Helfer 391 Bilder ([v-dv-kc-wiederbeleben](#v-dv-kc-wiederbeleben)) – nicht vergleichbar |
| Haltung Pistole nach dem Ziehen im Stand [O] <a id="v-dv-fw1-pistole-haengend"></a> | FW-MK n 37800–37870 | Pistole senkrecht hängend in der rechten Hand an der Hüfte, ≈ −90°, Langwaffe senkrecht hinter der linken Schulter, Mündung oben (n 37799–37812). Bestätigt Bestand „Gehen mit gezogenem Revolver“ (V-TB n 1200) und „Pistole im Menü“ |
| **Nachladen Langwaffe (Magazin 42) im Stand, im Anschlag – mit Ende der Körperanimation** [M] <a id="v-dv-fw2-nachladen-stand"></a> | FW-NR n 20457 → 20470 → 20551 → 20562 (340,95–342,70 s), 58,1/s | Letzter Schuss: Magazin 01 → 00 bei **n 20457** (n 20456 noch 01). Waffe bleibt im Anschlag bis n 20468, **Start (Waffe senkt sich) n 20470 ±2**. Waffe **steil vor der rechten Schulter, Mündung oben, ≈ +70 bis +80°** (n 20500, 20540; Projektion: Blick von hinten-rechts dicht an der Schulter, ±5°), Kopf neigt sich zur Waffe. HUD: Reserve 247 → 206 bei n 20547, **Magazin 00 → 41 bei n 20551**. **Waffe zurück auf Zielhöhe n 20558–20562 (Plateau ab n 20562 ±3)**, Zielring des Fadenkreuzes voll n 20572; n 20580 dreht die Figur ab. → **Start → HUD 81 Bilder (1,35 s); Start → wieder im Anschlag ≈ 92 Bilder (1,53 s); HUD → Anschlag +11 (±3)**; letzter Schuss → HUD 94. Kriterien: Start = erstes Bild, in dem die Mündung die Ziellinie verlässt; Ende = erstes Bild, ab dem die Mündung auf Zielhöhe ruht. Bestand: Ende der Körperanimation in Division bis 0.47 nie sichtbar ([V07](animationen.md#an-dv-nachladen-magazin)), Titanfall/Gears HUD 0,2–0,3 s vor „ruhig“ – hier 0,18 s. Waffe rot/schwarz, Klasse aus dem Bild nicht sicher (42 Schuss) |
| **Wechsel Langwaffe → Langwaffe in niedriger Deckung** [M Marker HUD, O Form] <a id="v-dv-fw2-wechsel"></a> | FW-NR n 1180 → 1204 → 1208 → 1240 → 1248 (19,67–20,80 s), 60/s | Vorher Gold-Tarn-Gewehr (Platz 2, 29/499) im Anschlag (n 1180), dann diagonal tief in den Händen in der Hocke (n 1192–1206). **Waffenleiste oben links erscheint n 1204** (Platz 1 „41/780“ hervorgehoben = Eingabe). **Bewegung ab n 1208 ±2**: n 1210 Gold-Gewehr senkrecht an der linken Körperseite, n 1214 Goldteil oben an Rücken/Schulter (Weg nach hinten über die Schulter, Lesart [O]); **n 1218–1238 Hände an der Brust, keine Waffe erkennbar** (Figur ≈ 15 % H, dunkel, Kamera von oben hinten). **HUD Magazin 29 → 41 bei n 1240**, Reserve 499 → 780 n 1242/1243; **rote Waffe erstes Bild n 1241** senkrecht vorn links (Mündung unten), n 1244 diagonal, **tief diagonal in Bereitschaft n 1248 ±2**. → Leiste → neue Waffe in der Hand 37 Bilder (0,62 s); Bewegung → Bereitschaft ≈ 40 Bilder (0,67 s). Bestand nur Revolver ↔ Langwaffe 19–24 Bilder ([v-dv-zieh-rev](#v-dv-zieh-rev)) – der Langwaffenwechsel dauert hier rund das Doppelte. Kein Kamerawechsel: Leiste und HUD bestätigen den Wechsel |
| **Geschütz setzen aus niedriger Deckung** [M] <a id="v-dv-fw2-geschuetz"></a> | FW-NR n 17354 → 17358 → 17362 → 17364–17376 → 17388 → 17390 (289,23–289,83 s), 60/s | Hocke hinter Betonbarriere (n 17354). **Aufrichten ab n 17358 ±2**; Geschützfeld am HUD rot ab **n 17362 ±1**. Rumpf halb aufrecht über der Barriere, **rechte Hand hält einen schwarzen Zylinder, Arm nach vorn-rechts und abwärts gestreckt n 17364–17376** (größte Streckung n 17368–17372), Hand zurück an die Brust n 17378–17382. **Gerät mit oranger Lampe auf der Barriere n 17388**, Figur wieder in der Hocke **n 17390**, „Pick Up“ n 17394. → Aufrichten → Hocke **32 Bilder (0,53 s) ±3**; HUD → Gerät steht 26 Bilder. Form [O]: **Setzen** auf die Deckung, kein Wurf im Bogen (Hand bewegt sich abwärts zum Ablageort). Die lange Gold-Waffe hängt dabei links am Körper; ob gehalten oder am Rucksack, ist nicht entscheidbar. Keine KH (Beine verdeckt) |
| Geschütz setzen aus der Hocke am Geländer (zweites Beispiel) [O] <a id="v-dv-fw2-geschuetz2"></a> | FW-NR n 11604 → 11610 → 11616–11625 → 11634 (193,40–193,90 s), 54/s | Geschützfeld rot n 11604–11610; Figur richtet sich aus der Hocke auf (≈ n 11610), **rechter Arm mit dunklem Gerät nach vorn gestreckt n 11616–11625**, zurück n 11628–11634, Kamera dreht n 11637. Gleiche Form wie [v-dv-fw2-geschuetz](#v-dv-fw2-geschuetz); Fenster 54/s (Doppel n 11601, 11607–11609), daher nur [O]; Aufrichten → Arm zurück ≈ 20–25 Bilder |
| **Drohne starten** [M Marker, O Form] <a id="v-dv-fw2-drohne"></a> | FW-NR n 1388 → 1404 → 1408 → 1420 (23,13–23,67 s), 60/s | Figur im Anschlag über dem Geländer bis n 1404 (Magazin 17), Kamera fährt n 1408 aus dem Anschlag, Figur hockt in niedriger Deckung, **rote Waffe beidhändig diagonal vor dem Körper – keine Wurf- oder Handgeste**. **Drohne erstes Bild n 1420** über der Figur (fliegend, Rotoren). → Anschlag verlassen → Drohne sichtbar 12–16 Bilder; die Drohne startet ohne Körperanimation (Lesart [O]: aus dem Rucksack, Start selbst verdeckt) |
| **Nachladen Langwaffe in niedriger Deckung (zwei Beispiele)** [M HUD, M Lage] <a id="v-dv-fw2-nachladen-deckung"></a> | FW-NR (1) n 2400 → 2494 (40,0–41,6 s), 59,5/s; (2) n 19758 → 19856 (329,3–330,9 s), 60/s | (1) Magazin 01 → 00 n 2400, 00 → 41 **n 2494 → 94 Bilder**; (2) 00 bei n 19758 ±2, 00 → 41 **n 19856 → ≈ 98 Bilder** – gleich dem Stand (94). **Haltung: rote Waffe tief vor der Brust, fast waagrecht, Mündung zur Deckung (≈ 0 bis −10°**, n 19822/19838, Blick von hinten-rechts bzw. seitlich, ±5°); Kopf gesenkt hinter der Deckung. Die **diagonale Gold-Waffe im Bild ist die verstaute am Rucksack** (n 2444–2508), nicht die nachgeladene. Start der Körperbewegung nicht abgrenzbar (Figur geht beim Leerschießen in Deckung). Wie Pistole in niedriger Deckung ([v-dv-93r-deckung](#v-dv-93r-deckung), ≈ +4°) und anders als V-SW (≈ −30°): in niedriger Deckung kippt auch die Langwaffe **nicht** steil |
| **Leiter hinauf** [M Dauer, O Form] <a id="v-dv-fw2-leiter"></a> | FW-NR n 11246 → 11252 → 11384–11390 → 11402 (187,43–190,03 s), 59,6/s | Rechter Arm hoch n 11246 ±2, Hand an der Leiter ≈ n 11252, Knie hoch n 11256; Klettern mit Händen an Holmen/Sprossen, **keine Waffe in der Hand**, Langwaffen am Rucksack; oben **beide Hände an den Haltebügeln n 11384–11390**, Körper über die Kante n 11393–11399, **aufrecht auf dem Dach n 11402 ±3**, Gehen ab n 11405. → **156 Bilder (2,60 s)** ±4. Leiterhöhe ohne Maßstab (keine KH). Bestand: Leiter nur 30/s ([› 5](#5-offen-und-nicht-messbar)); Seil 240 Bilder ([v-dv-seil](#v-dv-seil)) |
| **Nachladen Langwaffe A in niedriger Deckung, teilweise (26 → 71)** [M] <a id="v-dv-fw3-nachladen-deckung"></a> | FW-HO n 9469 → 9538 → 9541 (157,8–159,0 s), 59,5/s, 1 Doppelbild im Fenster | **Start (Reserve hell) n 9469 → Reserve 744 → 699 n 9538 (69 Bilder) → Magazin 26 → 71 n 9541: 72 Bilder (1,20 s)** ±1. Figur hockt seitlich hinter einem Pflanzkübel (Blick von links), schießt bis n ≈ 9470, duckt ab n ≈ 9488 ab. **Waffe bleibt während des Nachladens fast waagrecht vor der Brust, ≈ −15° (n 9500) bis +5° (n 9524)** [M Lage, ±5°, Projektion Seitenansicht] – nicht steil wie im Stand (+60 bis +85°, [3.4](#34-waffenhaltung-je-körperpose)). Bestand Deckung [O] V-SW ≈ −30°, Pistole [93R](#v-dv-93r-deckung) +4°. Zum Vergleich 93R teilweise Start → Füllung 74/76 (Start dort = Ziffern gedimmt) |
| **Nachladen Langwaffe A in niedriger Deckung, teilweise (43 → 71)** [M] <a id="v-dv-fw3-nachladen-deckung2"></a> | FW-HO n 7805 → 7810 → 7879 (130,1–131,3 s), 57,3/s (5 Doppelbilder im Fenster) | letzter Schuss 44 → 43 n 7805, **Start (Reserve hell) n 7810, Füllung 43 → 71 n 7879: 69 Bilder (1,15 s)** ±1, letzter Schuss → Füllung 74 (Reserve 850 → 822). Figur geht hinter einer Kiste in die Hocke; Kamera schwenkt, Körperform nicht lesbar. Zwei Fälle derselben Waffe: **69 / 72 Bilder** |
| **Nachladen Magazin-Schrot (B) hinter dem Ballistikschild, leer** [M] <a id="v-dv-fw3-schild-nachladen"></a> | FW-HO n 15847 → 15856 → 15946 → 15948 (264,1–265,8 s), 60,0/s, 0 Doppelbilder | letzter Schuss 01 → 00 n 15847, **Start (Reserve hell) n 15856 (+9), Reserve 172 → 152 n 15946, Magazin 00 → 20 n 15948: Start → Füllung 92 Bilder (1,53 s)**, letzter Schuss → Füllung 101 ±1. Schild links vor der Figur, Kamera dicht über der linken Schulter, Hände verdeckt [O Form]. **Gleich wie Bestand [ACS-12](#r-dv-acs) 93 Bilder ohne Schild** – der Schild ändert die Dauer nicht (ein Beispiel) |
| **Wechsel Langwaffe A → B im Gehen nach dem Verlassen der Deckung** [M HUD, O Körper] <a id="v-dv-fw3-wechsel-ab"></a> | FW-HO n 15427/15428 → 15467 (257,1–257,8 s), 59,5/s, 1 Doppelbild | **Waffenleiste erscheint n 15428 (n 15427 schwach) → Magazinfeld 71 → 20 n 15467: 39–40 Bilder (0,66 s)** ±1. Körper von hinten-rechts: n 15436–15446 hängt eine Langwaffe **senkrecht rechts neben dem Rucksack, Mündung unten**, wandert bis n 15446 nach oben an die rechte Rucksackseite; n 15466–15470 eine Langwaffe **steil (≈ +60°) an der rechten Hüfte/Rucksackseite**; ab n 15484 Waffe in der rechten Hand vorn, n 15500–15516 senkrecht rechts, Mündung oben. **Wann die Hand leer ist und wann B im Anschlag liegt, ist nicht lesbar** (Hände vor dem Körper, Kamera dreht n 15448–15464 mit); Rückenwaffen und Rucksack-Anhänger (Skeletthand) verdecken |
| **Wechsel Langwaffe B → A im Stand** [M HUD, O Körper] <a id="v-dv-fw3-wechsel-ba"></a> | FW-HO n 18261 → 18298 (304,4–305,0 s), 59,6/s, 1 Doppelbild | **Waffenleiste erscheint n 18261 (A schon gelb) → Magazinfeld 08 → 71 n 18298: 37 Bilder (0,62 s)** ±1. Beide Wechsel A↔B also **37–40 Bilder ab Leiste**. Körper genau von hinten: n 18276 eine Langwaffe mit Trommel und silbernem Bügel **steil ≈ +75° an der rechten Rucksackseite, Mündung über dem Kopf** (Projektion von hinten), ab n 18288 liegt sie senkrecht in der Rucksackmitte; eine zweite, lange schwarze Langwaffe steht senkrecht dahinter über den Kopf. Hand/Anschlag verdeckt. Lesart „alte Waffe über die rechte Schulter zum Rücken“ wie Bestand [Kard](#r-dv-ziehen) möglich, **nicht belegt** |
| Durch ein Schaufenster steigen (Vault) mit Schrotflinte B [O] <a id="v-dv-fw3-vault"></a> | FW-HO n 15540 → 15568 (259,0–259,5 s), 59,0/s | rechte Hand an der Fensterbank n ≈ 15542 ±2, Rumpf weit vor, Hand stützt n 15548–15552, Fuß auf der Bank n 15558, drüben/Landung n ≈ 15566–15568 → **≈ 24–28 Bilder** (Kamera dreht mit, Landung unscharf). **Die stützende rechte Hand ist leer; eine Langwaffe liegt diagonal über dem Rucksack, Mündung oben rechts über der Schulter** – anders als Bestand MV-SH (Gewehr senkrecht in der rechten Hand) |
| Hervorkommen aus niedriger Deckung zum Zielen [O] <a id="v-dv-fw3-hervorkommen"></a> | FW-HO n 9541 → 9549 → 9558 (159,0–159,3 s), 59,5/s | Bewegung beginnt im Füllbild n 9541, Kamera fährt in den Schulteranschlag, **ruhig n ≈ 9549 (≈ 8 Bilder)**, Zielbogen erscheint n 9558 (+17). Die Kamera fährt so schnell, dass der Körper nur in 1–2 Bildern sichtbar aufsteht – Körperdauer nicht trennbar |
| Ballistikschild ziehen (Fähigkeit) [O] <a id="v-dv-fw3-schild"></a> | FW-HO n 15600 → 15628 (260,0–260,5 s), 59,0/s | Figur geduckt im Innenraum (n 15600–15612), richtet sich n ≈ 15616 auf, Kamera rückt dicht über die linke Schulter (n 15620), **Schild links vor dem Körper ab n ≈ 15624–15628**; danach einhändig mit B über den Schildrand. Auslöseform verdeckt (Kamera im Körper) – nur Größenordnung ≈ 25 Bilder ab Aufrichten |

### 10.3 Muster (Beobachtung)

1. **Die steile Schulterform gilt im Stand, nicht in ruhiger niedriger Deckung:** im Stand +70 bis +85° ([FW-MK](#v-dv-fw1-nl-stand-deckung), [FW-NR](#v-dv-fw2-nachladen-stand)),
   im Laufen flacher ≈ +35° ([FW-MK](#v-dv-fw1-nl-lauf)), in der Hocke hinter niedriger Deckung **fast waagrecht vor der Brust** (−15 bis +5°, [FW-NR](#v-dv-fw2-nachladen-deckung),
   [FW-HO](#v-dv-fw3-nachladen-deckung)) – wie die [Pistole in Deckung](#v-dv-93r-deckung). Beim Lauf in die Deckung bleibt sie zunächst steil ([FW-MK](#v-dv-fw1-nl-deckung)).
2. **Bewegung bricht das Nachladen nicht ab** (Deckungswechsel, Laufen), wie bei der Pistole. Ab Start: FW-MK 75 (Deckungswechsel) / 86 (Stand → Deckung) / **108 (Laufen)**, FW-HO 69 / 72
   (Deckung), FW-NR 81 (Stand); ab letztem Schuss FW-NR 94 im Stand gegen 94–98 in Deckung. Deckung ändert die Dauer in diesen Beispielen nicht deutlich, das Laufen verlängert sie im einen Fall (+44 % gegen den Deckungswechsel derselben Waffe).
3. **Ende der Nachladebewegung erstmals sichtbar:** [FW-NR](#v-dv-fw2-nachladen-stand) Zähler voll **11 Bilder vor** „Waffe wieder auf Zielhöhe“ (≈ 92 Bilder ab Start). In Deckung
   fällt das Ende mit dem Hervorkommen zusammen; das Hervorkommen selbst zeigt **keinen Körperübergang** (1–3 Bilder, Kamera schneidet, [FW-MK](#v-dv-fw1-hervor)).
4. **Wechsel Langwaffe ↔ Langwaffe ≈ 37–40 Bilder** ab Waffenleiste in drei Fällen ([FW-NR](#v-dv-fw2-wechsel), [FW-HO A→B](#v-dv-fw3-wechsel-ab), [B→A](#v-dv-fw3-wechsel-ba)) –
   rund doppelt so lang wie Langwaffe ↔ Revolver/Pistole (16–24). Die alte Waffe geht seitlich am Körper nach hinten; wann die Hand leer ist, zeigt nur FW-NR (≈ 20 Bilder ohne Waffe, [O]).
5. **Pistole ziehen im Stand:** das Gewehr hängt erst **senkrecht an der rechten Seite, Mündung unten**, und steht dann in ≤ 2 Bildern senkrecht auf dem Rücken
   ([FW-MK](#v-dv-fw1-weg-gewehr)) – kein sichtbarer Schulterbogen; die Dauer (16 Bilder bis Pistole) passt zu [Revolver ziehen](#v-dv-zieh-rev).
6. **Fähigkeiten ohne Wurf:** Geschütz wird mit der rechten Hand **abwärts auf die Deckung gesetzt** (32 Bilder Aufrichten → Hocke, [FW-NR](#v-dv-fw2-geschuetz)); die Drohne startet
   **ohne Körpergeste**, die Waffe bleibt in beiden Händen ([FW-NR](#v-dv-fw2-drohne)). **Leiter und Vault mit leerer Hand**, die Waffen am Rucksack ([Leiter 156 Bilder](#v-dv-fw2-leiter),
   [Vault ≈ 24–28](#v-dv-fw3-vault), ein Beispiel [O]) – wie Seil, Rolle und Mauersprung; ein älteres Vault-Beispiel (MV-SH, [O]) zeigt dagegen das Gewehr in der Hand.

### 10.4 Prüfung und Zählung

- **Messagenten:** drei (Opus, high): `fw1/` (FW-MK), `fw2/` (FW-NR), `fw3/` (FW-HO) im Arbeitsordner `~/Library/Caches/CubeEscape/reference/aussenansicht/fieldwork/`.
- **Nachmessung des Koordinators: 7 Stellen, 7 bestätigt** (FW-MK Gewehr senkrecht rechts n 37790–37794 und auf dem Rücken n 37799, Zähler 00 → 30 n 12809/12810 und n 13672/13673, senkrecht n 13600;
  FW-HO Zähler 01 → 00 n 15846/15847 und 00 → 20 n 15947/15948, Waffe in der Hand flach in Deckung n 9505–9520 (die schräge Waffe ist die verstaute);
  FW-NR steil n 20500–20540 und zurück auf Zielhöhe n 20562, Leiter Hand n 11252 und oben n 11402).
- **Übernommen:** 23 Mess- und Sichtzeilen; im JSON 23 Einträge (Feld `agent` „fw1/fw2/fw3 (0.48 Fieldwork)“), `examples` gesamt 273; `clips.json` + 3.
- **Nicht in den Clips** (FW-MK 0–900 s, FW-NR 0–420 s, FW-HO 26–480 s gesichtet, Bögen 1 Bild je 1–2 s – kurze Ereignisse können fehlen): Granatenwurf, Abseilen, Kriechen,
  Blindfeuer, Schulterwechsel bei 60/s, Rolle, Nachladen in hoher Deckung, im Sprint oder in der Rolle, halbautomatisches Präzisionsgewehr; Sprint gegen Laufen nicht trennbar.
- **Weitere Kandidaten, nicht ausgewertet:** FW-HO Magazinsprünge n ≈ 6480–6600, 8520–8640, 18960–19080; FW-NR erster Geschützeinsatz n ≈ 1100–1200; die übrigen 105 min von FW-MK und
  die Clips `npHOc_HehsI` (Emotes), `jH5yrWsAYZg` (PvP), `Ve_d57J6ZbY`, `EoBZ9IcAO2A` (ohne HUD).
