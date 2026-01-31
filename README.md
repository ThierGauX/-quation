# Simulateur de Vol - Cessna 172

Ce projet est un simulateur de vol 2D développé avec Pygame, simulant les caractéristiques de vol d'un Cessna 172.

## Caractéristiques
- Modèle de vol réaliste (Cessna 172)
- Vitesse de décrochage : ~80 km/h
- Vitesse de décollage : ~100 km/h
- Vitesse max (VNE) : ~302 km/h
- Gestion des volets (Flaps)
- Tableau de bord fonctionnel

## Installation

Assurez-vous d'avoir Python installé. Installez les dépendances :

```bash
pip install pygame customtkinter Pillow
```

## Lancement

Pour lancer le menu du jeu :

```bash
python menu.py
```

Ou directement le simulateur :

```bash
python game.py
```

## Contrôles

- **Flèches HAUT/BAS** : Manche (Tangage)
- **Flèches GAUCHE/DROITE** : Gaz (Puissance)
- **A** : Démarrer / Couper Moteur
- **F** : Sortir / Rentrer Volets
