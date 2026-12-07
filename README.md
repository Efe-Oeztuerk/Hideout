# PROJECT: HIDEOUT

Asymmetrisches First-Person-Multiplayer-Horror-Survival im Browser: 1 Jäger gegen 8 Überlebende, jeder Gefangene wird infiziert und jagt mit.

- **Online:** bis zu 9 Spieler pro Raum, Schnelles Spiel (Matchmaking), private Räume mit 5-stelligem Code oder Link (`?r=CODE`), freie Plätze übernehmen Bots
- **Netzwerk:** Supabase Realtime (Projekt `okeyhane`, nur Broadcast/Presence, keine Tabellen) für Lobby und Verbindungsaufbau; das Spiel selbst läuft per WebRTC direkt zwischen den Browsern. Der Host simuliert Bots, Timer, Infektionen und Power-ups.
- **Sprachchat:** Proximity-Voice (je näher, desto lauter) und Team-Funk mit T
- **Offline:** „Gegen Bots üben“ funktioniert ohne Verbindung

Alles steckt in `index.html` (three.js r128 und supabase-js 2.45.4 kommen per CDN). Statisch hostbar, z. B. auf Vercel.
