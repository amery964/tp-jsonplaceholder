"""Client en ligne de commande pour les articles de JSONPlaceholder.

Usage :
    python blog.py lire 5
    python blog.py creer "Titre" "Contenu"
    python blog.py modifier 5 "Nouveau titre"
    python blog.py supprimer 5
"""
import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
ENTETES = {"Content-Type": "application/json; charset=UTF-8"}


def lire(post_id):
    reponse = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=2)
    if reponse.status_code == 404:
        print(f"Article {post_id} introuvable.")
        return
    article = reponse.json()
    print(f"[{article['id']}] {article['title']}")
    print(article["body"])


def creer(titre, contenu):
    donnees = {"title": titre, "body": contenu, "userId": 1}
    reponse = requests.post(
        f"{BASE_URL}/posts", json=donnees, headers=ENTETES, timeout=2
    )
    print(f"Créé (code {reponse.status_code}), id attribué : {reponse.json()['id']}")


def modifier(post_id, nouveau_titre):
    reponse = requests.patch(
        f"{BASE_URL}/posts/{post_id}",
        json={"title": nouveau_titre},
        headers=ENTETES,
        timeout=2,
    )
    print(f"Modifié (code {reponse.status_code}) :", reponse.json())


def supprimer(post_id):
    reponse = requests.delete(f"{BASE_URL}/posts/{post_id}", timeout=2)
    print(f"Supprimé (code {reponse.status_code})")


# commande -> (fonction, nombre d'arguments attendus)
COMMANDES = {
    "lire": (lire, 1),
    "creer": (creer, 2),
    "modifier": (modifier, 2),
    "supprimer": (supprimer, 1),
}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDES:
        print(__doc__)
        sys.exit(1)
    fonction, nb_arguments = COMMANDES[sys.argv[1]]
    arguments = sys.argv[2:]
    if len(arguments) != nb_arguments:
        print(__doc__)
        sys.exit(1)
    fonction(*arguments)


if __name__ == "__main__":
    main()