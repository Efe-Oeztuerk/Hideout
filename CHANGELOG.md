# Änderungen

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
