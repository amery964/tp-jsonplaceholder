# TP API REST (JSONPlaceholder) : réponses

DJANANG Amery

API utilisée : https://jsonplaceholder.typicode.com (sans clé, sans inscription).

## Exécution

```
pip install requests
python ex1.py
python ex2.py
python ex3.py
python ex4.py
python blog.py lire 5
python ex5.py
python rapport.py
```

## Fichiers

| Fichier | Contenu |
|---|---|
| `ex1.py` | Exercice 1 : première requête GET |
| `ex2.py` | Exercice 2 : paramètres, filtrage, pagination |
| `ex3.py` | Exercice 3 : combiner plusieurs ressources |
| `ex4.py`, `blog.py` | Exercice 4 : POST, PUT, PATCH, DELETE et client en ligne de commande |
| `ex5.py` | Exercice 5 : gestion des erreurs |
| `api.py`, `rapport.py` | Exercice 6 : mini-projet |
| `rapport.csv`, `rapport.json` | Résultats de l'exercice 6 |

## Exercice 1

- **Type renvoyé par `reponse.json()`** : un `dict` (un objet JSON). Pour `/users`, on obtient une `list` de `dict`.
- Le nom, l'e-mail et la ville s'obtiennent avec `utilisateur["name"]`, `utilisateur["email"]` et `utilisateur["address"]["city"]` (la ville est imbriquée dans `address`).
- `get_user(user_id)` renvoie le dictionnaire d'un utilisateur.
- Affichage de la liste complète au format `[id] Nom - entreprise`, par exemple `[1] Leanne Graham - Romaguera-Crona`.

## Exercice 2

- **URL appelée** : `https://jsonplaceholder.typicode.com/todos?userId=3&completed=true`
- **Utilisateur 5** : 12 tâches terminées, 8 non terminées.
- **Taux de tâches terminées par utilisateur** : 55 %, 40 %, 35 %, 30 %, 60 %, 30 %, 45 %, 55 %, 40 %, 60 % (utilisateurs 1 à 10). Les deux méthodes donnent exactement le même résultat.
- **Comparaison des temps** : méthode a (10 requêtes) = 0,60 s, méthode b (1 requête) = 0,04 s.
  Chaque requête HTTP coûte un aller-retour réseau (la latence), qui domine le temps de calcul. La méthode a paie cette latence 10 fois, la méthode b une seule fois, et le regroupement en Python est négligeable.
- **Pagination** : `params={"_limit": 10, "_page": 2}` renvoie les articles 11 à 20.

## Exercice 3

- **Article 1** : titre « sunt aut facere repellat provident occaecati excepturi optio reprehenderit », auteur Leanne Graham, 5 commentaires.
- **Utilisateur dont les articles ont reçu le plus de commentaires** : Leanne Graham, avec 50 commentaires au total.
- **Domaines des e-mails des commentateurs de l'utilisateur 1** : liste triée par ordre alphabétique et sans doublon (de `albertha.name` à `yasmin.io`, voir la sortie de `ex3.py`).
- **Nombre de requêtes HTTP de la version finale** : 3 (`/users`, `/posts`, `/comments`). Chaque route est appelée une seule fois, et les jointures se font en Python avec des dictionnaires (index par identifiant).

## Exercice 4

- **POST** : code **201 (Created)**, id attribué 101. Ce n'est pas 200 car une nouvelle ressource a été créée : 201 est plus précis que 200 (« OK »).
- **PUT et PATCH** : PUT remplace toute la ressource. En n'envoyant que le titre, `userId` et `body` disparaissent de la réponse (on obtient seulement `title` et `id`). PATCH ne modifie que le champ envoyé et conserve tous les autres.
- **DELETE** : code 200, corps `{}` (vide).
- **En-tête** : `Content-Type: application/json; charset=UTF-8`, vérifié avec `reponse.request.headers`.
- **Client `blog.py`** : commandes `lire`, `creer`, `modifier` et `supprimer`, par exemple `python blog.py modifier 5 "Nouveau titre"`.
- JSONPlaceholder simule les écritures : un GET ultérieur ne montre pas les modifications (l'id 101 est renvoyé à chaque création).

## Exercice 5

- **`/users/999`** renvoie le code **404** et `reponse.json()` vaut `{}`.
- `get_user` utilise `raise_for_status()` dans un `try/except` : elle affiche un message clair et renvoie `None` si l'utilisateur n'existe pas.
- **Serveur injoignable** simulé avec `https://jsonplaceholder.invalid` : `requests.exceptions.ConnectionError`.
- **Délai maximal** : `timeout=2` sur toutes les requêtes. Un délai volontairement trop court (`timeout=0.001`) lève une `ReadTimeout`, sous-classe de `requests.exceptions.Timeout`.
- **`appel_api(url, tentatives=3)`** réessaie en cas d'erreur réseau ou de code 5xx avec une attente croissante (1 s, 2 s, 4 s...), et ne réessaie pas sur un 404.

| Situation | Exception ou code | Réaction du script |
|---|---|---|
| Ressource introuvable | Code 404, `HTTPError` via `raise_for_status()` | `get_user` affiche un message et renvoie `None`, sans réessai |
| Serveur injoignable | `ConnectionError` | Message clair, puis réessais (1 s, 2 s, 4 s), puis abandon |
| Réponse trop lente | `Timeout` (`ReadTimeout` observé, au-delà de 2 s) | Message clair, puis réessais avec attente croissante |
| Erreur serveur | Code 5xx (par exemple 500) | Réessais avec attente croissante, puis abandon |

## Exercice 6

- **Architecture** : `api.py` regroupe les appels (timeout, réessais, gestion des erreurs, compteur de requêtes) et `rapport.py` l'importe pour calculer et exporter le rapport.
- **Requêtes HTTP** : 5 au total (une par route : `users`, `posts`, `comments`, `todos`, `albums`), sous la limite de 6.
- **Calculs par utilisateur** : nombre d'articles, de commentaires reçus (via `postId` puis `userId`), de tâches, taux de tâches terminées (en %) et nombre d'albums. Aucun identifiant n'est écrit en dur.
- **Exports** : `rapport.csv` (module `csv`) et `rapport.json` (indenté), triés par nombre de commentaires reçus décroissant. Exemple de première ligne : `1,Leanne Graham,Gwenborough,10,50,20,55.0,10`.
- **Résumé affiché** : utilisateur le plus actif = Leanne Graham (celui dont les articles ont reçu le plus de commentaires, critère qui départage les utilisateurs car chacun a le même nombre d'articles, de tâches et d'albums), taux moyen de tâches terminées = 45,0 %, requêtes HTTP envoyées = 5.
- **API injoignable** : le script s'arrête proprement avec un message clair (`Impossible de générer le rapport : ...`).
- **Options supplémentaires** : `--user 3` génère le rapport d'un seul utilisateur et `--format csv|json` choisit le format d'export.
