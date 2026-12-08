# PROJECT: HIDEOUT – Analyse & Plan (Stand 08.12.2026)

## Architektur (Ist)
- Eine Datei `index.html`, three.js r128 (CDN), alles prozedural (Texturen, Modelle, Sound über WebAudio).
- Multiplayer: Supabase Realtime nur für Lobby, Presence und WebRTC-Signalisierung; Spielverkehr per WebRTC-DataChannel (Mesh). Der Host ist autoritativ für Bots, Timer, Fänge, Infektionen, Power-ups und Rundenende; Clients senden eigene Position mit 15 Hz.
- Kollision: Raster (3 m Zellen) + AABB-Props. KI: BFS-Pfadsuche, Zustände wander/hide/flee bzw. patrol/invest/chase/search, Sicht (FOV, Licht, Ducken, Taschenlampe) und Gehör (Geräuschereignisse).

## Gut
Kernschleife (Verstecken → Jagd → Infektion), Lobby/Räume/Matchmaking, Proximity-Voice + Team-Funk, Angst-System über Sound, Touch-Steuerung, Bots füllen Plätze, Hintergrund-Tab des Hosts läuft weiter.

## Dringend verbessern
1. ~~Charaktere sind Block-Figuren~~ → erledigt: geriggte Quaternius-Figuren mit Animationen (Gesichtsdetails fehlen noch, Mannequin-Look).
2. Kein Host-Wechsel: verlässt der Host, endet der Raum.
3. Clients bestimmen ihre Position selbst (Speedhacks möglich); Host prüft nur Fangdistanz und offensichtliche Teleports.
4. Bot-Balance: untätige Überlebende sind gegen Bots nach ~2 Min. infiziert.
5. Türen sind nur automatisch, nicht schließ-/verriegelbar.

## Fehlt
Verletzung/Heilung, Rundenziele über das Überleben hinaus, echte Fotostudio-Assets (Modelle, PBR-Texturen, aufgenommene Sounds), Wiederverbindung, Melde-System.

## Externe Projekte – Bewertung
| Projekt | Ergebnis |
|---|---|
| Colyseus | Bringt echte Serverautorität und Reconnect, braucht aber einen dauerhaft laufenden Node-Server (Render Free schläft nach 15 Min., Kaltstart ~50 s). Sinnvoll als Phase 2, wenn Spieler da sind. Aktuell nicht integriert. |
| Rapier.js | Nicht nötig: Bewegung ist rasterbasiert, Physikobjekte gibt es kaum. Würde ~2 MB WASM und Synchronisierungsaufwand bringen. Nicht integriert. |
| EchoGame (Unity) | Nur konzeptionelle Referenz (Serverautorität, Voice). Kein Code übernommen. |
| three.js | Bereits Basis. Diese Runde: Bump-/Roughness-Maps aus den prozeduralen Texturen, Staubpartikel, Filmkorn. Upgrade auf neueres three.js + GLTFLoader ist Voraussetzung für echte Modelle. |

## Prioritäten (nächste Schritte)
1. Erledigt: GLTFLoader + AnimationMixer, CC0-Mannequin. Nächster Schritt: eigene Infizierten-/Jäger-Modelle (z. B. Quaternius Zombie Kit, CC0) und Kleidung als Mesh statt Farbe.
2. Host-Wechsel: ältester verbleibender Spieler übernimmt Bots/Timer.
3. Host prüft Bewegungsgeschwindigkeit pro Spieler statt nur Teleports.
4. Schließbare Türen (Geräusch beim Öffnen, Jäger bricht auf).
5. CC0-Texturen (ambientCG) und Sounds (Freesound CC0) ersetzen die prozeduralen.
