"""Exercice 3 : combiner plusieurs ressources (comme des jointures)."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Chargement : chaque route n'est appelée qu'UNE seule fois ---
# Nombre total de requêtes HTTP de cette version : 3
# (/users, /posts et /comments).
users = requests.get(f"{BASE_URL}/users").json()
posts = requests.get(f"{BASE_URL}/posts").json()
comments = requests.get(f"{BASE_URL}/comments").json()

# --- Index pour retrouver rapidement un élément par son identifiant ---
users_par_id = {u["id"]: u for u in users}
posts_par_id = {p["id"]: p for p in posts}

# Commentaires regroupés par article : {postId: [commentaires...]}
comments_par_post = {}
for c in comments:
    comments_par_post.setdefault(c["postId"], []).append(c)


# --- Question 1 : afficher_article ---
def afficher_article(post_id):
    """Affiche le titre, l'auteur et le nombre de commentaires d'un article."""
    article = posts_par_id[post_id]
    auteur = users_par_id[article["userId"]]  # jointure post -> user
    nb_commentaires = len(comments_par_post.get(post_id, []))
    print(f"Titre   : {article['title']}")
    print(f"Auteur  : {auteur['name']}")
    print(f"Comment.: {nb_commentaires}")


afficher_article(1)

# --- Question 2 : utilisateur dont les articles ont reçu le plus de commentaires ---
total_par_user = {}
for p in posts:
    nb = len(comments_par_post.get(p["id"], []))
    total_par_user[p["userId"]] = total_par_user.get(p["userId"], 0) + nb

meilleur_id = max(total_par_user, key=total_par_user.get)
print(f"Plus commenté : {users_par_id[meilleur_id]['name']} "
      f"({total_par_user[meilleur_id]} commentaires)")

# --- Question 3 : domaines des e-mails des commentateurs de l'utilisateur 1 ---
ids_articles_user1 = {p["id"] for p in posts if p["userId"] == 1}
domaines = {
    c["email"].split("@")[1]
    for c in comments
    if c["postId"] in ids_articles_user1
}  # un ensemble (set) supprime les doublons
print(sorted(domaines))  # triés par ordre alphabétique