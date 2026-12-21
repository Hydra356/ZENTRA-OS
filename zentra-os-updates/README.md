# Zentra OS Updates

Dépôt de démonstration pour préparer les mises à jour de Zentra OS.

## Arborescence

- `manifest.json` : version publiée et liste des opérations.
- `updates/wallpapers/` : fonds d'écran.
- `updates/themes/` : archives de thèmes.
- `updates/applications/` : paquets Debian `.deb`.
- `tools/zentra-update.py` : prototype qui lit le manifeste et affiche les opérations (mode simulation uniquement).

## Publier une mise à jour

1. Ajoutez vos fichiers dans `updates/`.
2. Calculez leur SHA-256 :
   `sha256sum updates/wallpapers/mon-fond.jpg`
3. Copiez le résultat dans le champ `sha256` correspondant de `manifest.json`.
4. Incrémentez `version`.
5. Envoyez les fichiers et le manifeste sur GitHub.

URL brute du manifeste :
`https://raw.githubusercontent.com/VOTRE_COMPTE/VOTRE_DEPOT/main/manifest.json`

## Important

Ce dépôt est un modèle de départ, pas encore un système d'installation sécurisé.
Le prototype ne modifie aucun fichier et n'exécute aucune commande.
Avant d'activer l'installation réelle, il faudra ajouter une signature numérique du manifeste,
une liste stricte de destinations autorisées, une validation des chemins, des sauvegardes,
une gestion des erreurs et une procédure de retour arrière.
Pour les composants système, privilégiez des paquets Debian signés installés via APT.
