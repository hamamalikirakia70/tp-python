"""TP04 - Caisse organisée en fonctions."""

SEUIL_REMISE_1 = 50000
TAUX_REMISE_1 = 0.10
SEUIL_REMISE_2 = 20000
TAUX_REMISE_2 = 0.05
TAUX_FRAIS_MOBILE = 1  # en pourcentage


# Partie A : fonctions de calcul
def calculer_taux_remise(montant: int) -> float:
    """Renvoie 0.10, 0.05 ou 0 selon le montant total."""
    if montant >= SEUIL_REMISE_1:
        return TAUX_REMISE_1
    if montant >= SEUIL_REMISE_2:
        return TAUX_REMISE_2
    return 0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs (entier, tronqué comme avec //)."""
    pourcentage = round(calculer_taux_remise(montant) * 100)
    return montant * pourcentage // 100


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais selon le mode de paiement."""
    if mode == "M":
        return net * TAUX_FRAIS_MOBILE // 100
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:,}".replace(",", " ") + " FCFA"


# Partie B : saisie et affichage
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


def saisir_mode_paiement() -> str:
    """Renvoie "E", "M" ou "C" (minuscule ou majuscule acceptée)."""
    while True:
        mode = input("Paiement (E espèces, M mobile, C crédit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Réponse invalide.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    montant = quantite * prix_unitaire
    print(f"{article:<15}{quantite:>4} x {prix_unitaire:>8} = {montant:>10} FCFA")


def afficher_recapitulatif(
    nombre: int, brut: int, remise: int, frais: int, net: int
) -> None:
    """Affiche le bas du ticket."""
    print("=" * 36)
    print(f"{'Nombre d articles':<20}: {nombre:>13}")
    print(f"{'Montant brut':<20}: {formater_montant(brut):>14}")
    print(f"{'Remise':<20}: {formater_montant(remise):>14}")
    print(f"{'Frais':<20}: {formater_montant(frais):>14}")
    print(f"{'NET À PAYER':<20}: {formater_montant(net):>14}")
    print("=" * 36)


# Partie C : programme principal
def main() -> None:
    """Enchaîne la saisie, les calculs et l'affichage."""
    total = 0
    nombre = 0

    while True:
        nom = input("Nom de l'article (vide pour terminer) : ").strip()
        if nom == "":
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(nom, quantite, prix)
        total += prix * quantite
        nombre += 1

    if nombre == 0:
        print("Aucun article saisi.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)

    match mode:
        case "E":
            pass
        case "M":
            pass
        case "C":
            print("Le montant est inscrit au cahier du client.")

    afficher_recapitulatif(nombre, total, remise, frais, net + frais)


if __name__ == "__main__":
    main()
