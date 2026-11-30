# Destiny 2 · Bewegungsatlas für Ego- und Außenansicht

REF 0.49 „Twinframe“ führt **108 Bewegungen, Teilphasen und Varianten** in einem [KI-Katalog](../data/bewegungsatlas.json) zusammen. Für den visuellen Einstieg gibt es ein [Quellenverzeichnis mit Sprungmarken](bewegungsatlas-quellen.md). Jeder Eintrag ordnet beiden Perspektiven ihre Belege zu. Verwandte Aufnahmen können nur die Bewegungsfamilie zeigen. Die 95 Referenzprofile geben je nach Beleg die sichtbare Form, Messung, Spielregel oder offene Bildfrage an. Die Anzahl von Bungies internen Animationsdateien ist unbekannt.

**Lesart.** M = Messung, O = qualitative Sichtung, B = Entwickler, S = Sekundärquelle, C = Community. „Bestand“ verweist auf frühere Projektmessungen. Leere Beleglisten und fehlende Zeiten kennzeichnen offene Fragen. Ein Verweis auf eine Quelle zur Steuerung belegt die Existenz einer Fähigkeit. Der Gelenkverlauf benötigt einen eigenen Bildbeleg.

## Form und Timing

| Aktion | Beleg | Reichweite des Belegs |
|---|---|---|
| Ducken | Im Warlock-Beispiel der Trials-Todeskamera bleibt der linke Fuß am Boden. Hinunter und hinauf je 12–13 Bilder bei 60/s. [D01](animationen.md#an-d2-ducken) | Fußkontakt und Höhe stammen aus der Außenaufnahme. |
| Rutschen | Außen liegt ein Bein vorn, das andere unter dem Körper. Anfang bis aufrecht rund 33 Bilder bei 59,94/s, konservativ ±4 Bilder. [Messzeile](destiny2.md#z-twin-rutschen) | Der Ego-Clip zeigt einen anderen Spieler und eine andere Situation. |
| Sprint | In zwei Ego-Beispielen liegen vertikale Waffenhochpunkte rund 0,317 s auseinander. Die seitliche Periode ist über zwei Zyklen belegt. Getrennte Außenaufnahmen lassen die Zuordnung zum linken Fuß offen. [Ego](destiny2.md#methode-21) · [Außen](animationen.md#an-d2-lauf) | Eine phasengleiche Aufnahme von Waffe und Fuß fehlt. |
| Landung | Ein Titan läuft nach dem Aufsatz in 4–7 Bildern weiter. Beim Jäger mit Schwert ist eine stärkere Kniebeuge sichtbar. [D04](animationen.md#an-d2-landung) · [D05](animationen.md#an-d2-jaeger-schwertsprung) | Schwertsprung und Landung im Lauf haben unterschiedliche Voraussetzungen. |

**Bewertung.** Für Animatoren macht ein ruhender Fuß das Ducken am neuen Rig überprüfbar. Die Glitch-Kamera liefert bei Lauf und Rutsche eine gut erkennbare Silhouette, doch Robe und Kamerawinkel verdecken Handkontakte. In drei unabhängigen Diskussionen beschreiben Spieler den Warlock-Glide als schwer zu erlernen. Geübte Spieler bewerten dieselbe Flugkontrolle positiv. Die Berichte beschreiben Wahrnehmung und Lernaufwand. [Spielerstimmen und Entwicklerquellen](bewegungsatlas-quellen.md)

**Offen.** Viele explizit aufgeführte Diagonalen und Standdrehungen sind offene Vergleichsfälle. Für harte Basislandung, Handkontakt an Kanten und mehrere Fähigkeiten fehlen isolierte Bildfolgen. Neun Jump-, Lift- und Glide-Optionen beschreiben Auswahlmöglichkeiten. Ob dafür neun eigene Clips verwendet werden, ist offen.

## Boden

| Bewegung und ID | Ego · zugehörige Profile | Außenansicht oder Klassenmechanik · zugehörige Profile | Weitere Grundlage |
|---|---|---|---|
| Ruhestand, Hände frei<br>`d2-ground-idle-relaxed` | Kein zugeordnetes Profil | Ruhestand, Hände frei · offen | – |
| Kampfbereitschaft während der Bewegung<br>`d2-ground-combat-ready-observed` | [Laufen ohne Sprint](https://www.youtube.com/watch?v=MpYNiAGiyOI) (O bestand · 132.4–134.95 s) | [Kampfbereitschaft während der Bewegung](https://www.youtube.com/watch?v=mK3KsrZW_nQ) (O · 22.022–23.023 s) | – |
| Ruhestand in Kampfbereitschaft<br>`d2-ground-idle-ready` | [Ruhe/Hüftbereitschaft](https://clips.twitch.tv/InexpensiveTenaciousHawkStrawBeary-mddhkbeLsh2ABDA0) (O bestand · 4.400–4.450 s) | Ruhestand in Kampfbereitschaft · offen | – |
| Gehen vorwärts<br>`d2-ground-walk-f` | [Laufen ohne Sprint](https://www.youtube.com/watch?v=MpYNiAGiyOI) (O bestand · 132.4–134.95 s) | Gehen vorwärts · offen | – |
| Gehen rückwärts<br>`d2-ground-walk-b` | Seitwärtslaufen links/rechts · offen | Gehen rückwärts · offen | – |
| Gehen seitwärts links<br>`d2-ground-walk-l` | Seitwärtslaufen links/rechts · offen | Gehen seitwärts links · offen | – |
| Gehen seitwärts rechts<br>`d2-ground-walk-r` | Seitwärtslaufen links/rechts · offen | Gehen seitwärts rechts · offen | – |
| Gehen diagonal vorwärts links<br>`d2-ground-walk-fl` | Seitwärtslaufen links/rechts · offen | Gehen diagonal vorwärts links · offen | – |
| Gehen diagonal vorwärts rechts<br>`d2-ground-walk-fr` | Seitwärtslaufen links/rechts · offen | Gehen diagonal vorwärts rechts · offen | – |
| Gehen diagonal rückwärts links<br>`d2-ground-walk-bl` | Seitwärtslaufen links/rechts · offen | Gehen diagonal rückwärts links · offen | – |
| Gehen diagonal rückwärts rechts<br>`d2-ground-walk-br` | Seitwärtslaufen links/rechts · offen | Gehen diagonal rückwärts rechts · offen | – |
| Laufen vorwärts<br>`d2-ground-run-f` | [Laufen ohne Sprint](https://www.youtube.com/watch?v=MpYNiAGiyOI) (O bestand · 132.4–134.95 s) | [Laufen vorwärts](https://www.youtube.com/watch?v=mK3KsrZW_nQ) (O · 16.6166–17.017 s) | [D19](animationen.md#an-d2-lauf) |
| Laufen rückwärts<br>`d2-ground-run-b` | Seitwärtslaufen links/rechts · offen | Laufen rückwärts · offen | – |
| Laufen seitwärts links<br>`d2-ground-run-l` | Seitwärtslaufen links/rechts · offen | Laufen seitwärts links · offen | – |
| Laufen seitwärts rechts<br>`d2-ground-run-r` | Seitwärtslaufen links/rechts · offen | Laufen seitwärts rechts · offen | – |
| Laufen diagonal vorwärts links<br>`d2-ground-run-fl` | Seitwärtslaufen links/rechts · offen | Laufen diagonal vorwärts links · offen | – |
| Laufen diagonal vorwärts rechts<br>`d2-ground-run-fr` | Seitwärtslaufen links/rechts · offen | Laufen diagonal vorwärts rechts · offen | – |
| Laufen diagonal rückwärts links<br>`d2-ground-run-bl` | Seitwärtslaufen links/rechts · offen | Laufen diagonal rückwärts links · offen | – |
| Laufen diagonal rückwärts rechts<br>`d2-ground-run-br` | Seitwärtslaufen links/rechts · offen | Laufen diagonal rückwärts rechts · offen | – |
| Sprint vorwärts<br>`d2-ground-sprint-f` | [Sprintschleife hohe Trageform](https://www.youtube.com/watch?v=IncvPoV9-lI) (M bestand O frisch · 11.167–12.750; 13.367–14.633 s)<br>[Sprintschleife tiefe Trageform](https://twitch.tv/datto/clip/BlueThoughtfulPeachTinyFace) (M bestand · 8.808–10.075 s) | Sprint vorwärts · offen | – |
| Sprint mit Linksbogen<br>`d2-ground-sprint-curve-l` | [Sprintschleife hohe Trageform](https://www.youtube.com/watch?v=IncvPoV9-lI) (M bestand O frisch · 11.167–12.750; 13.367–14.633 s)<br>[Sprintschleife tiefe Trageform](https://twitch.tv/datto/clip/BlueThoughtfulPeachTinyFace) (M bestand · 8.808–10.075 s) | Sprint mit Linksbogen · offen | – |
| Sprint mit Rechtsbogen<br>`d2-ground-sprint-curve-r` | [Sprintschleife hohe Trageform](https://www.youtube.com/watch?v=IncvPoV9-lI) (M bestand O frisch · 11.167–12.750; 13.367–14.633 s)<br>[Sprintschleife tiefe Trageform](https://twitch.tv/datto/clip/BlueThoughtfulPeachTinyFace) (M bestand · 8.808–10.075 s) | Sprint mit Rechtsbogen · offen | – |
| Lauf mit Richtungsbogen<br>`d2-ground-run-curve-observed` | Seitwärtslaufen links/rechts · offen | [Lauf mit Richtungsbogen](https://www.youtube.com/watch?v=mK3KsrZW_nQ) (O · 16.016–17.017 s) | – |
| Seitliches Umsetzen bei geführter Waffe<br>`d2-ground-combat-lateral` | Seitwärtslaufen links/rechts · offen | [Seitliches Umsetzen bei geführter Waffe](https://www.youtube.com/watch?v=mK3KsrZW_nQ) (O · 27.027–30.03 s) | – |
| Anlaufen vorwärts<br>`d2-ground-start-f` | Kein zugeordnetes Profil | Anlaufen vorwärts · offen | – |
| Anlaufen rückwärts<br>`d2-ground-start-b` | Kein zugeordnetes Profil | Anlaufen rückwärts · offen | – |
| Anlaufen seitwärts links<br>`d2-ground-start-l` | Kein zugeordnetes Profil | Anlaufen seitwärts links · offen | – |
| Anlaufen seitwärts rechts<br>`d2-ground-start-r` | Kein zugeordnetes Profil | Anlaufen seitwärts rechts · offen | – |
| Abstoppen vorwärts<br>`d2-ground-stop-f` | Kein zugeordnetes Profil | Abstoppen vorwärts · offen | – |
| Abstoppen rückwärts<br>`d2-ground-stop-b` | Kein zugeordnetes Profil | Abstoppen rückwärts · offen | – |
| Abstoppen seitwärts links<br>`d2-ground-stop-l` | Kein zugeordnetes Profil | Abstoppen seitwärts links · offen | – |
| Abstoppen seitwärts rechts<br>`d2-ground-stop-r` | Kein zugeordnetes Profil | Abstoppen seitwärts rechts · offen | – |
| Ducken ein<br>`d2-ground-crouch-enter` | Kein zugeordnetes Profil | [Ducken ein](https://www.youtube.com/watch?v=zyTUpz3Yrfk) (M/C (Bestand) · 13.616666666666667–13.816666666666666 s) | [D01](animationen.md#an-d2-ducken) |
| Geduckter Ruhestand<br>`d2-ground-crouch-idle` | Kein zugeordnetes Profil | [Geduckter Ruhestand](https://www.youtube.com/watch?v=zyTUpz3Yrfk) (M/C (Bestand) · 13.816666666666666–13.85 s) | [D01](animationen.md#an-d2-ducken) |
| Ducken aus<br>`d2-ground-crouch-exit` | Kein zugeordnetes Profil | [Ducken aus](https://www.youtube.com/watch?v=zyTUpz3Yrfk) (M/C (Bestand) · 13.85–14.05 s) | [D01](animationen.md#an-d2-ducken) |
| Geducktes Gehen vorwärts<br>`d2-ground-crouch-f` | Kein zugeordnetes Profil | [Geducktes Gehen vorwärts](https://www.youtube.com/watch?v=u6fV-y_PWHo) (O/C (Bestand) · 25.666666666666668–29.966666666666665 s) | [D02](animationen.md#an-d2-geduckt) |
| Geducktes Gehen rückwärts<br>`d2-ground-crouch-b` | Seitwärtslaufen links/rechts · offen | Geducktes Gehen rückwärts · offen | – |
| Geducktes Gehen seitwärts links<br>`d2-ground-crouch-l` | Seitwärtslaufen links/rechts · offen | Geducktes Gehen seitwärts links · offen | – |
| Geducktes Gehen seitwärts rechts<br>`d2-ground-crouch-r` | Seitwärtslaufen links/rechts · offen | Geducktes Gehen seitwärts rechts · offen | – |
| Rutschen: Absenken<br>`d2-ground-slide-entry` | [Rutschen aus Sprint](https://clips.twitch.tv/InexpensiveTenaciousHawkStrawBeary-mddhkbeLsh2ABDA0) (O frisch M bestand · 5.267–5.333 s) | [Rutschen: Absenken](https://www.youtube.com/watch?v=StvGHilGzq8) (M/O · 38.204833–38.304933 s) | [D03](animationen.md#an-d2-rutschen) |
| Rutschen: tiefe Fahrtpose<br>`d2-ground-slide-travel` | [Rutschen aus Sprint](https://clips.twitch.tv/InexpensiveTenaciousHawkStrawBeary-mddhkbeLsh2ABDA0) (O frisch M bestand · 5.267–5.333 s) | [Rutschen: tiefe Fahrtpose](https://www.youtube.com/watch?v=StvGHilGzq8) (O · 38.304933–38.722017 s) | [D03](animationen.md#an-d2-rutschen) |
| Rutschen: Aufrichten und Anschluss<br>`d2-ground-slide-exit` | [Rutschen aus Sprint](https://clips.twitch.tv/InexpensiveTenaciousHawkStrawBeary-mddhkbeLsh2ABDA0) (O frisch M bestand · 5.267–5.333 s) | [Rutschen: Aufrichten und Anschluss](https://www.youtube.com/watch?v=StvGHilGzq8) (M/O · 38.705333–38.905533 s) | [D03](animationen.md#an-d2-rutschen) |
| Drehen am Ort links<br>`d2-ground-turn-left` | Kein zugeordnetes Profil | Drehen am Ort links · offen | – |
| Drehen am Ort rechts<br>`d2-ground-turn-right` | Kein zugeordnetes Profil | Drehen am Ort rechts · offen | – |
| Umkehren links<br>`d2-ground-turn-u-left` | Kein zugeordnetes Profil | Umkehren links · offen | – |
| Umkehren rechts<br>`d2-ground-turn-u-right` | Kein zugeordnetes Profil | Umkehren rechts · offen | – |
| Kante hochziehen niedrig<br>`d2-ground-mantle-low` | Kein zugeordnetes Profil | Kante hochziehen niedrig · offen | – |
| Kante hochziehen höher<br>`d2-ground-mantle-high` | Kein zugeordnetes Profil | Kante hochziehen höher · offen | – |
## Luft und Klasse

| Bewegung und ID | Ego · zugehörige Profile | Außenansicht oder Klassenmechanik · zugehörige Profile | Weitere Grundlage |
|---|---|---|---|
| Bodenabsprung<br>`d2_air_takeoff` | [Sprung / Fall in Ego](https://clips.twitch.tv/AmericanDepressedEggplantPrimeMe-B5nOQUY7MpR2Sknj) (offen zurueckgezogener altbefund · 6.901–7.184 s) | [Bodenabsprung](https://primagames.com/eguides/destiny-2-eguide/field-manual/basic-actions) (S) | – |
| Scheitel / Luftzustand<br>`d2_air_apex` | [Sprung / Fall in Ego](https://clips.twitch.tv/AmericanDepressedEggplantPrimeMe-B5nOQUY7MpR2Sknj) (offen zurueckgezogener altbefund · 6.901–7.184 s) | [Scheitel / Luftzustand](https://primagames.com/eguides/destiny-2-eguide/field-manual/basic-actions) (S) | – |
| Freier Fall / Kante verlassen<br>`d2_air_fall` | [Sprung / Fall in Ego](https://clips.twitch.tv/AmericanDepressedEggplantPrimeMe-B5nOQUY7MpR2Sknj) (offen zurueckgezogener altbefund · 6.901–7.184 s) | [Freier Fall / Kante verlassen](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | [D04](animationen.md#an-d2-landung) |
| Normale Landung<br>`d2_air_land_soft` | Landung in Ego · offen | [Normale Landung](https://www.youtube.com/watch?v=vzcGQI-O_qc) (S M Bestand O eigene Formprüfung · ≈00:56.8–00:58.3; Aufsatz ≈00:58.2 (n/59,94; Suchbereich)) | [D04](animationen.md#an-d2-landung) · [D05](animationen.md#an-d2-jaeger-schwertsprung) · [D06](animationen.md#an-d2-titan-lift) · [D07](animationen.md#an-d2-warlock-gleiten) |
| Harte Landung<br>`d2_air_land_hard` | Landung in Ego · offen | [Harte Landung](https://primagames.com/eguides/destiny-2-eguide/field-manual/basic-actions) (S) | – |
| High Jump<br>`d2_air_hunter_high_jump` | Kein zugeordnetes Profil | [High Jump](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Strafe Jump<br>`d2_air_hunter_strafe_jump` | Kein zugeordnetes Profil | [Strafe Jump](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Triple Jump<br>`d2_air_hunter_triple_jump` | Kein zugeordnetes Profil | [Triple Jump](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| High Lift<br>`d2_air_titan_high_lift` | Kein zugeordnetes Profil | [High Lift](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Strafe Lift<br>`d2_air_titan_strafe_lift` | Kein zugeordnetes Profil | [Strafe Lift](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Catapult Lift<br>`d2_air_titan_catapult_lift` | Kein zugeordnetes Profil | [Catapult Lift](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Strafe Glide<br>`d2_air_warlock_strafe_glide` | Kein zugeordnetes Profil | [Strafe Glide](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Burst Glide<br>`d2_air_warlock_burst_glide` | Kein zugeordnetes Profil | [Burst Glide](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Balanced Glide<br>`d2_air_warlock_balanced_glide` | Kein zugeordnetes Profil | [Balanced Glide](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Blink<br>`d2_air_blink_hunter` | Kein zugeordnetes Profil | [Blink](https://www.bungie.net/7/en/News/article/51678) (B) | – |
| Blink<br>`d2_air_blink_warlock` | Kein zugeordnetes Profil | [Blink](https://d2.destinygamewiki.com/wiki/Movement_Abilities) (S) | – |
| Marksman's Dodge<br>`d2_air_dodge_marksman` | Kein zugeordnetes Profil | [Marksman's Dodge](https://d2.destinygamewiki.com/wiki/Dodge) (S) | – |
| Gambler's Dodge<br>`d2_air_dodge_gambler` | Kein zugeordnetes Profil | [Gambler's Dodge](https://d2.destinygamewiki.com/wiki/Dodge) (S) | – |
| Acrobat's Dodge<br>`d2_air_dodge_acrobat` | Kein zugeordnetes Profil | [Acrobat's Dodge](https://www.bungie.net/7/en/News/Article/destiny_update_9_7_0) (B) | – |
| Vanishing Step – Dodge-Variante<br>`d2_air_vanishing_step` | Kein zugeordnetes Profil | [Vanishing Step – Dodge-Variante](https://www.bungie.net/7/en/News/Article/51021) (B C) | – |
| Icarus Dash<br>`d2_air_icarus_dash` | Kein zugeordnetes Profil | [Icarus Dash](https://d2.destinygamewiki.com/wiki/Icarus_Dash) (S) | – |
| Thruster<br>`d2_air_thruster` | Kein zugeordnetes Profil | [Thruster](https://www.bungie.net/7/en/News/Article/destiny_update_9_7_0) (B) | – |
| Strand Grapple<br>`d2_air_grapple` | Kein zugeordnetes Profil | [Strand Grapple](https://www.bungie.net/7/en/News/Article/inside-strand) (B) | – |
| Grapple Melee<br>`d2_air_grapple_melee` | Kein zugeordnetes Profil | [Grapple Melee](https://www.bungie.net/7/en/News/Article/inside-strand) (B) | – |
| Shatterdive<br>`d2_air_shatterdive` | Kein zugeordnetes Profil | [Shatterdive](https://www.light.gg/db/items/2934767476/shatterdive/) (S) | – |
| Ensnaring Slam<br>`d2_air_ensnaring_slam` | Kein zugeordnetes Profil | [Ensnaring Slam](https://www.bungie.net/7/en/News/Article/inside-strand) (B) | – |
| Trapper’s Ambush / Quickfall – historisch<br>`d2_air_trappers_ambush_historical` | Kein zugeordnetes Profil | [Trapper’s Ambush / Quickfall – historisch](https://www.bungie.net/7/en/News/Article/51021) (B) | – |
| Trapper’s Ambush / Quickfall – Umbau 9.7.0<br>`d2_air_trappers_ambush_9_7` | Kein zugeordnetes Profil | [Trapper’s Ambush / Quickfall – Umbau 9.7.0](https://www.youtube.com/watch?v=QID-RwSjzx4) (B O · 00:03–00:05 (qualitative Suchstelle; keine Dauermessung)) | – |
| Phoenix Dive<br>`d2_air_phoenix_dive` | Kein zugeordnetes Profil | [Phoenix Dive](https://www.bungie.net/7/en/News/article/51380) (B) | – |
| Ascension<br>`d2_air_ascension` | Kein zugeordnetes Profil | [Ascension](https://press.bungie.com/Get-an-Extra-Look-at-the-New-Supers-and-Aspects-Arriving-with-Destiny-) (B) | – |
| Weavewalk<br>`d2_air_weavewalk` | Kein zugeordnetes Profil | [Weavewalk](https://d2.destinygamewiki.com/wiki/Weavewalk) (S B) | – |
| Heat Rises / längere Luftkontrolle<br>`d2_air_heat_rises` | Kein zugeordnetes Profil | [Heat Rises / längere Luftkontrolle](https://www.bungie.net/7/en-us/News/Article/dev_insights_abilities_armor_preview) (B) | – |
| Phantom Surge<br>`d2_air_phantom_surge` | Kein zugeordnetes Profil | [Phantom Surge](https://www.bungie.net/7/en/News/Article/destiny_update_9_7_0) (B) | – |
| Skating / Grapple-Skate / Well- oder Shatter-Kombination<br>`d2_air_skating_combo` | Kein zugeordnetes Profil | [Skating / Grapple-Skate / Well- oder Shatter-Kombination](https://www.youtube.com/watch?v=6urNzK1CsZ8) (C · 00:00–01:45 (Kapitel; nicht voll gesichtet)) | – |
## Ansicht und Ausrüstung

| Bewegung und ID | Ego · zugehörige Profile | Außenansicht oder Klassenmechanik · zugehörige Profile | Weitere Grundlage |
|---|---|---|---|
| Sprint beginnen<br>`sprint-ein` | [Sprintbeginn hohe Trageform](https://clips.twitch.tv/InexpensiveTenaciousHawkStrawBeary-mddhkbeLsh2ABDA0) (M bestand O frisch · 4.450 / 4.484 / 4.600 / 4.634 s) | Kein zugeordnetes Profil | – |
| Sprint beenden<br>`sprint-aus` | [Sprintende zur Hüfte](https://www.youtube.com/watch?v=vCApMolmZko) (M bestand · 94.067–94.200 s) | Kein zugeordnetes Profil | – |
| Zielhaltung einnehmen<br>`ziel-ein` | [ADS-Eintritt](https://clips.twitch.tv/InexpensiveTenaciousHawkStrawBeary-mddhkbeLsh2ABDA0) (M bestand · 3.000–3.250 s) | Kein zugeordnetes Profil | [D20](animationen.md#an-d2-halteposen) · [Quelle](zielbewegung.md) |
| In Zielhaltung gehen<br>`ziel-halten` | ADS halten / ADS in Bewegung · offen | Kein zugeordnetes Profil | [D20](animationen.md#an-d2-halteposen) · [Quelle](zielbewegung.md) |
| Zielhaltung verlassen<br>`ziel-aus` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D20](animationen.md#an-d2-halteposen) · [Quelle](zielbewegung.md) |
| Super-Aktivierung (Kamera Ego → dritte Person bis Blitz)<br>`ausruestung-d08` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D08](animationen.md#an-d2-super) · [Quelle](animationen.md#an-d2-super) |
| Schwert in der Schulteransicht (Ruhe, Angriffe, Block, Kamerawechsel)<br>`ausruestung-d09` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D09](animationen.md#an-d2-schwert) · [Quelle](animationen.md#an-d2-schwert) |
| Nachladen Primärwaffe (Gewehr, MP, Scout) – Ego und von außen<br>`ausruestung-d11` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D11](animationen.md#an-d2-nachladen-primaer) · [Quelle](animationen.md#an-d2-nachladen-primaer) |
| Nachladen Handkanone und Seitenwaffe – Ego und von außen<br>`ausruestung-d12` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D12](animationen.md#an-d2-nachladen-pistole) · [Quelle](animationen.md#an-d2-nachladen-pistole) |
| Nachladen Schrotflinte (Einzelhülsen, Ego)<br>`ausruestung-d13` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D13](animationen.md#an-d2-nachladen-schrot) · [Quelle](animationen.md#an-d2-nachladen-schrot) |
| Nachladen Scharfschützengewehr (Ego)<br>`ausruestung-d14` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D14](animationen.md#an-d2-nachladen-sniper) · [Quelle](animationen.md#an-d2-nachladen-sniper) |
| Nachladen Fusions- und Linearfusionsgewehr (Batterie, Ego)<br>`ausruestung-d15` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D15](animationen.md#an-d2-nachladen-fusion) · [Quelle](animationen.md#an-d2-nachladen-fusion) |
| Nachladen Werfer (Granatwerfer, Raketenwerfer) – Ego und von außen<br>`ausruestung-d16` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D16](animationen.md#an-d2-nachladen-werfer) · [Quelle](animationen.md#an-d2-nachladen-werfer) |
| Nachladen Maschinengewehr (Deckel und Gurt, Ego)<br>`ausruestung-d17` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D17](animationen.md#an-d2-nachladen-mg) · [Quelle](animationen.md#an-d2-nachladen-mg) |
| Waffenwechsel: Wegstecken, leere Sicht, Ziehen (Ego) und was außen zu sehen ist<br>`ausruestung-d18` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D18](animationen.md#an-d2-wechsel) · [Quelle](animationen.md#an-d2-wechsel) |
## Sonderfortbewegung

| Bewegung und ID | Ego · zugehörige Profile | Außenansicht oder Klassenmechanik · zugehörige Profile | Weitere Grundlage |
|---|---|---|---|
| Sparrow aufsteigen<br>`sparrow-auf` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D10](animationen.md#an-d2-sparrow) · [Quelle](animationen.md#an-d2-sparrow) |
| Sparrow absteigen<br>`sparrow-ab` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [D10](animationen.md#an-d2-sparrow) · [Quelle](animationen.md#an-d2-sparrow) |
| Skimmer gleiten / grinden<br>`skimmer-grind` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/this-week-in-destiny-02-29-24) |
| Matterspark auf Kepler<br>`matterspark` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://help.bungie.net/hc/en-us/articles/39425757480212-Matterspark-Guide) |
## Aktionsgebundene Fortbewegung

| Bewegung und ID | Ego · zugehörige Profile | Außenansicht oder Klassenmechanik · zugehörige Profile | Weitere Grundlage |
|---|---|---|---|
| Shield Bash<br>`shield-bash` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/update-7-3-0-patch-notes) |
| Seismic Strike<br>`seismic-strike` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/update-7-3-0-patch-notes) |
| Hammer Strike<br>`hammer-strike` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/update-7-3-0-patch-notes) |
| Consecration<br>`consecration` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/update-7-3-0-patch-notes) |
| Howl of the Storm<br>`howl` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/update-7-3-0-patch-notes) |
| Lightning Surge<br>`lightning-surge` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/update-7-3-0-patch-notes) |
| Tempest Strike<br>`tempest` | Kein zugeordnetes Profil | Kein zugeordnetes Profil | [Quelle](https://www.bungie.net/7/en/News/Article/update-7-3-0-patch-notes) |
