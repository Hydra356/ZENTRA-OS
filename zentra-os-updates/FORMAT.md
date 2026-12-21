# Format du manifeste Zentra Update (schema_version 1)

`manifest.json` décrit la dernière version publiée de ZENTRA OS et **tout ce qu'un ordinateur
installé depuis l'ISO de base (0.1) doit recevoir** pour y arriver. Il ne contient aucun fichier :
il indique où les trouver dans ce dépôt. L'ISO ne change plus : toutes les évolutions passent par ici.

Il est accompagné de `manifest.json.sig`, signature OpenPGP détachée faite avec la clé
privée ZENTRA. Zentra Update refuse un manifeste sans signature valide pour la clé
`keys/zentra-update.pub` intégrée à ZENTRA OS.

## Manifeste cumulatif

Chaque nouvelle version **garde** les opérations des versions précédentes (une seule par destination)
et en ajoute. Sur chaque ordinateur, Zentra Update ne télécharge et ne fait que ce qui manque :
un ordinateur en 0.1 reçoit tout, un ordinateur en 0.4 ne reçoit que la nouveauté de la 0.5.

## Champs principaux

| Champ | Type | Obligatoire | Rôle |
|---|---|---|---|
| `schema_version` | entier | oui | Toujours `1` pour ce format. Toute autre valeur est refusée. |
| `version` | texte | oui | Version publiée (`0.2`, `0.3`, `1.2.0`). `0.1` = `0.1.0`. |
| `minimum_version` | texte | oui | Version minimale installée : `0.1` (ISO de base). |
| `release_notes` | liste de textes | oui | Nouveautés de cette version, affichées à l'utilisateur. |
| `updates` | liste d'opérations | oui | Peut être vide. |

## Opérations

Toute action non listée ici est refusée, ainsi que tout champ inconnu.

| `action` | Champs | Effet sur un ordinateur |
|---|---|---|
| `add` | `source`, `destination`, `sha256`, `size` | Absent : ajouté. Identique : rien. Différent et posé par Zentra Update : remplacé (sauvegardé). Sinon : refus. |
| `replace` | `source`, `destination`, `sha256`, `size` | Comme `add`, mais peut aussi remplacer un fichier présent non posé par Zentra Update (sauvegardé). |
| `delete` | `destination` | Absent : rien. Posé par Zentra Update : supprimé (sauvegardé). Sinon : refus. |
| `install_package` | `package` **ou** `source` + `sha256` + `size` | Paquet Debian par son nom (déjà installé : rien), ou `.deb` de ce dépôt (même version déjà installée : rien). Tous les paquets d'une mise à jour sont installés en une seule fois, sans jamais en supprimer. |

- `source` : chemin relatif dans `zentra-os-updates/`, sous `updates/`. L'adresse est construite par Zentra Update :
  `https://raw.githubusercontent.com/Hydra356/ZENTRA-OS/main/zentra-os-updates/<source>`.
- `destination` : chemin absolu, uniquement sous :
  - `/usr/share/wallpapers/Zentra*/` (fonds d'écran KDE)
  - `/usr/share/zentra/updates/`
  - `/usr/share/plasma/look-and-feel/org.zentra.*/`
  - `/usr/share/color-schemes/Zentra*.colors`

  Un fichier appartenant à un paquet Debian n'est jamais modifié : on publie un nouveau `.deb`.
- `sha256` et `size` : calculés par la publication, jamais à la main.
- Nom des `.deb` : `<paquet>_<version>_<architecture>.deb`.

Zentra Update n'exécute jamais de commande provenant du manifeste. En cas d'échec, tout est restauré.

## Publier une version (sans ISO)

Depuis Windows, dans `C:\Users\ejedh\zentra-os` :

1. Ajouts éventuels, dans la VM zentra-builder :
   - fond d'écran : `scripts/make-wallpaper-update.sh <Nom> <graine> "<Nom affiché>"` puis
     `scripts/manifest_tool.py add zentra-os-updates <source> <destination>` pour chaque fichier ;
   - application Debian : `scripts/manifest_tool.py add-package zentra-os-updates <nom>` ;
   - paquet .deb maison : le copier dans `updates/packages/` puis `scripts/manifest_tool.py add-deb zentra-os-updates <fichier.deb>` ;
   - modification de ZENTRA OS (thème, réglages, Zentra Update…) : modifier les sources du projet.
2. `.\host\publier.ps1 -Version 0.3 -Notes "Nouveauté 1","Nouveauté 2"` :
   paquets ZENTRA reconstruits à la nouvelle version, manifeste, signature, aperçu, et dossier
   `out\github-upload\zentra-os-updates\` contenant uniquement les fichiers nouveaux ou modifiés.
3. Envoyer ce dossier sur GitHub (Add file → Upload files), **en un seul commit**.
4. `.\host\publier.ps1 -Verifier` : confirme que GitHub est identique au projet.

Ne jamais modifier `manifest.json` sur GitHub : la signature deviendrait invalide.
Les exemples de `examples/` ne sont jamais lus par Zentra Update.
