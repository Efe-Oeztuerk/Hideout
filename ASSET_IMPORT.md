# Assets importieren
1. Nur CC0/MIT (oder CC-BY mit Eintrag in CREDITS.md). Lizenz pro Datei prüfen, nicht nur pro Repository.
2. Ordner: `assets/characters/`, `assets/props/`, `assets/textures/` (max. 1K, JPG/WebP), `assets/audio/` (OGG/MP3, mono für 3D-Sound).
3. Modelle als **GLB**, Dreiecke: Charakter ≤ 8 000, Requisite ≤ 2 000. Mit gltf-transform komprimieren (`npx @gltf-transform/cli optimize in.glb out.glb --compress meshopt`).
4. Charaktere brauchen Animationen mit diesen Namen: `Idle`, `Walk`, `Run`, `Crouch`, `Grab`, `Death`.
5. Eintrag in ASSET_CATALOG.md (Name, Quelle, URL, Lizenz, Datum, Änderungen, Pfad).
6. Für Charakter-GLBs muss vorher three.js auf eine Version mit GLTFLoader/AnimationMixer gehoben werden (ANALYSIS.md, Priorität 1).
