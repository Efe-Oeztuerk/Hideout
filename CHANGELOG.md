# Änderungen

## 08.12.2026 – Monster, Anlage, Verletzungen, Host-Migration
**Monster**
- Neues eigenständiges Monster statt Mannequin-Jäger. Es entsteht prozedural auf dem CC0-Rig: Knochen-Proportionen (lange Arme und Hals, dünner Rumpf, kleiner Kopf), Haut-Shader mit Flecken und Adern, Maul mit Zähnen, 6 leuchtende Augen, Rippen, Rückenstacheln und Krallen.
- Animationen: Ruhe (atmend, gebeugt), langsames Gehen, Sprinten, Suchen/Lauschen (geduckt, Kopf schwenkt und zuckt), Angriff und Fang. Klick-Laute beim Suchen.
- KI-Zustand „Lauschen“: Das Monster bleibt stehen und hört 1,6× besser.
- Externe Monster-Modelle geprüft und verworfen, Begründung in ASSET_CATALOG.md.

**Anlage**
- Neue Karte 36×30 mit 7 neuen Bereichen: Serverraum (Racks, Summen), Kontrollzentrum (Pulte mit Monitoren), Generatorraum (Generatoren, Brummen, Sicherungskasten), OP 1 (OP-Tisch mit Leuchte), Quarantäne (Plastikvorhänge, Betten), Lager B (Hochregale) und Wartungstunnel (Rohre, rotes Licht).
- Farbiges Licht und Schilder je Bereich.

**Verletzung & Rettung** (Infection und Classic)
- Gesund → verletzt (langsamer, Blutspur, Stöhnen) → am Boden (kriechen, 40 s bis zum Verbluten). Nur Niedergestreckte können gefangen werden.
- Rettung durch Teamkameraden (E, 4 s, laut, riskant), Verband (H, 5 s, 1 pro Runde plus Fundstücke).
- Bots fliehen kriechend, verbinden sich und retten Teamkameraden, wenn das Monster weit genug weg ist.

**Netzwerk**
- Host-Migration: Wahl über Presence, Übernahme von Bots, Timer und Rollen, Schutz vor zwei Hosts.
- Wiederverbinden mit gleicher ID (sessionStorage); der Host sendet den Match-Zustand.
- Ein verlassener Spieler wird sofort vom Bot übernommen.

**Tests**
- 35 automatische Tests, getrennt in [SIM] und [LOKAL] (echte Browser mit WebRTC und Fake-Mikrofon). Neu: Fangreichweite, Verletzungsablauf, Rettung, Verbluten, Abbruch, Wiederverbindung, Host-Ausfall, Sprachchat nah/fern, Bildschirmgrößen und GLB-Ladefehler.
- Die Supabase-Attrappe simuliert jetzt Verbindungsabbrüche per Heartbeat.

**Sonstiges**
- Statuszeile im HUD gekürzt, damit sie auf kleinen Bildschirmen nicht umbricht.

## 08.12.2026 – Gameplay, Horror & Multiplayer-Erweiterung
**Modi**
- Lobby-Auswahl: *Infection* (bisher) und neu *Classic Hide & Seek*.
- Classic: Gefangene scheiden endgültig aus (Todesanimation), der Suchende gewinnt, wenn niemand übrig ist, die Überlebenden, wenn die Zeit abläuft. Der Fang wird vom Host bestätigt (`grabReq` → `grab` → `inf`, Distanzprüfung).
- Zuschauermodus: zwischen lebenden Spielern wechseln (◀ ▶, Q/E), Ego- oder Schulteransicht, Anzahl der Überlebenden. Keine freie Kamera und keine Positionsliste (Anti-Spionage).

**Sprachchat** (bestehendes WebRTC-System erweitert)
- Stufen Flüstern 4 m / Normal 12 m / Schreien 25 m (Taste G, Handy-Knopf „Stimme“), Werte in `VRANGE`.
- Hinter Wänden gedämpft, Richtung per HRTF-Panner.
- Team-Funk (T): Akku (leert sich beim Senden, lädt langsam), Rauschen, Qualität sinkt mit Entfernung, Senden erzeugt ein Funkknacken, das der Jäger hört.
- Lautstärke erzeugt Geräusche für die KI: Flüstern 0, Normal 6 m, Schreien 22 m.
- Toten-Chat: Ausgeschiedene hören nur Ausgeschiedene, Lebende nur Lebende.

**Interaktion & Rollen**
- Türen verriegeln (Überlebende, 15 s, 30 s Abklingzeit) und aufbrechen (Jäger, laut; Jäger-Bots brechen Türen auf dem Weg auf).
- Sicherungskasten: Jäger sabotiert den Strom (30 s Blackout, 60 s Abklingzeit); Überlebende reparieren in 4 s Stillstand (macht Lärm). Bots nutzen beides.
- Flaschen werfen (X / „Werfen“, 2 pro Runde): zerschellen laut und locken den Jäger.
- Panik: Bei höchster Gefahr keuchen Überlebende manchmal unkontrolliert (weniger oft, wenn geduckt und still).

**Zufallsereignisse** (vom Host, alle 75–120 s, helfen beiden Seiten): Alarm (Geräusche gehen im Lärm unter), Lichtstörung, Lockdown (3 Türen verriegelt).

**Psychologischer Horror** (selten, alle 55–110 s, nur lokal): Tür bewegt sich von selbst, Licht hinter dir geht aus, ferner Schrei, verzerrte Durchsage, Schatten im Augenwinkel. Lampen flackern, wenn der Jäger nah ist.

**Tests**: `tests/run_tests.py` (Sprachkanäle, Classic-Fang, Eliminierung, Synchronisierung, Rundenende). Test-Haken nur mit `?test` in der URL.

**Assets geprüft, nicht integriert**: mintdotgg/free-3d-models (enthält keine GLB-Dateien, nur Links), Touhid-HZ/shooter-asset-library, Ariescar/gobkit-free-assets, KayKit Halloween Bits – alle CC0, aber Low-Poly-/Cartoon-Stil, passt nicht zum realistischen Look.

**Noch offen**: neue Kartenbereiche (Serverraum, Quarantäne, Tunnel …), eigenes Monster-Modell mit Such-/Angriffsanimationen, Host-Wechsel, Verletzung/Rettung.
