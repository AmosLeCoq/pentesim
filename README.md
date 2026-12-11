# PenteSim RC

Simulateur de planeur radiocommandé de pente et de thermique, directement dans le navigateur.

**▶ Jouer en ligne : https://amoslecoq.github.io/pentesim/**   ·   **Version Windows : [PenteSim.exe](PenteSim.exe)**

## Ce qu'il propose

- **Physique réaliste** : chaque morceau d'aile calcule sa portance, sa traînée et son décrochage (lacet inverse, dièdre, vrille, phugoïde…).
- **Vent réaliste** : rafales et sautes de direction qui arrivent de l'amont, ascendance de pente qui monte d'autant plus haut que le relief est grand, survitesse sur la crête, vent freiné près du sol (surtout au-dessus des bois) et lisse quand il vient de la mer, abri et rotor derrière les crêtes, les bois et les bâtiments, air plus agité l'après-midi, **thermiques** qui dérivent avec le vent et aspirent l'air autour d'eux. Le vent réglé est celui mesuré au décollage.
- **Planeurs** : racer F3F carbone, Le Fish (voltige, d'après les plans de Steve Lange), MicroMax, Bubble Surfer, planeur de pente 2 m, RES, DLG, aile volante EPP, **F5J 3,8 m** (motoplaneur) et **Flamingo 2006** (Tangent / Graupner, 2,85 m, 2,65 kg, 4 volets, empennage en T monobloc, d'après la notice).
- **Pilote automatique** (touche **I**, deux modes) :
  - **IA entraînée** : le réseau de neurones du projet [MA-Metier-Autopilote](https://github.com/AmosLeCoq/MA-Metier-Autopilote), appris par renforcement dans un simulateur simplifié ([ia/politique.json](ia/politique.json)). Il reçoit les mêmes 51 mesures qu'à l'entraînement (vitesse, inclinaison, hauteur, vario énergie totale, direction du pilote et du vent, relief devant, mémoire des 12 dernières secondes de vario) et donne une inclinaison et une vitesse, que la boucle interne transforme en ailerons et profondeur.
  - **Pilote classique** (2ᵉ appui sur I) : l'algorithme de référence. En pente, allers-retours sur la ligne d'ascendance trouvée sur la carte du relief ; en plaine, recherche des thermiques au vario, enroulement (centrage de Reichmann) et sortie quand ils faiblissent.
  - Les deux n'utilisent que les capteurs d'un vrai planeur, lancent seuls (montée moteur du F5J, sandow) et relancent après chaque atterrissage. Un 3ᵉ appui sur I rend la main.
  - **Zones** (onglet *Pilote auto* du menu) : dessinez sur la carte une **zone de recherche** et une **zone d'atterrissage** (gardées pour chaque terrain). Le pilote auto **quadrille** la zone de recherche (passes parallèles en travers du vent, espacées de 70 m) et y enroule les thermiques qu'il trouve ; en plaine, l'IA entraînée prend les commandes dès que ça monte. Quand il ne lui reste que la hauteur pour rejoindre la zone d'atterrissage (finesse prudente, vent de face, réserve réglable), il y rentre, perd sa hauteur en cercles, fait un tour de piste (vent arrière, dernier virage) et une **finale toujours face au vent** aux aérofreins, puis un arrondi pour toucher lentement ; **volets et aérofreins sont rentrés à la dernière seconde** pour ne pas les abîmer (temporisation « slow » de 0,7 s comme sur une radio, sans va-et-vient). Par vent, la finale se fait plus vite (+ la moitié du vent), le plan de descente tient compte du vent de face, la piste est suivie comme un alignement, et par vent fort il descend en cercles au **butterfly** à fond, au vent de la zone, pour que la dérive le ramène au-dessus. En pente, s'il dépasse la zone, il fait un 360° au-dessus du plateau et ne fait jamais demi-tour au-dessus de la pente. **Touche L** : rentrer se poser tout de suite (sur la zone dessinée, sinon sur la cible du terrain) ; 2ᵉ appui : annuler. **Plafond** réglable (120 m par défaut, la limite légale en catégorie ouverte) : au-dessus, il quitte l'ascendance, accélère et sort les aérofreins.
- **Terrains** : colline, falaise de craie au bord de la mer, plaine avec lancer au sandow.
- **Votre propre pente** : « ＋ Mon lieu réel… » ouvre une carte (satellite, topo ou plan). Cherchez un lieu ou collez des coordonnées copiées depuis Google Maps, cliquez là où vous pilotez, choisissez le vent : le jeu génère le terrain réel (relief, forêts, lacs, mer, routes et bâtiments) en quelques secondes et le garde pour la prochaine fois.
- **Vue pilote déplaçable** (glisser à la souris et molette, ou Ctrl + flèches et Pg↑ Pg↓ ; N pour revenir au pilote) : placez-vous en bas de la pente, à une base F3F ou près de l'atterrissage.
- **Eau** : couleur selon la profondeur, fond visible au bord, vagues qui déferlent sur la plage, vaguelettes et risées qui suivent le vent et ses rafales.
- **Modes de jeu** : vol libre, course F3F chronométrée, précision d'atterrissage, durée en thermique.
- **Modes de vol** configurables par planeur (Vitesse / Normal / Thermique), comme sur une radio.

## Commandes

- **Radio RC en USB** (mode « USB Joystick (HID) » : EdgeTX, OpenTX, FrSky, RadioMaster, Jumper…) ou **manette** : réglage dans le menu, onglet *Radio / commandes*.
- Clavier : flèches = ailerons et profondeur, Q/D = dérive, Z/S = aérofreins, Espace = lancer, R = replacer, C = caméra, T = thermiques, I = pilote automatique, L = atterrissage automatique, 1/2/3 = modes de vol, Échap = menu.

Fonctionne dans Chrome, Edge ou Firefox récents sur ordinateur.

## Version Windows

[PenteSim.exe](PenteSim.exe) : le même jeu dans sa propre fenêtre, utilisable hors-ligne (F11 = plein écran ; seule la création d'un lieu réel demande internet). Windows SmartScreen peut afficher un avertissement au premier lancement (programme non signé) : « Informations complémentaires » → « Exécuter quand même ».

## Données des lieux réels

- Relief : [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) sur AWS (Copernicus EU-DEM, SRTM, USGS 3DEP, ETOPO1…). Précision d'environ 25 m en Europe : les petites buttes sont adoucies.
- Forêts, eau, routes et bâtiments : © contributeurs [OpenStreetMap](https://www.openstreetmap.org/copyright), tuiles [OpenFreeMap](https://openfreemap.org/) / OpenMapTiles.
- Fonds de carte du sélecteur : Esri World Imagery, OpenTopoMap, OpenStreetMap. Recherche de lieux : Nominatim.

## Développement

- Le jeu tient dans un seul fichier : [index.html](index.html) (three.js chargé depuis jsDelivr).
- Refaire l'exe après une modification : voir [exe/build.py](exe/build.py) (Python + pywebview + PyInstaller).
