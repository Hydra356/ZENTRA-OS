#!/usr/bin/env python3
"""Prototype Zentra Update : vérifie et affiche le manifeste, sans rien installer."""

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import PurePosixPath

DEFAULT_MANIFEST = (
    "https://raw.githubusercontent.com/VOTRE_COMPTE/VOTRE_DEPOT/main/manifest.json"
)
ALLOWED_ACTIONS = {"add", "replace", "delete", "install_package"}

def fetch_json(url):
    request = urllib.request.Request(
        url, headers={"User-Agent": "Zentra-Update/0.1"}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))

def validate_manifest(data):
    if not isinstance(data, dict):
        raise ValueError("Le manifeste doit être un objet JSON.")
    if data.get("schema_version") != 1:
        raise ValueError("Version de schéma non prise en charge.")
    if not isinstance(data.get("version"), str):
        raise ValueError("Champ 'version' manquant ou invalide.")
    updates = data.get("updates")
    if not isinstance(updates, list):
        raise ValueError("Le champ 'updates' doit être une liste.")

    for index, item in enumerate(updates):
        if not isinstance(item, dict):
            raise ValueError(f"Opération {index}: format invalide.")
        if item.get("action") not in ALLOWED_ACTIONS:
            raise ValueError(f"Opération {index}: action inconnue.")
        destination = item.get("destination", "")
        if not isinstance(destination, str) or not destination.startswith("/"):
            raise ValueError(f"Opération {index}: destination absolue requise.")
        if ".." in PurePosixPath(destination).parts:
            raise ValueError(f"Opération {index}: destination interdite.")
        if item["action"] != "delete":
            source = item.get("source", "")
            if not isinstance(source, str) or source.startswith("/") or ".." in PurePosixPath(source).parts:
                raise ValueError(f"Opération {index}: source relative invalide.")
            digest = item.get("sha256", "")
            if not isinstance(digest, str) or len(digest) != 64:
                raise ValueError(f"Opération {index}: SHA-256 manquant ou invalide.")

def main():
    parser = argparse.ArgumentParser(description="Zentra Update (simulation)")
    parser.add_argument("--manifest", default=DEFAULT_MANIFEST,
                        help="URL HTTPS du manifeste GitHub")
    args = parser.parse_args()

    if not args.manifest.startswith("https://"):
        print("Erreur : seule une URL HTTPS est acceptée.", file=sys.stderr)
        return 2

    try:
        data = fetch_json(args.manifest)
        validate_manifest(data)
    except Exception as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1

    print(f"Zentra OS — version publiée : {data['version']}")
    for item in data["updates"]:
        print(f"- {item['action']}: {item['destination']}")
    print("\nMode simulation : aucun fichier n'a été téléchargé ou modifié.")
    print("N'activez pas l'installation réelle avant d'ajouter signatures,")
    print("contrôles d'intégrité effectifs, sauvegardes et retour arrière.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
