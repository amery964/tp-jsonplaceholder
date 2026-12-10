"""Exercice 6 : rapport d'activité des utilisateurs de JSONPlaceholder.

Usage :
    python rapport.py
    python rapport.py --user 3 --format csv
"""
import argparse
import csv
import json
import sys
from collections import Counter

import api

COLONNES = ["id", "nom", "ville", "articles", "commentaires_recus",
            "taches", "taux_termine", "albums"]


def construire_rapport():
    """Appelle chaque route UNE fois (5 requêtes) et calcule une ligne par utilisateur."""
    users = api.recuperer("users")
    posts = api.recuperer("posts")
    comments = api.recuperer("comments")
    todos = api.recuperer("todos")
    albums = api.recuperer("albums")

    # Un commentaire est lié à un article (postId), qui est lié à un auteur (userId).
    auteur_de = {p["id"]: p["userId"] for p in posts}

    # Counter renvoie 0 pour une clé absente : pratique pour les utilisateurs sans données.
    nb_articles = Counter(p["userId"] for p in posts)
    nb_commentaires = Counter(
        auteur_de[c["postId"]] for c in comments if c["postId"] in auteur_de
    )
    nb_taches = Counter(t["userId"] for t in todos)
    nb_terminees = Counter(t["userId"] for t in todos if t["completed"])
    nb_albums = Counter(a["userId"] for a in albums)

    lignes = []
    for u in users:  # aucun identifiant écrit en dur : tout vient de l'API
        uid = u["id"]
        taux = round(100 * nb_terminees[uid] / nb_taches[uid], 1) if nb_taches[uid] else 0.0
        lignes.append({
            "id": uid,
            "nom": u["name"],
            "ville": u["address"]["city"],
            "articles": nb_articles[uid],
            "commentaires_recus": nb_commentaires[uid],
            "taches": nb_taches[uid],
            "taux_termine": taux,
            "albums": nb_albums[uid],
        })
    # Tri par nombre de commentaires reçus, décroissant.
    lignes.sort(key=lambda ligne: ligne["commentaires_recus"], reverse=True)
    return lignes


def exporter_csv(lignes, chemin="rapport.csv"):
    with open(chemin, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=COLONNES)
        writer.writeheader()
        writer.writerows(lignes)


def exporter_json(lignes, chemin="rapport.json"):
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(lignes, fichier, indent=2, ensure_ascii=False)


def afficher_resume(lignes):
       # Définition choisie : le plus actif est celui dont les articles
    # ont reçu le plus de commentaires (critère qui départage les utilisateurs,
    # car chacun a le même nombre d'articles, de tâches et d'albums).
    plus_actif = max(lignes, key=lambda l: l["commentaires_recus"])
    moyenne = sum(l["taux_termine"] for l in lignes) / len(lignes)
    print("--- Résumé ---")
    print(f"Utilisateur le plus actif : {plus_actif['nom']}")
    print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
    print(f"Requêtes HTTP envoyées : {api.nombre_requetes()}")


def main():
    parser = argparse.ArgumentParser(description="Rapport d'activité JSONPlaceholder")
    parser.add_argument("--user", type=int, help="ne traiter que cet utilisateur")
    parser.add_argument("--format", choices=["csv", "json"],
                        help="n'exporter que ce format (par défaut : les deux)")
    args = parser.parse_args()

    try:
        lignes = construire_rapport()
    except api.ErreurAPI as erreur:
        print(f"Impossible de générer le rapport : {erreur}")
        sys.exit(1)  # fin propre avec un message clair

    if args.user is not None:
        lignes = [l for l in lignes if l["id"] == args.user]
        if not lignes:
            print(f"Utilisateur {args.user} introuvable.")
            sys.exit(1)

    if args.format in (None, "csv"):
        exporter_csv(lignes)
        print("rapport.csv écrit.")
    if args.format in (None, "json"):
        exporter_json(lignes)
        print("rapport.json écrit.")
    afficher_resume(lignes)


if __name__ == "__main__":
    main()