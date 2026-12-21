# Format du manifeste Zentra Update (schema_version 1)

`manifest.json` décrit la dernière version publiée de ZENTRA OS et les opérations
qui y mènent. Il ne contient aucun fichier : il indique où les trouver dans ce dépôt.

Il est accompagné de `manifest.json.sig`, signature OpenPGP détachée faite avec la clé
privée ZENTRA. Zentra Update refuse un manifeste sans signature valide pour la clé
`keys/zentra-update.pub` intégrée à ZENTRA OS.

## Champs principaux

| Champ | Type | Obligatoire | Rôle |
|---|---|---|---|
| `schema_version` | entier | oui | Toujours `1` pour ce format. Toute autre valeur est refusée. |
| `version` | texte | oui | Version publiée, chiffres séparés par des points (`0.1`, `0.2`, `1.2.0`). `0.1` = `0.1.0`. |
| `minimum_version` | texte | oui | Version minimale installée pour pouvoir appliquer cette mise à jour. |
| `release_notes` | liste de textes | oui | Nouveautés affichées à l'utilisateur. |
| `updates` | liste d'opérations | oui | Peut être vide. |

## Opérations

Toute action non listée ici est refusée, ainsi que tout champ inconnu.

| `action` | Champs | Effet |
|---|---|---|
| `add` | `source`, `destination`, `sha256`, `size` | Ajoute un fichier qui n'existe pas encore. |
| `replace` | `source`, `destination`, `sha256`, `size` | Remplace un fichier existant (sauvegardé avant). |
| `delete` | `destination` | Supprime un fichier ajouté auparavant par Zentra Update. |
| `install_package` | `package` **ou** `source` + `sha256` + `size` | Installe un paquet Debian : par son nom depuis les dépôts Debian, ou un `.deb` de ce dépôt. |

- `source` : chemin relatif dans `zentra-os-updates/`. L'adresse est construite par Zentra Update :
  `https://raw.githubusercontent.com/Hydra356/ZENTRA-OS/main/zentra-os-updates/<source>`.
  Interdits : chemin absolu, `..`, `\`, caractères de contrôle.
- `destination` : chemin absolu sur l'ordinateur, uniquement sous une destination autorisée :
  - `/usr/share/wallpapers/Zentra*/` (fonds d'écran KDE)
  - `/usr/share/zentra/updates/`
  - `/usr/share/plasma/look-and-feel/org.zentra.*/`
  - `/usr/share/color-schemes/Zentra*.colors`
  
  Un fichier appartenant à un paquet Debian (`dpkg -S`) ne peut être ni remplacé ni supprimé :
  pour le modifier, publier un nouveau paquet `.deb`.
- `sha256` et `size` : **ne pas les écrire à la main**. Le script de publication les calcule.
- `package` : nom de paquet Debian (`[a-z0-9][a-z0-9+.-]+`), sans option ni version.

Zentra Update n'exécute jamais de commande provenant du manifeste.

## Publier une mise à jour

1. Déposer les fichiers dans `updates/` (fonds dans `updates/wallpapers/`, etc.).
2. Modifier `manifest.json` : `version`, `release_notes`, opérations (sans `sha256` ni `size`).
3. Lancer la publication (dans la VM zentra-builder) : `scripts/publier-mise-a-jour.sh`.
   Elle remplit `sha256` et `size`, vérifie tout, puis crée `manifest.json.sig`.
4. Envoyer sur GitHub (Add file → Upload files) les fichiers ajoutés, `manifest.json`
   et `manifest.json.sig`, **ensemble**.

Ne plus modifier `manifest.json` après la signature : la moindre modification
(même un retour à la ligne) rend la signature invalide et Zentra Update refusera la mise à jour.

Les exemples de `examples/` ne sont jamais lus par Zentra Update.
