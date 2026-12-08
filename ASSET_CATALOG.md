# Asset-Katalog
Alle aktuell genutzten Assets werden **zur Laufzeit im Code erzeugt** (Canvas-Texturen, three.js-Geometrie, WebAudio-Synthese). Ausnahme: das geriggte Charaktermodell (siehe unten).

| Bereich | Umsetzung | Ort im Code |
|---|---|---|
| Wände, Böden, Decken, Spinde, Kisten, Schilder | Canvas-Texturen + Bump-/Roughness-Maps | `makeTextures`, `makeMats` |
| Charaktere (Überlebende, Infizierte, Jäger) | Quaternius-Mannequin (GLB), Kleidung per Shader eingefärbt; Box-Modelle als Ersatz | `mkRigged`, `mkHumanBox`, `mkHunterBox` |
| Requisiten (Tische, Betten, Regale, Serverracks, Rohre, Stromkästen, Kameras, Feuerlöscher, Flecken, Fallen) | Geometrie | `mk*`, `buildDetails`, `placeTrap` |
| Sounds (Schritte, Atmen, Herzschlag, Musik, Türen, Alarm) | WebAudio-Synthese | `AU` |

## Recherchiert, noch nicht integriert
| Asset | Quelle | Lizenz | Grund |
|---|---|---|---|
| Universal Animation Library 2 | quaternius.com | CC0 | Download-Seite aus der Bau-Umgebung nicht erreichbar; benötigt GLTFLoader (siehe ASSET_IMPORT.md) |
| Animated Human Low Poly | opengameart.org (Quaternius) | CC0 | wie oben |
| KayKit Character Animations | opengameart.org (Kay Lousberg) | CC0 | wie oben |
| GDQuest Mannequin | github.com/gdquest-demos/godot-3d-mannequin | CC-BY 4.0 | Attribution nötig; Stil (Schaufensterpuppe) als Testobjekt denkbar |

## Integriert
| Name | Quelle | URL | Lizenz | Kommerziell | Datum | Änderungen | Pfad |
|---|---|---|---|---|---|---|---|
| Universal Animation Library (Standard), Mannequin + 11 Animationen (Idle, Walk, Jog, Sprint, Crouch Idle/Fwd, Jump, Punch, Hit, Death, Interact) | Quaternius, gespiegelt von J-Ponzo | https://github.com/J-Ponzo/gltf-universal-animation-library | CC0 1.0 | ja | 08.12.2026 | 35 von 46 Animationen entfernt, nachabgetastet, als GLB (989 KB) | `assets/characters/survivor.glb` (+ `LICENSE-Quaternius-UAL-CC0.txt`) |
| GLTFLoader, SkeletonUtils (three.js r128) | three.js | https://github.com/mrdoob/three.js | MIT | ja | 08.12.2026 | keine | `lib/` |

## Weitere geprüfte Quellen
| Quelle | Lizenz | Status |
|---|---|---|
| github.com/hendri1202/zombie-game (Quaternius Zombie Apocalypse Kit) | CC0 laut README | Klonen aus der Bau-Umgebung fehlgeschlagen, nicht integriert |
| Quaternius „Post Apocalypse Pack“ | teils CC-BY 3.0, teils CC0 (Version unklar) | wegen unklarer Lizenz pro Datei nicht verwendet |
| Mixamo-Modelle (z. B. three.js Soldier/Xbot) | Adobe-Bedingungen, Weitergabe der Rohdateien eingeschränkt | nicht verwendet |

## Monster-Recherche (08.12.2026)
| Quelle | Ergebnis | Entscheidung |
|---|---|---|
| Quaternius / Kenney / KayKit (Halloween, Skeletons) | CC0, aber Low-Poly bzw. Cartoon | verworfen (Stilvorgabe) |
| Gobkit, Touhid-HZ, Ariescar (GitHub) | Low-Poly / Cartoon | verworfen |
| mintdotgg-Repos | keine GLB-Modelle | nicht nutzbar |
| Sketchfab-Kreaturen „The Clerk“ u. ä. | kostenpflichtig oder ohne klare kommerzielle Lizenz | verworfen (Lizenz) |
| Poly Haven / ambientCG | keine Kreaturen; aus der Sandbox nicht erreichbar | – |

Ergebnis: Es wurde kein realistisches, CC0/MIT-lizenziertes und kommerziell nutzbares Horror-Monster mit Rig gefunden. Deshalb ist das Monster prozedural auf dem vorhandenen CC0-Rig gebaut. Ein späterer Tausch gegen ein gekauftes Modell ist möglich, weil `mkMonster()` der einzige Einstiegspunkt ist.
