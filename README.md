# PenteSim RC

Simulateur de planeur radiocommandé de pente et de thermique, directement dans le navigateur.

**▶ Jouer en ligne : https://amoslecoq.github.io/pentesim/**   ·   **Version Windows : [PenteSim.exe](PenteSim.exe)**

## Ce qu'il propose

- **Physique réaliste** : chaque morceau d'aile calcule sa portance, sa traînée et son décrochage (lacet inverse, dièdre, vrille, phugoïde…).
- **Ascendance de pente** calculée à partir du relief, rafales, rotor derrière la crête, **thermiques** qui dérivent avec le vent.
- **Planeurs** : racer F3F carbone, Le Fish (voltige), MicroMax, Bubble Surfer, planeur de pente 2 m, RES, DLG, aile volante EPP.
- **Terrains** : colline, falaise de craie au bord de la mer, plaine avec lancer au sandow.
- **Modes de jeu** : vol libre, course F3F chronométrée, précision d'atterrissage, durée en thermique.
- **Modes de vol** configurables par planeur (Vitesse / Normal / Thermique), comme sur une radio.

## Commandes

- **Radio RC en USB** (mode « USB Joystick (HID) » : EdgeTX, OpenTX, FrSky, RadioMaster, Jumper…) ou **manette** : réglage dans le menu, onglet *Radio / commandes*.
- Clavier : flèches = ailerons et profondeur, Q/D = dérive, Z/S = aérofreins, Espace = lancer, R = replacer, C = caméra, T = thermiques, 1/2/3 = modes de vol, Échap = menu.

Fonctionne dans Chrome, Edge ou Firefox récents sur ordinateur.

## Version Windows

[PenteSim.exe](PenteSim.exe) : le même jeu dans sa propre fenêtre, utilisable hors-ligne (F11 = plein écran). Windows SmartScreen peut afficher un avertissement au premier lancement (programme non signé) : « Informations complémentaires » → « Exécuter quand même ».

## Développement

- Le jeu tient dans un seul fichier : [index.html](index.html) (three.js chargé depuis jsDelivr).
- Refaire l'exe après une modification : voir [exe/build.py](exe/build.py) (Python + pywebview + PyInstaller).
