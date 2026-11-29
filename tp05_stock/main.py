"""TP05 - Gestion d'un stock avec des listes et des tuples."""

SEUIL_COMMANDE = 5
LARGEUR = 60

type Article = tuple[str, int, int]  # (nom, prix unitaire en FCFA, quantité)


# Partie A : création et affichage du stock
def creer_stock_initial() -> list[Article]:
    """Renvoie le stock de départ (deux articles ont une quantité inférieure à 5)."""
    return [
        ("Sucre 1 kg", 850, 40),
        ("Riz 25 kg", 12500, 12),
        ("Huile 1 L", 1200, 3),
        ("Lait en poudre", 2500, 25),
        ("Savon", 300, 60),
        ("Pâtes", 500, 4),
    ]


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers."""
    return f"{montant:,}".replace(",", " ")


def valeur_article(article: Article) -> int:
    """Renvoie la valeur d'un article : prix unitaire multiplié par quantité."""
    _, prix, quantite = article
    return prix * quantite


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées, avec sa valeur totale."""
    print()
    print("=" * LARGEUR)
    print(f"{'N°':<4}{'Article':<22}{'Prix':>10}{'Qté':>10}{'Valeur':>14}")
    print("-" * LARGEUR)
    for numero, article in enumerate(stock, start=1):
        nom, prix, quantite = article
        print(
            f"{numero:<4}{nom:<22}{formater_montant(prix):>10}"
            f"{quantite:>10}{formater_montant(valeur_article(article)):>14}"
        )
    print("-" * LARGEUR)
    print(f"{'Valeur totale (FCFA)':<36}{formater_montant(valeur_totale(stock)):>24}")
    print("=" * LARGEUR)


# Partie B : calculs (ni input ni print)
def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for article in stock:
        total += valeur_article(article)
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    noms = []
    for nom, _, quantite in stock:
        if quantite < seuil:
            noms.append(nom)
    return noms


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite.

    Utilise sorted : le stock reçu n'est pas modifié.
    """
    return sorted(stock, key=valeur_article, reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (sans tenir compte des
    majuscules), ou None s'il n'existe pas."""
    recherche = nom.strip().casefold()
    for position, (nom_article, _, _) in enumerate(stock):
        if nom_article.casefold() == recherche:
            return position
    return None


# Partie C : modifications
def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute un article au stock, sauf si un article du même nom existe déjà.

    Modifie la liste reçue.
    """
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article et renvoie True.

    Renvoie False si l'article est inconnu ou si la quantité est insuffisante.
    Modifie la liste reçue : un tuple ne se modifie pas, donc on remplace le
    tuple de l'article, à sa position, par un nouveau tuple.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix, disponible = stock[position]
    if quantite <= 0 or quantite > disponible:
        return False
    stock[position] = (nom_article, prix, disponible - quantite)
    return True


# Partie D : programme principal
def saisir_entier_positif(message: str) -> int:
    """Redemande tant que l'entier saisi n'est pas strictement positif."""
    while True:
        try:
            valeur = int(input(message))
        except ValueError:
            print("Veuillez saisir un nombre entier.")
            continue
        if valeur > 0:
            return valeur
        print("La valeur doit être strictement positive.")


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()

    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                afficher_stock(stock)
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                a_commander = articles_a_commander(stock, SEUIL_COMMANDE)
                if a_commander:
                    print(f"Articles à commander (quantité < {SEUIL_COMMANDE}) :")
                    for nom in a_commander:
                        print(f"  - {nom}")
                else:
                    print("Aucun article à commander.")
            case "4":
                nom = input("Nom de l'article vendu : ").strip()
                quantite = saisir_entier_positif("Quantité vendue : ")
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou quantité insuffisante.")
            case "5":
                nom = input("Nom du nouvel article : ").strip()
                prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
                quantite = saisir_entier_positif("Quantité : ")
                avant = len(stock)
                ajouter_article(stock, (nom, prix, quantite))
                if len(stock) == avant:
                    print("Cet article existe déjà : ajout refusé.")
                else:
                    print("Article ajouté.")
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3, 4, 5 ou 0.")


if __name__ == "__main__":
    main()
