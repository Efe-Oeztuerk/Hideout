# PROJECT: HIDEOUT

Asymmetrisches First-Person-Multiplayer-Horror im Browser: 1 Monster gegen 8 Überlebende in einer unterirdischen Forschungsanlage.

**Spielen:** https://efe-oeztuerk.github.io/Hideout/

## Modi
- **Infection:** Gefangene werden infiziert und jagen mit.
- **Classic Hide & Seek:** Gefangene scheiden aus und schauen zu (Zuschauermodus, Toten-Chat).
- **Gegen Bots üben:** offline, ohne Konto.

## Spielsysteme
- **Monster:** eigenständige Kreatur (prozedural auf CC0-Rig): verlängerte Arme und Hals, Krallen, Zähne, sechs Augen, Rückenstacheln, fleckige Haut mit Adern. Eigene Animationen für Ruhe, Gehen, Suchen/Lauschen, Angriff und Fang. Klick-Laute beim Suchen. Die KI bleibt zum Lauschen stehen und hört dann besser.
- **Anlage:** 36×30 Felder mit Serverraum, Kontrollzentrum, Generatorraum, OP 1, Quarantäne, Lager B, Wartungstunnel, Labor und Verwaltung. Jeder Bereich hat eigenes Licht, eigene Requisiten, Verstecke und Raumgeräusche (Generator, Server).
- **Verletzung & Rettung (beide Modi):** Der 1. Treffer verletzt (Blutspur, Hinken, leiser Schmerzlaut). Der 2. Treffer streckt nieder: man kriecht, und nach 40 s verblutet man. Gefangen werden kann nur, wer am Boden liegt.
  - Ein Teamkamerad hilft mit E (4 s, laut).
  - Ein Verband pro Runde (H, 5 s still); weitere Verbände liegen auf der Karte.
- **Verstecken:** Verstecke sind zeitlich begrenzt. Unter Tischen ist man sichtbarer als in Schränken. Lüftungsschächte sind nur für Überlebende, mit Nachteilen.
- **Interaktion:** Türen verriegeln oder aufbrechen, Strom sabotieren oder reparieren, Flaschen werfen, zufällige Psycho-Events.
- **Sprachchat:** Proximity-Voice (Flüstern 4 m / Normal 12 m / Schreien 25 m, G), Team-Funk mit Akku (T), Toten-Chat.

## Steuerung
WASD laufen · Shift rennen · C/Strg ducken · E benutzen/retten · H verbinden · X werfen · F Licht · V Mikro · G Stimme · T Funk · Esc Pause. Am Handy gibt es Touch-Knöpfe.

## Technik
- Alles steckt in `index.html` (three.js r128 per CDN, `lib/GLTFLoader.js`, `lib/SkeletonUtils.js`).
- **Netzwerk:** Supabase Realtime (Presence und Broadcast) für Lobby und Signalisierung. Spieldaten laufen per WebRTC zwischen den Browsern. Der Host simuliert Bots, Timer, Treffer und Events und prüft die Fangreichweite.
- **Host-Migration:** Fällt der Host weg, wählen alle denselben Nachfolger, nämlich den am frühesten beigetretenen Spieler laut Presence. Er übernimmt Bots, Timer und Rollen; der alte Host wird zum Bot. Treten zwei Hosts auf, tritt der spätere zurück. Grenzen stehen in `ANALYSIS.md`.
- **Wiederverbinden:** Die Spieler-ID bleibt pro Tab erhalten (`sessionStorage`). Wer im selben Tab neu lädt und demselben Raum beitritt, übernimmt seine Figur samt Zustand wieder vom Bot.
- **Fallback:** Lädt das GLB-Modell nicht, nutzt das Spiel einfache Ersatzfiguren und läuft weiter.

## Tests
```
pip install playwright && playwright install chromium
python tests/run_tests.py
```
- **[SIM]** prüft Spiellogik im Browser ohne Netzwerk: Sprachreichweiten, Treffer/Niederstrecken/Fang, Rettung, Verbluten, Infection, Rundenende, GLB-Ladefehler und 4 Bildschirmgrößen.
- **[LOKAL]** startet drei echte Browser-Tabs mit echtem WebRTC (Daten und Fake-Mikrofon), getestet werden:
  - Proximity-Voice nah/fern
  - Fangreichweite (6 m abgelehnt, 1,2 m angenommen)
  - Spielerabbruch → Bot
  - Wiederverbindung
  - Host-Ausfall und Migration
  - Rundenende nach Host-Wechsel

  Supabase wird dabei durch `tests/supabase-mock.js` ersetzt (mit Heartbeat-Timeout wie beim echten Dienst).
- **Nicht automatisiert:** echte Online-Tests über das Internet gegen Supabase, mit NAT, TURN und Geräten in verschiedenen Netzen. Diese müssen von Hand mit mehreren Geräten erfolgen.
