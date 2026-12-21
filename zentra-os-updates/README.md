# ZENTRA OS : mises à jour

Dossier lu par **Zentra Update**, le logiciel de mise à jour de ZENTRA OS.

- `manifest.json` : dernière version publiée et opérations (format : `FORMAT.md`).
- `manifest.json.sig` : signature du manifeste. Sans elle, aucune mise à jour n'est acceptée.
- `keys/zentra-update.pub` : clé publique de vérification (aussi intégrée à ZENTRA OS).
- `updates/wallpapers/`, `updates/themes/`, `updates/packages/` : fichiers des mises à jour.
- `examples/` : exemples de manifeste, jamais appliqués.

Adresse du manifeste :
`https://raw.githubusercontent.com/Hydra356/ZENTRA-OS/main/zentra-os-updates/manifest.json`

La procédure de publication est décrite dans `FORMAT.md`. La clé privée de signature
ne doit jamais être déposée dans ce dépôt.
