# Asset-Katalog
Alle aktuell genutzten Assets werden **zur Laufzeit im Code erzeugt** (Canvas-Texturen, three.js-Geometrie, WebAudio-Synthese). Es liegen keine externen Modell-, Textur- oder Audiodateien im Repository.

| Bereich | Umsetzung | Ort im Code |
|---|---|---|
| Wände, Böden, Decken, Spinde, Kisten, Schilder | Canvas-Texturen + Bump-/Roughness-Maps | `makeTextures`, `makeMats` |
| Charaktere (Überlebende, Infizierte, Jäger) | Box/Kugel-Modelle | `mkHuman`, `mkHunter` |
| Requisiten (Tische, Betten, Regale, Serverracks, Rohre, Stromkästen, Kameras, Feuerlöscher, Flecken, Fallen) | Geometrie | `mk*`, `buildDetails`, `placeTrap` |
| Sounds (Schritte, Atmen, Herzschlag, Musik, Türen, Alarm) | WebAudio-Synthese | `AU` |

## Recherchiert, noch nicht integriert
| Asset | Quelle | Lizenz | Grund |
|---|---|---|---|
| Universal Animation Library 2 | quaternius.com | CC0 | Download-Seite aus der Bau-Umgebung nicht erreichbar; benötigt GLTFLoader (siehe ASSET_IMPORT.md) |
| Animated Human Low Poly | opengameart.org (Quaternius) | CC0 | wie oben |
| KayKit Character Animations | opengameart.org (Kay Lousberg) | CC0 | wie oben |
| GDQuest Mannequin | github.com/gdquest-demos/godot-3d-mannequin | CC-BY 4.0 | Attribution nötig; Stil (Schaufensterpuppe) als Testobjekt denkbar |
